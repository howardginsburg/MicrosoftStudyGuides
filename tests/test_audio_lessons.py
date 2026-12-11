import json
import io
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
import audio_lessons


class AudioLessonsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.guide = self.root / "guides" / "EX-123"
        self.content = self.guide / "content"
        self.content.mkdir(parents=True)
        self.audio = self.root / "docs" / "audio" / "EX-123"
        self.audio.mkdir(parents=True)
        (self.guide / "config.json").write_text(json.dumps({
            "exam": "EX-123", "fragments": ["frontmatter.html", "domain1.html"]
        }), encoding="utf-8")
        (self.content / "frontmatter.html").write_text(
            '<ol id="audio-tracks">\n</ol>', encoding="utf-8")
        self.write_objectives()
        dialogue = "\n\n".join(f"{'Andrew' if i % 2 == 0 else 'Bree'}: Turn {i}."
                               for i in range(10))
        for stem in ("1-1-1", "1-1-2"):
            (self.audio / f"{stem}.txt").write_text(dialogue, encoding="utf-8")
            (self.audio / f"{stem}.mp3").write_bytes(b"recording " + stem.encode())
        audio_lessons.update_playlist(self.guide, self.audio)
        audio_lessons.snapshot(self.guide, self.audio, False)

    def write_objectives(self, first="First", second="Second"):
        (self.content / "domain1.html").write_text(
            '<section class="domain"><section class="skillgroup">'
            f'<section class="objective" id="obj-1-1-1"><h3>1.1.1 {first}</h3><p>Fact</p></section>'
            f'<section class="objective" id="obj-1-1-2"><h3>1.1.2 {second}</h3><p>Fact</p></section>'
            '</section></section>', encoding="utf-8")

    def issues(self):
        return audio_lessons.check_guide(self.guide, self.audio)[2]

    def test_detects_guide_transcript_and_recording_changes(self):
        self.assertEqual(self.issues(), [])
        self.write_objectives(first="Changed")
        (self.audio / "1-1-1.txt").write_text(
            (self.audio / "1-1-1.txt").read_text(encoding="utf-8") + " Changed.", encoding="utf-8")
        (self.audio / "1-1-2.mp3").write_bytes(b"replacement")
        issues = "\n".join(self.issues())
        self.assertIn("playlist title differs", issues)
        self.assertIn("obj-1-1-1: source changed", issues)
        self.assertIn("obj-1-1-1: transcript changed", issues)
        self.assertIn("obj-1-1-2: audio changed", issues)
        self.assertIn("obj-1-1-2: playlist audio version is stale", issues)

    def test_detects_retired_and_missing_objectives_and_regenerates_titles(self):
        source = (self.content / "domain1.html").read_text(encoding="utf-8")
        source = source.replace("obj-1-1-2", "obj-1-1-3").replace("1.1.2 Second", "1.1.3 Third")
        (self.content / "domain1.html").write_text(source, encoding="utf-8")
        issues = "\n".join(self.issues())
        self.assertIn("obj-1-1-3: objective is missing", issues)
        self.assertIn("obj-1-1-2: playlist objective was removed", issues)
        self.assertIn("obj-1-1-2: retired objective remains", issues)
        self.assertIn("obj-1-1-3: missing or empty", issues)

    def test_playlist_uses_current_titles_and_audio_content_version(self):
        front = self.content / "frontmatter.html"
        front.write_text(front.read_text(encoding="utf-8").replace(
            "1-1-1.mp3", "1-1-1.mp3?v=old"), encoding="utf-8")
        self.write_objectives(first="Updated & improved")
        audio_lessons.update_playlist(self.guide, self.audio)
        _, tracks = audio_lessons.load_playlist(self.guide)
        self.assertEqual(tracks[0]["title"], "1.1.1 Updated & improved")
        version = audio_lessons.digest((self.audio / "1-1-1.mp3").read_bytes())[:16]
        self.assertTrue(tracks[0]["href"].endswith("?v=" + version))
        self.assertIn("source changed", "\n".join(self.issues()))

    def test_playlist_never_silently_removes_tracks(self):
        (self.audio / "1-1-2.mp3").unlink()
        original = (self.content / "frontmatter.html").read_text(encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "would remove tracks"):
            audio_lessons.update_playlist(self.guide, self.audio)
        self.assertEqual((self.content / "frontmatter.html").read_text(encoding="utf-8"), original)
        audio_lessons.update_playlist(self.guide, self.audio, allow_removals=True)
        self.assertEqual(len(audio_lessons.load_playlist(self.guide)[1]), 1)

    def test_baseline_requires_complete_files_and_explicit_replacement(self):
        with self.assertRaisesRegex(ValueError, "Baseline exists"):
            audio_lessons.snapshot(self.guide, self.audio, False)
        (self.audio / "1-1-2.mp3").unlink()
        with self.assertRaisesRegex(ValueError, "missing or empty"):
            audio_lessons.snapshot(self.guide, self.audio, True)

    def test_partial_pilot_requires_explicit_opt_in(self):
        front = self.content / "frontmatter.html"
        lines = front.read_text(encoding="utf-8").splitlines()
        front.write_text("\n".join(line for line in lines if "obj-1-1-2" not in line), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing from playlist"):
            audio_lessons.snapshot(self.guide, self.audio, True)
        audio_lessons.snapshot(self.guide, self.audio, True, allow_partial=True)
        checked, tracks, issues = audio_lessons.check_guide(self.guide, self.audio, allow_partial=True)
        self.assertEqual(len(checked), 1)
        self.assertEqual(len(tracks), 1)
        self.assertEqual(issues, [])
        self.assertIn("missing from playlist", "\n".join(self.issues()))

    def test_optional_decode_reports_corrupt_audio(self):
        failed = mock.Mock(returncode=1, stderr="invalid data")
        with mock.patch.object(audio_lessons.shutil, "which", return_value="ffmpeg"), \
             mock.patch.object(audio_lessons.subprocess, "run", return_value=failed):
            issues = audio_lessons.check_guide(self.guide, self.audio, decode=True)[2]
        self.assertIn("audio decode failed: invalid data", "\n".join(issues))

    def test_dialogue_rejects_references_to_visual_material(self):
        path = self.audio / "1-1-1.txt"
        path.write_text(path.read_text(encoding="utf-8") + " Look at the diagram.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "not standalone"):
            audio_lessons.read_dialogue(path)

    def test_synthesis_rejects_more_than_50_voice_turns(self):
        path = self.audio / "1-1-1.txt"
        path.write_text("\n\n".join(f"{'Andrew' if i % 2 == 0 else 'Bree'}: Turn {i}."
                                    for i in range(51)), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "at most 50"):
            audio_lessons.ssml_for(path)

    def test_paid_synthesis_requires_approval_and_budget_before_network(self):
        with mock.patch.object(audio_lessons, "ROOT", self.root), \
             mock.patch.object(audio_lessons, "synthesize") as synthesize:
            result = audio_lessons.main([str(self.guide), "synthesize", "--tracks", "obj-1-1-1",
                                         "--price-per-million", "10", "--endpoint",
                                         "https://example.cognitiveservices.azure.com",
                                         "--account", "user@example.com", "--budget", "1"])
            self.assertEqual(result, 1)
            synthesize.assert_not_called()
        plan = audio_lessons.synthesis_plan(self.guide, self.audio, ["obj-1-1-1"])
        with mock.patch.object(audio_lessons.shutil, "which") as which:
            with self.assertRaisesRegex(ValueError, "exceeds"):
                audio_lessons.synthesize(plan, "https://example.cognitiveservices.azure.com",
                                         "user@example.com", 0, 10, True)
            which.assert_not_called()

    def test_paid_ending_check_requires_approval(self):
        with mock.patch.object(audio_lessons, "ROOT", self.root), \
             mock.patch.object(audio_lessons, "verify_endings") as verify:
            result = audio_lessons.main([str(self.guide), "verify-endings", "--tracks", "obj-1-1-1",
                                         "--rate-per-hour", "10", "--endpoint",
                                         "https://example.cognitiveservices.azure.com",
                                         "--account", "user@example.com", "--budget", "1"])
            self.assertEqual(result, 1)
            verify.assert_not_called()

    def test_ending_cost_estimate_is_offline(self):
        with mock.patch.object(audio_lessons, "ROOT", self.root), \
             mock.patch.object(audio_lessons, "speech_client") as client:
            result = audio_lessons.main([str(self.guide), "estimate-endings", "--tracks", "obj-1-1-1",
                                         "--rate-per-hour", "10"])
            self.assertEqual(result, 0)
            client.assert_not_called()

    def test_rejects_untrusted_endpoint_before_authentication(self):
        plan = audio_lessons.synthesis_plan(self.guide, self.audio, ["obj-1-1-1"])
        with mock.patch.object(audio_lessons.shutil, "which") as which:
            with self.assertRaisesRegex(ValueError, "custom-domain"):
                audio_lessons.synthesize(plan, "https://attacker.example", "user@example.com",
                                         1, 10, True)
            which.assert_not_called()

    def test_synthesis_checks_identity_and_saves_response(self):
        plan = audio_lessons.synthesis_plan(self.guide, self.audio, ["obj-1-1-1"])
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = b"ID3" + b"audio" * 300
        opener = mock.Mock()
        opener.open.return_value = response
        with mock.patch.object(audio_lessons.shutil, "which", return_value="az"), \
             mock.patch.object(audio_lessons.subprocess, "check_output",
                               side_effect=[json.dumps({"user": {"name": "USER@example.com"}}),
                                            json.dumps({"accessToken": "token"})]), \
             mock.patch.object(audio_lessons.urllib.request, "build_opener", return_value=opener):
            audio_lessons.synthesize(plan, "https://example.cognitiveservices.azure.com",
                                     "user@example.com", 1, 10, True)
        self.assertEqual((self.audio / "1-1-1.mp3").read_bytes(), b"ID3" + b"audio" * 300)
        request = opener.open.call_args.args[0]
        self.assertEqual(request.full_url,
                         "https://example.cognitiveservices.azure.com/tts/cognitiveservices/v1")
        self.assertIn(b"DragonHDLatestNeural", request.data)

    def test_synthesis_rejects_wrong_identity_before_request(self):
        plan = audio_lessons.synthesis_plan(self.guide, self.audio, ["obj-1-1-1"])
        original = (self.audio / "1-1-1.mp3").read_bytes()
        with mock.patch.object(audio_lessons.shutil, "which", return_value="az"), \
             mock.patch.object(audio_lessons.subprocess, "check_output",
                               return_value=json.dumps({"user": {"name": "other@example.com"}})), \
             mock.patch.object(audio_lessons.urllib.request, "build_opener") as opener:
            with self.assertRaisesRegex(ValueError, "does not match"):
                audio_lessons.synthesize(plan, "https://example.cognitiveservices.azure.com",
                                         "user@example.com", 1, 10, True)
            opener.assert_not_called()
        self.assertEqual((self.audio / "1-1-1.mp3").read_bytes(), original)

    def test_verify_endings_sends_valid_pcm_and_checks_recognized_words(self):
        transcript = self.audio / "1-1-1.txt"
        transcript.write_text(transcript.read_text(encoding="utf-8").replace(
            "Turn 9.", "Good luck and happy studying."), encoding="utf-8")
        plan = audio_lessons.synthesis_plan(self.guide, self.audio, ["obj-1-1-1"])
        response = io.BytesIO(json.dumps({
            "RecognitionStatus": "Success", "DisplayText": "Good luck and happy studying."
        }).encode())
        opener = mock.Mock()
        opener.open.return_value = response
        result = mock.Mock(stdout=b"\0\0" * 16000)
        with mock.patch.object(audio_lessons.shutil, "which", return_value="ffmpeg"), \
             mock.patch.object(audio_lessons, "speech_client", return_value=("az", opener)), \
             mock.patch.object(audio_lessons, "speech_token", return_value="token"), \
             mock.patch.object(audio_lessons.subprocess, "run", return_value=result):
            audio_lessons.verify_endings(plan, self.audio, "https://example.cognitiveservices.azure.com",
                                         "user@example.com", 1, 10)
        request = opener.open.call_args.args[0]
        self.assertIn("/stt/speech/recognition/", request.full_url)
        with wave.open(io.BytesIO(request.data), "rb") as wav:
            self.assertEqual((wav.getnchannels(), wav.getsampwidth(), wav.getframerate()), (1, 2, 16000))
            self.assertEqual(wav.getnframes(), 16000)


if __name__ == "__main__":
    unittest.main()

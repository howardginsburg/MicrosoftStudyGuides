import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class AudioCatalogTest(unittest.TestCase):
    def test_badge_requires_built_playlist_and_local_recording(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            engine = root / "engine"
            guide = root / "guides" / "EX-123"
            docs = root / "docs"
            engine.mkdir()
            guide.mkdir(parents=True)
            docs.mkdir()
            for name in ("build_index.py", "audio_lessons.py"):
                shutil.copy(ROOT / "engine" / name, engine / name)
            (guide / "config.json").write_text(json.dumps({"exam": "EX-123"}), encoding="utf-8")

            def has_audio():
                subprocess.run([sys.executable, str(engine / "build_index.py")],
                               check=True, capture_output=True, text=True)
                return json.loads((docs / "guides.json").read_text(encoding="utf-8"))["guides"][0]["has_audio"]

            self.assertFalse(has_audio())
            html = docs / "EX-123.html"
            html.write_text('<ol id="audio-tracks"></ol>', encoding="utf-8")
            self.assertFalse(has_audio())
            html.write_text(
                '<ol id="audio-tracks"><li><a href="audio/EX-123/1-1-1.mp3?v=123" '
                'data-objective="obj-1-1-1">Lesson</a></li></ol>', encoding="utf-8")
            self.assertFalse(has_audio())
            audio = docs / "audio" / "EX-123" / "1-1-1.mp3"
            audio.parent.mkdir(parents=True)
            audio.write_bytes(b"recording")
            self.assertTrue(has_audio())
            html.write_text(
                '<ol id="audio-tracks"><li><a href="https://example.com/audio/EX-123/1-1-1.mp3" '
                'data-objective="obj-1-1-1">Lesson</a></li></ol>', encoding="utf-8")
            self.assertFalse(has_audio())


if __name__ == "__main__":
    unittest.main()

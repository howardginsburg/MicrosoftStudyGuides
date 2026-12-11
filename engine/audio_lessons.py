"""Opt-in podcast preparation, validation, and Azure Speech synthesis."""

import argparse
import hashlib
import html
from html.parser import HTMLParser
import io
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import wave
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
VOICES = {
    "Andrew": "en-US-Andrew:DragonHDLatestNeural",
    "Bree": "en-US-Bree:DragonHDLatestNeural",
}
FORMAT = "audio-24khz-48kbitrate-mono-mp3"
OBJECTIVE = re.compile(r"obj-\d+-\d+-\d+\Z")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def synthesis_settings_digest():
    return digest(json.dumps({"voices": VOICES, "format": FORMAT}, sort_keys=True).encode("utf-8"))


class ObjectiveParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.objectives = []
        self.current = None
        self.depth = 0
        self.in_heading = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and "objective" in attrs.get("class", "").split():
            if self.current is not None:
                raise ValueError("Nested objectives are not supported")
            ident = attrs.get("id", "")
            if not OBJECTIVE.fullmatch(ident):
                raise ValueError(f"Invalid objective ID: {ident}")
            self.current = {"id": ident, "parts": [], "title": []}
            self.depth = 0
        if self.current is not None:
            self.current["parts"].append(self.get_starttag_text())
            if tag == "section":
                self.depth += 1
            if tag == "h3":
                self.in_heading = True

    def handle_startendtag(self, tag, attrs):
        if self.current is not None:
            self.current["parts"].append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if self.current is None:
            return
        self.current["parts"].append(f"</{tag}>")
        if tag == "h3":
            self.in_heading = False
        if tag == "section":
            self.depth -= 1
            if self.depth == 0:
                title = html.unescape("".join(self.current["title"])).strip()
                if not title:
                    raise ValueError(f"Missing heading for {self.current['id']}")
                self.objectives.append({
                    "id": self.current["id"], "title": title,
                    "source": digest("".join(self.current["parts"]).encode("utf-8")),
                })
                self.current = None

    def handle_data(self, data):
        if self.current is not None:
            self.current["parts"].append(data)
            if self.in_heading:
                self.current["title"].append(data)

    def handle_entityref(self, name):
        self.handle_data(f"&{name};")

    def handle_charref(self, name):
        self.handle_data(f"&#{name};")

    def handle_comment(self, data):
        if self.current is not None:
            self.current["parts"].append(f"<!--{data}-->")


class PlaylistParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.lists = 0
        self.current = None
        self.tracks = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "ol" and attrs.get("id") == "audio-tracks":
            self.lists += 1
            self.depth = 1
        elif self.depth and tag == "ol":
            self.depth += 1
        if self.depth and tag == "a":
            self.current = {"id": attrs.get("data-objective", ""),
                            "href": attrs.get("href", ""), "title": ""}

    def handle_data(self, data):
        if self.current is not None:
            self.current["title"] += data

    def handle_endtag(self, tag):
        if self.current is not None and tag == "a":
            self.current["title"] = self.current["title"].strip()
            self.tracks.append(self.current)
            self.current = None
        if self.depth and tag == "ol":
            self.depth -= 1


def load_guide(guide):
    config = json.loads((guide / "config.json").read_text(encoding="utf-8"))
    exam = config["exam"]
    if not re.fullmatch(r"[A-Za-z0-9-]+", exam):
        raise ValueError("Invalid exam identifier")
    parser = ObjectiveParser()
    for fragment in config["fragments"]:
        parser.feed((guide / "content" / fragment).read_text(encoding="utf-8"))
    parser.close()
    if parser.current is not None:
        raise ValueError("Unclosed objective section")
    ids = [item["id"] for item in parser.objectives]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("No objectives or duplicate objective IDs")
    return exam, parser.objectives


def load_playlist(guide):
    path = guide / "content" / "frontmatter.html"
    text = path.read_text(encoding="utf-8")
    parser = PlaylistParser()
    parser.feed(text)
    if parser.lists != 1:
        raise ValueError("Frontmatter must contain exactly one audio-tracks list")
    return text, parser.tracks


def audio_paths(audio_dir, objective):
    stem = objective[4:]
    return audio_dir / (stem + ".txt"), audio_dir / (stem + ".mp3")


def read_dialogue(path):
    text = path.read_text(encoding="utf-8").strip()
    if re.search(r"https?://|www\.", text, re.I):
        raise ValueError(f"{path.name}: spoken URLs are not supported")
    if re.search(r"\b(?:the|this|our|your)\s+(?:study\s+)?(?:guide|diagram|figure)\b", text, re.I):
        raise ValueError(f"{path.name}: reference to a guide or visual is not standalone audio")
    turns = []
    for paragraph in re.split(r"\n\s*\n", text):
        speaker, separator, content = paragraph.partition(": ")
        if not separator or speaker not in VOICES or not content.strip():
            raise ValueError(f"{path.name}: invalid speaker or empty turn")
        turns.append((speaker, content.strip()))
    if len(turns) < 10 or {speaker for speaker, _ in turns} != set(VOICES):
        raise ValueError(f"{path.name}: expected at least ten turns with both speakers")
    return turns


def expected_href(exam, ident):
    return f"audio/{exam}/{ident[4:]}.mp3"


def check_guide(guide, audio_dir, *, check_state=True, decode=False, allow_partial=False):
    exam, objectives = load_guide(guide)
    _, tracks = load_playlist(guide)
    issues = []
    ids = [item["id"] for item in objectives]
    track_ids = [track["id"] for track in tracks]
    if not track_ids:
        issues.append("Playlist has no audio lessons")
    if audio_dir.is_dir():
        expected_names = {path.name for ident in ids for path in audio_paths(audio_dir, ident)}
        for path in sorted(audio_dir.iterdir()):
            if path.is_file() and path.suffix in (".txt", ".mp3") and path.name not in expected_names:
                issues.append(f"{path.name}: audio file has no current objective")
    if track_ids != ids:
        for ident in ids:
            if not allow_partial and ident not in track_ids:
                issues.append(f"{ident}: objective is missing from playlist")
        for ident in track_ids:
            if ident not in ids:
                issues.append(f"{ident}: playlist objective was removed or renumbered")
        if len(track_ids) != len(set(track_ids)):
            issues.append("Playlist contains duplicate objective IDs")
        expected_order = [ident for ident in ids if ident in track_ids]
        if track_ids != expected_order and set(track_ids) <= set(ids) and len(track_ids) == len(set(track_ids)):
            issues.append("Playlist objective order differs from the guide")
    by_id = {item["id"]: item for item in objectives}
    for track in tracks:
        objective = by_id.get(track["id"])
        if objective is None:
            issues.append(f"{track['id']}: playlist references an unknown objective")
            continue
        parts = urllib.parse.urlsplit(track["href"])
        if parts.scheme or parts.netloc or parts.fragment or parts.path != expected_href(exam, track["id"]):
            issues.append(f"{track['id']}: invalid audio path {track['href']}")
        if track["title"] != objective["title"]:
            issues.append(f"{track['id']}: playlist title differs from the guide")
        versions = urllib.parse.parse_qs(parts.query).get("v", [])
        _, audio = audio_paths(audio_dir, track["id"])
        if (len(versions) == 1 and re.fullmatch(r"[0-9a-f]{16}", versions[0])
                and audio.is_file() and versions[0] != digest(audio.read_bytes())[:16]):
            issues.append(f"{track['id']}: playlist audio version is stale; update the playlist")

    state_path = guide / "audio-state.json"
    state = None
    if check_state:
        if not state_path.exists():
            issues.append("No audio-state.json baseline; run snapshot to record the current files")
        else:
            state = json.loads(state_path.read_text(encoding="utf-8"))
            if state.get("version") != 1 or state.get("exam") != exam or not isinstance(state.get("tracks"), dict):
                raise ValueError("Invalid or incompatible audio-state.json")
            if state.get("synthesis") != synthesis_settings_digest():
                issues.append("Speech voice or format settings changed since baseline; review recordings")
            for ident in state["tracks"].keys() - set(ids):
                issues.append(f"{ident}: retired objective remains in audio state")
            for ident in state["tracks"].keys() & (set(ids) - set(track_ids)):
                issues.append(f"{ident}: baseline exists but the playlist track is missing")
    decoder = None
    if decode:
        decoder = shutil.which("ffmpeg")
        if not decoder:
            raise ValueError("--decode requires ffmpeg on PATH")
    checked_objectives = [item for item in objectives if not allow_partial or item["id"] in track_ids]
    for objective in checked_objectives:
        ident = objective["id"]
        transcript, audio = audio_paths(audio_dir, ident)
        for path in (transcript, audio):
            if not path.is_file() or path.stat().st_size == 0:
                issues.append(f"{ident}: missing or empty {path.name}")
        if not transcript.is_file() or not audio.is_file() or not audio.stat().st_size:
            continue
        try:
            read_dialogue(transcript)
        except ValueError as error:
            issues.append(str(error))
        if decoder:
            result = subprocess.run([decoder, "-v", "error", "-xerror", "-i", str(audio),
                                     "-f", "null", "-"], capture_output=True, text=True)
            if result.returncode:
                issues.append(f"{ident}: audio decode failed: {result.stderr.strip()}")
        if state is not None:
            saved = state["tracks"].get(ident)
            if saved is None:
                issues.append(f"{ident}: no baseline")
            else:
                actual = {"source": objective["source"],
                          "transcript": digest(transcript.read_bytes()),
                          "audio": digest(audio.read_bytes())}
                for field in actual:
                    if saved.get(field) != actual[field]:
                        issues.append(f"{ident}: {field} changed since baseline; review the lesson")
    return checked_objectives, tracks, issues


def update_playlist(guide, audio_dir, allow_removals=False):
    exam, objectives = load_guide(guide)
    original, old_tracks = load_playlist(guide)
    old_ids = [track["id"] for track in old_tracks]
    if len(old_ids) != len(set(old_ids)):
        raise ValueError("Playlist contains duplicate objective IDs; resolve them before updating")
    entries = []
    included = set()
    for objective in objectives:
        ident = objective["id"]
        transcript, audio = audio_paths(audio_dir, ident)
        if not transcript.is_file() or not audio.is_file():
            continue
        included.add(ident)
        href = expected_href(exam, ident) + "?v=" + digest(audio.read_bytes())[:16]
        entries.append(f'      <li><a href="{html.escape(href, quote=True)}" '
                       f'data-objective="{ident}">{html.escape(objective["title"])}</a></li>')
    if not entries:
        raise ValueError("No transcript and audio pairs found; playlist not changed")
    removed = [ident for ident in old_ids if ident not in included]
    if removed and not allow_removals:
        raise ValueError("Playlist update would remove tracks; review them and pass --allow-removals: "
                         + ", ".join(removed))
    updated, count = re.subn(r'(<ol id="audio-tracks">\s*\n).*?(\s*</ol>)',
                              lambda match: match.group(1) + "\n".join(entries) + match.group(2),
                              original, count=1, flags=re.S)
    if count != 1:
        raise ValueError("Could not locate audio-tracks list; playlist not changed")
    with (guide / "content" / "frontmatter.html").open("w", encoding="utf-8", newline="") as output:
        output.write(updated)
    print(f"Playlist updated: {len(entries)} of {len(objectives)} objectives")
    if removed:
        print("Removed playlist entries: " + ", ".join(removed))


def snapshot(guide, audio_dir, replace, allow_partial=False):
    exam, _ = load_guide(guide)
    objectives, _, issues = check_guide(guide, audio_dir, check_state=False, allow_partial=allow_partial)
    if issues:
        raise ValueError("Cannot create baseline:\n" + "\n".join(issues))
    path = guide / "audio-state.json"
    if path.exists() and not replace:
        raise ValueError("Baseline exists; pass --replace after reviewing changes")
    records = {}
    for item in objectives:
        transcript, audio = audio_paths(audio_dir, item["id"])
        records[item["id"]] = {
            "source": item["source"], "transcript": digest(transcript.read_bytes()),
            "audio": digest(audio.read_bytes()),
        }
    path.write_text(json.dumps({"version": 1, "exam": exam,
                                "synthesis": synthesis_settings_digest(), "tracks": records},
                               indent=2) + "\n", encoding="utf-8")
    print(f"Recorded change-detection baseline for {len(records)} lessons.")
    print("A baseline records current files; it does not verify accuracy or transcript/audio agreement.")


def ssml_for(transcript):
    turns = read_dialogue(transcript)
    if len(turns) > 50:
        raise ValueError(f"{transcript.name}: Speech synthesis supports at most 50 voice tags per request")
    body = "".join('<voice name="' + html.escape(VOICES[speaker], quote=True) + '">'
                   + html.escape(content) + '<break time="350ms"/></voice>'
                   for speaker, content in turns)
    return ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" '
            'xml:lang="en-US">' + body + "</speak>")


def synthesis_plan(guide, audio_dir, ids, require_ssml=True):
    _, objectives = load_guide(guide)
    known = {item["id"] for item in objectives}
    if not ids or len(ids) != len(set(ids)) or any(ident not in known for ident in ids):
        raise ValueError("Select distinct, existing objective IDs, such as obj-1-1-1")
    plan = []
    for ident in ids:
        transcript, target = audio_paths(audio_dir, ident)
        if require_ssml:
            body = ssml_for(transcript)
        else:
            read_dialogue(transcript)
            body = None
        plan.append((ident, target, body))
    return plan


def show_estimate(plan, price):
    characters = sum(len(ssml) for _, _, ssml in plan)
    estimate = characters * price / 1_000_000
    print(f"{len(plan)} lessons; {characters} SSML characters; rough estimate: {estimate:.4f}")
    print("Estimate uses the supplied rate, not a quote; billing rules, taxes and retries can change cost.")
    return estimate


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise urllib.error.HTTPError(req.full_url, code, "Redirect refused", headers, fp)


def speech_client(endpoint, account):
    url = urllib.parse.urlsplit(endpoint)
    if (url.scheme != "https" or not url.hostname
            or not re.fullmatch(r"[a-z0-9-]+\.cognitiveservices\.azure\.com", url.hostname)
            or url.username or url.password or url.port or url.path not in ("", "/")
            or url.query or url.fragment):
        raise ValueError("Endpoint must be an HTTPS Azure Cognitive Services custom-domain root")
    az = shutil.which("az.cmd" if sys.platform == "win32" else "az")
    if not az:
        raise ValueError("Azure CLI is required for synthesis")
    selected = json.loads(subprocess.check_output([az, "account", "show", "-o", "json"], text=True))
    if selected["user"]["name"].casefold() != account.casefold():
        raise ValueError("Azure CLI account does not match --account")
    return az, urllib.request.build_opener(NoRedirect())


def speech_token(az):
    return json.loads(subprocess.check_output(
        [az, "account", "get-access-token", "--resource", "https://cognitiveservices.azure.com",
         "-o", "json"], text=True))["accessToken"]


def synthesize(plan, endpoint, account, budget, price, replace):
    estimate = show_estimate(plan, price)
    if estimate > budget:
        raise ValueError("Estimated cost exceeds the approved budget")
    for ident, target, _ in plan:
        if target.exists() and not replace:
            raise ValueError(f"{ident}: recording exists; pass --replace to overwrite")
    az, opener = speech_client(endpoint, account)
    for ident, target, ssml in plan:
        request = urllib.request.Request(
            endpoint.rstrip("/") + "/tts/cognitiveservices/v1",
            data=ssml.encode("utf-8"),
            headers={"Authorization": "Bearer " + speech_token(az), "Content-Type": "application/ssml+xml",
                     "X-Microsoft-OutputFormat": FORMAT, "User-Agent": "StudyGuideAudio"},
            method="POST")
        with opener.open(request, timeout=300) as response:
            data = response.read()
        if (len(data) < 1000 or not (data.startswith(b"ID3") or
                (data[0] == 0xff and data[1] & 0xe0 == 0xe0))):
            raise ValueError(f"{ident}: invalid Speech MP3 response; existing recording preserved")
        temp = target.with_suffix(".mp3.part")
        temp.write_bytes(data)
        temp.replace(target)
        print(f"{ident}: synthesized {len(data)} bytes; verify before updating baseline")


def ending_estimate(plan, rate):
    estimate = len(plan) * 20 * rate / 3600
    print(f"{len(plan)} clips up to 20 seconds each; rough recognition estimate: {estimate:.4f}")
    print("Billing minimums, rounding and retries can change cost; this is not a hard cap.")
    return estimate


def verify_endings(plan, audio_dir, endpoint, account, budget, rate):
    estimate = ending_estimate(plan, rate)
    if estimate > budget:
        raise ValueError("Estimated cost exceeds the approved budget")
    decoder = shutil.which("ffmpeg")
    if not decoder:
        raise ValueError("Ending verification requires ffmpeg on PATH")
    for ident, target, _ in plan:
        if not target.is_file() or target.stat().st_size == 0:
            raise ValueError(f"{ident}: recording is missing or empty")
    az, opener = speech_client(endpoint, account)
    for ident, target, _ in plan:
        transcript, _ = audio_paths(audio_dir, ident)
        words = re.findall(r"[a-z']+", transcript.read_text(encoding="utf-8").lower())
        expected = set(words[-4:])
        if len(expected) < 3:
            raise ValueError(f"{ident}: transcript ending has too few distinct words to verify")
        pcm = subprocess.run(
            [decoder, "-v", "error", "-sseof", "-20", "-i", str(target), "-ac", "1",
             "-ar", "16000", "-acodec", "pcm_s16le", "-f", "s16le", "pipe:1"],
            check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
        if not pcm:
            raise ValueError(f"{ident}: no audio was decoded from the ending")
        buffer = io.BytesIO()
        with wave.open(buffer, "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(16000)
            wav.writeframes(pcm)
        request = urllib.request.Request(
            endpoint.rstrip("/") + "/stt/speech/recognition/conversation/cognitiveservices/v1?language=en-US",
            data=buffer.getvalue(), headers={"Authorization": "Bearer " + speech_token(az),
                                "Content-Type": "audio/wav; codecs=audio/pcm; samplerate=16000"},
            method="POST")
        with opener.open(request, timeout=60) as response:
            result = json.load(response)
        if result.get("RecognitionStatus") != "Success":
            raise ValueError(f"{ident}: Speech recognition did not return a successful result")
        heard = set(re.findall(r"[a-z']+", result.get("DisplayText", "").lower()))
        if len(expected & heard) < 3:
            raise ValueError(f"{ident}: ending did not match; review the transcript and recording")
        print(f"{ident}: ending recognized; this does not verify the entire recording")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("guide", type=Path, help="Guide directory")
    sub = parser.add_subparsers(dest="command", required=True)
    status = sub.add_parser("check", help="Check coverage, transcripts and baseline")
    status.add_argument("--decode", action="store_true", help="Decode every MP3 with ffmpeg")
    status.add_argument("--allow-partial", action="store_true", help="Check only listed tracks and report remaining objectives")
    playlist = sub.add_parser("playlist", help="Update the existing playlist from guide headings and available files")
    playlist.add_argument("--allow-removals", action="store_true", help="Allow removing reviewed playlist entries")
    snap = sub.add_parser("snapshot", help="Record current files as a change-detection baseline")
    snap.add_argument("--replace", action="store_true", help="Replace an existing baseline after review")
    snap.add_argument("--allow-partial", action="store_true", help="Baseline only listed tracks")
    estimate = sub.add_parser("estimate", help="Estimate synthesis input before authorizing a paid run")
    generate = sub.add_parser("synthesize", help="Explicitly synthesize selected lessons with Azure")
    ending_price = sub.add_parser("estimate-endings", help="Estimate ending recognition before authorizing a paid run")
    endings = sub.add_parser("verify-endings", help="Opt-in paid Speech recognition of recording endings")
    for cmd in (estimate, generate):
        cmd.add_argument("--tracks", nargs="+", required=True, help="Objective IDs, e.g. obj-1-1-1")
        cmd.add_argument("--price-per-million", type=float, required=True,
                         help="User-verified rate in the budget currency per million characters")
    generate.add_argument("--endpoint", required=True, help="Azure Speech custom-domain root")
    generate.add_argument("--account", required=True, help="Expected Azure CLI account")
    generate.add_argument("--budget", type=float, required=True, help="Approved estimated budget")
    generate.add_argument("--approve-cost", action="store_true", help="Confirm explicit approval for this paid run")
    generate.add_argument("--replace", action="store_true", help="Replace selected existing recordings")
    for cmd in (ending_price, endings):
        cmd.add_argument("--tracks", nargs="+", required=True, help="Objective IDs, e.g. obj-1-1-1")
        cmd.add_argument("--rate-per-hour", type=float, required=True, help="User-verified recognition rate per hour")
    endings.add_argument("--endpoint", required=True, help="Azure Speech custom-domain root")
    endings.add_argument("--account", required=True, help="Expected Azure CLI account")
    endings.add_argument("--budget", type=float, required=True, help="Approved estimated budget")
    endings.add_argument("--approve-cost", action="store_true", help="Confirm explicit approval for this paid run")
    args = parser.parse_args(argv)
    guide = args.guide.resolve()
    try:
        exam, _ = load_guide(guide)
        audio_dir = ROOT / "docs" / "audio" / exam
        if args.command == "check":
            objectives, _, issues = check_guide(guide, audio_dir, decode=args.decode,
                                                allow_partial=args.allow_partial)
            for issue in issues:
                print("ERROR:", issue, file=sys.stderr)
            if issues:
                return 1
            print(f"Audio checks passed for {len(objectives)} lessons"
                  + (" with MP3 decoding." if args.decode else " (MP3 decoding not requested)."))
            if args.allow_partial:
                _, all_objectives = load_guide(guide)
                included = {item["id"] for item in objectives}
                missing = [item["id"] for item in all_objectives if item["id"] not in included]
                print("Objectives without playlist tracks: " + (", ".join(missing) if missing else "none"))
            print("These checks do not prove accuracy or transcript/audio agreement; listening review is required.")
        elif args.command == "playlist":
            update_playlist(guide, audio_dir, args.allow_removals)
        elif args.command == "snapshot":
            snapshot(guide, audio_dir, args.replace, args.allow_partial)
        else:
            plan = synthesis_plan(guide, audio_dir, args.tracks,
                                  require_ssml=args.command in ("estimate", "synthesize"))
            if args.command in ("estimate", "synthesize") and not 0 <= args.price_per_million < float("inf"):
                raise ValueError("Price must be finite and nonnegative")
            if args.command in ("estimate-endings", "verify-endings") and not 0 <= args.rate_per_hour < float("inf"):
                raise ValueError("Recognition rate must be finite and nonnegative")
            if args.command == "estimate":
                show_estimate(plan, args.price_per_million)
            elif args.command == "estimate-endings":
                ending_estimate(plan, args.rate_per_hour)
            else:
                if not args.approve_cost:
                    raise ValueError("Paid Speech operations require --approve-cost")
                if not 0 <= args.budget < float("inf"):
                    raise ValueError("Budget must be finite and nonnegative")
                if args.command == "synthesize":
                    synthesize(plan, args.endpoint, args.account, args.budget, args.price_per_million, args.replace)
                else:
                    verify_endings(plan, audio_dir, args.endpoint, args.account, args.budget, args.rate_per_hour)
        return 0
    except (ValueError, KeyError, OSError, json.JSONDecodeError,
            subprocess.CalledProcessError, urllib.error.URLError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

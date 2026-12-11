"""Opt-in browser playback smoke test for a locally built audio-enabled guide."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import sys
import threading
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exam", help="Exam ID, for example DP-700")
    parser.add_argument("--channel", default="msedge", help="Installed Playwright Chromium channel")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9-]+", args.exam):
        parser.error("Invalid exam ID")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Playwright is required for this optional browser test.")

    docs = ROOT / "docs"
    audio_dir = docs / "audio" / args.exam
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(docs)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel=args.channel, headless=True)
            try:
                page = browser.new_page(viewport={"width": 390, "height": 844})
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))

                def serve_audio(route):
                    filename = Path(unquote(urlparse(route.request.url).path)).name
                    path = audio_dir / filename
                    if not path.is_file():
                        route.fulfill(status=404, body="Missing audio")
                        return
                    data = path.read_bytes()
                    headers = {"Accept-Ranges": "bytes", "Content-Type": "audio/mpeg"}
                    range_header = route.request.headers.get("range")
                    if range_header:
                        match = re.fullmatch(r"bytes=(\d+)-(\d*)", range_header)
                        if not match:
                            raise ValueError(f"Unexpected Range header: {range_header}")
                        start = int(match.group(1))
                        end = min(int(match.group(2)) if match.group(2) else len(data) - 1, len(data) - 1)
                        headers["Content-Range"] = f"bytes {start}-{end}/{len(data)}"
                        route.fulfill(status=206, headers=headers, body=data[start:end + 1])
                    else:
                        route.fulfill(status=200, headers=headers, body=data)

                page.route("**/*.mp3*", serve_audio)
                page.goto(f"http://127.0.0.1:{server.server_port}/{args.exam}.html")
                tracks = page.locator("#audio-tracks a")
                count = tracks.count()
                assert count > 0, "No audio tracks"
                assert page.locator(".audio-pilot button").count() == count
                assert not page.locator("#audio-playlist").evaluate("element => element.open")
                assert page.evaluate("""() => [...document.querySelectorAll('#audio-tracks details')]
                    .every(item => !item.open)""")
                assert page.locator("#audio-tracks > details.audio-domain").count() > 0
                assert page.locator("#audio-tracks details.audio-group").count() > 0
                page.locator("#audio-playlist > summary").click()
                domain = page.locator("#audio-tracks > details.audio-domain").first
                domain.locator(":scope > summary").click()
                group = domain.locator("details.audio-group").first
                group.locator(":scope > summary").click()
                assert tracks.first.is_visible()
                group.locator(":scope > summary").click()
                assert not tracks.first.is_visible()
                audio = page.locator("#audio-player")
                audio.evaluate("element => element.muted = true")
                page.locator(".brand").evaluate("element => element.firstChild.textContent = 'EX-123'")
                for index in sorted({0, count // 2, count - 1}):
                    track = tracks.nth(index)
                    ident = track.get_attribute("data-objective")
                    filename = track.get_attribute("href").split("?")[0].split("/")[-1]
                    button = page.locator(f"#{ident} .audio-pilot button")
                    button.click()
                    page.wait_for_function("""name => {
                        const audio = document.querySelector('#audio-player');
                        return audio.currentSrc.includes(name) && audio.readyState >= 1 && !audio.paused;
                    }""", arg=filename)
                    if index:
                        assert page.evaluate("""() => !('mediaSession' in navigator) ||
                            !('MediaMetadata' in window) || navigator.mediaSession.metadata.artist === 'EX-123 Study Guide'""")
                    assert button.get_attribute("aria-label").startswith("Pause ")
                    button.click()
                    assert audio.evaluate("element => element.paused")
                    button.click()
                    page.wait_for_function("!document.querySelector('#audio-player').paused")
                if count > 1:
                    first_group = page.locator("#audio-tracks details.audio-group").first
                    first_group_size = first_group.locator("a").count()
                    index = min(first_group_size - 1, count - 2)
                    ident = tracks.nth(index).get_attribute("data-objective")
                    page.locator(f"#{ident} .audio-pilot button").click()
                    page.wait_for_function("""index => {
                        const audio = document.querySelector('#audio-player');
                        return audio.readyState >= 1 && !audio.paused &&
                          document.querySelectorAll('#audio-tracks a')[index].getAttribute('aria-current') === 'true';
                    }""", arg=index)
                    audio.evaluate("element => element.currentTime = element.duration - 0.25")
                    page.wait_for_function("""index =>
                        document.querySelectorAll('#audio-tracks a')[index + 1].getAttribute('aria-current') === 'true'
                    """, arg=index)
                    page.wait_for_function("!document.querySelector('#audio-player').paused")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                assert not errors, errors
                print(f"{count} tracks: grouping, mobile playback and automatic advancement passed.")
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


if __name__ == "__main__":
    main()

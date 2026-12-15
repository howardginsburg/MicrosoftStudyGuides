# Microsoft Certification Study Guides

Community-built, **clean-room** study guides for Microsoft certification exams — each grounded only in
public **Microsoft Learn** documentation, with original writing, original SVG diagrams, and original
practice questions. Every guide ships with a matching **practice-exam simulator**. Guides are published
as a static **GitHub Pages** site.

**🔗 Live site:** https://howardginsburg.github.io/MicrosoftStudyGuides/

Because everything is original and Learn-grounded (no courseware, no exam dumps, no copied images),
the guides are safe to share.

---

## Available guides

The catalog is generated from each guide's `config.json` — browse the live site for the current list:

**👉 https://howardginsburg.github.io/MicrosoftStudyGuides/**

Each guide is a single self-contained interactive HTML file (sidebar TOC, per-objective progress
checkboxes, search, reveal-answer practice, copy-code buttons, light/dark toggle, Print button).
DP-700, DP-800, DP-600, DP-420, and AI-103 include two-voice podcast lessons for their objectives.
Open the collapsed audio playlist, then expand a domain and subdomain, or play a lesson within its objective. The shared player supports
lesson navigation, playback speed, downloading, and resuming in the same browser; it automatically
starts the next available lesson. Background playback and automatic advancement depend on the browser
and device. Streaming requires access to the separately served audio files; downloaded MP3s can be
played offline.

---

## Optional podcast workflow

Audio is **opt-in per exam**. Creating or refreshing a guide never generates speech, creates Azure
resources, or incurs Speech charges as part of a normal build. The existing lessons use Andrew as
instructor and Bree as co-host, with Azure Dragon HD voices; transcripts and MP3s are in
`docs/audio/<EXAM>/`. Scripts must be original, grounded in public Learn, engaging, and understandable
without the guide, diagrams, or spoken URLs. Use the existing research and objective text as context,
but verify technical claims and explain visual or code-dependent concepts in words.

For an explicitly requested audio collection:

1. Author one UTF-8 `<objective>.txt` transcript per objective under `docs/audio/<EXAM>/`
   (for `obj-1-1-1`, use `1-1-1.txt`). Separate dialogue turns with blank lines and prefix each
   with `Andrew: ` or `Bree: `; use both speakers and 10–50 turns per synthesis request. Review
   technical accuracy, pronunciation, pacing, standalone clarity, and costs before synthesis. Ensure
   text sent to Speech contains only approved, shareable material. No transcript/MP3 is a substitute
   for a human listening review. Dragon HD `Latest` voices can change over time.
2. Obtain the current applicable Speech price and estimate the selected scripts with
   `python engine\audio_lessons.py guides\<EXAM> estimate --tracks obj-1-1-1 --price-per-million <rate>`.
   The estimate counts SSML characters; actual billing can differ. Present the rate, currency, estimated
   spend, and scope for approval. Do not generate or provision resources until explicitly authorized.
3. Use an existing suitable Speech resource where possible. If a resource must be created, use the
   account explicitly requested by the user; verify the active account and obtain approval first.
   The generator uses the selected Azure CLI profile and verifies `--account`; configure `AZURE_CONFIG_DIR`
   if using an isolated profile. No keys or tokens belong in the repository. For an approved run:

   ```powershell
   python engine\audio_lessons.py guides\<EXAM> synthesize --tracks obj-1-1-1 --price-per-million <rate> --budget <approved-estimate> --approve-cost --account <approved-account> --endpoint https://<speech-custom-domain>.cognitiveservices.azure.com
   ```

   `--budget` and the rate use the same currency. This is an estimate guard, **not** a hard billing
   cap; taxes, billing rules, and failed or repeated requests can change the charge. Existing MP3s
   are not overwritten without `--replace`. Generated files require review before publication.
4. For a new audio-enabled guide, insert `template/audio-playlist.html` into its frontmatter. Run
   `python engine\audio_lessons.py guides\<EXAM> playlist` to populate it from current objective
   headings and transcript/MP3 pairs. Links get a content-based version to prevent stale browser
   caches. The command refuses to remove existing entries unless reviewed and run with
   `--allow-removals`. The player groups tracks using the guide's own domain and skill-group
   headings. Rebuild the guide and run `python engine\build_index.py` afterward so the catalog's
   audio badge reflects the built playlist and available recordings.
5. After reviewing the current files, run `python engine\audio_lessons.py guides\<EXAM> snapshot`
   and then `python engine\audio_lessons.py guides\<EXAM> check`. A snapshot records hashes for
   change detection; it **does not** establish that the audio matches the transcript or is accurate.
   `check` reports missing, reordered, renamed, retired, or changed objectives, transcripts, and
   recordings. Pass `--decode` to `check` to decode each MP3 with an independently installed ffmpeg.
   A deliberate pilot can use `--allow-partial` with both `snapshot` and `check`; the check reports
   objectives without tracks. Without that flag full coverage is required.
   An additional **paid** ending check can recognize the last 20 seconds of selected lessons using
   ffmpeg and Azure Speech. Obtain the current speech-to-text rate, estimate first, and get explicit
   cost approval before running recognition:

   ```powershell
   python engine\audio_lessons.py guides\<EXAM> estimate-endings --tracks obj-1-1-1 --rate-per-hour <rate>
   python engine\audio_lessons.py guides\<EXAM> verify-endings --tracks obj-1-1-1 --rate-per-hour <rate> --budget <approved-estimate> --approve-cost --account <approved-account> --endpoint https://<speech-custom-domain>.cognitiveservices.azure.com
   ```

   The rough estimate excludes billing minimums, rounding and retries. This checks only a few words
   at the end and can misrecognize them; it cannot prove the whole episode matches the transcript.
6. Run the normal guide build and the optional muted browser test
   `python tests\verify_audio_player.py <EXAM>`. The latter needs Playwright and an installed Edge
   browser (`--channel` can select another installed Chromium channel); these are not build
   dependencies. Listen to representative lessons and review the rest as appropriate before publishing.

When refreshing an audio-enabled guide, run `check` before and after the content changes. Investigate
every reported change, including renumbered/retired objectives; review and update affected transcripts,
request approval before paid regeneration, update the playlist, and recheck playback. After all
changed lessons are reviewed and verified, run `snapshot --replace` (and `--allow-partial` if
appropriate), then `check` again. A new snapshot is not a substitute for those reviews. If audio
cannot be updated, explicitly flag the stale lessons and resolve the publication decision with the user.
Keep the baseline under `guides/<EXAM>/audio-state.json`; it contains hashes, not duplicated titles.
GitHub Pages serves static MP3s and does not use Speech credentials or the Speech resource at playback
time. Consider repository history and Pages hosting limits before adding large collections.

---

## Practice-exam simulator

Every guide that ships a question bank also gets a **practice exam** at
[`exam.html`](https://howardginsburg.github.io/MicrosoftStudyGuides/exam.html). From a guide card on the
landing page, the **"Practice exam"** link deep-links to that exam (`exam.html?exam=<EXAM>`). The
simulator lets you:

- pick **Exam mode** (timed, feedback at the end) or **Practice mode** (instant per-question feedback),
- choose how many questions and which domains to include, and randomize order,
- get a scored report with a **readiness estimate** and a **per-domain breakdown** vs the blueprint
  weighting, plus per-question review with explanations and Microsoft Learn references.

Question banks are original, clean-room, and Learn-grounded — like the guides, they contain no real exam
questions or courseware. Readiness bands are unofficial (based on percent correct only).

---

## How it works

```
guides/<EXAM>/     SOURCE for each guide (config + content fragments + diagrams + research + questions)
  questions/         practice-exam bank for the guide (one domainN.json per domain, optional scenarios.json)
engine/            reusable, exam-agnostic build tooling
  build_public.py    one guide     -> docs/<EXAM>.html      (inlines CSS/JS/SVG; runs a clean-room guard)
  build_quiz.py      one guide's questions -> docs/quiz/<EXAM>.json + docs/quiz/exams.json (clean-room guard)
  build_index.py     all configs   -> docs/guides.json      (guide catalog manifest)
  build_all.py       build every guide + every quiz bank + regenerate the manifest
  audio_lessons.py   opt-in audio playlist, drift checks, estimates and paid synthesis
template/          starting points for a new exam (config.example.json, TEMPLATE.md authoring contract)
  audio-playlist.html optional player markup for an audio-enabled guide
docs/              PUBLISHED site (committed, served by Pages)
  index.html         landing page; JS fetches guides.json + quiz/exams.json and renders the guide cards
  exam.html          standalone practice-exam simulator (fetches quiz/exams.json + quiz/<EXAM>.json)
  guides.json        generated guide catalog manifest
  quiz/exams.json    generated practice-exam catalog manifest
  quiz/<EXAM>.json   each built question bank
  <EXAM>.html        each built guide
  audio/<EXAM>/      optional separately served transcripts and MP3s
```

The published site is **flat files** in `/docs`. The landing page can't list a directory on Pages, so
the build emits a `guides.json` manifest (and a `quiz/exams.json` manifest for the practice exams) that
`index.html` reads client-side — add or refresh a guide and both catalogs update themselves.

---

## Generate or refresh a guide (agentic)

Everything is driven by **`GENERATE_PUBLIC_STUDY_GUIDE.prompt.md`**. Open the repo with an AI coding
agent and ask it to either flow:

**Create a new guide**
> Use GENERATE_PUBLIC_STUDY_GUIDE to **create** a guide for exam `DP-700`

The agent scaffolds `guides/DP-700/`, fetches the official Skills Measured blueprint, researches public
Microsoft Learn (parallel sub-agents), authors original content + diagrams + practice questions **and a
matching practice-exam bank**, builds `docs/DP-700.html` + `docs/quiz/DP-700.json`, and regenerates the
`docs/guides.json` and `docs/quiz/exams.json` manifests.

**Refresh an existing guide** (full re-check)
> Use GENERATE_PUBLIC_STUDY_GUIDE to **refresh** `DP-600`

The agent re-fetches the blueprint, diffs the outline, re-pulls Learn for changed objectives, re-authors
what changed **in both the guide and its question bank**, bumps `last_refreshed`, and rebuilds both.

Both flows end by regenerating the manifests, then you commit + push and Pages redeploys.

---

## Build it yourself

Plain Python 3 (standard library only — no third-party packages):

```powershell
python engine\build_all.py                 # build every guide + every quiz bank + manifests -> docs\
python engine\build_public.py guides\DP-600  # build just one guide -> docs\DP-600.html
python engine\build_quiz.py   guides\DP-600  # build just one practice-exam bank -> docs\quiz\DP-600.json
python guides\DP-600\make_diagrams.py        # regenerate a guide's SVG diagrams

# preview the landing page / practice exams (fetch() needs http, not file://):
cd docs; python -m http.server            # then open http://localhost:8000/
```

---

## GitHub Pages

Served from **`/docs` on the default branch** (Settings → Pages). Public repo, so it works on the Free
plan. Push to the default branch and the site redeploys automatically.

---

## Requirements

- **Python 3** (standard library only) to build.
- A modern browser to view a built guide (CSS, JavaScript and diagrams are inlined; separately
  hosted audio requires a connection unless downloaded).
- For generating/refreshing guides: an AI coding agent with the **Microsoft Learn MCP tools**.
- Optional podcast synthesis or paid ending recognition: Azure CLI and an authorized Azure Speech
  resource; optional MP3 decoding and ending recognition: ffmpeg; optional browser testing:
  Playwright and an installed compatible browser.

## License & disclaimer

Code and original content are released under the **MIT License** (see `LICENSE`).

These guides are independent, unofficial study aids. They are **not affiliated with, endorsed by, or
sponsored by Microsoft**. "Microsoft", "Power BI", "Fabric", and certification exam names are trademarks
of Microsoft, used nominatively. Content is original and grounded in public Microsoft Learn
documentation; objective titles quote the public Skills Measured blueprint. Provided as-is, without warranty.

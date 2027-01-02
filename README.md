# SafeCity Agent — Multi-Agency Camera Intelligence (Demo)

**Concept demo with synthetic data. Not affiliated with Punjab Police, Safe City Authority, or ANF. No real camera access. No real person tracked.**

> **One pole, three jobs, two dashboards, zero blind handover.**
> ایک کیمرہ نیٹ ورک — ٹریفک، حفاظت اور منظور شدہ نگرانی

By **Ahmad Faraz Khan** — Senior Full-Stack AI Engineer (Agentic AI, Computer Vision, FastAPI, LangGraph/MCP).

## Repo map (start here)

> **Presentation standard:** [`docs/PRESENTATION-STANDARD.md`](docs/PRESENTATION-STANDARD.md) — 18 explored steps at the front, each with a step image + n8n-style node/circuit diagram (generated diagrams on a 3840×2160 canvas; synthetic data, not real camera imagery, not upscaled photos), notes under every image, full system circuit, code walkthrough with verified line ranges, reviewer guide, and measured results.

| Path | What is inside |
|---|---|
| [`index.html`](index.html) | Interactive dashboard (142 lines): synthetic banner, camera grid, fog slider, route + drone map, Police owner / ANF limited tabs, alerts, daily report download, 4-language switcher (English \| Urdu \| Arabic \| Chinese, RTL, persisted) |
| [`surveillance/engine.py`](surveillance/engine.py) | Core engine, pure Python, zero dependencies (230 lines): watchlist + expiry, 0.64 threshold, fog/thermal, route + honest gaps, haversine, drone plan + relay, out-of-range protocol, RBAC, hash-chained audit, daily report, demo scenario |
| [`tests/test_engine.py`](tests/test_engine.py) | 9 tests (58 lines) — threshold, expiry, fog, gaps, drone layer, alerts, RBAC, audit chain, demo |
| [`docs/PRESENTATION-STANDARD.md`](docs/PRESENTATION-STANDARD.md) | 18 explored steps + system circuit + code walkthrough + reviewer guide + measured results + honest limits |
| [`docs/presentation-assets/`](docs/presentation-assets/) | 37 PNG diagrams at 3840×2160 (18 step + 18 circuit + 1 system circuit) |
| [`media/presentation.mp4`](media/presentation.mp4) | English-narration presentation video over the 18 step images, Ken Burns movement, 1280×720 GitHub-compressed copy, 5 min 51 s (honestly not native 4K video) |
| [`media/workflow.mp4`](media/workflow.mp4) | English-narration workflow video over the 18 circuit diagrams + system circuit, 1280×720 GitHub-compressed copy, 5 min 3 s |
| [`media/thumbnail.png`](media/thumbnail.png) | Video thumbnail, 1920×1080, synthetic-demo banner included |
| [`docs/DESIGN.md`](docs/DESIGN.md) | Full design: governance/MoU model, architecture, cybersecurity, roadmap |
| [`docs/GLOBAL-COMPARISON.md`](docs/GLOBAL-COMPARISON.md) | Global depth-research comparison summary |
| [`tools/build_presentation.py`](tools/build_presentation.py) | Regenerates the diagrams, presentation doc, and narration scripts (Pillow) |

![SafeCity AI thumbnail](media/thumbnail.png)

## What it does

One Safe City camera network does three jobs at once:

1. **Traffic** — number plate (ANPR), speed, wrong-way, helmet/seatbelt, vehicle-attribute search (colour/make/body) even without a plate.
2. **Public safety** — accident, crowd, abandoned object; bispectral visible + thermal head so fog, blur and darkness do not blind the system.
3. **Authorized watchlist surveillance** — approved person/vehicle seen → instant alert with photo and location → cross-camera route → daily report.

**Out-of-range protocol (the differentiator):** when a flagged target leaves camera coverage, the system sends **repeated squad alerts** with last location, direction and time, and **auto-launches a thermal + zoom drone from city HQ** (approx. 30 km layer) that follows with live coverage and location to the ANF dashboard. A relay drone takes over on low battery.

## Governance model

- **Punjab Police / Safe City = owner** of cameras, control room, watchlist approval and retention.
- **ANF = limited dashboard under written MoU** — only approved targets/areas, live alerts, selected clips, route map, drone feed and daily report. No camera control, no bulk search.
- Non-target faces masked in ANF view; every view/search/download/export in a **hash-chained immutable audit log**.
- **Threshold discipline:** below the tested match threshold there is no alert at all; every alert is human-verified before action. A match is a lead, never proof.
- Expired watchlist entries never alert.

## Based on global depth research

Compared China, America, UK, Germany/Europe, Dubai, Saudi Arabia, Singapore and South Korea AI camera systems; took each one's strengths and fixed shared weaknesses (fog blindness, out-of-range loss, false alerts, data-sharing abuse, vendor lock-in, weak audit). Full comparison and design documents are in `docs/`.

## Run the demo

No dependencies. Open the dashboard:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

Or just open `index.html` in any browser. Click **Run Simulation** for gate → market → stop → out-of-range → drone launch. Drag the fog slider to clear CAM-02. Switch Police / ANF tabs. Generate the daily report.

**Language switcher:** pill selector at the top — **English | اردو | العربية | 中文**. The whole page switches to one language at a time (never mixed), Urdu/Arabic render right-to-left, and the choice is remembered in `localStorage` (`safecity-lang`). All 85 UI strings (headings, cards, alerts, banner, simulation messages) are translated; proper nouns, IDs, times and numbers stay as-is.

Core engine (pure Python, zero dependencies):

```bash
python3 -m surveillance.engine   # prints the synthetic demo scenario as JSON
python3 -m pytest tests/ -q      # or: python3 -m unittest discover tests
```

## Project structure

```
index.html                  Interactive dashboard (camera grid, fog, route, drone, alerts, report)
surveillance/engine.py      Watchlist/threshold, fog, route+gaps, drone plan, RBAC, audit chain, report
tests/test_engine.py        9 tests
docs/PRESENTATION-STANDARD.md  18 explored steps, circuits, walkthrough, reviewer guide, measured results
docs/presentation-assets/   37 diagrams at 3840x2160 (generated, synthetic, not camera imagery)
media/                      presentation.mp4 + workflow.mp4 (1280x720 GitHub-compressed, English narration) + thumbnail.png
docs/                       Design + global comparison summaries
tools/build_presentation.py Regenerates diagrams + presentation doc (Pillow)
```

## Cybersecurity

Private camera network with no direct internet, encryption in transit and storage, 2FA, least-privilege role-based access, privacy masking, tamper/cover/move alerts, signed firmware/boot, secure element, hash-chained audit, encrypted backups. Honestly: **no system is 100% unhackable** — defence in depth makes attack hard and detection early.

## Honest limits

- This is a **demo**: synthetic watchlist, simulated cameras and drone. Detection metrics shown are demo values, not measured field accuracy.
- Real deployment needs government approval, written MoU, legal watchlist authority, drone airspace permission and a pilot (suggested 20–50 poles + 2 drones) with measured false-alert rate before scaling — months, official channels only.
- Face/plate matching makes mistakes; human verification is mandatory.

## Roadmap

Demo v1 (this) → sample-video YOLO/OpenCV detection + FastAPI backend → multi-camera route simulation → security hardening → official engagement → pilot if approved.

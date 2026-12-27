# SafeCity Agent — Multi-Agency Camera Intelligence (Demo)

**Concept demo with synthetic data. Not affiliated with Punjab Police, Safe City Authority, or ANF. No real camera access. No real person tracked.**

> **One pole, three jobs, two dashboards, zero blind handover.**
> ایک کیمرہ نیٹ ورک — ٹریفک، حفاظت اور منظور شدہ نگرانی

By **Ahmad Faraz Khan** — Senior Full-Stack AI Engineer (Agentic AI, Computer Vision, FastAPI, LangGraph/MCP).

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
docs/                       Design + global comparison summaries
```

## Cybersecurity

Private camera network with no direct internet, encryption in transit and storage, 2FA, least-privilege role-based access, privacy masking, tamper/cover/move alerts, signed firmware/boot, secure element, hash-chained audit, encrypted backups. Honestly: **no system is 100% unhackable** — defence in depth makes attack hard and detection early.

## Honest limits

- This is a **demo**: synthetic watchlist, simulated cameras and drone. Detection metrics shown are demo values, not measured field accuracy.
- Real deployment needs government approval, written MoU, legal watchlist authority, drone airspace permission and a pilot (suggested 20–50 poles + 2 drones) with measured false-alert rate before scaling — months, official channels only.
- Face/plate matching makes mistakes; human verification is mandatory.

## Roadmap

Demo v1 (this) → sample-video YOLO/OpenCV detection + FastAPI backend → multi-camera route simulation → security hardening → official engagement → pilot if approved.

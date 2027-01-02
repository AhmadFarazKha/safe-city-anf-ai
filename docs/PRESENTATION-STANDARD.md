# SafeCity AI — Presentation Standard (explored steps)

> **Synthetic concept demo only — no agency affiliation, no real cameras, no real data, no real person tracked.** Images are generated diagrams on a 3840×2160 (4K) canvas: synthetic data, not real camera imagery, not upscaled photos. Videos are 1920×1080 (honestly not native 4K video). Prepared locally 1 January 2027 (PKT); not uploaded anywhere by this refinement.

**Reviewer path:** read the 18 steps below in order (each has a step image + an n8n-style node/circuit diagram + notes), then the full system circuit, code walkthrough, reviewer guide, and measured results. Videos: [`../media/presentation.mp4`](../media/presentation.mp4) (English narration over step images) and [`../media/workflow.mp4`](../media/workflow.mp4) (English narration over circuit diagrams); thumbnail [`../media/thumbnail.png`](../media/thumbnail.png).

## Step 01 — Honest boundary first

![Step 01: Honest boundary first](presentation-assets/step-01.png)

![Step 01 circuit: Honest boundary first](presentation-assets/step-01-circuit.png)

- **What is visible:** A shield with a green tick under the orange synthetic-demo banner. The circuit image shows the flow **Synthetic data** (demo only) → **Banner** (always visible) → **No affiliation** (stated upfront) → **Reviewer** (knows the limits).
- **What happens:** Every screen and document opens with the boundary, so nobody can mistake this demo for a live police system.
- **Code:** `surveillance/engine.py:1-9 · index.html:35` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "I start every presentation of SafeCity AI with this line, because trust comes from honesty: this is my concept demo on synthetic data, and I claim no access to any real camera network."

## Step 02 — One pole, three jobs, two dashboards

![Step 02: One pole, three jobs, two dashboards](presentation-assets/step-02.png)

![Step 02 circuit: One pole, three jobs, two dashboards](presentation-assets/step-02-circuit.png)

- **What is visible:** Four KPI cards: 128 demo cameras, 3 watchlist alerts, 17 traffic events, 30 kilometre drone layer. The circuit image shows the flow **Camera pole** (one network) → **Traffic** (plates + speed) → **Safety** (crowd + incidents) → **Watchlist** (approved only) → **Dashboards** (owner + limited).
- **What happens:** The dashboard frames the whole idea in one glance: one network doing three jobs for two role-separated dashboards.
- **Code:** `index.html:36-51` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "This is the heart of my design. Cities already have camera poles; my system makes each pole work three jobs at once instead of building a separate network for every agency."

## Step 03 — Four languages, one page at a time

![Step 03: Four languages, one page at a time](presentation-assets/step-03.png)

![Step 03 circuit: Four languages, one page at a time](presentation-assets/step-03-circuit.png)

- **What is visible:** A language list with English selected and right-to-left marked for Urdu and Arabic. The circuit image shows the flow **Language pill** (user picks) → **setLang()** (saves choice) → **applyLang()** (rewrites strings) → **RTL flip** (Urdu + Arabic) → **One language** (never mixed).
- **What happens:** setLang() stores the choice in localStorage; applyLang() rewrites every labelled string and flips page direction for RTL languages.
- **Code:** `index.html:38, 115-119, 126` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "I build every interface so a person in my own country can read it in Urdu first, and the same page serves Arabic and Chinese readers without mixing languages."

## Step 04 — Camera grid: multi-task AI

![Step 04: Camera grid: multi-task AI](presentation-assets/step-04.png)

![Step 04 circuit: Camera grid: multi-task AI](presentation-assets/step-04-circuit.png)

- **What is visible:** Four synthetic camera panels with roads, a green detection box, and live markers. No real imagery. The circuit image shows the flow **CAM-01** (plate + speed) → **CAM-02** (thermal in fog) → **CAM-03** (gate entry) → **CAM-04** (crowd flow) → **Grid** (one operator view).
- **What happens:** Each simulated feed carries a different job — plate and speed, thermal in fog, entry logging, crowd flow — proving the multi-task idea visually.
- **Code:** `index.html:54-58` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "Look at the four panels: I am showing that one grid can watch traffic, fog, gates, and markets together, instead of one operator staring at one feed."

## Step 05 — Watchlist entry: approved + expiry

![Step 05: Watchlist entry: approved + expiry](presentation-assets/step-05.png)

![Step 05 circuit: Watchlist entry: approved + expiry](presentation-assets/step-05-circuit.png)

- **What is visible:** The synthetic watchlist record: ID, plate, approver, and expiry date in four rows. The circuit image shows the flow **Nominate** (target + reason) → **Approve** (owner signs) → **Entry WL-001** (plate + descriptors) → **Expiry** (2027-12-31) → **Expired** (never alerts).
- **What happens:** WatchlistEntry carries approver and expiry as required fields; is_active() compares the date so expired entries are dead by construction.
- **Code:** `surveillance/engine.py:26-36 · index.html:78-81` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "A watchlist without an approver and an expiry date is a danger, so in my design those two fields are compulsory — no approval, no entry; expired, no alert."

## Step 06 — Threshold discipline: below = no alert

![Step 06: Threshold discipline: below = no alert](presentation-assets/step-06.png)

![Step 06 circuit: Threshold discipline: below = no alert](presentation-assets/step-06-circuit.png)

- **What is visible:** A gauge showing 0.94 above the 0.64 threshold alerting, and 0.50 below it staying silent. The circuit image shows the flow **Confidence** (0.94 / 0.50) → **Expiry check** (first gate) → **Threshold 0.64** (second gate) → **Alert** (only if both pass) → **Silence** (below threshold).
- **What happens:** evaluate_match() checks expiry first, then the threshold: below 0.64 there is no alert at all, which is how false alarms are starved.
- **Code:** `surveillance/engine.py:19, 61-67` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "This is my favourite safety rule. A weak match does not become a weak alert — it becomes silence. Only a strong, in-date match is allowed to disturb an officer."

## Step 07 — Sighting: one honest record

![Step 07: Sighting: one honest record](presentation-assets/step-07.png)

![Step 07 circuit: Sighting: one honest record](presentation-assets/step-07-circuit.png)

- **What is visible:** A map pin labelled CAM with the first sighting: 06:10 AM PKT, Colony Gate, 94 percent. The circuit image shows the flow **Detection** (synthetic) → **Sighting** (camera + place) → **Time PKT** (06:10 AM) → **Confidence** (94%) → **Stored** (route input).
- **What happens:** Every detection becomes a Sighting record with where, when, and how confident — the atomic fact the route, alerts, and report all build on.
- **Code:** `surveillance/engine.py:40-48` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "Before any clever agent work, I insist on one clean record per sighting. If the basic fact is honest, everything built on it can be audited."

## Step 08 — Fog: bispectral visible + thermal

![Step 08: Fog: bispectral visible + thermal](presentation-assets/step-08.png)

![Step 08 circuit: Fog: bispectral visible + thermal](presentation-assets/step-08-circuit.png)

- **What is visible:** Side-by-side visible panel lost in fog stripes and a thermal panel glowing through it. The circuit image shows the flow **Fog arrives** (visible drops) → **Dehaze slider** (enhancement 0-1) → **Thermal 0.92** (primary sensor) → **Activity** (still detectable) → **Clear air** (visible evidence).
- **What happens:** fog_visibility() blends dehazing with a thermal score and picks the primary sensor; at low enhancement thermal leads, activity stays detectable.
- **Code:** `surveillance/engine.py:70-84 · index.html:56, 59-60, 123-125` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "Fog blinds ordinary cameras in our winters. My answer is two eyes on one pole: thermal sees the activity, visible keeps the evidence when the air clears."

## Step 09 — Cross-camera route with honest gaps

![Step 09: Cross-camera route with honest gaps](presentation-assets/step-09.png)

![Step 09 circuit: Cross-camera route with honest gaps](presentation-assets/step-09-circuit.png)

- **What is visible:** A dashed route across a map grid through four numbered synthetic stops. The circuit image shows the flow **Sightings** (4 stops) → **Sort by time** (06:10 to 06:52) → **Measure legs** (haversine) → **Gap check** (over 3 km flagged) → **Route** (honest map).
- **What happens:** build_route() sorts sightings by time, measures each leg, and flags any leg over 3 km as a coverage gap instead of inventing movement.
- **Code:** `surveillance/engine.py:87-97 · index.html:63-75` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "When the target disappears between cameras, my route says so openly. A marked gap is honest; an invented path could send a squad to the wrong street."

## Step 10 — Haversine: real distance maths

![Step 10: Haversine: real distance maths](presentation-assets/step-10.png)

![Step 10 circuit: Haversine: real distance maths](presentation-assets/step-10-circuit.png)

- **What is visible:** The route map annotated with the three measured leg distances and zero gaps. The circuit image shows the flow **Coordinates** (lat + lon) → **Radians** (convert) → **Haversine** (great-circle) → **Leg km** (1.08 / 1.11 / 1.21) → **Reuse** (drone distance).
- **What happens:** haversine_km() converts latitude/longitude pairs into kilometres, feeding both route legs and drone distance with one tested formula.
- **Code:** `surveillance/engine.py:100-105` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "I do not estimate distances by eye. One small, tested maths function measures every leg, so the route and the drone plan always agree with each other."

## Step 11 — Out of range: zero blind handover

![Step 11: Out of range: zero blind handover](presentation-assets/step-11.png)

![Step 11 circuit: Out of range: zero blind handover](presentation-assets/step-11-circuit.png)

- **What is visible:** A red out-of-range alert card with a warning triangle and the repeated squad alert text. The circuit image shows the flow **Last sighting** (CAM-02 06:52) → **Red alert** (repeated ×3) → **Squad** (location + direction) → **Amber alert** (drone launch) → **Coverage** (never blind).
- **What happens:** out_of_range_protocol() returns two alerts together: the repeated red squad alert and the amber drone auto-launch, so coverage never just ends.
- **Code:** `surveillance/engine.py:134-147` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "The moment a target leaves camera range is where ordinary systems go blind. Mine shouts three times to the squad and launches the drone in the same breath."

## Step 12 — Drone mission: 30 km layer, ETA 3.6 min

![Step 12: Drone mission: 30 km layer, ETA 3.6 min](presentation-assets/step-12.png)

![Step 12 circuit: Drone mission: 30 km layer, ETA 3.6 min](presentation-assets/step-12-circuit.png)

- **What is visible:** A drawn quadcopter with thermal camera eye and the demo mission numbers. The circuit image shows the flow **HQ pin** (synthetic) → **Distance** (3.59 km) → **Layer check** (within 30 km: yes) → **ETA** (3.6 minutes) → **Live feed** (ANF + squad).
- **What happens:** DroneMission.plan() computes distance, checks the 30 km layer, derives ETA from speed, and states the legal note for real flight.
- **Code:** `surveillance/engine.py:20-22, 109-131` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "The drone is not a gadget in my design; it is the bridge over the blind spot, and the plan shows its distance and arrival time before anyone relies on it."

## Step 13 — Relay drone before battery dies

![Step 13: Relay drone before battery dies](presentation-assets/step-13.png)

![Step 13 circuit: Relay drone before battery dies](presentation-assets/step-13-circuit.png)

- **What is visible:** A battery bar marked relay ready, with the handover rule underneath. The circuit image shows the flow **Battery** (50 min) → **Round trip** (ETA × 2) → **Margin** (+ 15 min) → **Compare** (fits or not) → **Relay** (scheduled early).
- **What happens:** plan() compares round-trip time plus a 15-minute margin against battery; if it does not fit, a relay drone is scheduled before return is forced.
- **Code:** `surveillance/engine.py:22, 117-131` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "A drone that must turn back mid-chase recreates the blind spot. So the relay decision is made by arithmetic at launch, not by panic at low battery."

## Step 14 — Governance: owner vs limited dashboard

![Step 14: Governance: owner vs limited dashboard](presentation-assets/step-14.png)

![Step 14 circuit: Governance: owner vs limited dashboard](presentation-assets/step-14-circuit.png)

- **What is visible:** Two role cards: police owner with full control, ANF limited with alerts and reports only. The circuit image shows the flow **Police owner** (full control) → **MoU approval** (targets + areas) → **ANF limited** (alerts + route) → **can() check** (every action) → **Denied** (move / approve).
- **What happens:** ROLE_PERMISSIONS plus can() enforce least privilege in code: the limited role simply does not hold move_cameras or approve_watchlist.
- **Code:** `surveillance/engine.py:151-162 · index.html:85-94` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "Sharing is a view, not a handover. The owner keeps the cameras and the keys; the partner agency sees only its approved slice, enforced by code, not promises."

## Step 15 — Audit log: hash-chained, tamper-evident

![Step 15: Audit log: hash-chained, tamper-evident](presentation-assets/step-15.png)

![Step 15 circuit: Audit log: hash-chained, tamper-evident](presentation-assets/step-15-circuit.png)

- **What is visible:** Three audit entry blocks linked in a chain, each stamped SHA-256. The circuit image shows the flow **Officer acts** (view / export) → **Record** (who + why + time) → **SHA-256** (hash + prev hash) → **Chain grows** (append only) → **Verify** (tamper exposed).
- **What happens:** AuditLog.record() hashes officer, action, reason, time, and the previous hash; verify_chain() recomputes the chain and exposes any edit.
- **Code:** `surveillance/engine.py:165-186` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "Power without a record invites misuse. In my system every look leaves a fingerprint, and changing yesterday's record breaks today's chain where everyone can see it."

## Step 16 — Daily report: AI drafts, officer approves

![Step 16: Daily report: AI drafts, officer approves](presentation-assets/step-16.png)

![Step 16 circuit: Daily report: AI drafts, officer approves](presentation-assets/step-16-circuit.png)

- **What is visible:** A report page listing the four sightings with times and confidence, approval warning in red. The circuit image shows the flow **Sightings** (sorted by time) → **Alerts** (red + amber) → **Draft report** (markdown) → **Officer** (approves) → **Download** (.md file).
- **What happens:** daily_report() renders the sorted sightings and alerts as markdown; the dashboard button downloads the same shape as a file.
- **Code:** `surveillance/engine.py:189-203 · index.html:99-106, 138-141` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "The agent does the paperwork, the officer keeps the authority. The report arrives drafted and labelled, and nothing leaves until a human approves it."

## Step 17 — End to end: one synthetic morning

![Step 17: End to end: one synthetic morning](presentation-assets/step-17.png)

![Step 17 circuit: End to end: one synthetic morning](presentation-assets/step-17-circuit.png)

- **What is visible:** A five-point timeline from gate to drone across the synthetic morning. The circuit image shows the flow **Gate 06:10** (entered) → **Market 06:24** (met vehicle) → **Stop 06:41** (4 minutes) → **Exit 06:52** (out of range) → **Drone** (handover live).
- **What happens:** demo_scenario() wires watchlist, match, route, alerts, drone, fog, and report into one JSON; runSim() replays the same story on the dashboard.
- **Code:** `surveillance/engine.py:206-226 · index.html:127-137` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "Now watch the whole story in one line: gate, market, stop, out of range, drone. Every earlier step you saw is a working part of this single morning."

## Step 18 — Measured results + honest limits

![Step 18: Measured results + honest limits](presentation-assets/step-18.png)

![Step 18 circuit: Measured results + honest limits](presentation-assets/step-18-circuit.png)

- **What is visible:** A checklist: tests pass, legs measured, ETA computed, limits stated. The circuit image shows the flow **Run tests** (9 tests) → **9 / 9 pass** (verified) → **Demo numbers** (measured) → **Limits** (printed openly) → **Next** (pilot if approved).
- **What happens:** Nine tests cover threshold, expiry, fog, gaps, drone layer, alerts, RBAC, audit chain, and the demo; all pass, and the limits stay printed beside them.
- **Code:** `tests/test_engine.py:1-58` (line ranges verified by grep on 1 January 2027).
- **Ahmad explains:** "I finish where I started: with proof and its limits side by side. Nine tests pass, the numbers are measured from the code, and field accuracy is a claim I do not make."

## Full system circuit

![Full system circuit](presentation-assets/system-circuit.png)

- **What is visible:** six nodes — synthetic sightings → threshold gate → route + gaps → alerts + drone → RBAC + audit → daily report.
- **What happens:** one synthetic sighting stream passes the expiry/threshold gate, becomes an honest route, triggers the out-of-range + drone protocol, is filtered by role permissions, written to the hash-chained audit log, and ends as an officer-approved daily report.
- **Code:** `surveillance/engine.py:19-226` (whole engine) with the dashboard in `index.html:35-142`.
- **Ahmad explains:** "Read this one picture and you have read my whole system: honest input, a strict gate, an honest route, no blind handover, governed access, a tamper-evident record, and a report a human approves."

## Code walkthrough (real files, verified line ranges)

| File | Lines | What it does |
|---|---|---|
| `surveillance/engine.py` | 1-9 | Module docstring: synthetic-only boundary, match = lead, human verifies. |
| `surveillance/engine.py` | 19-22 | Constants: `MATCH_THRESHOLD = 0.64`, drone range 30 km, speed 60 km/h, battery 50 min. |
| `surveillance/engine.py` | 26-36 | `WatchlistEntry` dataclass + `is_active()` expiry check. |
| `surveillance/engine.py` | 40-58 | `Sighting` and `Alert` dataclasses (atomic records). |
| `surveillance/engine.py` | 61-67 | `evaluate_match()`: expired → below_threshold → alert. |
| `surveillance/engine.py` | 70-84 | `fog_visibility()`: dehaze + thermal primary-sensor choice. |
| `surveillance/engine.py` | 87-97 | `build_route()`: time-sorted legs, >3 km coverage-gap flag. |
| `surveillance/engine.py` | 100-106 | `haversine_km()`: great-circle distance. |
| `surveillance/engine.py` | 109-131 | `DroneMission.plan()`: distance, 30 km layer, ETA, relay rule, legal note. |
| `surveillance/engine.py` | 134-147 | `out_of_range_protocol()`: red repeated alert + amber drone launch. |
| `surveillance/engine.py` | 151-162 | `ROLE_PERMISSIONS` + `can()`: police owner vs ANF limited vs auditor. |
| `surveillance/engine.py` | 165-186 | `AuditLog.record()` / `verify_chain()`: SHA-256 hash chain. |
| `surveillance/engine.py` | 189-203 | `daily_report()`: markdown report, officer-approval footer. |
| `surveillance/engine.py` | 206-230 | `demo_scenario()` + `__main__` JSON print. |
| `index.html` | 35-51 | Synthetic banner, header, language pill, tabs, KPI cards. |
| `index.html` | 54-81 | Camera grid, fog slider, route map + drone, watchlist table. |
| `index.html` | 85-112 | Police owner card, ANF limited card, alerts, report, cyber note, honest-limits note. |
| `index.html` | 115-142 | `I18N` dictionaries (en/ur/ar/zh), `setLang/applyLang`, `view`, `fog`, `runSim`, `downloadReport`. |
| `tests/test_engine.py` | 1-58 | 9 pytest-style tests (see measured results). |
| `tools/build_presentation.py` | — | Regenerates these diagrams + this document + narration scripts (Pillow). |

## Reviewer guide

1. **Start with the boundary** (Step 01 + README top): synthetic demo, no affiliation — judge the design, not a deployment claim.
2. **Run it in one minute:** `python3 -m surveillance.engine` prints the demo JSON; open `index.html`, press **Run Simulation**, drag the fog slider, switch Police/ANF tabs, switch all four languages, download the daily report.
3. **Check the safety logic in code:** threshold + expiry (`engine.py:61-67`), gap honesty (`87-97`), RBAC denial (`151-162`), audit tamper failure (`165-186`).
4. **Check the numbers:** measured results below are copied from actual runs on 1 January 2027 (PKT), not typed from memory.
5. **What is NOT claimed:** no real cameras, no field accuracy, no agency access, no 100% unhackable security, videos are 1920×1080 not native 4K, images are generated 4K-canvas diagrams not photos.

## Measured results (actual runs, 1 January 2027 PKT)

- **Tests:** 9/9 passed — `test_threshold_discipline`, `test_expired_never_alerts`, `test_fog_thermal_primary`, `test_route_marks_gaps`, `test_drone_30km_layer`, `test_out_of_range_repeated_alerts`, `test_rbac_police_owner_anf_limited`, `test_audit_hash_chain`, `test_daily_report_and_demo` (pytest-style functions executed directly; pytest is not installed in this environment, and `unittest discover` finds 0 because the tests are plain functions — stated honestly).
- **Demo scenario** (`python3 -m surveillance.engine`): match decision `alert` at 0.94; route stops 4, legs 1.08 km / 1.11 km / 1.21 km, coverage gaps 0; alerts 2 (red repeated ×3 + amber drone launch); drone distance 3.59 km, within 30 km layer `true`, ETA 3.6 minutes, relay needed `false`; fog at enhancement 0.8 → visible clarity 0.85, thermal 0.92, primary sensor `visible`, activity detectable `true`.
- **Fog low check:** `fog_visibility(0.1)` → visible 0.325, thermal 0.92, primary `thermal`, activity detectable `true`.
- **Below-threshold check:** `evaluate_match(0.50, …)` → `below_threshold` (no alert).
- **Assets:** 37 PNG diagrams at 3840×2160 (18 step + 18 circuit + 1 system circuit) in `docs/presentation-assets/`; thumbnail 1920×1080; two English-narrated videos at 1920×1080, 24 fps, H.264 + AAC in `media/` — `presentation.mp4` 351.3 s (5 min 51 s), mean volume −20.2 dB, max −4.3 dB; `workflow.mp4` 302.7 s (5 min 3 s), mean volume −20.0 dB, max −4.3 dB (ffprobe + volumedetect verified 1 January 2027 PKT). Narration: gTTS British-English voice (edge-tts connection was blocked in this environment, so the honest fallback was used); Ken Burns pan movement over the step/circuit diagrams; no burned-in dialogue captions.

## Honest limits

- Synthetic watchlist, simulated cameras and drone; detection/confidence values are demo values, **not measured field accuracy**.
- Real deployment needs government approval, written MoU, legal watchlist authority, drone airspace permission, and a measured pilot before scaling.
- Face/plate matching makes mistakes; human verification is mandatory. A match is a lead, never proof.
- Images: generated diagrams on a 3840×2160 canvas — not camera imagery, not upscaled photos. Videos: 1920×1080 renders from those diagrams — not native 4K video.

# Safe City + ANF — Global AI Camera Comparison & Unique Best Design
**For Ahmad Faraz Khan — 26 December 2026 — Research only, project build paused**
Concept demo / design research. No agency affiliation, no real camera access, no real-person tracking.

## English Summary
The world has split into three models: (1) scale + face/plate intelligence (China, Dubai, Saudi Arabia, Singapore), (2) networked plate/vehicle intelligence with cloud sharing (America), and (3) accuracy + privacy + audit discipline (UK, Germany/Europe, South Korea hardware). No single country is best at everything. The unique best design for Ahmad's Safe City + ANF concept takes: China's edge AI + low-light + large face/plate databases, America's vehicle-attribute search + solar/cellular rapid deployment + real-time crime centre aggregation, UK's independently tested threshold + human verification + published false-alert reporting, Germany/Europe's privacy masking + secure element + signed firmware, Dubai's one-command-centre pooling of all agency cameras, Saudi Arabia's radar+ANPR+AI traffic fusion and crowd/drone layer, Singapore's descriptor search across a dense network, and South Korea's dual-NPU, thermal, rugged PTZ hardware. Then it fixes their shared weaknesses: fog/blur blindness, out-of-range loss, false alerts, data-sharing abuse, vendor lock-in, and weak audit — with bispectral thermal+visible cameras, fog enhancement, drone handover (approx. 30 km city layer), repeated out-of-range squad alerts, dual Police-owner / ANF-limited dashboards, and immutable audit.

## اردو خلاصہ
دنیا تین راستوں پر ہے: چین، دبئی، سعودی عرب اور سنگاپور بڑے پیمانے اور چہرہ/نمبر پلیٹ ذہانت میں آگے ہیں؛ امریکہ گاڑی کی خصوصیات سے تلاش اور تیز تنصیب میں؛ برطانیہ، جرمنی اور جنوبی کوریا درستگی، پرائیویسی اور مضبوط hardware میں۔ کوئی ایک ملک ہر چیز میں بہترین نہیں۔ احمد کے منصوبے کا منفرد بہترین ڈیزائن سب کی خوبیاں لے کر ان کی کمزوریاں دور کرتا ہے: دھند/دھندلاہٹ میں thermal camera، حد سے باہر جانے پر بار بار squad alert اور drone handover، غلط alert پر انسان کی تصدیق، اور Police مالک / ANF محدود dashboard کے ساتھ مکمل audit۔

---

## 1. Comparison Table

| Country / System | Latest pro-level specs | Strengths | Weaknesses |
|---|---|---|---|
| **China — Hikvision / Dahua** | Edge deep learning on camera; AcuSense / WizSense human-vehicle classification, DeepinView/WizMind face recognition; NVR face libraries up to 300,000 faces, match <100ms class; 2–32MP, ColorVu/Full-Color low light, H.265+; ANPR built into mid tiers | Largest catalog, cheapest at scale, best low-light value, face+plate+perimeter in one box, fast false-alarm reduction (claimed 80–90%) | US federal ban / trust & cybersecurity concerns, vendor lock-in, privacy/oversight weak, accuracy claims vendor-led |
| **America — Flock, Axon, Genetec, Motorola** | Solar/cellular ALPR (Flock Falcon), streetlight retrofit in <1 hour (Axon Lightpost), vehicle attribute search (colour/make/body/marks) without plate, real-time aggregation (Axon Fusus), ~$2,500–3,000/camera/year cloud | Rapid deployment no trenching, search by vehicle description, multi-agency lookup, bodycam/evidence ecosystem | Data-sharing scandals, retention fights (7–90 days+), cloud dependence, recurring lease cost, face recognition mostly avoided so person tracking weaker |
| **UK — Met Police LFR, NEC NeoFace** | Fixed lamppost + van LFR, 8K Axis cameras in Croydon pilot, watchlists ~17,000–19,000, threshold ~0.64–0.65, 5G backhaul, independent NPL testing | Published false-alert rate ~0.0003% of faces, human review, signage/officers present, arrests measured (Croydon: 173 in 24 deployments) | No dedicated primary legislation yet, demographic disparity in false alerts, small watchlist vs city scale, van model slow/expensive |
| **Germany / Europe — Axis, Bosch** | ARTPEC-9 DLPU edge analytics, AV1/H.265 Zipstream, Lightfinder low light, Forensic WDR, Live Privacy Shield dynamic masking on-camera, Edge Vault secure element FIPS 140-3 L3, signed OS/boot, IK10/IP66, -40 to 50°C | Privacy by design, cybersecurity certification, image health alerts, GDPR discipline, retention ~72h norm | Face recognition legally narrow, slower/less scale, premium price, analytics conservative |
| **Dubai — Oyoon** | City-wide pooling: tourism, Metro, roads, buildings into one command centre; face templates + plate + behaviour, microphones/speaker warnings, predictive policing claim, 5,000–10,000+ cameras reported | One umbrella across agencies/private, response time claim 6.46 → <3 min, prevention warnings, smart-city integration | No published accuracy/false-match, retention, watchlist criteria or challenge route; transparency gap |
| **Saudi Arabia — Saher, Sawaher/Basir** | Radar up to 500m + ANPR Arabic/GCC plates + AI vehicle class/lane, wrong-way/stopped/fog detection; Hajj layer 15,000+ cameras, thermal, drones, crowd AI | Traffic enforcement at national scale, sensor fusion (radar+loop+LiDAR+video), crowd safety, fog visibility alerts | Mostly traffic/crowd, person watchlist less public, heat/dust environment, data governance not public |
| **Singapore — PolCam** | 90,000–100,000+ cameras, plan 200,000 by mid-2030s, descriptor search (clothing etc.), AI analytics refresh with HTX benchmarking | Density, missing-person + crime solving proof, continuous tuning/validation, command centre sense-making | Biometric layer policy unresolved, density cost, small city-state not copyable 1:1 |
| **South Korea — Hanwha Vision** | Wisenet 9 dual-NPU (analytics + image enhancement separate), 8MP/45MP, PTRZ, 55x zoom, IR 500m PTZ, thermal NETD <20mK person detection ~399m (60mm), FIPS 140-3 L3, IP66/67/68 IK10/11, -50 to 60°C | Best rugged hardware, thermal range, attribute metadata (clothing colour, bag, mask, glasses), BestShot + similarity search | Hardware-led, platform/governance must be built, premium cost, thermal export controls |
| **Drone layer — DJI enterprise class** | Thermal 1280×1024, 59 min flight, 176x hybrid zoom, IP55, LiDAR+mmWave fog/rain sensing, onboard AI 20+ target types, patrol route auto-report | Follows out-of-range target, fog/night thermal, live location to squad | Battery ~1 hour so relay/second drone needed, airspace/legal approval, wind/rain limits, cost |

## 2. Shared Weaknesses Everywhere (our upgrade targets)
1. **Fog, blur, darkness, backlight** — visible-only cameras go blind; face match quality drops.
2. **Out of range = lost** — fixed cameras end at colony/city gaps; no automatic handover.
3. **False alerts** — twins, low image quality, demographic imbalance; action without human check is dangerous.
4. **Data-sharing abuse** — who searched whom, retention, and cross-agency access are the political failure point (America/UK lessons).
5. **Vendor lock-in + recurring lease** — cloud-only models rent forever; proprietary codecs/analytics trap the owner.
6. **No published accuracy** — Dubai/Saudi/China scale claims without independent false-match rates.
7. **Weak audit** — many systems log poorly; court evidence and accountability suffer.
8. **Single-purpose cameras** — traffic OR safety OR surveillance, rarely all three well on one pole.

## 3. Unique Best Design for Safe City + ANF (Ahmad's version)
**Principle: one pole, three jobs, two dashboards, zero blind handover.**

### Camera pole (pro specs chosen from winners)
- **Bispectral head:** 8MP visible (ColorVu-class low light, 120dB WDR) + thermal 640×512 (NETD ≤50mK) — thermal sees through fog/smoke/darkness, visible gives face/plate evidence.
- **Edge AI dual-NPU style:** one processor for analytics, one for image enhancement (dehaze, blur sharpening, low-light) so enhancement never slows detection.
- **PTZ companion** at junctions: 43–55x zoom, IR 300–500m, auto-track watchlist person/vehicle.
- **ANPR + radar fusion** (Saudi lesson): plate + speed + vehicle attributes (colour/make/body/marks — America lesson) so search works even without plate.
- **Solar + cellular option** (Flock lesson) for gap locations; streetlight-power retrofit (Axon lesson) in built areas; fibre where available.
- **Hardening:** IP66/67, IK10, -20 to 60°C design for Punjab heat/dust, tamper/cover/move alert, image-health alert (Axis lesson).
- **Security in hardware:** secure element, signed firmware/boot, encrypted storage, 802.1X, no direct internet for cameras.

### Intelligence layer
- Watchlist face + plate + vehicle-attribute + clothing descriptor search (Singapore/Hanwha lesson).
- Threshold discipline (UK lesson): independently tested threshold, below-threshold = no alert; every alert human-verified before action.
- Cross-camera route agent: gate → market → stop → exit, with times, map, likely next route.
- **Out-of-range protocol (unique):** target leaves coverage → repeated squad alerts with last location/direction/time + **drone auto-launch from city HQ** (approx. 30 km layer, thermal+zoom, live feed to ANF dashboard), second drone relay on low battery, squad ground follow guided by live location.
- Fog mode: dehazing + thermal primary + visibility alert to traffic control (Saudi fog lesson).
- Daily + weekly ANF report agent: movements, routes, meetings, stops — draft by AI, approved by officer.

### Governance layer (fixes America/UK/Dubai weaknesses)
- **Punjab Police / Safe City = owner** of cameras, control room, watchlist approval, retention.
- **ANF = limited dashboard** under written MoU: only approved targets/areas, live alerts, selected clips, route map, daily report; no camera control, no bulk search.
- Privacy masking for non-target faces in ANF view (Germany lesson); unmask only on verified match with reason logged.
- Immutable audit: every view/search/download/export with officer, time, reason; hash-chained evidence export for court.
- Published internal accuracy: false-alert rate, demographic check, threshold reviews — measured, not claimed.
- Retention tiers: non-match faces deleted immediately/short; plate reads short default; evidence clips case-based long.
- Open standards (ONVIF/RTSP, H.265/AV1) to avoid vendor lock-in; owner-controlled storage, cloud only as encrypted backup.

### Why this is unique
No reviewed system combines all of: bispectral fog-proof poles + vehicle-attribute search + UK-style threshold/human verification + German privacy masking + Dubai-style single pooling + Saudi sensor fusion + drone out-of-range handover + dual-owner/limited-agency dashboards with immutable audit. That combination is Ahmad's differentiator.

## 4. Honest Limits
- Demo first: synthetic watchlist, sample video, simulated drone — 1–2 weeks class build when Ahmad unpauses.
- Real deployment: government approval, MoU, legal watchlist authority, drone airspace permission, pilot city — months, official channels only.
- Face/plate match is a lead, never proof alone. No system is 100% accurate or unhackable.
- Costs scale with poles; start pilot: 20–50 poles + 2 drones + command dashboard, measure false alerts and response time before scaling.

## Sources (checked 26 Dec 2026)
- Hikvision vs Dahua AI/NVR comparison — https://pvrblog.com/cameras/compare/hikvision-vs-dahua/
- Dahua/Hikvision AI NVR evaluation — https://www.cctv-mall.com/blogs/news/comprehensive-evaluation-of-dahua-nvr616dh-64-xi-and-hikvision-ds-9664nxi-s16lcd-the-ultimate-ai-powered-surveillance-solutions
- Axon Outpost/Lightpost/Fusus — https://bilbodata.com/research.html
- Flock vs traditional ALPR — https://eztoolset.com/flock-safety-or-traditional-alpr-a-guide-to-privacy-features-and-cost/
- UK Met LFR annual report / Croydon pilot — https://www.biometricupdate.com/202612/uk-proposes-lfr-on-public-transit-as-part-of-crackdown-on-antisocial-behavior
- Axis P3275-LVE specs / Edge Vault — https://www.axis.com/products/axis-p3275-lve
- Axis vs Bosch privacy analytics — https://inferensys.com/differences/long-form-video-intelligence-platforms/privacy-preserving-video-analytics/axis-live-privacy-shield-vs-bosch-intelligent-video-analytics
- Dubai Oyoon — https://www.policeainews.com/technologies/oyoon-dubai-surveillance
- Saudi Saher/Sawaher — https://www.arabnews.com/saudi-arabia/how-saudi-arabia-is-using-advanced-automated-systems-to-tackle-traffic-congestion-2591881
- Saudi smart traffic cameras — https://iptech.com.sa/blog/smart-traffic-cameras-vision-2030-saudi-arabia
- Singapore PolCam HTX — https://www.htx.gov.sg/whats-happening/all-news---events/all-news/2026/engineering-marvels-that-have-changed-the-face-of-public-safety-in-singapore
- Hanwha X Plus dual-NPU — https://www.hanwhavision.com/in/news-events/article/ar017286
- Hanwha rugged PTZ — https://www.hanwhavision.com/uk/news-events/article/hanwha-vision-launches-its-first-ruggedised-ptz-camera-range-ideal-for-harsh-environments
- Bispectral thermal camera — https://digital-watchdog.com/productdetail/DWC-XTBG05DiT/
- DJI Matrice thermal drone class — https://halorobotics.com/en/dji-enterprise-en/dji-matrice-5-thermal-en/

*Research only — build paused by Ahmad. Design/demo concept, no affiliation or access claimed.*

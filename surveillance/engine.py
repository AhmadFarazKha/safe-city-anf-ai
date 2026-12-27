"""SafeCity Agent — multi-agency camera intelligence (concept demo).

Synthetic data only. No agency affiliation, no real camera access,
no real-person tracking. A face/plate match is a lead, never proof:
a human officer verifies before any action.

Design principle (from the 26 Dec 2026 design + global comparison):
one pole, three jobs, two dashboards, zero blind handover.
"""
from __future__ import annotations

import hashlib
import json
import math
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone

# UK-style threshold discipline: below threshold = no alert at all.
MATCH_THRESHOLD = 0.64
DRONE_RANGE_KM = 30.0
DRONE_SPEED_KMH = 60.0
DRONE_BATTERY_MIN = 50.0


@dataclass
class WatchlistEntry:
    entry_id: str
    kind: str  # "person" | "vehicle"
    label: str
    approved_by: str
    expires: str  # ISO date; expired entries never alert
    plate: str = ""
    descriptors: tuple = ()  # clothing colour, vehicle colour/make/body...

    def is_active(self, on_date: str) -> bool:
        return on_date <= self.expires


@dataclass
class Sighting:
    camera_id: str
    place: str
    time_pkt: str
    confidence: float
    entry_id: str
    activity: str = "seen"
    lat: float = 0.0
    lon: float = 0.0


@dataclass
class Alert:
    level: str  # info | amber | red
    title: str
    detail: str
    time_pkt: str
    repeats: int = 1
    human_verified: bool = False


def evaluate_match(confidence: float, entry: WatchlistEntry, on_date: str) -> str:
    """Return 'alert', 'below_threshold', or 'expired'."""
    if not entry.is_active(on_date):
        return "expired"
    if confidence < MATCH_THRESHOLD:
        return "below_threshold"
    return "alert"


def fog_visibility(enhancement: float, thermal: bool = True) -> dict:
    """Fog/blur handling: dehaze slider 0..1 + thermal primary in fog.

    Returns honest visibility estimate; thermal sees activity through
    fog/darkness, visible camera keeps face/plate evidence when clear.
    """
    e = max(0.0, min(1.0, enhancement))
    visible = round(0.25 + 0.75 * e, 3)          # dehazed visible feed
    thermal_score = 0.92 if thermal else 0.0     # bispectral head
    return {
        "visible_clarity": visible,
        "thermal_clarity": thermal_score,
        "primary_sensor": "thermal" if thermal and visible < 0.7 else "visible",
        "activity_detectable": max(visible, thermal_score) >= 0.6,
    }


def build_route(sightings: list[Sighting]) -> dict:
    """Cross-camera route with honest gaps (never invent movement)."""
    ordered = sorted(sightings, key=lambda s: s.time_pkt)
    legs, gaps = [], 0
    for a, b in zip(ordered, ordered[1:]):
        dist = haversine_km(a.lat, a.lon, b.lat, b.lon)
        gap = dist > 3.0  # no camera coverage between -> mark, don't invent
        gaps += int(gap)
        legs.append({"from": a.place, "to": b.place, "km": round(dist, 2),
                     "coverage_gap": gap})
    return {"stops": [asdict(s) for s in ordered], "legs": legs, "gaps": gaps}


def haversine_km(lat1, lon1, lat2, lon2) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


@dataclass
class DroneMission:
    """Out-of-range handover: auto-launch from city HQ, ~30 km layer."""
    hq: tuple = (32.5839, 71.5375)  # synthetic HQ pin (demo map only)
    target: tuple = (32.61, 71.56)
    range_km: float = DRONE_RANGE_KM
    speed_kmh: float = DRONE_SPEED_KMH
    battery_min: float = DRONE_BATTERY_MIN

    def plan(self) -> dict:
        dist = haversine_km(*self.hq, *self.target)
        eta_min = dist / self.speed_kmh * 60
        within = dist <= self.range_km
        # Relay: second drone takes over before battery forces return.
        relay_needed = (eta_min * 2 + 15) > self.battery_min
        return {
            "distance_km": round(dist, 2),
            "within_30km_layer": within,
            "eta_minutes": round(eta_min, 1),
            "relay_drone_needed": relay_needed,
            "live_feed_to": "ANF limited dashboard + squad phones",
            "auto_return": "low battery / mission complete",
            "legal_note": "Real flight needs airspace + agency approval.",
        }


def out_of_range_protocol(last: Sighting, repeats: int = 3) -> list[Alert]:
    """Repeated squad alerts + drone launch — zero blind handover."""
    alerts = [Alert(
        level="red",
        title="OUT OF RANGE — repeated squad alert",
        detail=(f"Last seen {last.place} ({last.camera_id}) at {last.time_pkt} PKT. "
                f"Alert sent {repeats}x to squad with last location + direction."),
        time_pkt=last.time_pkt, repeats=repeats)]
    alerts.append(Alert(
        level="amber", title="Drone auto-launch from city HQ",
        detail="Thermal + zoom drone follows with live coverage and location "
               "until squad handover or relay drone takes over.",
        time_pkt=last.time_pkt))
    return alerts


# --- Governance: Police owner vs ANF limited (MoU) -------------------------
ROLE_PERMISSIONS = {
    "police_owner": {"view_all_cameras", "move_cameras", "approve_watchlist",
                     "approve_anf_access", "view_audit", "export_evidence"},
    "anf_limited": {"view_approved_cameras", "view_alerts", "view_route",
                    "view_daily_report"},
    "auditor": {"view_audit"},
}


def can(role: str, action: str) -> bool:
    return action in ROLE_PERMISSIONS.get(role, set())


@dataclass
class AuditLog:
    """Immutable, hash-chained audit: every view/search/download/export."""
    entries: list = field(default_factory=list)

    def record(self, officer: str, action: str, reason: str) -> dict:
        prev = self.entries[-1]["hash"] if self.entries else "GENESIS"
        stamp = datetime.now(timezone.utc).isoformat()
        payload = f"{prev}|{stamp}|{officer}|{action}|{reason}"
        entry = {"time_utc": stamp, "officer": officer, "action": action,
                 "reason": reason, "prev": prev,
                 "hash": hashlib.sha256(payload.encode()).hexdigest()}
        self.entries.append(entry)
        return entry

    def verify_chain(self) -> bool:
        prev = "GENESIS"
        for e in self.entries:
            payload = f"{prev}|{e['time_utc']}|{e['officer']}|{e['action']}|{e['reason']}"
            if hashlib.sha256(payload.encode()).hexdigest() != e["hash"]:
                return False
            prev = e["hash"]
        return True


def daily_report(sightings: list[Sighting], alerts: list[Alert],
                 date_label: str) -> str:
    """AI-drafted daily report for ANF — officer approves before sending."""
    lines = [f"# Daily Report for ANF — {date_label} (DEMO, synthetic data)",
             "", "| Time (PKT) | Place | Activity | Confidence |",
             "|---|---|---|---|"]
    for s in sorted(sightings, key=lambda x: x.time_pkt):
        lines.append(f"| {s.time_pkt} | {s.place} | {s.activity} | {s.confidence:.0%} |")
    lines += ["", "## Alerts"]
    lines += [f"- [{a.level.upper()}] {a.time_pkt} PKT — {a.title}: {a.detail}"
              for a in alerts]
    lines += ["", "Route map, photos and clips attached in dashboard.",
              "Draft by AI agent — human officer approval required.",
              "Concept demo only: no agency affiliation, no real person tracked."]
    return "\n".join(lines)


def demo_scenario() -> dict:
    """One synthetic morning: gate -> market -> stop -> out of range -> drone."""
    entry = WatchlistEntry("WL-001", "vehicle", "Demo vehicle B",
                           approved_by="Police owner (demo)", expires="2027-12-31",
                           plate="DEMO-123", descriptors=("white", "sedan"))
    sightings = [
        Sighting("CAM-03", "Colony Gate", "06:10 AM", 0.94, "WL-001", "Entered", 32.585, 71.540),
        Sighting("CAM-04", "Market Road", "06:24 AM", 0.91, "WL-001", "Met vehicle B", 32.592, 71.548),
        Sighting("CAM-01", "Main Boulevard", "06:41 AM", 0.88, "WL-001", "Stopped 4 min", 32.600, 71.555),
        Sighting("CAM-02", "Fog Zone Exit", "06:52 AM", 0.86, "WL-001", "Out of range", 32.610, 71.560),
    ]
    alerts = out_of_range_protocol(sightings[-1])
    return {
        "watchlist": asdict(entry),
        "match_decision": evaluate_match(0.94, entry, "2026-12-26"),
        "route": build_route(sightings),
        "alerts": [asdict(a) for a in alerts],
        "drone": DroneMission(target=(32.610, 71.560)).plan(),
        "fog": fog_visibility(0.8),
        "report": daily_report(sightings, alerts, "26 December 2026"),
    }


if __name__ == "__main__":
    print(json.dumps(demo_scenario(), indent=2, ensure_ascii=False))

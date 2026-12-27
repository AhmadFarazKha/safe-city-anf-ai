import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from surveillance.engine import (WatchlistEntry, Sighting, evaluate_match,
    fog_visibility, build_route, DroneMission, out_of_range_protocol,
    can, AuditLog, daily_report, demo_scenario)

E = WatchlistEntry("WL-1", "vehicle", "Demo", "Police", "2027-12-31")

def test_threshold_discipline():
    assert evaluate_match(0.94, E, "2026-12-26") == "alert"
    assert evaluate_match(0.50, E, "2026-12-26") == "below_threshold"

def test_expired_never_alerts():
    old = WatchlistEntry("WL-2", "person", "Old", "Police", "2025-01-01")
    assert evaluate_match(0.99, old, "2026-12-26") == "expired"

def test_fog_thermal_primary():
    f = fog_visibility(0.1)
    assert f["primary_sensor"] == "thermal" and f["activity_detectable"]
    assert fog_visibility(1.0)["visible_clarity"] == 1.0

def test_route_marks_gaps():
    s = [Sighting("C1", "Gate", "06:10 AM", .9, "WL-1", lat=32.58, lon=71.54),
         Sighting("C2", "Far", "07:10 AM", .9, "WL-1", lat=32.75, lon=71.70)]
    r = build_route(s)
    assert r["gaps"] == 1 and r["legs"][0]["coverage_gap"]

def test_drone_30km_layer():
    plan = DroneMission().plan()
    assert plan["within_30km_layer"] and plan["eta_minutes"] > 0
    far = DroneMission(target=(33.5, 72.5)).plan()
    assert not far["within_30km_layer"]

def test_out_of_range_repeated_alerts():
    a = out_of_range_protocol(Sighting("CAM-04", "Exit", "06:52 AM", .86, "WL-1"))
    assert a[0].level == "red" and a[0].repeats == 3
    assert "Drone" in a[1].title

def test_rbac_police_owner_anf_limited():
    assert can("police_owner", "move_cameras")
    assert not can("anf_limited", "move_cameras")
    assert can("anf_limited", "view_daily_report")
    assert not can("anf_limited", "approve_watchlist")

def test_audit_hash_chain():
    log = AuditLog()
    log.record("Officer A", "view_alerts", "approved target")
    log.record("Officer B", "export_evidence", "case demo")
    assert log.verify_chain()
    log.entries[0]["action"] = "tampered"
    assert not log.verify_chain()

def test_daily_report_and_demo():
    d = demo_scenario()
    assert d["match_decision"] == "alert"
    assert "Daily Report for ANF" in d["report"]
    assert "synthetic" in d["report"].lower()
    assert len(d["route"]["stops"]) == 4

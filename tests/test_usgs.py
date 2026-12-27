import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.usgs_observer import load, significant_quakes, alert_fires, THRESHOLD_MAG

def test_proof1_usgs_past_day_has_events():
    data = load()
    assert data["metadata"]["count"] >= 100

def test_proof1_usgs_significant_quake_alert_fires():
    data = load()
    sig = significant_quakes(data)
    assert len(sig) >= 1
    assert all((f["properties"]["mag"] or 0) >= THRESHOLD_MAG for f in sig)

def test_proof1_usgs_max_magnitude_above_threshold():
    data = load()
    mags = [f["properties"]["mag"] for f in data["features"]]
    assert max(mags) >= THRESHOLD_MAG

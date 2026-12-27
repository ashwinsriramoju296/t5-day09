import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.power_observer import load, missing_days, alert_fires

def test_proof3_nasa_power_has_series():
    data = load()
    vals = data["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"]
    assert len(vals) == 8

def test_proof3_nasa_power_data_gap_alert_fires():
    data = load()
    gaps = missing_days(data)
    assert len(gaps) >= 3
    assert alert_fires(data) is True

def test_proof3_nasa_power_gap_includes_recent_days():
    data = load()
    gaps = missing_days(data)
    assert "20261227" in gaps

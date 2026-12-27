import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.monaco_observer import load, current_pm25, alert_fires, PM25_WHO_ANNUAL

def test_proof2_monaco_pm25_reading_present():
    data = load()
    assert "pm2_5" in data["current"]

def test_proof2_monaco_pm25_who_alert_fires():
    data = load()
    assert current_pm25(data) > PM25_WHO_ANNUAL
    assert alert_fires(data) is True

def test_proof2_monaco_pm25_above_guideline_value():
    data = load()
    assert current_pm25(data) == 5.7

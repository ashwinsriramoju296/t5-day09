"""Observation logic for the USGS earthquakes proof."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "usgs_all_day.json")
THRESHOLD_MAG = 4.5  # USGS ShakeAlert public alerting threshold (M>=4.5)

def load():
    with open(DATA_PATH) as f:
        return json.load(f)

def significant_quakes(data=None):
    data = data or load()
    return [f for f in data["features"] if (f["properties"].get("mag") or 0) >= THRESHOLD_MAG]

def alert_fires(data=None):
    return len(significant_quakes(data)) >= 1

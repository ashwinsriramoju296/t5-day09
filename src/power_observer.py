"""Observation logic for the NASA POWER (Kuwait) proof."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "nasa_power_kw2.json")
MISSING = -999.0

def load():
    with open(DATA_PATH) as f:
        return json.load(f)

def missing_days(data=None):
    data = data or load()
    vals = data["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"]
    return [k for k, v in vals.items() if v == MISSING]

def alert_fires(data=None):
    return len(missing_days(data)) >= 3

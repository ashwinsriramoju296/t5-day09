"""Observation logic for the Open-Meteo air quality (Monaco) proof."""
import json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "openmeteo_aq_monaco.json")
PM25_WHO_ANNUAL = 5.0  # WHO annual PM2.5 guideline (ug/m3)

def load():
    with open(DATA_PATH) as f:
        return json.load(f)

def current_pm25(data=None):
    data = data or load()
    return data["current"]["pm2_5"]

def alert_fires(data=None):
    return current_pm25(data) > PM25_WHO_ANNUAL

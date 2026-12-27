# t5-day09 — Track 5, AI-First Observation, Day 9

Three observation proofs (observation -> threshold -> alert -> decision) on live public data.

- Proof 1: USGS earthquakes, industry 34 Earth Observation / GIS, EU. Alert M>=4.5 (11 today).
- Proof 2: Open-Meteo air quality, industry 13 Hotel, Monaco. Alert PM2.5 > 5 ug/m3 (5.7 today).
- Proof 3: NASA POWER, industry 7 Renewable Energy, Kuwait. Alert data gap >= 3 days (-999.0).

## Run tests
```
pip install -r requirements.txt
python -m pytest -v
```

Live data fetched 2026-12-27 (UTC). Raw files in data/. Charts in charts/ (verified RGB, 256+ colours).

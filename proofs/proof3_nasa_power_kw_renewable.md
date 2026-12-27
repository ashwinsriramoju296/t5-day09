# Proof 3 — NASA POWER, Renewable Energy, Kuwait

## 1. Client archetype / industry / country
- Client archetype: solar-farm operator in Kuwait.
- Locked industry name: 7 Renewable Energy.
- Country: Kuwait (KWD pricing).

## 2. Live reading
- Endpoint: `https://power.larc.nasa.gov/api/temporal/daily/point?parameters=T2M,PRECTOTCORR,WS10M,ALLSKY_SFC_SW_DWN&community=RE&longitude=47.9774&latitude=29.3759&start=20261220&end=20261227&format=JSON`
- Fetch timestamp (UTC): 2026-12-27T04:34:00Z
- Daily values (Kuwait City): 2026-12-20 T2M 12.97, precip 0.0, wind 5.78, irradiance 3.1121; 12-21 12.36/0.0/5.40/3.5909; 12-22 12.07/0.0/5.13/3.6494; 12-23 12.33/0.0/5.57/-999.0 (missing); 12-24..12-27 all -999.0 (missing).

## 3. Observation logic
- Threshold: data-gap alert when no valid daily observation for >= 3 consecutive days (value == -999.0).
- Why defensible: NASA POWER uses -999.0 as missing sentinel; solar operator cannot plan from missing irradiance.
- What the data says: 4 consecutive missing days (12-24 to 12-27); irradiance also missing 12-23; only 3 valid irradiance days (3.11-3.65).

## 4. Alert rule and decision
- Alert rule: `nasa_power_data_gap` fires when >= 3 consecutive days return -999.0 for ALLSKY_SFC_SW_DWN.
- Fires today: YES (4 consecutive missing days).
- Decision: fall back to Open-Meteo forecast for irradiance estimate, mark NASA POWER degraded, schedule re-ingestion; do not halt plant.

## 5. Named test (pytest)
- Check name: `test_proof3_nasa_power_data_gap_alert_fires`
- Output: 3 tests PASSED (see results_log.md).

## 6. Pricing (KWD, Kuwait)
- Setup: 1,500 KWD
- Annual: 3,600 KWD
- Overage: 0.04 KWD per 1,000 readings

## 7. Thinking skills, insight, decision, risk
- 5 thinking skills: Data-first reasoning, Threshold design, Anomaly detection, Decision under uncertainty, Cost-risk tradeoff.
- Key insight: most actionable signal today is absence of data, not a bad value.
- Decision made: treat -999.0 as data-gap alert, not zero irradiance.
- Risk killed: avoided misreading missing data as no sun and shutting down plant.

## 8. Anomalies and negatives
- 4 consecutive missing days (-999.0) for all params 12-24..12-27; NASA POWER lag.
- Irradiance missing 12-23 while temp/wind present: parameter-specific gap first.
- Only 3 valid irradiance days; not enough for robust daily average.
- Kuwait winter irradiance (3.1-3.6) low vs summer; seasonal baseline not in window.
- Cross-check: NOAA SWPC K-index peaked 5.67 on 2026-12-24 (minor storm) same window; plausible contributor, not confirmed.
- Open-Meteo forecast Kuwait (same day): temp 11.8 C, humidity 83%, wind 4.2 m/s; used as fallback context.

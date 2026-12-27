# Proof 2 — Open-Meteo air quality, Hotel, Monaco

## 1. Client archetype / industry / country
- Client archetype: luxury hotel operator in Monaco (guest experience and HVAC).
- Locked industry name: 13 Hotel.
- Country: Monaco (EUR pricing).

## 2. Live reading
- Endpoint: `https://air-quality-api.open-meteo.com/v1/air-quality?latitude=43.7102&longitude=7.2620&hourly=pm10,pm2_5,ozone,nitrogen_dioxide&current=pm10,pm2_5,ozone,nitrogen_dioxide&timezone=Europe/Monaco`
- Fetch timestamp (UTC): 2026-12-27T04:34:00Z
- Values (current, 2026-12-27T05:00): pm10 7.1, pm2_5 5.7, ozone 34.0, NO2 6.2 ug/m3.

## 3. Observation logic
- Threshold: PM2.5 > 5.0 ug/m3 (WHO annual guideline).
- Why defensible: WHO annual guideline is 5 ug/m3; premium-air hotel alerts when outdoor exceeds it.
- What the data says: PM2.5 5.7 just above 5.0; other pollutants low.

## 4. Alert rule and decision
- Alert rule: `monaco_pm25_who` fires when current PM2.5 > 5.0 ug/m3.
- Fires today: YES (5.7 > 5.0).
- Decision: switch HVAC to recirculation with HEPA, notify front desk, post air-quality notice.

## 5. Named test (pytest)
- Check name: `test_proof2_monaco_pm25_who_alert_fires`
- Output: 3 tests PASSED (see results_log.md).

## 6. Pricing (EUR, Monaco)
- Setup: 2,500 EUR
- Annual: 5,000 EUR
- Overage: 0.008 EUR per 1,000 readings

## 7. Thinking skills, insight, decision, risk
- 5 thinking skills: Data-first reasoning, Threshold design, Anomaly detection, Decision under uncertainty, Cost-risk tradeoff.
- Key insight: small exceedance (5.7 vs 5.0) still alerts because guideline is annual target.
- Decision made: alert on any exceedance of WHO annual PM2.5 guideline.
- Risk killed: avoided ignoring low-level chronic exposure affecting guest comfort.

## 8. Anomalies and negatives
- PM2.5 only marginally above guideline; rule sensitive, may fire most days.
- Single-point reading, not daily average.
- Ozone/NO2 low; PM2.5 is sole trigger; weak multi-pollutant context.
- Open-Meteo air quality is a model product, not station measurement.

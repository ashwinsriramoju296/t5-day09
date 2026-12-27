# Proof 1 — USGS earthquakes, Earth Observation / GIS, EU

## 1. Client archetype / industry / country
- Client archetype: Earth-observation and GIS risk-analytics firm (reinsurance / catastrophe modelling).
- Locked industry name: 34 Earth Observation / GIS.
- Country: EU (Italy-based client, EUR pricing).

## 2. Live reading
- Endpoint: `https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson`
- Fetch timestamp (UTC): 2026-12-27T04:33:25Z
- Values received: 201 earthquakes in the past day; magnitude range 0.11 to 5.5; 11 events with magnitude >= 4.5.
- Significant events (M>=4.5): M5.5 Indonesia 639km deep (2026-12-26T21:08:37Z); M5.4 Ambon Indonesia 10km (2026-12-27T04:03:08Z); M5.3 South Sandwich Islands; M5.1 Philippines; M5.1 China; M5.0 Chile; M4.9 Mid-Indian Ridge; M4.7 Chile; M4.6 Kuril'sk Russia; M4.6 Chamba India; M4.6 Solomon Islands.
- Feed metadata generated: 1798345965000 (ms).

## 3. Observation logic
- Threshold: magnitude >= 4.5 (USGS ShakeAlert public alerting threshold).
- Why defensible: USGS uses M>=4.5 for public alerting, deliberately below damage level.
- What the data says: 11 of 201 events (5.5%) crossed threshold in 24h; largest M5.5 deep Indonesia. No EU events today but client monitors global exposure.

## 4. Alert rule and decision
- Alert rule: `usgs_significant_quake` fires when any event in past 24h has magnitude >= 4.5.
- Fires today: YES (11 events).
- Decision: re-run portfolio exposure aggregation, notify underwriting, refresh GIS risk layers; no automatic policy change.

## 5. Named test (pytest)
- Check name: `test_proof1_usgs_significant_quake_alert_fires`
- Output: 3 tests PASSED (see results_log.md).

## 6. Pricing (EUR, EU)
- Setup: 3,000 EUR
- Annual: 6,000 EUR
- Overage: 0.01 EUR per 1,000 readings

## 7. Thinking skills, insight, decision, risk
- 5 thinking skills: Data-first reasoning, Threshold design, Anomaly detection, Decision under uncertainty, Cost-risk tradeoff.
- Key insight: a single global M>=4.5 threshold is a stable, defensible trigger even with no EU events today.
- Decision made: use M>=4.5 as alert threshold and ship GIS risk-refresh workflow.
- Risk killed: avoided over-alerting on small (M<4.5) events flooding underwriters.

## 8. Anomalies and negatives
- No EU earthquakes today; global alert gives noise to EU-only client.
- Feed count drifts between fetches (201 vs 202); tests use >= thresholds.
- Mixed magnitude types (ml, mb, mww, md).
- Deep events (639 km) cross M>=4.5 but low surface impact; rule ignores depth.
- Tavily confirmed USGS ShakeAlert uses M>=4.5 for public alerting.

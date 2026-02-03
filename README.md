# Real-Time Temperature Anomaly Detection & Drift Monitoring

## Problem
Industrial machines can fail catastrophically due to overheating.
Temperature anomalies are strong early indicators of mechanical or electrical failures.

## Objective
- Monitor temperature in real time
- Detect anomalies (spikes, rapid increase)
- Detect data drift over time
- Trigger alerts before failure occurs

## Why Temperature?
- Leading indicator of failure
- Easy to interpret
- Critical for safety systems

## Severity Levels
- Normal: < 60°C
- Warning: 60–75°C
- High: 75–90°C
- Critical: > 90°C

## Tech Stack
- Python
- FastAPI
- Podman / Docker-compatible containers
- Prometheus & Grafana

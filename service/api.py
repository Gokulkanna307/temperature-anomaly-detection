from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import Response

from prometheus_client import Counter, Gauge, generate_latest

from service.anomaly_detector import detect_anomaly
from drift.drift_detector import detect_drift
from service.decision_engine import make_decision

# -----------------------
# FastAPI app
# -----------------------
app = FastAPI(title="Real-time Temperature Monitoring Service")

# -----------------------
# Prometheus metrics
# -----------------------
temperature_gauge = Gauge(
    "temperature_value",
    "Current temperature reading"
)

anomaly_counter = Counter(
    "anomaly_events_total",
    "Total anomaly events detected"
)

drift_counter = Counter(
    "drift_events_total",
    "Total drift events detected"
)

# -----------------------
# Request schema
# -----------------------
class TemperatureInput(BaseModel):
    temperature: float


# -----------------------
# Health check
# -----------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# -----------------------
# Prediction endpoint
# -----------------------
@app.post("/predict")
def predict(data: TemperatureInput):
    # Run detectors
    anomaly = detect_anomaly(data.temperature)
    drift = detect_drift(data.temperature)
    decision = make_decision(anomaly, drift)

    # Update metrics
    temperature_gauge.set(data.temperature)

    if anomaly["anomaly"]:
        anomaly_counter.inc()

    if drift["drift"]:
        drift_counter.inc()

    # Response
    return {
        "temperature": data.temperature,
        "anomaly": anomaly,
        "drift": drift,
        "decision": decision
    }


# -----------------------
# Metrics endpoint
# -----------------------
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")


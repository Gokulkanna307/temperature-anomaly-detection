from fastapi import FastAPI
from pydantic import BaseModel

from service.anomaly_detector import detect_anomaly
from drift.drift_detector import detect_drift
from service.decision_engine import make_decision

app = FastAPI(title="Temperature Monitoring Service")


class TemperatureInput(BaseModel):
    temperature: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(data: TemperatureInput):
    anomaly = detect_anomaly(data.temperature)
    drift = detect_drift(data.temperature)
    decision = make_decision(anomaly, drift)

    return {
        "temperature": data.temperature,
        "anomaly": anomaly,
        "drift": drift,
        "decision": decision
    }

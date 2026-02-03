import json
from collections import deque
from datetime import datetime

# Load baseline statistics
with open("model/baseline_stats.json") as f:
    BASELINE = json.load(f)

# Load temperature thresholds
with open("model/thresholds.json") as f:
    THRESHOLDS = json.load(f)

BASELINE_MEAN = BASELINE["mean"]
BASELINE_STD = BASELINE["std"]

WINDOW_SIZE = 300   # last 5 minutes (1 reading/sec)
temp_window = deque(maxlen=WINDOW_SIZE)
time_window = deque(maxlen=WINDOW_SIZE)


def detect_anomaly(temperature: float):
    now = datetime.now()

    temp_window.append(temperature)
    time_window.append(now)

    result = {
        "timestamp": now.isoformat(),
        "temperature": temperature,
        "z_score": None,
        "rate_of_change": None,
        "anomaly": False,
        "severity": "NORMAL"
    }

    # ---- Z-score anomaly detection ----
    if BASELINE_STD > 0:
        z_score = (temperature - BASELINE_MEAN) / BASELINE_STD
        result["z_score"] = round(z_score, 2)

        if abs(z_score) > 3:
            result["anomaly"] = True

    # ---- Rate of change detection ----
    if len(temp_window) >= 60:
        delta_temp = temperature - temp_window[-60]
        result["rate_of_change"] = round(delta_temp, 2)

        if delta_temp > THRESHOLDS["rate_of_change_critical"]:
            result["anomaly"] = True
            result["severity"] = "CRITICAL"
            return result

    # ---- Absolute temperature thresholds ----
    if temperature > THRESHOLDS["critical_max"]:
        result["severity"] = "CRITICAL"
        result["anomaly"] = True
    elif temperature > THRESHOLDS["high_max"]:
        result["severity"] = "HIGH"
    elif temperature > THRESHOLDS["warning_max"]:
        result["severity"] = "WARNING"

    return result

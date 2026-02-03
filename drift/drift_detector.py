import json
from collections import deque
from datetime import datetime

# Load baseline statistics
with open("model/baseline_stats.json") as f:
    BASELINE = json.load(f)

BASELINE_MEAN = BASELINE["mean"]
BASELINE_STD = BASELINE["std"]

WINDOW_SIZE = 600  # last 10 minutes (1 reading/sec)
temp_window = deque(maxlen=WINDOW_SIZE)


def detect_drift(temperature: float):
    temp_window.append(temperature)

    result = {
        "timestamp": datetime.now().isoformat(),
        "live_mean": None,
        "baseline_mean": BASELINE_MEAN,
        "drift": False,
        "severity": "NORMAL"
    }

    if len(temp_window) < WINDOW_SIZE:
        return result  # not enough data yet

    live_mean = sum(temp_window) / len(temp_window)
    result["live_mean"] = round(live_mean, 2)

    diff = abs(live_mean - BASELINE_MEAN)

    if diff > 3 * BASELINE_STD:
        result["drift"] = True
        result["severity"] = "SEVERE_DRIFT"
    elif diff > 2 * BASELINE_STD:
        result["drift"] = True
        result["severity"] = "DRIFT"
    elif diff > BASELINE_STD:
        result["severity"] = "WARNING"

    return result

import time
from drift_detector import detect_drift

# simulate slow temperature increase
temps = [48] * 300 + [50] * 300 + [55] * 300 + [60] * 300

for t in temps:
    result = detect_drift(t)
    if result["drift"]:
        print(result)
    time.sleep(0.01)

import random
import time
from anomaly_detector import detect_anomaly

temps = [48, 49, 50, 52, 55, 60, 72, 85, 92]

for t in temps:
    result = detect_anomaly(t)
    print(result)
    time.sleep(1)

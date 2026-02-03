import time
import random
from datetime import datetime

BASE_TEMP = 50
NOISE = 2

DRIFT_PER_MIN = 0.02        # slow degradation
FAILURE_SPIKE_PROB = 0.01  # rare failures

current_temp = BASE_TEMP
drift = 0.0

print("Starting temperature sensor simulation...\n")

while True:
    drift += DRIFT_PER_MIN / 60
    noise = random.uniform(-NOISE, NOISE)

    if random.random() < FAILURE_SPIKE_PROB:
        spike = random.uniform(15, 30)
    else:
        spike = 0

    current_temp = BASE_TEMP + drift + noise + spike

    print({
        "timestamp": datetime.now().isoformat(),
        "temperature": round(current_temp, 2)
    })

    time.sleep(1)

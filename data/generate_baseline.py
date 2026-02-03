import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

BASE_TEMP = 48     # healthy machine temperature
NOISE_STD = 2      # natural variation
ROWS = 10000       # baseline size

start_time = datetime.now()

timestamps = [
    start_time + timedelta(seconds=i)
    for i in range(ROWS)
]

temperatures = np.random.normal(
    loc=BASE_TEMP,
    scale=NOISE_STD,
    size=ROWS
)

df = pd.DataFrame({
    "timestamp": timestamps,
    "temperature": temperatures
})

df.to_csv("data/baseline_temperature.csv", index=False)

print("Baseline temperature data generated")
print(df.head())

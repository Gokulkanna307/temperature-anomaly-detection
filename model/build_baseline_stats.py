import pandas as pd
import json

BASELINE_FILE = "data/baseline_temperature.csv"
OUTPUT_FILE = "model/baseline_stats.json"

# Load baseline data
df = pd.read_csv(BASELINE_FILE)

mean_temp = df["temperature"].mean()
std_temp = df["temperature"].std()

baseline_stats = {
    "mean": round(mean_temp, 2),
    "std": round(std_temp, 2)
}

# Save stats
with open(OUTPUT_FILE, "w") as f:
    json.dump(baseline_stats, f, indent=4)

print("Baseline statistics calculated:")
print(baseline_stats)

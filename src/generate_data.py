import os
import numpy as np
import pandas as pd

np.random.seed(42)

def ensure_dirs():
    os.makedirs("data/bronze", exist_ok=True)
    os.makedirs("data/silver", exist_ok=True)
    os.makedirs("data/gold", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

def generate_data():
    dates = pd.date_range(start="2026-01-01", periods=500, freq="h")
    df = pd.DataFrame({
        "timestamp": np.random.choice(dates, 5000),
        "site": np.random.choice(["NORTH", "SOUTH", "OFFSHORE"], 5000),
        "asset": np.random.choice(["PUMP_1", "PUMP_2", "TURBINE_1"], 5000),
        "metric": np.random.choice(["temperature", "pressure"], 5000),
        "value": np.random.normal(50, 10, 5000),
        "unit": np.random.choice(["C", "bar", "wrong_unit"], 5000)
    })

    # inject missing values
    df.loc[df.sample(frac=0.02).index, "value"] = None

    df.to_csv("data/bronze/sensor_readings.csv", index=False)

if __name__ == "__main__":
    ensure_dirs()
    generate_data()
    print("Data generated.")

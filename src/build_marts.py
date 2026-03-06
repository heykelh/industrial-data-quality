import pandas as pd

def build():
    df = pd.read_csv("data/silver/sensor_readings_clean.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df = df.dropna(subset=["timestamp"])

    df["date"] = df["timestamp"].dt.date

    mart_daily = (
        df.groupby(["date", "site", "asset", "metric"], as_index=False)["value"]
          .mean()
          .rename(columns={"value": "avg_value"})
    )

    mart_daily.to_csv("data/gold/mart_daily_readings.csv", index=False)
    print("? mart_daily_readings generated.")

if __name__ == "__main__":
    build()

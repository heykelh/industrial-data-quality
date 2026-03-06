import pandas as pd

def clean_data():
    df = pd.read_csv("data/bronze/sensor_readings.csv")

    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    df = df.drop_duplicates()

    df.to_csv("data/silver/sensor_readings_clean.csv", index=False)

if __name__ == "__main__":
    clean_data()

import pandas as pd

THRESHOLDS = {
    "temperature": {"min": -10, "max": 120, "unit": "C"},
    "pressure": {"min": 0.5, "max": 350, "unit": "bar"},
}

def dq_checks():
    df = pd.read_csv("data/silver/sensor_readings_clean.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    issues = []

    # Missing value / timestamp
    miss = df[df["value"].isna() | df["timestamp"].isna()]
    for _, r in miss.iterrows():
        issues.append({**r.to_dict(), "issue_type": "missing_value", "severity": "high"})

    # Wrong unit + Out of range
    for metric, thr in THRESHOLDS.items():
        sub = df[df["metric"] == metric].copy()

        wrong_unit = sub[sub["unit"] != thr["unit"]]
        for _, r in wrong_unit.iterrows():
            issues.append({**r.to_dict(), "issue_type": "wrong_unit", "severity": "medium"})

        oor = sub[(sub["value"].notna()) & ((sub["value"] < thr["min"]) | (sub["value"] > thr["max"]))]
        for _, r in oor.iterrows():
            issues.append({**r.to_dict(), "issue_type": "out_of_range", "severity": "high"})

    issues_df = pd.DataFrame(issues)
    if issues_df.empty:
        issues_df = pd.DataFrame(columns=list(df.columns) + ["issue_type", "severity"])

    # Metrics
    total = len(df)
    missing_rate = df["value"].isna().mean() if total else 0.0
    bad_ts_rate = df["timestamp"].isna().mean() if total else 0.0
    wrong_unit_rate = (issues_df["issue_type"].eq("wrong_unit").mean() if len(issues_df) else 0.0)
    oor_rate = (issues_df["issue_type"].eq("out_of_range").mean() if len(issues_df) else 0.0)

    dq_score = max(0.0, 1.0 - (missing_rate*0.4 + bad_ts_rate*0.2 + wrong_unit_rate*0.2 + oor_rate*0.2))

    metrics = pd.DataFrame([{
        "total_rows": total,
        "missing_rate": float(missing_rate),
        "bad_timestamp_rate": float(bad_ts_rate),
        "wrong_unit_rate": float(wrong_unit_rate),
        "out_of_range_rate": float(oor_rate),
        "dq_score": float(dq_score),
    }])

    issues_df.to_csv("data/gold/dq_issues.csv", index=False)
    metrics.to_csv("data/gold/dq_metrics.csv", index=False)

    print("DQ report generated (dq_metrics + dq_issues).")

if __name__ == "__main__":
    dq_checks()

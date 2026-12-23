import pandas as pd


def score(rows: pd.DataFrame, flag: str) -> dict:
    alerts = rows[flag]
    tp = (alerts & rows.unusual).sum()
    fp = (alerts & ~rows.unusual).sum()
    days = rows[["device", "day"]].drop_duplicates().shape[0]
    return {
        "Precision (%)": 100 * tp / alerts.sum() if alerts.any() else float("nan"),
        "Recall (%)": 100 * tp / rows.unusual.sum() if rows.unusual.any() else float("nan"),
        "False positives / device-day": fp / days,
    }

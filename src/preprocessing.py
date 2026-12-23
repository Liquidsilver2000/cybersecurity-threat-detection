import numpy as np
import pandas as pd
from src.model import fit_scores


def engineer(raw: pd.DataFrame) -> pd.DataFrame:
    d = raw.sort_values(["device", "timestamp"]).copy()
    if d.duplicated(["device", "timestamp"]).any() or d["count"].lt(0).any():
        raise ValueError("Expected unique device-hours and nonnegative counts")
    # History at a comparable hour; never include the current observation.
    g = d.groupby(["device", "hour"])["count"]
    d["expected"] = g.transform(lambda s: s.shift().rolling(7, min_periods=3).mean())
    d["deviation"] = (d["count"] - d.expected) / np.sqrt(d.expected.clip(lower=1))
    d["workday"] = (d.day % 7 < 5).astype(int)
    d["hour_sin"] = np.sin(2 * np.pi * d.hour / 24)
    d["hour_cos"] = np.cos(2 * np.pi * d.hour / 24)
    return d


def prepare(raw: pd.DataFrame) -> pd.DataFrame:
    d = engineer(raw).dropna(subset=["deviation"])
    return fit_scores(d[d.day < 10], d[d.day >= 10])

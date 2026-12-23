import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from src.evaluation import score

FEATURES = ["count", "expected", "deviation", "workday", "hour_sin", "hour_cos"]


def percentile(reference: np.ndarray, observed: np.ndarray) -> np.ndarray:
    return 100 * np.searchsorted(np.sort(reference), observed, side="right") / len(reference)


def fit_scores(train: pd.DataFrame, test: pd.DataFrame) -> pd.DataFrame:
    detector = IsolationForest(n_estimators=80, random_state=42, n_jobs=1).fit(train[FEATURES])
    forest = percentile(
        -detector.score_samples(train[FEATURES]), -detector.score_samples(test[FEATURES])
    )
    rolling = percentile(train.deviation.abs().to_numpy(), test.deviation.abs().to_numpy())
    return test.assign(forest_score=forest, rolling_score=rolling)


def reviewed(rows: pd.DataFrame, column: str, budget: int, cutoff: int) -> pd.Series:
    ordered = rows.loc[rows[column] >= cutoff].sort_values(
        ["day", column, "timestamp", "device"], ascending=[True, False, True, True]
    )
    selected = ordered.groupby("day", sort=False).head(budget)
    return pd.Series(rows.index.isin(selected.index), index=rows.index)


def analyze(sample: pd.DataFrame, decision: str, setting: int) -> dict:
    budget = int(decision.split()[0])
    d = sample.assign(
        forest_alert=reviewed(sample, "forest_score", budget, setting),
        rolling_alert=reviewed(sample, "rolling_score", budget, setting),
    )
    table = pd.DataFrame(
        [score(d, col) for col in ["forest_alert", "rolling_alert"]],
        index=["Isolation Forest", "Rolling deviation"],
    )
    return dict(detail=d, comparison=table, review_count=int(d.forest_alert.sum()), budget=budget)

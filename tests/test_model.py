import numpy as np
import pandas as pd
from data.generate_data import generate
from src.preprocessing import engineer, prepare
from src.model import reviewed, FEATURES


def test_history_is_past_only_and_cold_start():
    raw = generate(3, 0.5)
    a = engineer(raw)
    assert a.loc[a.day < 3, "deviation"].isna().all()
    row = a[a.day == 8].iloc[0]
    prior = a[(a.device == row.device) & (a.hour == row.hour) & a.day.between(1, 7)]
    assert np.isclose(row.expected, prior["count"].mean())
    raw.loc[raw.day >= 8, "count"] += 100
    b = engineer(raw)
    assert a.loc[a.day <= 8, "expected"].equals(b.loc[b.day <= 8, "expected"])


def test_labels_never_enter_scores():
    raw = generate(42, 0.5)
    a = prepare(raw)
    raw["unusual"] = ~raw.unusual
    raw["maintenance"] = ~raw.maintenance
    b = prepare(raw)
    assert not {"unusual", "maintenance", "device"}.intersection(FEATURES)
    assert a[["forest_score", "rolling_score"]].equals(b[["forest_score", "rolling_score"]])
    assert a.day.min() == 10


def test_ties_and_empty_policy():
    d = pd.DataFrame(
        {"device": ["B", "A", "B"], "timestamp": [1, 1, 2], "day": [1, 1, 2], "s": [90, 90, 80]}
    )
    assert reviewed(d, "s", 1, 80).tolist() == [False, True, True]
    assert not reviewed(d, "s", 1, 99).any()

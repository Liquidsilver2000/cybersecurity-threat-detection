import numpy as np
import pandas as pd
from src.evaluation import score


def test_review_budget_metrics():
    d = pd.DataFrame(
        {
            "day": [1, 1, 1, 2],
            "device": ["A", "B", "A", "A"],
            "unusual": [True, False, False, True],
            "alert": [True, True, False, False],
        }
    )
    s = score(d, "alert")
    assert s["Precision (%)"] == 50
    assert s["Recall (%)"] == 50
    assert np.isclose(s["False positives / device-day"], 1 / 3)

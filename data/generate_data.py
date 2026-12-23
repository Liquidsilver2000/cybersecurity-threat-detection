import numpy as np
import pandas as pd


def generate(seed: int = 42, scale: float = 1.0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    devices = round(60 * scale)
    days = 30
    device = np.repeat(np.arange(devices), 24 * days)
    tick = np.tile(np.arange(24 * days), devices)
    hour = tick % 24
    day = tick // 24
    load = rng.uniform(4, 20, devices)[device]
    work = np.where((hour >= 8) & (hour < 19) & (day % 7 < 5), 1.8, 0.7)
    maintenance = (day % 7 == 5) & (hour == (2 + device % 3))
    unusual = rng.random(len(tick)) < 0.013
    multiplier = np.where(unusual, rng.choice([0.12, 3.3], len(tick)), 1)
    count = rng.poisson(load * work * multiplier + maintenance * load * 2.2)
    return pd.DataFrame(
        dict(
            timestamp=pd.Timestamp("2025-01-06") + pd.to_timedelta(tick, unit="h"),
            device=np.array([f"D{i + 1:03}" for i in range(devices)])[device],
            day=day,
            hour=hour,
            count=count,
            maintenance=maintenance,
            unusual=unusual,
        )
    )

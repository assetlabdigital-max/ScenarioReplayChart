"""Scenario path vs realized close error metrics."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .scenarios import SCENARIO_LABELS


@dataclass(frozen=True)
class ScenarioScore:
    key: str
    label: str
    n: int
    mae: float
    rmse: float
    mape: float


def score_scenarios(
    scenarios: dict[str, pd.Series],
    realized: pd.Series,
) -> list[ScenarioScore]:
    """
    Align each scenario to realized closes by position (first m overlapping bars).
    Returns scores sorted by RMSE ascending (closest first).
    """
    if realized.empty:
        return []

    scores: list[ScenarioScore] = []
    actual = realized.astype(float).to_numpy()
    m = len(actual)

    for key, path in scenarios.items():
        pred = path.astype(float).to_numpy()[:m]
        if len(pred) == 0:
            continue
        n = min(len(pred), m)
        a = actual[:n]
        p = pred[:n]
        err = p - a
        mae = float(np.mean(np.abs(err)))
        rmse = float(np.sqrt(np.mean(err**2)))
        mape = float(np.mean(np.abs(err) / np.clip(np.abs(a), 1e-12, None)) * 100.0)
        scores.append(
            ScenarioScore(
                key=key,
                label=SCENARIO_LABELS.get(key, key),
                n=n,
                mae=mae,
                rmse=rmse,
                mape=mape,
            )
        )

    scores.sort(key=lambda s: (s.rmse, s.mae, s.mape))
    return scores


def closest_label(scores: list[ScenarioScore]) -> str | None:
    if not scores:
        return None
    return scores[0].label


def scores_to_frame(scores: list[ScenarioScore]) -> pd.DataFrame:
    if not scores:
        return pd.DataFrame(columns=["scenario", "n", "MAE", "RMSE", "MAPE %", "closest"])
    closest = scores[0].key
    rows = [
        {
            "scenario": s.label,
            "n": s.n,
            "MAE": round(s.mae, 4),
            "RMSE": round(s.rmse, 4),
            "MAPE %": round(s.mape, 3),
            "closest": "yes" if s.key == closest else "",
        }
        for s in scores
    ]
    return pd.DataFrame(rows)

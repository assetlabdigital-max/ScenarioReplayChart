"""Rule-based forward projections from an event bar. See docs/SCENARIOS.md."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .indicators import atr, mean_log_return, sma


@dataclass(frozen=True)
class ScenarioParams:
    horizon: int = 20
    return_lookback: int = 20
    mean_revert_lambda: float = 0.15
    mean_revert_sma: int = 50
    atr_window: int = 14
    atr_kappa: float = 0.5


SCENARIO_KEYS = ("trend", "mean_revert", "vol_expand")
SCENARIO_LABELS = {
    "trend": "Trend continuation",
    "mean_revert": "Mean reversion",
    "vol_expand": "Vol expansion (ATR)",
}


def project_scenarios(
    df: pd.DataFrame,
    event_index: int,
    params: ScenarioParams | None = None,
) -> dict[str, pd.Series]:
    """
    Build forward scenario paths starting the day *after* the event bar.
    Index of each Series is the calendar dates of subsequent bars when available,
    else synthetic business-day offsets for the remaining horizon.
    """
    params = params or ScenarioParams()
    if event_index < 0 or event_index >= len(df):
        raise IndexError("event_index out of range")

    hist = df.iloc[: event_index + 1]
    c0 = float(hist["Close"].iloc[-1])
    event_date = pd.Timestamp(hist.index[-1])
    r = mean_log_return(hist["Close"], params.return_lookback)

    # Prefer real forward dates when bars exist after the event
    forward_dates = list(df.index[event_index + 1 : event_index + 1 + params.horizon])
    if len(forward_dates) < params.horizon:
        # Pad with business days for display when history ends
        last = forward_dates[-1] if forward_dates else event_date
        while len(forward_dates) < params.horizon:
            last = last + pd.offsets.BDay(1)
            forward_dates.append(last)

    k = np.arange(1, params.horizon + 1, dtype=float)
    trend = c0 * np.exp(r * k)

    m = _anchor_mean(hist["Close"], params.mean_revert_sma)
    mr = m + (c0 - m) * ((1.0 - params.mean_revert_lambda) ** k)

    atr0 = atr(hist, params.atr_window).iloc[-1]
    atr0 = float(atr0) if pd.notna(atr0) else 0.0
    sign = 1.0 if r >= 0 else -1.0
    vol = c0 + sign * atr0 * k * params.atr_kappa

    idx = pd.DatetimeIndex(forward_dates)
    return {
        "trend": pd.Series(trend, index=idx, name="trend"),
        "mean_revert": pd.Series(mr, index=idx, name="mean_revert"),
        "vol_expand": pd.Series(vol, index=idx, name="vol_expand"),
    }


def realized_forward(
    df: pd.DataFrame,
    event_index: int,
    horizon: int,
) -> pd.Series:
    """Actual closes after the event, up to horizon bars."""
    end = min(len(df), event_index + 1 + horizon)
    slice_ = df.iloc[event_index + 1 : end]["Close"]
    return slice_.copy()


def _anchor_mean(close: pd.Series, window: int) -> float:
    for w in (window, 20, 10):
        s = sma(close, w)
        val = s.iloc[-1]
        if pd.notna(val):
            return float(val)
    return float(close.iloc[-1])

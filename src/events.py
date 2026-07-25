"""Configurable technical event detection."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import pandas as pd

from .indicators import sma

EventType = Literal["sma_cross", "breakout", "volume_spike"]


@dataclass(frozen=True)
class EventConfig:
    event_type: EventType = "sma_cross"
    sma_fast: int = 20
    sma_slow: int = 50
    breakout_n: int = 20
    volume_lookback: int = 20
    volume_mult: float = 2.0


@dataclass(frozen=True)
class EventHit:
    index: int
    date: pd.Timestamp
    label: str
    price: float


def detect_events(df: pd.DataFrame, config: EventConfig) -> list[EventHit]:
    if config.event_type == "sma_cross":
        return _sma_cross(df, config.sma_fast, config.sma_slow)
    if config.event_type == "breakout":
        return _breakout(df, config.breakout_n)
    if config.event_type == "volume_spike":
        return _volume_spike(df, config.volume_lookback, config.volume_mult)
    raise ValueError(f"Unknown event type: {config.event_type}")


def _sma_cross(df: pd.DataFrame, fast: int, slow: int) -> list[EventHit]:
    if fast >= slow:
        raise ValueError("sma_fast must be < sma_slow")
    close = df["Close"]
    f = sma(close, fast)
    s = sma(close, slow)
    prev_diff = f.shift(1) - s.shift(1)
    curr_diff = f - s
    golden = (prev_diff <= 0) & (curr_diff > 0)
    death = (prev_diff >= 0) & (curr_diff < 0)

    hits: list[EventHit] = []
    for i, (is_g, is_d) in enumerate(zip(golden.fillna(False), death.fillna(False))):
        if not (is_g or is_d):
            continue
        label = "SMA golden cross" if is_g else "SMA death cross"
        hits.append(
            EventHit(
                index=i,
                date=pd.Timestamp(df.index[i]),
                label=label,
                price=float(close.iloc[i]),
            )
        )
    return hits


def _breakout(df: pd.DataFrame, n: int) -> list[EventHit]:
    if n < 2:
        raise ValueError("breakout_n must be >= 2")
    high_roll = df["High"].shift(1).rolling(n, min_periods=n).max()
    low_roll = df["Low"].shift(1).rolling(n, min_periods=n).min()
    close = df["Close"]
    up = close > high_roll
    down = close < low_roll

    hits: list[EventHit] = []
    for i, (is_up, is_down) in enumerate(zip(up.fillna(False), down.fillna(False))):
        if not (is_up or is_down):
            continue
        label = f"{n}d high breakout" if is_up else f"{n}d low breakout"
        hits.append(
            EventHit(
                index=i,
                date=pd.Timestamp(df.index[i]),
                label=label,
                price=float(close.iloc[i]),
            )
        )
    return hits


def _volume_spike(df: pd.DataFrame, lookback: int, mult: float) -> list[EventHit]:
    if lookback < 2:
        raise ValueError("volume_lookback must be >= 2")
    vol = df["Volume"]
    avg = sma(vol, lookback).shift(1)
    spike = vol > (avg * mult)
    close = df["Close"]

    hits: list[EventHit] = []
    for i, is_spike in enumerate(spike.fillna(False)):
        if not is_spike:
            continue
        hits.append(
            EventHit(
                index=i,
                date=pd.Timestamp(df.index[i]),
                label=f"Volume >= {mult:.1f}x SMA{lookback}",
                price=float(close.iloc[i]),
            )
        )
    return hits

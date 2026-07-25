"""OHLCV download via yfinance (public, may be delayed)."""

from __future__ import annotations

from functools import lru_cache
from typing import Literal

import pandas as pd
import yfinance as yf

Period = Literal["3mo", "6mo", "1y", "2y", "5y"]


def _normalize_ohlcv(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        raise ValueError("No market data returned. Check symbol / period / network.")

    # yfinance may return MultiIndex columns for single tickers in some versions
    if isinstance(df.columns, pd.MultiIndex):
        df = df.copy()
        df.columns = df.columns.get_level_values(0)

    needed = ["Open", "High", "Low", "Close", "Volume"]
    missing = [c for c in needed if c not in df.columns]
    if missing:
        raise ValueError(f"OHLCV columns missing: {missing}")

    out = df[needed].dropna(how="any").copy()
    out.index = pd.to_datetime(out.index).tz_localize(None)
    out = out.sort_index()
    if out.empty:
        raise ValueError("OHLCV empty after cleaning.")
    return out


@lru_cache(maxsize=32)
def fetch_ohlcv(symbol: str, period: Period = "1y") -> pd.DataFrame:
    """Download daily OHLCV. Cached in-process; not real-time."""
    ticker = symbol.strip().upper()
    if not ticker:
        raise ValueError("Symbol is required.")

    raw = yf.download(
        ticker,
        period=period,
        interval="1d",
        auto_adjust=True,
        progress=False,
        threads=False,
    )
    return _normalize_ohlcv(raw)


def clear_data_cache() -> None:
    fetch_ohlcv.cache_clear()

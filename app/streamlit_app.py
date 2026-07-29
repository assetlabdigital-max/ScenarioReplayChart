"""ScenarioReplayChart — local replay UI (Streamlit + Plotly)."""

from __future__ import annotations

import sys
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st
from dotenv import load_dotenv
import os

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

load_dotenv(ROOT / ".env")

from src.data import fetch_ohlcv  # noqa: E402
from src.events import EventConfig, detect_events  # noqa: E402
from src.metrics import closest_label, score_scenarios, scores_to_frame  # noqa: E402
from src.scenarios import (  # noqa: E402
    SCENARIO_LABELS,
    ScenarioParams,
    project_scenarios,
    realized_forward,
)

DISCLAIMER = (
    "Educational / retrospective tool only — not investment advice, "
    "not a price prediction service, and not a guarantee of returns. "
    "Data via public sources (yfinance) may be delayed or incomplete. "
    "No broker / autotrading integration."
)

SCENARIO_COLORS = {
    "trend": "#2563eb",
    "mean_revert": "#d97706",
    "vol_expand": "#7c3aed",
}


def main() -> None:
    st.set_page_config(
        page_title="ScenarioReplayChart",
        page_icon="📈",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.title("ScenarioReplayChart")
    st.caption(
        "Event-time scenario projections vs realized price — a replay / study tool, "
        "not a forecasting product."
    )
    st.info(DISCLAIMER)

    # Deep-link from browser extension / bookmarks: ?symbol=SPY&period=1y&event=sma_cross
    qp = st.query_params
    periods = ["3mo", "6mo", "1y", "2y", "5y"]
    event_options = ["sma_cross", "breakout", "volume_spike"]
    default_symbol = str(qp.get("symbol", os.getenv("DEFAULT_SYMBOL", "SPY"))).strip().upper()
    default_period = str(qp.get("period", os.getenv("DEFAULT_PERIOD", "1y")))
    if default_period not in periods:
        default_period = "1y"
    default_event = str(qp.get("event", "sma_cross"))
    if default_event not in event_options:
        default_event = "sma_cross"
    try:
        default_horizon = int(qp.get("horizon", os.getenv("DEFAULT_HORIZON_DAYS", "20")))
    except (TypeError, ValueError):
        default_horizon = int(os.getenv("DEFAULT_HORIZON_DAYS", "20"))
    default_horizon = max(5, min(60, default_horizon))

    with st.sidebar:
        st.header("Controls")
        symbol = st.text_input(
            "Symbol",
            value=default_symbol,
        ).strip().upper()
        period = st.selectbox(
            "History period",
            options=periods,
            index=periods.index(default_period),
        )
        horizon = st.slider(
            "Projection horizon (trading days)",
            min_value=5,
            max_value=60,
            value=default_horizon,
        )

        st.subheader("Event trigger")
        event_type = st.selectbox(
            "Type",
            options=event_options,
            index=event_options.index(default_event),
            format_func=lambda x: {
                "sma_cross": "SMA cross",
                "breakout": "N-day high/low breakout",
                "volume_spike": "Volume spike",
            }[x],
        )
        sma_fast = st.number_input("SMA fast", 5, 100, 20, 1)
        sma_slow = st.number_input("SMA slow", 10, 200, 50, 1)
        breakout_n = st.number_input("Breakout lookback N", 5, 120, 20, 1)
        vol_lb = st.number_input("Volume SMA lookback", 5, 120, 20, 1)
        vol_mult = st.number_input("Volume spike multiplier", 1.1, 10.0, 2.0, 0.1)

        st.subheader("Scenario knobs")
        mr_lambda = st.slider("Mean-revert λ", 0.05, 0.5, 0.15, 0.01)
        atr_kappa = st.slider("ATR step κ", 0.1, 1.5, 0.5, 0.05)

        st.markdown("---")
        st.markdown(
            "Formulas: [`docs/SCENARIOS.md`](../docs/SCENARIOS.md) · "
            "Disclaimer: [`docs/DISCLAIMER.md`](../docs/DISCLAIMER.md)"
        )

    if not symbol:
        st.warning("Enter a symbol to load data.")
        return

    try:
        df = fetch_ohlcv(symbol, period)  # type: ignore[arg-type]
    except Exception as exc:  # noqa: BLE001 — surface data errors in UI
        st.error(f"Failed to load data for {symbol}: {exc}")
        return

    config = EventConfig(
        event_type=event_type,  # type: ignore[arg-type]
        sma_fast=int(sma_fast),
        sma_slow=int(sma_slow),
        breakout_n=int(breakout_n),
        volume_lookback=int(vol_lb),
        volume_mult=float(vol_mult),
    )
    try:
        events = detect_events(df, config)
    except Exception as exc:  # noqa: BLE001
        st.error(f"Event detection failed: {exc}")
        return

    # Keep events that still have at least 1 bar of realized forward path
    usable = [e for e in events if e.index < len(df) - 1]
    if not usable:
        st.warning(
            "No events found for this configuration (or none with forward bars). "
            "Try another period or trigger settings."
        )
        _price_only_chart(df, symbol)
        return

    st.subheader("Replay timeline")
    labels = [
        f"{e.date.date()} · {e.label} @ {e.price:.2f}" for e in usable
    ]
    # Streamlit slider requires min < max; single-event case cannot use 0..0.
    if len(usable) == 1:
        idx = 0
        st.caption(f"Selected: **{labels[0]}** · 1 event total")
    else:
        idx = st.slider(
            "Event index (scrub to replay)",
            min_value=0,
            max_value=len(usable) - 1,
            value=len(usable) - 1,
            help="Move through detected events. Chart shows history up to that event, "
            "scenario projections, and the realized path afterward.",
        )
        st.caption(f"Selected: **{labels[idx]}** · {len(usable)} events total")

    event = usable[idx]
    params = ScenarioParams(
        horizon=horizon,
        mean_revert_lambda=float(mr_lambda),
        atr_kappa=float(atr_kappa),
    )
    scenarios = project_scenarios(df, event.index, params)
    realized = realized_forward(df, event.index, horizon)
    scores = score_scenarios(scenarios, realized)

    left, right = st.columns([2.2, 1])
    with left:
        fig = build_chart(df, event.index, scenarios, realized, symbol)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("### Scenario vs realized")
        if realized.empty:
            st.write("No realized bars after this event yet (edge of history).")
        else:
            winner = closest_label(scores)
            st.success(
                f"Closest path (lowest RMSE): **{winner}** "
                f"over {scores[0].n} trading days after the event."
            )
            st.dataframe(scores_to_frame(scores), hide_index=True, use_container_width=True)
            st.caption(
                "Lower RMSE / MAE / MAPE = closer path after the fact. "
                "This is retrospective path proximity, not predictive skill."
            )

        st.markdown("### At event")
        st.write(
            {
                "date": str(event.date.date()),
                "label": event.label,
                "close": round(event.price, 4),
                "horizon": horizon,
            }
        )

    with st.expander("How to read this"):
        st.markdown(
            """
1. Pick a symbol and history window (public daily data; may be delayed).
2. Choose an event rule (SMA cross, breakout, volume spike).
3. Scrub the timeline to an event date — the chart shows:
   - solid **history** up to the event
   - dashed **scenario projections** drawn as if at that moment
   - solid **realized** closes afterward for comparison
4. The sidebar metrics say which rule-based path was nearer the realized close.

This is a **replay / study** aid. It does not tell you what will happen next.
            """
        )


def build_chart(df, event_index, scenarios, realized, symbol: str) -> go.Figure:
    hist = df.iloc[: event_index + 1]
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=hist.index,
            y=hist["Close"],
            mode="lines",
            name="History (close)",
            line=dict(color="#111827", width=2),
        )
    )

    # Vertical marker at event
    event_date = hist.index[-1]
    event_price = float(hist["Close"].iloc[-1])
    fig.add_vline(x=event_date, line_width=1, line_dash="dot", line_color="#6b7280")
    fig.add_trace(
        go.Scatter(
            x=[event_date],
            y=[event_price],
            mode="markers",
            name="Event",
            marker=dict(size=10, color="#dc2626", symbol="diamond"),
        )
    )

    for key, path in scenarios.items():
        fig.add_trace(
            go.Scatter(
                x=path.index,
                y=path.values,
                mode="lines",
                name=f"Scenario: {SCENARIO_LABELS[key]}",
                line=dict(color=SCENARIO_COLORS[key], width=2, dash="dash"),
            )
        )

    if not realized.empty:
        # Connect event close → first realized for visual continuity
        rx = [event_date, *list(realized.index)]
        ry = [event_price, *list(realized.values)]
        fig.add_trace(
            go.Scatter(
                x=rx,
                y=ry,
                mode="lines",
                name="Realized (close)",
                line=dict(color="#059669", width=2.5),
            )
        )

    fig.update_layout(
        title=f"{symbol} — event projection vs realized",
        xaxis_title="Date",
        yaxis_title="Price",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
        margin=dict(l=40, r=20, t=60, b=40),
        height=560,
        template="plotly_white",
        hovermode="x unified",
    )
    return fig


def _price_only_chart(df, symbol: str) -> None:
    fig = go.Figure(
        go.Scatter(x=df.index, y=df["Close"], mode="lines", name="Close", line=dict(color="#111827"))
    )
    fig.update_layout(title=f"{symbol} close", height=420, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)


if __name__ == "__main__":
    main()

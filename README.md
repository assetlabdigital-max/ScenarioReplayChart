# ScenarioReplayChart

Local **replay / study** tool: pick a symbol → detect technical events → draw rule-based scenario projections from that moment → overlay what actually happened and compare path error.

This is **not** a TradingView clone, **not** investment advice, and **not** a “price prediction” product.  
See [`docs/DISCLAIMER.md`](docs/DISCLAIMER.md) and formulas in [`docs/SCENARIOS.md`](docs/SCENARIOS.md).

## Product structure

| Piece | Role |
| --- | --- |
| **App** (`app/`) | Main product — chart, scenarios, replay, metrics |
| **Extension** (`extension/`) | Companion launcher — grab ticker from Yahoo / TradingView → open the app |

Deep link example: `http://localhost:8501/?symbol=SPY&period=1y&event=sma_cross&horizon=20`  
Extension install: [`docs/EXTENSION.md`](docs/EXTENSION.md).

## Stack

- Python + **Streamlit** UI
- **Plotly** chart (light overlay — no drawing tools / social / full indicator suite)
- **yfinance** daily OHLCV (public; may be delayed — no real-time / ultra-low-latency claims)
- Rule-based scenarios only (trend / mean-reversion / ATR vol-expansion)
- Chrome / Edge **MV3** launcher extension (optional)

## Quick start (app)

```bash
cd ScenarioReplayChart
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env   # optional; Windows. On Unix: cp .env.example .env

streamlit run app/streamlit_app.py
```

Browser opens at `http://localhost:8501`. Default demo symbol is **SPY**.

## Quick start (extension launcher)

1. Keep the app running on `localhost:8501`
2. **Install from Chrome Web Store (public):**  
   https://chromewebstore.google.com/detail/fagmaakdcdjlkmpejbdmpadjobcancij  
   Or local: Extensions → Developer mode → **Load unpacked** → choose `extension/`
3. On a Yahoo quote or TradingView symbol page, click the icon → **Open replay**

| | |
| --- | --- |
| Chrome item ID | `fagmaakdcdjlkmpejbdmpadjobcancij` |
| Version | 0.1.0 (Public) |
| Upload ZIP (updates) | [`dist/STORE_SUBMIT_THIS.zip`](dist/STORE_SUBMIT_THIS.zip) |
| Submit checklist | [`docs/STORE_SUBMIT.md`](docs/STORE_SUBMIT.md) |
| Extension notes | [`docs/EXTENSION.md`](docs/EXTENSION.md) |

## What you get in the UI

1. Symbol + history period + projection horizon
2. Event trigger: SMA cross · N-day breakout · volume spike (tunable)
3. Timeline slider across detected events (replay)
4. Chart: history → dashed scenario lines → realized close
5. Metrics table: MAE / RMSE / MAPE per scenario; which path was closest after the fact

## Project layout

| Path | Role |
| --- | --- |
| `app/streamlit_app.py` | Local web UI |
| `extension/` | Browser launcher (MV3) |
| `src/data.py` | yfinance OHLCV |
| `src/events.py` | Event detection |
| `src/scenarios.py` | Projection rules |
| `src/metrics.py` | Scenario vs realized scores |
| `docs/SCENARIOS.md` | Transparent formulas |
| `docs/DISCLAIMER.md` | Fixed disclaimer |
| `docs/EXTENSION.md` | Extension install / positioning |
| `docs/HANDOFF.md` | Scope / YES-NO |

## Out of scope (MVP)

- Broker / autotrading integration
- Paid-site scraping
- “Guaranteed forecasts” or advisory marketing
- Full TradingView feature parity
- Extension as a standalone trading product (launcher only)

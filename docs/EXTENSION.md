# Browser extension (launcher)

**Product split**

| Piece | Role | Monetize as |
| --- | --- | --- |
| Local / web app (`app/streamlit_app.py`) | Full replay UI, scenarios, metrics | Main product |
| `extension/` (Chrome / Edge MV3) | Detect ticker → open app with deep link | Add-on / free companion |

The extension does **not** clone TradingView, place trades, or claim forecasts. It only launches ScenarioReplayChart with `?symbol=…`.

## Published (Chrome Web Store)

- **Live:** https://chromewebstore.google.com/detail/fagmaakdcdjlkmpejbdmpadjobcancij  
- Item ID: `fagmaakdcdjlkmpejbdmpadjobcancij`  
- Version: `0.1.0` · Visibility: Public  

Edge Add-ons: check Partner Center (may still be In review / Published separately).

## Chrome Web Store upload zip (updates)

**Submit order for new versions:** Chrome first → Edge after.  
Full checklist + paste text: [`docs/STORE_SUBMIT.md`](STORE_SUBMIT.md).

```text
dist/STORE_SUBMIT_THIS.zip
```

Full path on this machine:

```text
...\ScenarioReplayChart\dist\STORE_SUBMIT_THIS.zip
```

Versioned twin (same file):

```text
dist/ScenarioReplayChart-Launcher-0.1.0-chrome-web-store.zip
```

Details: [`dist/README.md`](../dist/README.md). Rebuild:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\pack_extension_store.ps1
```

## Install (unpacked, local)

Chrome “Load unpacked” needs the **`extension/` folder**, not the store zip.

1. Start the app: `streamlit run app/streamlit_app.py`
2. Chrome / Edge → `chrome://extensions` (or `edge://extensions`)
3. Enable **Developer mode**
4. **Load unpacked** → select this repo’s `extension/` folder
5. Pin the action icon

## Usage

- Open Yahoo Finance quote or TradingView symbol page → click the extension → **Open replay**
- Or type a ticker in the popup
- Or right-click selected text → **Replay in ScenarioReplayChart**
- Settings (gear / Options): base URL (default `http://localhost:8501`), period, event, horizon

## Deep link

```text
http://localhost:8501/?symbol=SPY&period=1y&event=sma_cross&horizon=20
```

## Store listing notes

- Position as **launcher / study companion**, not “AI stock picker”
- Keep financial disclaimers visible in store description and popup
- Prefer shipping the paid value in the **app**; keep the extension narrow (storage / contextMenus / activeTab only)

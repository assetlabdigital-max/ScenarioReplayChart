# Store submit guide — ScenarioReplayChart Launcher

**Chrome Web Store — published (Public)**  
https://chromewebstore.google.com/detail/fagmaakdcdjlkmpejbdmpadjobcancij  
Item ID: `fagmaakdcdjlkmpejbdmpadjobcancij` · Version `0.1.0`

**Order for future updates:**  
1) **Chrome Web Store** (this file §A)  
2) **Edge Add-ons** after Chrome package is ready (§B)

You click Login / Submit yourself. This doc is paste-ready copy + click order only.  
No app/chart feature work here — launcher package + listing only.

| Asset | Path |
| --- | --- |
| Upload ZIP | `dist/STORE_SUBMIT_THIS.zip` |
| Rebuild ZIP | `powershell -ExecutionPolicy Bypass -File scripts\pack_extension_store.ps1` |
| Images | `dist/store-assets/` |
| Privacy policy (public) | https://github.com/assetlabdigital-max/ScenarioReplayChart/blob/main/docs/PRIVACY_EXTENSION.md |
| Repo | https://github.com/assetlabdigital-max/ScenarioReplayChart |
| Chrome listing | https://chromewebstore.google.com/detail/fagmaakdcdjlkmpejbdmpadjobcancij |

---

# A) Chrome Web Store — updates (already published)

Live listing: https://chromewebstore.google.com/detail/fagmaakdcdjlkmpejbdmpadjobcancij

## A0. Preflight checklist (new version)

- [ ] Developer account active (**$5 / identity already done — do not re-pay**)
- [ ] ZIP rebuilt; zip **root** contains `manifest.json` (not nested in `extension/`)
- [ ] Bump `extension/manifest.json` `version` before upload
- [ ] Local smoke: Load unpacked `extension/` → Yahoo `SPY` → Open replay
- [ ] Category **Productivity** / Tools; no prediction / profit / TV-clone marketing

## A1. Dashboard click order

1. Open [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole)
2. **New item** (or existing draft) → **Upload** → choose  
   `dist/STORE_SUBMIT_THIS.zip`
3. After package accepts → open the item → fill tabs roughly in this order:
   - **Store listing**
   - **Privacy practices** (required)
   - **Distribution** (visibility / countries)
4. Review warnings → **Submit for review** (you click Submit)

## A2. Store listing (Chrome) — paste

### Name
From package (do not fight the form):

```text
ScenarioReplayChart Launcher
```

### Summary / short description (≤ 132 characters)

```text
Open tickers in ScenarioReplayChart for event-time scenario replay. Study only, not investment advice.
```

### Detailed description

```text
ScenarioReplayChart Launcher helps you open a stock ticker in your ScenarioReplayChart replay app in one click.

It is for students, educators, researchers, and self-directed market study. It connects quote pages such as Yahoo Finance and TradingView with your ScenarioReplayChart environment. It does not place trades, connect to a broker, scrape paid websites, or provide investment advice or price forecasts.

What it does:
- Detects a ticker on Yahoo Finance or TradingView quote and symbol pages
- Lets you type a symbol in the popup, or use the right-click menu on selected text
- Opens your configured ScenarioReplayChart app with deep-link parameters such as symbol, period, event, and horizon
- Saves launcher preferences in browser extension storage so your base address and defaults can persist

What it does not do:
- Does not trade or offer brokerage features
- Does not load remote code
- Does not collect personal data to a developer server
- Does not clone TradingView or promise market predictions

ScenarioReplayChart is a local study tool that compares rule-based scenario projections drawn at technical event times with the realized price path afterward. This extension is only the companion launcher.

Keep ScenarioReplayChart running at the base address you set in Settings (often a local app). For educational and retrospective study only.
```

### Category
**Productivity**

### Language
English (United States) — add more locales later if needed

### Official URL (optional but useful)

```text
https://github.com/assetlabdigital-max/ScenarioReplayChart
```

### Support URL / email
Use your support email (same as other listings).  
Homepage OK: repo URL above.

### Privacy policy URL *

```text
https://github.com/assetlabdigital-max/ScenarioReplayChart/blob/main/docs/PRIVACY_EXTENSION.md
```

## A3. Screenshots & graphics (Chrome)

Chrome needs **at least one** screenshot (1280×800 or 640×400). Promo tiles help discovery.

| Upload | File in `dist/store-assets/` | Size |
| --- | --- | --- |
| Screenshot 1 (required) | `screenshot-1-1280x800.png` | 1280×800 |
| Screenshot 2 (recommended) | `screenshot-2-1280x800.png` | 1280×800 |
| Store icon | use package 128px, or `logo-300.png` if the form asks for a larger logo | 128 / 300 |
| Small promo (optional) | `promo-small-440x280.png` | 440×280 |
| Marquee / large (optional) | `promo-large-1400x560.png` | 1400×560 |

YouTube: leave blank unless you have a real demo.

## A4. Privacy practices / data safety (Chrome) — paste

### Single purpose

```text
This extension has one purpose: launch the user’s ScenarioReplayChart replay app with a stock ticker. It detects a symbol from the current Yahoo Finance or TradingView page (or from selected text / manual entry), then opens the configured app URL with that symbol. It does not trade, scrape paid sites, show ads, or provide investment advice.
```

### Remote code
**No**

```text
All JavaScript is bundled inside the extension package (popup, options, background service worker, and content scripts). The extension does not load external scripts, remote modules, or evaluate remote code via eval.
```

### Data collection
Select that you **do not** collect / sell user data to your servers.  
If asked what is stored locally:

```text
The extension does not collect user data to a developer-operated server. It only stores launcher preferences (base URL, period, event, horizon) in the browser’s extension storage. Ticker detection happens locally in the browser.
```

### Permission justifications

**storage**

```text
Used only to save the user’s launcher settings: app base URL, default period, event type, and horizon. Settings are stored in the browser’s extension storage so they persist between sessions. No other personal data is stored.
```

**contextMenus**

```text
Used to add right-click menu items so the user can open ScenarioReplayChart with the selected ticker text, or with the ticker detected on a Yahoo Finance / TradingView page. This is part of the single launcher purpose.
```

**activeTab**

```text
Used when the user clicks the extension action so we can read the active tab’s URL (and, when the content script is present, the detected ticker) to pre-fill the symbol before opening the replay app. Access is limited to the user-initiated action.
```

**Host permissions** (`finance.yahoo.com`, `tradingview.com`, `localhost`)

```text
https://finance.yahoo.com/* and https://www.tradingview.com/* — required for a content script that detects the ticker symbol on quote/symbol pages so the popup and context menu can pre-fill it. http://localhost/* — required to open the user’s locally running ScenarioReplayChart app with deep-link query parameters. We do not access unrelated sites.
```

## A5. Distribution

- Visibility: **Public** (or Unlisted if you want a quiet first ship)
- Countries: all, unless you restrict
- Pricing: Free (launcher companion; paid value stays in the app)

## A6. Cert / reviewer notes (Chrome “Notes from reviewer” if present)

Same content as Edge notes is fine (under ~2000 chars). Short version:

```text
PURPOSE: Companion launcher. Detects/enters a ticker and opens ScenarioReplayChart via deep link. Not trading, not brokerage, not investment advice.

TEST ACCOUNTS: None.

DEPENDENCY: Full test needs ScenarioReplayChart app (default http://localhost:8501). If not running, opened tab may fail to load — expected.
Repo: https://github.com/assetlabdigital-max/ScenarioReplayChart

RUN APP: clone repo → venv → pip install -r requirements.txt → streamlit run app/streamlit_app.py

TEST: Options base URL localhost:8501 → open Yahoo quote/SPY → extension Open replay → confirm deep-link tab. Optional: TradingView, right-click selection, manual symbol.

PERMISSIONS: storage=settings; contextMenus=launch; activeTab=symbol on click; hosts=Yahoo/TradingView + localhost.
NO REMOTE CODE.
```

## A7. Chrome done when…

- [ ] Package uploaded without errors  
- [ ] Listing + Privacy practices filled  
- [ ] Screenshot(s) uploaded  
- [ ] You clicked **Submit for review** (or draft fully ready to submit)  

→ Then go to **§B Edge**.

---

# B) Edge Add-ons — only after Chrome (§A)

Partner Center registration fee: **$0**.  
Reuse the same ZIP, same privacy URL, same images.  
Align wording with Chrome; Edge Description must stay **URL-free** (no `http`, no `localhost` in customer Description).

## B1. Partner Center click order

1. [Partner Center — Edge Add-ons](https://partner.microsoft.com/dashboard/microsoftedge)
2. Create / open product → upload `dist/STORE_SUBMIT_THIS.zip`
3. **Properties** → Category **Productivity**; Website = repo; Support = email; Mature = unchecked
4. **Privacy** → paste from [`docs/EDGE_STORE_PRIVACY.md`](EDGE_STORE_PRIVACY.md) (or §B2 below)
5. **Store listings** → English (US): Description from §B3 (no URLs); upload images from `dist/store-assets/`
6. **Submit / Publish** → Notes for certification from §B4  
7. You click Submit

## B2. Privacy form (Edge) — paste

Use [`docs/EDGE_STORE_PRIVACY.md`](EDGE_STORE_PRIVACY.md). Privacy policy URL:

```text
https://github.com/assetlabdigital-max/ScenarioReplayChart/blob/main/docs/PRIVACY_EXTENSION.md
```

Remote code: **No**. Data categories: **none**. Certify all three boxes.

## B3. Edge Description (no URLs; ≥ 250 characters)

```text
ScenarioReplayChart Launcher helps you open a stock ticker in your ScenarioReplayChart replay app in one click.

It is for students, educators, researchers, and self-directed market study. It connects quote pages such as Yahoo Finance and TradingView with your local ScenarioReplayChart environment. It does not place trades, connect to a broker, scrape paid websites, or provide investment advice or price forecasts.

What it does:
- Detects a ticker on Yahoo Finance or TradingView quote and symbol pages
- Lets you type a symbol in the popup, or use the right-click menu on selected text
- Opens your configured ScenarioReplayChart app with deep-link parameters such as symbol, period, event, and horizon
- Saves launcher preferences in browser extension storage so your base address and defaults can persist

What it does not do:
- Does not trade or offer brokerage features
- Does not load remote code
- Does not collect personal data to a developer server

ScenarioReplayChart is a local study tool that compares rule-based scenario projections drawn at technical event times with the realized price path afterward. This extension is only the companion launcher.

Keep ScenarioReplayChart running at the base address you set in Settings. For educational and retrospective study only.
```

Do **not** paste `http://localhost:8501` into Edge Description (URL checker). Put localhost only in **Notes for certification**.

Search terms / images / notes: see [`dist/store-assets/LISTING_EN_US.md`](../dist/store-assets/LISTING_EN_US.md).

## B4. Notes for certification (Edge, &lt; 2000 chars)

```text
PURPOSE: Companion launcher. Detects/enters a ticker and opens ScenarioReplayChart via deep link. Not trading, not brokerage, not investment advice.

TEST ACCOUNTS: None. No login, API keys, or social accounts.

DEPENDENCY: Fully testing requires the local ScenarioReplayChart app (default http://localhost:8501). If it is not running, the opened tab may fail to load; that is expected.
Repo: https://github.com/assetlabdigital-max/ScenarioReplayChart
Privacy: https://github.com/assetlabdigital-max/ScenarioReplayChart/blob/main/docs/PRIVACY_EXTENSION.md

RUN APP (Windows):
1) Clone repo
2) python -m venv .venv
3) .venv\Scripts\activate
4) pip install -r requirements.txt
5) streamlit run app/streamlit_app.py
6) Open http://localhost:8501

TEST EXTENSION:
1) Install package
2) Options: Base URL http://localhost:8501
3) Open https://finance.yahoo.com/quote/SPY
4) Click extension icon; symbol should prefill; click Open replay
5) Confirm new tab opens with symbol/period/event/horizon params
6) Optional: TradingView symbol page detection
7) Optional: select AAPL text, right-click Replay in ScenarioReplayChart
8) Optional: type a symbol manually in popup

WITHOUT APP: Popup/settings still work; replay tab opens but page may not load until app runs.

PERMISSIONS: storage=settings; contextMenus=right-click launch; activeTab=read symbol on user click; hosts=Yahoo/TradingView detection + localhost app open.

NO REMOTE CODE. All JS is packaged. Contact via listing support email.
```

---

## Related files

- [`docs/EXTENSION.md`](EXTENSION.md) — product split + ZIP path  
- [`docs/DISCLAIMER.md`](DISCLAIMER.md) — study-only positioning  
- [`docs/PRIVACY_EXTENSION.md`](PRIVACY_EXTENSION.md) — public policy text  
- [`docs/EDGE_STORE_PRIVACY.md`](EDGE_STORE_PRIVACY.md) — Edge Privacy tab  
- [`dist/store-assets/LISTING_EN_US.md`](../dist/store-assets/LISTING_EN_US.md) — Edge listing extras  

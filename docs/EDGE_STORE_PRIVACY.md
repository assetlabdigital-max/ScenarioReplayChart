# Edge Add-ons — Privacy form (paste-ready)

**Do Edge only after Chrome Web Store package/listing is ready or submitted.**  
Chrome-first checklist: [`docs/STORE_SUBMIT.md`](STORE_SUBMIT.md) §A then §B.

Use these answers for the Microsoft Edge Add-ons **Privacy** step.  
Privacy policy URL (public):

```text
https://github.com/assetlabdigital-max/ScenarioReplayChart/blob/main/docs/PRIVACY_EXTENSION.md
```

---

## Single purpose description *

```text
This extension has one purpose: launch the user’s ScenarioReplayChart replay app with a stock ticker. It detects a symbol from the current Yahoo Finance or TradingView page (or from selected text / manual entry), then opens the configured app URL (default http://localhost:8501) with that symbol. It does not trade, scrape paid sites, show ads, or provide investment advice.
```

---

## Permission justifications

### storage justification *

```text
Used only to save the user’s launcher settings: app base URL, default period, event type, and horizon. Settings are stored in the browser’s extension storage so they persist between sessions. No other personal data is stored.
```

### contextMenus justification *

```text
Used to add right-click menu items so the user can open ScenarioReplayChart with the selected ticker text, or with the ticker detected on a Yahoo Finance / TradingView page. This is part of the single launcher purpose.
```

### activeTab justification *

```text
Used when the user clicks the extension action so we can read the active tab’s URL (and, when the content script is present, the detected ticker) to pre-fill the symbol before opening the replay app. Access is limited to the user-initiated action.
```

### Host permission justification *

```text
https://finance.yahoo.com/* and https://www.tradingview.com/* — required for a content script that detects the ticker symbol on quote/symbol pages so the popup and context menu can pre-fill it. http://localhost/* — required to open the user’s locally running ScenarioReplayChart app (default http://localhost:8501) with deep-link query parameters. We do not access unrelated sites.
```

---

## Are you using remote code? *

**No**

### Justification (if the form still asks when No)

```text
All JavaScript is bundled inside the extension package (popup, options, background service worker, and content scripts). The extension does not load external scripts, remote modules, or evaluate remote code via eval.
```

If the form only needs Yes/No, select **No** and leave justification blank if allowed.

---

## Data usage — What user data do you plan to collect…?

Select **none** of the personal-data categories (no PII, health, financial account data, auth secrets, communications, location, web history sold to you, etc.), **unless** the form has an explicit “None” option — choose that.

Clarification for reviewers (if there is a free-text / “other” box):

```text
The extension does not collect user data to a developer-operated server. It only stores launcher preferences (base URL, period, event, horizon) in the browser’s extension storage. Ticker detection happens locally in the browser.
```

### Privacy policy URL

Host `docs/PRIVACY_EXTENSION.md` somewhere public, then paste that HTTPS URL.

Examples (after you publish the file):

```text
https://YOUR_GITHUB_USER.github.io/ScenarioReplayChart/PRIVACY_EXTENSION.html
```

or a raw/docs site URL you control.

Until you have a public URL, create a simple GitHub Pages / Notion / Google Doc (Anyone with link) page containing the same text as `docs/PRIVACY_EXTENSION.md`, then paste that link here.

Even when you claim “no server collection,” Edge often still wants a policy URL — provide one.

---

## I certify that the following disclosures are true *

Check **all three** certification boxes (required). Only do this if the statements match your listing and this policy (they do for the current launcher).

# Privacy Policy — ScenarioReplayChart Launcher

**Last updated:** 2026-07-25

This privacy policy applies to the **ScenarioReplayChart Launcher** browser extension (Chrome Web Store and Microsoft Edge Add-ons / Chromium).

## Summary

The extension is a **launcher** that helps you open a ticker symbol in your own ScenarioReplayChart app (typically running locally). It is **not** investment advice and does **not** place trades.

We do **not** operate a backend that collects, sells, or monetizes your browsing or financial data through this extension.

## Data we store

The extension may store the following **settings in your browser** via the browser’s extension storage (`storage.sync` / local sync provided by the browser):

- App base URL (default: `http://localhost:8501`)
- Default chart period, event trigger type, and projection horizon

These settings stay in your browser profile (and may sync across your signed-in browser profiles if you enable browser sync). **We do not receive a copy of this data on our servers** through the extension.

## Data we do not collect

The extension does **not** intentionally collect or transmit:

- Name, email, or account credentials
- Payment or brokerage information
- Precise location
- Browsing history to our servers
- Page contents to our servers
- Analytics, advertising IDs, or tracking pixels

When you use “Open replay”, the extension opens a URL you configured (for example your local app) with query parameters such as `symbol`, `period`, `event`, and `horizon`. That request goes to **the host you configured**, not to a ScenarioReplayChart analytics service inside the extension package.

## Host access

On Yahoo Finance and TradingView pages, a content script may read the page URL (and limited on-page cues) **only to detect a ticker symbol** so the launcher can pre-fill it. This detection runs in your browser and is not uploaded by the extension to our servers.

## Remote code

The extension does **not** load remote JavaScript or Wasm. All executable code ships inside the extension package.

## Contact

For privacy questions about this extension, contact the publisher using the support email listed on the Chrome Web Store or Edge Add-ons listing page.

## Changes

We may update this policy when the extension’s data practices change. The “Last updated” date at the top will be revised accordingly.

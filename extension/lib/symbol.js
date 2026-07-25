/** Shared ticker helpers for content script + popup. */

const TICKER_RE = /^[A-Z][A-Z0-9.\-]{0,9}$/;

function normalizeTicker(raw) {
  if (!raw) return null;
  let s = String(raw).trim().toUpperCase();
  // TradingView: NASDAQ-AAPL / NYSE-BRK.B
  if (s.includes("-") && !s.includes(".")) {
    const parts = s.split("-");
    s = parts[parts.length - 1];
  }
  s = s.replace(/^\$/, "");
  if (!TICKER_RE.test(s)) return null;
  // Filter obvious non-tickers
  const block = new Set([
    "HTTP",
    "HTTPS",
    "WWW",
    "HTML",
    "NULL",
    "TRUE",
    "FALSE",
    "AND",
    "THE",
    "FOR",
    "USD",
  ]);
  if (block.has(s)) return null;
  return s;
}

function detectFromUrl(href) {
  try {
    const u = new URL(href);
    const host = u.hostname.replace(/^www\./, "");

    // Yahoo: /quote/AAPL or /quote/AAPL/...
    if (host === "finance.yahoo.com") {
      const m = u.pathname.match(/\/quote\/([^/?#]+)/i);
      if (m) return normalizeTicker(decodeURIComponent(m[1]));
    }

    // TradingView: /symbols/NASDAQ-AAPL/ or /symbols/AAPL/
    if (host === "tradingview.com") {
      const m = u.pathname.match(/\/symbols\/([^/?#]+)/i);
      if (m) return normalizeTicker(decodeURIComponent(m[1]));
    }
  } catch (_) {
    /* ignore */
  }
  return null;
}

function detectFromSelection(text) {
  if (!text) return null;
  const token = text.trim().split(/\s+/)[0];
  return normalizeTicker(token);
}

// Expose for both service worker importScripts-less and content/popup globals
if (typeof globalThis !== "undefined") {
  globalThis.SRCSymbol = {
    normalizeTicker,
    detectFromUrl,
    detectFromSelection,
  };
}

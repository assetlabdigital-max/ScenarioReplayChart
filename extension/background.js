/** Context menu launcher → local ScenarioReplayChart app. */

const DEFAULTS = {
  baseUrl: "http://localhost:8501",
  period: "1y",
  event: "sma_cross",
  horizon: "20",
};

async function getSettings() {
  const stored = await chrome.storage.sync.get(DEFAULTS);
  return { ...DEFAULTS, ...stored };
}

function buildReplayUrl(settings, symbol) {
  const base = (settings.baseUrl || DEFAULTS.baseUrl).replace(/\/$/, "");
  const u = new URL(base + "/");
  u.searchParams.set("symbol", symbol);
  u.searchParams.set("period", settings.period || DEFAULTS.period);
  u.searchParams.set("event", settings.event || DEFAULTS.event);
  u.searchParams.set("horizon", String(settings.horizon || DEFAULTS.horizon));
  return u.toString();
}

async function openReplay(symbol) {
  const settings = await getSettings();
  const url = buildReplayUrl(settings, symbol);
  await chrome.tabs.create({ url });
}

chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.removeAll(() => {
    chrome.contextMenus.create({
      id: "src-open-selection",
      title: "Replay in ScenarioReplayChart: “%s”",
      contexts: ["selection"],
    });
    chrome.contextMenus.create({
      id: "src-open-page",
      title: "Replay this page ticker in ScenarioReplayChart",
      contexts: ["page"],
      documentUrlPatterns: [
        "https://finance.yahoo.com/*",
        "https://www.tradingview.com/*",
      ],
    });
  });
});

chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  if (info.menuItemId === "src-open-selection") {
    const raw = (info.selectionText || "").trim().split(/\s+/)[0];
    const symbol = normalizeQuick(raw);
    if (!symbol) return;
    await openReplay(symbol);
    return;
  }
  if (info.menuItemId === "src-open-page" && tab?.id != null) {
    try {
      const res = await chrome.tabs.sendMessage(tab.id, { type: "GET_PAGE_SYMBOL" });
      if (res?.symbol) await openReplay(res.symbol);
    } catch (_) {
      // content script may not be injected yet
      const fromUrl = detectUrlQuick(tab.url || "");
      if (fromUrl) await openReplay(fromUrl);
    }
  }
});

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  if (msg?.type === "OPEN_REPLAY" && msg.symbol) {
    openReplay(String(msg.symbol).toUpperCase()).then(() => sendResponse({ ok: true }));
    return true;
  }
  if (msg?.type === "GET_SETTINGS") {
    getSettings().then((s) => sendResponse(s));
    return true;
  }
  return false;
});

function normalizeQuick(raw) {
  if (!raw) return null;
  let s = String(raw).trim().toUpperCase().replace(/^\$/, "");
  if (s.includes("-") && !s.includes(".")) {
    const parts = s.split("-");
    s = parts[parts.length - 1];
  }
  return /^[A-Z][A-Z0-9.\-]{0,9}$/.test(s) ? s : null;
}

function detectUrlQuick(href) {
  try {
    const u = new URL(href);
    const host = u.hostname.replace(/^www\./, "");
    if (host === "finance.yahoo.com") {
      const m = u.pathname.match(/\/quote\/([^/?#]+)/i);
      if (m) return normalizeQuick(decodeURIComponent(m[1]));
    }
    if (host === "tradingview.com") {
      const m = u.pathname.match(/\/symbols\/([^/?#]+)/i);
      if (m) return normalizeQuick(decodeURIComponent(m[1]));
    }
  } catch (_) {
    /* ignore */
  }
  return null;
}

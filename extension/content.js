/** Detect page ticker and answer popup/background messages. */

function pageSymbol() {
  const fromUrl = globalThis.SRCSymbol.detectFromUrl(location.href);
  if (fromUrl) return fromUrl;

  // Yahoo quote header fallback
  const yahooTitle = document.querySelector(
    'h1[data-testid="quote-hdr"] , #quote-header-info h1'
  );
  if (yahooTitle) {
    const m = yahooTitle.textContent.match(/\(([A-Z0-9.\-]{1,10})\)/);
    if (m) {
      const t = globalThis.SRCSymbol.normalizeTicker(m[1]);
      if (t) return t;
    }
  }

  const sel = globalThis.SRCSymbol.detectFromSelection(
    window.getSelection()?.toString() || ""
  );
  return sel;
}

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  if (msg?.type === "GET_PAGE_SYMBOL") {
    sendResponse({ symbol: pageSymbol() || null, url: location.href });
    return true;
  }
  return false;
});

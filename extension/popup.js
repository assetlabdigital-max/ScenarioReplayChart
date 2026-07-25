async function detectActiveTabSymbol() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab?.id) return { symbol: null, source: null };

  const fromUrl = globalThis.SRCSymbol.detectFromUrl(tab.url || "");
  if (fromUrl) return { symbol: fromUrl, source: "url" };

  try {
    const res = await chrome.tabs.sendMessage(tab.id, { type: "GET_PAGE_SYMBOL" });
    if (res?.symbol) return { symbol: res.symbol, source: "page" };
  } catch (_) {
    /* no content script on this tab */
  }
  return { symbol: null, source: null };
}

async function init() {
  const input = document.getElementById("symbol");
  const hint = document.getElementById("hint");
  const openBtn = document.getElementById("open");
  const optionsBtn = document.getElementById("options");

  const detected = await detectActiveTabSymbol();
  if (detected.symbol) {
    input.value = detected.symbol;
    hint.textContent = `Detected from ${detected.source}: ${detected.symbol}`;
  } else {
    hint.textContent = "Type a ticker, or open Yahoo / TradingView quote page.";
  }

  openBtn.addEventListener("click", async () => {
    const symbol = globalThis.SRCSymbol.normalizeTicker(input.value);
    if (!symbol) {
      hint.textContent = "Enter a valid ticker (e.g. SPY, AAPL).";
      input.focus();
      return;
    }
    hint.textContent = "Opening local app…";
    chrome.runtime.sendMessage({ type: "OPEN_REPLAY", symbol }, () => {
      window.close();
    });
  });

  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter") openBtn.click();
  });

  optionsBtn.addEventListener("click", () => {
    chrome.runtime.openOptionsPage();
  });
}

init();

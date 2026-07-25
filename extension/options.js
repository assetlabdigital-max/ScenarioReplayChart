const DEFAULTS = {
  baseUrl: "http://localhost:8501",
  period: "1y",
  event: "sma_cross",
  horizon: "20",
};

async function load() {
  const s = await chrome.storage.sync.get(DEFAULTS);
  document.getElementById("baseUrl").value = s.baseUrl;
  document.getElementById("period").value = s.period;
  document.getElementById("event").value = s.event;
  document.getElementById("horizon").value = s.horizon;
}

async function save() {
  const baseUrl = document.getElementById("baseUrl").value.trim() || DEFAULTS.baseUrl;
  const period = document.getElementById("period").value;
  const event = document.getElementById("event").value;
  let horizon = String(document.getElementById("horizon").value || DEFAULTS.horizon);
  const n = Number(horizon);
  if (!Number.isFinite(n) || n < 5 || n > 60) horizon = DEFAULTS.horizon;

  await chrome.storage.sync.set({ baseUrl, period, event, horizon });
  document.getElementById("status").textContent = "Saved.";
}

document.getElementById("save").addEventListener("click", save);
load();

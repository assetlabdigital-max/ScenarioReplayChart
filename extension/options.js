const DEFAULTS = {
  baseUrl: "https://assetlabdigital-max.github.io/ScenarioReplayChart/demo/",
  period: "1y",
  event: "sma_cross",
  horizon: "20",
};

async function refreshPlan() {
  const plan = await SRCPlan.srcGetPlan();
  document.getElementById("planLine").textContent = plan.pro
    ? `Plan: Pro · ${plan.priceLabel}`
    : `Plan: Free · ${plan.freeLaunchesPerDay} launches/day`;
  const buy = document.getElementById("buy");
  if (plan.purchaseUrl && !plan.pro) {
    buy.hidden = false;
    buy.href = plan.purchaseUrl;
    buy.textContent = `Buy Pro · ${plan.priceLabel}`;
  } else {
    buy.hidden = true;
  }
  document.getElementById("presetWrap").hidden = !plan.pro;
  document.getElementById("baseHint").textContent = plan.pro
    ? "Pro: any http(s) ScenarioReplayChart app URL."
    : "Free: localhost OR official public demo. Use “Use public demo” for store-style testing.";
  if (plan.pro) await loadPresets();
  return plan;
}

async function load() {
  const s = await chrome.storage.sync.get(DEFAULTS);
  document.getElementById("baseUrl").value = s.baseUrl;
  document.getElementById("period").value = s.period;
  document.getElementById("event").value = s.event;
  document.getElementById("horizon").value = s.horizon;

  const lic = await chrome.storage.local.get(SRC_PLAN.licenseStorageKey);
  document.getElementById("license").value = lic[SRC_PLAN.licenseStorageKey] || "";
  await refreshPlan();
}

async function save() {
  const plan = await SRCPlan.srcGetPlan();
  let baseUrl = document.getElementById("baseUrl").value.trim() || DEFAULTS.baseUrl;
  if (!SRCPlan.isAllowedBaseUrl(baseUrl, plan.pro)) {
    document.getElementById("status").textContent =
      "Free allows localhost or the official public demo URL. Pro unlocks any https app host.";
    return;
  }
  const period = document.getElementById("period").value;
  const event = document.getElementById("event").value;
  let horizon = String(document.getElementById("horizon").value || DEFAULTS.horizon);
  const n = Number(horizon);
  if (!Number.isFinite(n) || n < 5 || n > 60) horizon = DEFAULTS.horizon;

  await chrome.storage.sync.set({ baseUrl, period, event, horizon });
  document.getElementById("status").textContent = "Saved.";
}

async function activate() {
  const status = document.getElementById("licenseStatus");
  status.classList.remove("err");
  const raw = document.getElementById("license").value;
  const v = await SRCPlan.srcSetLicense(raw);
  if (!v.ok) {
    status.classList.add("err");
    status.textContent = v.error || "Invalid key.";
    return;
  }
  document.getElementById("license").value = v.key;
  status.textContent = "Pro activated (offline key).";
  await refreshPlan();
}

async function clearLicense() {
  await SRCPlan.srcClearLicense();
  document.getElementById("license").value = "";
  document.getElementById("licenseStatus").textContent = "License cleared. Back to Free.";
  await refreshPlan();
}

async function loadPresets() {
  const list = await SRCPlan.srcGetPresets();
  const sel = document.getElementById("presetPick");
  sel.innerHTML =
    '<option value="">Load preset…</option>' +
    list
      .map(
        (p, i) =>
          `<option value="${i}">${p.name} (${p.period}/${p.event}/${p.horizon})</option>`
      )
      .join("");
  sel.onchange = async () => {
    if (sel.value === "") return;
    const p = list[Number(sel.value)];
    if (!p) return;
    document.getElementById("baseUrl").value = p.baseUrl;
    document.getElementById("period").value = p.period;
    document.getElementById("event").value = p.event;
    document.getElementById("horizon").value = p.horizon;
    document.getElementById("status").textContent = `Loaded preset “${p.name}”. Click Save defaults to keep.`;
  };
}

async function savePreset() {
  const status = document.getElementById("status");
  const r = await SRCPlan.srcSavePreset({
    name: document.getElementById("presetName").value,
    baseUrl: document.getElementById("baseUrl").value,
    period: document.getElementById("period").value,
    event: document.getElementById("event").value,
    horizon: document.getElementById("horizon").value,
  });
  if (!r.ok) {
    status.textContent = r.error || "Could not save preset.";
    return;
  }
  status.textContent = "Preset saved.";
  document.getElementById("presetName").value = "";
  await loadPresets();
}

document.getElementById("save").addEventListener("click", save);
document.getElementById("activate").addEventListener("click", activate);
document.getElementById("clearLicense").addEventListener("click", clearLicense);
document.getElementById("savePreset").addEventListener("click", savePreset);
document.getElementById("useDemo").addEventListener("click", () => {
  document.getElementById("baseUrl").value = SRCPlan.PUBLIC_DEMO_BASE_URL;
  document.getElementById("status").textContent =
    "Public demo URL filled. Click Save defaults, then Open replay from the popup.";
});
load();

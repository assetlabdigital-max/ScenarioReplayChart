/**
 * Free vs Pro (lifetime license). Offline key check — no server.
 * Format: SRC1-XXXXXXXX-CCCC
 */
(function (global) {
  const SRC_PLAN = {
    productName: "ScenarioReplayChart",
    /** Set after Lemon Squeezy / Stripe Checkout is live (not Gumroad). */
    purchaseUrl: "https://buy.stripe.com/dRmcN54DVbLebzJ6gy8bS00",
    priceLabel: "$29 lifetime",
    freeLaunchesPerDay: 5,
    historyLimit: 30,
    freeHistoryLimit: 0,
    licenseStorageKey: "srcProLicense",
    usageStorageKey: "srcUsage",
    historyStorageKey: "srcSymbolHistory",
    presetsStorageKey: "srcPresets",
  };

  /** uint32 djb2-xor — must match scripts/gen-src-license.ps1 / gen_src_license.py */
  function srcChecksum(body) {
    let h = 5381 >>> 0;
    for (let i = 0; i < body.length; i++) {
      h = Math.imul(h, 33) ^ body.charCodeAt(i);
      h = h >>> 0;
    }
    return h.toString(36).toUpperCase().padStart(4, "0").slice(-4);
  }

  function srcNormalizeLicense(raw) {
    return String(raw || "")
      .trim()
      .toUpperCase()
      .replace(/\s+/g, "");
  }

  function srcValidateLicense(raw) {
    const key = srcNormalizeLicense(raw);
    const m = /^SRC1-([A-Z0-9]{8})-([A-Z0-9]{4})$/.exec(key);
    if (!m) {
      return {
        ok: false,
        error: "Invalid license format. Expected SRC1-XXXXXXXX-XXXX",
      };
    }
    const body = m[1];
    const check = m[2];
    if (srcChecksum(body) !== check) {
      return { ok: false, error: "Invalid license key." };
    }
    return { ok: true, key: "SRC1-" + body + "-" + check };
  }

  function srcIssueLicense(bodySeed) {
    const body = String(bodySeed || "")
      .toUpperCase()
      .replace(/[^A-Z0-9]/g, "")
      .slice(0, 8)
      .padEnd(8, "0");
    return "SRC1-" + body + "-" + srcChecksum(body);
  }

  function todayKey() {
    return new Date().toISOString().slice(0, 10);
  }

  function isLocalBaseUrl(url) {
    try {
      const u = new URL(url);
      return (
        u.hostname === "localhost" ||
        u.hostname === "127.0.0.1" ||
        u.hostname === "[::1]"
      );
    } catch (_) {
      return false;
    }
  }

  /** Free may use localhost OR the official public demo host (store review / trial). */
  function isAllowedBaseUrl(url, pro) {
    if (pro) return true;
    if (isLocalBaseUrl(url)) return true;
    try {
      const u = new URL(url);
      if (u.protocol !== "https:") return false;
      if (u.hostname === "assetlabdigital-max.github.io") return true;
    } catch (_) {
      return false;
    }
    return false;
  }

  const PUBLIC_DEMO_BASE_URL =
    "https://assetlabdigital-max.github.io/ScenarioReplayChart/demo/";

  async function srcIsPro() {
    const data = await chrome.storage.local.get(SRC_PLAN.licenseStorageKey);
    const stored = data[SRC_PLAN.licenseStorageKey];
    if (!stored) return false;
    return srcValidateLicense(stored).ok;
  }

  async function srcSetLicense(raw) {
    const v = srcValidateLicense(raw);
    if (!v.ok) return v;
    await chrome.storage.local.set({ [SRC_PLAN.licenseStorageKey]: v.key });
    return v;
  }

  async function srcClearLicense() {
    await chrome.storage.local.remove(SRC_PLAN.licenseStorageKey);
  }

  async function srcGetUsage() {
    const data = await chrome.storage.local.get(SRC_PLAN.usageStorageKey);
    const u = data[SRC_PLAN.usageStorageKey] || {};
    const day = todayKey();
    if (u.day !== day) return { day, launches: 0 };
    return { day, launches: Number(u.launches) || 0 };
  }

  async function srcRecordLaunch() {
    const usage = await srcGetUsage();
    const next = { day: todayKey(), launches: usage.launches + 1 };
    await chrome.storage.local.set({ [SRC_PLAN.usageStorageKey]: next });
    return next;
  }

  /**
   * @returns {{ ok: true, pro: boolean, remaining: number } | { ok: false, pro: false, remaining: number, error: string }}
   */
  async function srcCanLaunch() {
    const pro = await srcIsPro();
    if (pro) return { ok: true, pro: true, remaining: Infinity };
    const usage = await srcGetUsage();
    const limit = SRC_PLAN.freeLaunchesPerDay;
    const remaining = Math.max(0, limit - usage.launches);
    if (remaining <= 0) {
      return {
        ok: false,
        pro: false,
        remaining: 0,
        error: `Free plan: ${limit} launches per day. Upgrade to Pro for unlimited.`,
      };
    }
    return { ok: true, pro: false, remaining };
  }

  async function srcPushHistory(symbol) {
    const pro = await srcIsPro();
    if (!pro || !symbol) return;
    const data = await chrome.storage.local.get(SRC_PLAN.historyStorageKey);
    const list = Array.isArray(data[SRC_PLAN.historyStorageKey])
      ? data[SRC_PLAN.historyStorageKey]
      : [];
    const next = [symbol, ...list.filter((s) => s !== symbol)].slice(
      0,
      SRC_PLAN.historyLimit
    );
    await chrome.storage.local.set({ [SRC_PLAN.historyStorageKey]: next });
  }

  async function srcGetHistory() {
    const pro = await srcIsPro();
    if (!pro) return [];
    const data = await chrome.storage.local.get(SRC_PLAN.historyStorageKey);
    return Array.isArray(data[SRC_PLAN.historyStorageKey])
      ? data[SRC_PLAN.historyStorageKey]
      : [];
  }

  async function srcGetPresets() {
    const pro = await srcIsPro();
    if (!pro) return [];
    const data = await chrome.storage.local.get(SRC_PLAN.presetsStorageKey);
    return Array.isArray(data[SRC_PLAN.presetsStorageKey])
      ? data[SRC_PLAN.presetsStorageKey]
      : [];
  }

  async function srcSavePreset(preset) {
    const pro = await srcIsPro();
    if (!pro) return { ok: false, error: "Presets are a Pro feature." };
    const name = String(preset?.name || "").trim().slice(0, 40);
    if (!name) return { ok: false, error: "Preset name required." };
    const entry = {
      name,
      period: preset.period || "1y",
      event: preset.event || "sma_cross",
      horizon: String(preset.horizon || "20"),
      baseUrl: preset.baseUrl || "http://localhost:8501",
    };
    const list = await srcGetPresets();
    const next = [entry, ...list.filter((p) => p.name !== name)].slice(0, 20);
    await chrome.storage.local.set({ [SRC_PLAN.presetsStorageKey]: next });
    return { ok: true, presets: next };
  }

  async function srcGetPlan() {
    const pro = await srcIsPro();
    const usage = await srcGetUsage();
    const remaining = pro
      ? null
      : Math.max(0, SRC_PLAN.freeLaunchesPerDay - usage.launches);
    return {
      plan: pro ? "pro" : "free",
      pro,
      priceLabel: SRC_PLAN.priceLabel,
      purchaseUrl: SRC_PLAN.purchaseUrl,
      freeLaunchesPerDay: SRC_PLAN.freeLaunchesPerDay,
      launchesUsedToday: usage.launches,
      launchesRemainingToday: remaining,
      historyLimit: SRC_PLAN.historyLimit,
      features: {
        unlimitedLaunches: pro,
        symbolHistory: pro,
        namedPresets: pro,
        nonLocalBaseUrl: pro,
        appLicenseDeepLink: pro,
      },
    };
  }

  global.SRC_PLAN = SRC_PLAN;
  global.SRCPlan = {
    srcChecksum,
    srcNormalizeLicense,
    srcValidateLicense,
    srcIssueLicense,
    srcIsPro,
    srcSetLicense,
    srcClearLicense,
    srcGetUsage,
    srcRecordLaunch,
    srcCanLaunch,
    srcPushHistory,
    srcGetHistory,
    srcGetPresets,
    srcSavePreset,
    srcGetPlan,
    isLocalBaseUrl,
    isAllowedBaseUrl,
    PUBLIC_DEMO_BASE_URL,
  };
})(typeof self !== "undefined" ? self : globalThis);

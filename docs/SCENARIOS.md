# Scenario formulas (transparent, rule-based)

All scenarios start at an **event bar** \(t = 0\) with close \(C_0\).  
Horizon \(H\) is the number of forward trading days to project (default 20).  
Paths are **illustrative assumptions**, not forecasts.

Notation uses daily OHLCV series available up to and including the event bar.

---

## Shared inputs

| Symbol | Meaning |
| --- | --- |
| \(C_t\) | Close on day \(t\) |
| \(H_t, L_t\) | High / Low |
| \(V_t\) | Volume |
| \(\mathrm{SMA}_n(t)\) | Simple moving average of close over \(n\) bars ending at \(t\) |
| \(\mathrm{ATR}_n(t)\) | Average True Range over \(n\) bars (Wilder-style mean of TR) |
| \(r\) | Recent mean daily log-return over lookback \(L\) (default 20): \(r = \frac{1}{L}\sum_{i=0}^{L-1}\ln\frac{C_{-i}}{C_{-i-1}}\) |
| \(\sigma\) | Recent stdev of daily log-returns over \(L\) |

True range:

\[
\mathrm{TR}_t = \max(H_t - L_t,\ |H_t - C_{t-1}|,\ |L_t - C_{t-1}|)
\]

---

## 1. Trend continuation (`trend`)

Assume the recent average daily drift persists linearly in log space:

\[
\hat{C}_k^{\text{trend}} = C_0 \cdot e^{r \cdot k}, \quad k = 1,\ldots,H
\]

If fewer than \(L+1\) bars exist before the event, \(r = 0\) (flat path).

---

## 2. Mean reversion (`mean_revert`)

Pull toward a slow SMA with half-life style blending:

\[
M = \mathrm{SMA}_{50}(0)
\]

\[
\hat{C}_k^{\text{mr}} = M + (C_0 - M)\cdot(1 - \lambda)^k, \quad k = 1,\ldots,H
\]

Default \(\lambda = 0.15\) (stronger pull → larger \(\lambda\)).  
If \(\mathrm{SMA}_{50}\) is undefined, fall back to \(\mathrm{SMA}_{20}\) or \(C_0\).

---

## 3. Volatility expansion — ATR band mid (`vol_expand`)

Use ATR as a daily step size along the sign of recent drift:

\[
s = \mathrm{sign}(r)\quad\text{(or }+1\text{ if }r=0\text{)}
\]

\[
\hat{C}_k^{\text{vol}} = C_0 + s \cdot \mathrm{ATR}_{14}(0) \cdot k \cdot \kappa, \quad k = 1,\ldots,H
\]

Default \(\kappa = 0.5\) (half-ATR per day cumulative).  
Optional bands for display only (not scored unless enabled):

\[
\hat{C}_k^{\text{vol}\pm} = \hat{C}_k^{\text{vol}} \pm \mathrm{ATR}_{14}(0)\cdot\sqrt{k}
\]

---

## Scoring vs realized path

For each scenario \(s\) and available realized closes \(C_1,\ldots,C_{m}\) where \(m=\min(H, \text{bars after event})\):

\[
\mathrm{MAE}_s = \frac{1}{m}\sum_{k=1}^{m}\left|\hat{C}_k^{s} - C_k\right|
\]

\[
\mathrm{RMSE}_s = \sqrt{\frac{1}{m}\sum_{k=1}^{m}\left(\hat{C}_k^{s} - C_k\right)^2}
\]

\[
\mathrm{MAPE}_s = \frac{100}{m}\sum_{k=1}^{m}\frac{\left|\hat{C}_k^{s} - C_k\right|}{C_k}
\]

**Closest scenario** = lowest \(\mathrm{RMSE}\) among scored scenarios (ties broken by MAE).  
This measures *path proximity after the fact*, not predictive skill or expected edge.

---

## Event triggers (detection rules)

### SMA cross (`sma_cross`)

Golden: \(\mathrm{SMA}_{\text{fast}}(t-1) \le \mathrm{SMA}_{\text{slow}}(t-1)\) and \(\mathrm{SMA}_{\text{fast}}(t) > \mathrm{SMA}_{\text{slow}}(t)\).  
Death: opposite inequality. Default fast=20, slow=50.

### N-day high/low breakout (`breakout`)

High breakout: \(C_t > \max(H_{t-N},\ldots,H_{t-1})\).  
Low breakout: \(C_t < \min(L_{t-N},\ldots,L_{t-1})\). Default \(N=20\).

### Volume spike (`volume_spike`)

\[
V_t > \mu_V \cdot \mathrm{SMA}_n(V)_{t-1}
\]

Default \(n=20\), \(\mu_V=2.0\).

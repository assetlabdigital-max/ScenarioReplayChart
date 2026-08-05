# Edge certification fix — policy 1.1.3

## Failure (0.1.0)

Reviewers set Base URL to `http://localhost:8501`, opened Yahoo SPY, clicked Open replay, and got **can't reach this page** because no Streamlit process runs on Microsoft’s test machines.

## Fix in 0.2.2

1. **Public demo** (always reachable):  
   https://assetlabdigital-max.github.io/ScenarioReplayChart/demo/  
   Deterministic chart + scenario metrics in the browser (no Python).
2. Extension **default Base URL** = that public demo.
3. Settings button **Use public demo URL**.
4. Free plan allows localhost **or** official `*.github.io` demo host.

## Notes for certification (paste on resubmit)

```text
PURPOSE: Companion launcher. Opens ScenarioReplayChart (public demo or local app) with a ticker deep link. Not trading or investment advice.

TEST ACCOUNTS: None.

IMPORTANT — DO NOT USE localhost FOR CERTIFICATION
Primary / default Base URL (works without installing anything):
https://assetlabdigital-max.github.io/ScenarioReplayChart/demo/

TEST STEPS:
1) Install extension (fresh profile). Default Base URL should already be the public demo above.
   If an old localhost value is saved: Settings → Use public demo URL → Save defaults.
2) Open https://finance.yahoo.com/quote/SPY
3) Click the extension icon → Open replay
4) A tab opens to the public demo with symbol/period/event/horizon query params.
   You should see an interactive chart (history, scenarios, realized path) and a metrics table — not a browser error page.

OPTIONAL local app (end users only, not required for certification):
http://localhost:8501 after running Streamlit from the GitHub repo.

Product ID: 08795cfa-d196-4070-abeb-23390e36ab9c
Repo: https://github.com/assetlabdigital-max/ScenarioReplayChart
Privacy: https://github.com/assetlabdigital-max/ScenarioReplayChart/blob/main/docs/PRIVACY_EXTENSION.md

NO REMOTE CODE in the extension package. Demo page uses Plotly CDN for visualization only.
```

## Resubmit

1. Partner Center → ScenarioReplayChart Launcher → **Update**
2. Upload package: `dist/STORE_SUBMIT_THIS.zip` (version **0.2.2**)
3. Replace Notes for certification with the block above
4. Confirm Store listing Description has **no** `http://localhost` (URL checker)
5. Submit

# Disclaimer

**ScenarioReplayChart is a local study / replay visualization tool.**

It is **not** investment advice, a trading signal service, a price oracle, or a guarantee of future returns.

## What this tool does

- Detects configurable technical *events* on historical OHLCV data.
- Draws transparent, rule-based *hypothetical* forward paths (scenarios) from each event date.
- Overlays what actually happened afterward so you can compare “projection at the time” vs realized price.
- Summarizes which scenario path was closer to realized closes (error metrics only — not “correct predictions”).

## What this tool does not do

- Does **not** predict or promise future prices.
- Does **not** provide buy/sell recommendations or portfolio advice.
- Does **not** connect to brokers or place orders.
- Does **not** claim real-time or ultra-low-latency market data.
- Does **not** scrape paid/restricted websites.

## Data

Market data comes from public sources (e.g. Yahoo Finance via `yfinance`). Quotes may be delayed, incomplete, or wrong. Always verify against primary sources if decisions depend on numbers.

## Liability

By using this software you accept that all outputs are for educational / retrospective analysis only. You alone are responsible for any decisions you make. The authors and distributors accept no liability for losses arising from use of this tool.

# Tech Stock Lab

Repository: https://github.com/victorhuii/tech-stock-lab

## Website description

A reproducible historical snapshot-analysis tool explaining adjusted returns, volatility, drawdown, correlations and empirical tail risk for four technology stocks.

![Measured results](assets/evaluation.png)

[SVG image](assets/evaluation.svg)

## Implementation contribution

Independent implementation inspired by Sajal Sharma’s portfolio. Schema/date/OHLC validation, exact common-session alignment, adjusted-price simple returns, normalized growth, annualization, sample volatility, drawdown, return correlation, and historical tail risk. VaR is the inverse empirical loss CDF; ES integrates the exact worst 5% sample mass, including a fractional boundary observation. Returns already use the supplied Adj Close; adding dividend cash again would double-count the provider adjustment.

## Measured evidence

251 aligned price observations from 2025-07-01 through 2026-06-30; no dates dropped and no missing-data fill. Values below describe the upstream-supplied historical snapshot, not independently verified live prices.

- AAPL: adjusted-price sample return 39.79%, annualized volatility 23.75%, maximum drawdown 13.80%, historical one-observation 95% VaR 1.97%, ES 3.25%.
- MSFT: adjusted-price sample return -23.59%, annualized volatility 26.99%, maximum drawdown 34.50%, historical one-observation 95% VaR 2.74%, ES 4.08%.
- AMZN: adjusted-price sample return 8.11%, annualized volatility 31.10%, maximum drawdown 21.74%, historical one-observation 95% VaR 3.10%, ES 4.38%.
- GOOGL: adjusted-price sample return 103.82%, annualized volatility 29.93%, maximum drawdown 20.37%, historical one-observation 95% VaR 2.39%, ES 3.11%.

## Resume bullets

- Built a provenance-tracked four-stock historical analysis pipeline with schema/OHLC validation, aligned sessions, cached snapshots and explicit adjustment conventions.
- Implemented volatility, drawdown, return correlation and fractional-tail historical expected shortfall, checked against hand-calculated references; published reproducible summary figures without predictive claims.

## Limits and attribution

Snapshots are cached from the upstream repository, whose notebook describes Yahoo/yfinance sourcing; they are not authenticated exchange observations or live quotes. The original vendor acquisition timestamp is unknown; our download timestamps and hashes are explicit. Price adjustment/history can be revised. This is a short, selected four-stock sample; annualization and historical tails are estimates, not forecasts, future-loss bounds, or stock recommendations. No portfolio optimization, backtest, fees/taxes or predictive model is presented. Raw daily data stays local; public chart series is month-end normalized growth.

Independent implementation inspired by [Sajal Sharma’s stock-analysis notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/Stock%20Market%20Analysis%20for%20Tech%20Stocks.ipynb), MIT. Data is downloaded explicitly from its data/stocks/AAPL.csv, MSFT.csv, AMZN.csv and GOOGL.csv snapshots; provenance records exact URLs, local UTC retrieval dates and SHA-256 identities. [Yahoo adjusted-close convention](https://help.yahoo.com/kb/SLN28256.html) describes applicable split/dividend adjustments. Dataset/provider rights remain theirs; code licensing does not imply rights to redistribute price archives.

## Working hosted application

[Use the browser app](https://tech-stock-lab.pages.dev). Added hash-verified direct snapshot loading, strict browser CSV/OHLC/date validation, common-session alignment and new date-range statistics without an inference backend. Twelve live range comparisons agree with the Python implementation within 0.000000000001; UI tests verify changed ticker/date selections compute locally without repeat data requests. No raw daily prices are committed into the deployed app and no synthetic fallback is presented as market history.

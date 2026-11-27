# Recorded results

251 aligned price observations from 2025-07-01 through 2026-06-30; no dates dropped and no missing-data fill. Values below describe the upstream-supplied historical snapshot, not independently verified live prices.

- AAPL: adjusted-price sample return 39.79%, annualized volatility 23.75%, maximum drawdown 13.80%, historical one-observation 95% VaR 1.97%, ES 3.25%.
- MSFT: adjusted-price sample return -23.59%, annualized volatility 26.99%, maximum drawdown 34.50%, historical one-observation 95% VaR 2.74%, ES 4.08%.
- AMZN: adjusted-price sample return 8.11%, annualized volatility 31.10%, maximum drawdown 21.74%, historical one-observation 95% VaR 3.10%, ES 4.38%.
- GOOGL: adjusted-price sample return 103.82%, annualized volatility 29.93%, maximum drawdown 20.37%, historical one-observation 95% VaR 2.39%, ES 3.11%.

## Method and limits

Schema/date/OHLC validation, exact common-session alignment, adjusted-price simple returns, normalized growth, annualization, sample volatility, drawdown, return correlation, and historical tail risk. VaR is the inverse empirical loss CDF; ES integrates the exact worst 5% sample mass, including a fractional boundary observation. Returns already use the supplied Adj Close; adding dividend cash again would double-count the provider adjustment.

Snapshots are cached from the upstream repository, whose notebook describes Yahoo/yfinance sourcing; they are not authenticated exchange observations or live quotes. The original vendor acquisition timestamp is unknown; our download timestamps and hashes are explicit. Price adjustment/history can be revised. This is a short, selected four-stock sample; annualization and historical tails are estimates, not forecasts, future-loss bounds, or stock recommendations. No portfolio optimization, backtest, fees/taxes or predictive model is presented. Raw daily data stays local; public chart series is month-end normalized growth.

Full parameters, data identities and metrics are in [evaluation.json](evaluation.json).

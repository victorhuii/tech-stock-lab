# Tech Stock Lab

Descriptive analysis of fixed AAPL, MSFT, AMZN and GOOGL historical snapshot CSVs in the upstream data/stocks directory. Fetch/cache with local retrieval timestamp and exact hashes; original provider acquisition date is unknown. Use Adj Close for simple returns and normalized growth, never add dividends again. Validate dates/prices/OHLC/volume, align on observed common dates without forward filling and report any dropped dates. Publish annualized geometric return (252-observation convention), sample annualized volatility, maximum drawdown, return correlation and signed one-day 95% historical VaR/fractional-tail ES. Raw data remains local; public plots/JSON contain summary statistics and month-end normalized growth only. App can filter cached date ranges with >=21 aligned observations. No predictions, stock recommendations, live quotes, fabricated fallback, optimized portfolio or trading results.

## Acceptance

- Independent runnable local app, bounded inputs and explicit errors.
- Frozen evaluation choices, meaningful checks and recorded results.
- Source provenance, attribution, honest limits and portfolio Markdown/figures.
- Minimal off-white/navy/teal UI; no paid APIs or live services required after setup.
- Lightweight CI, separate Desktop/GitHub repo, lowercase milestone commits.

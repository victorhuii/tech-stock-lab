# Tech Stock Lab

<!-- project-navigation:start -->
[Architecture](docs/ARCHITECTURE.md) · [Design choices](docs/DECISIONS.md) · [Portfolio](docs/PORTFOLIO.md) · [Demo and deployment](docs/DEPLOYMENT.md) · [Open app](https://tech-stock-lab.pages.dev)
<!-- project-navigation:end -->

A reproducible historical snapshot-analysis tool explaining adjusted returns, volatility, drawdown, correlations and empirical tail risk for four technology stocks.

## Use online

[Open the working stock-analysis app](https://tech-stock-lab.pages.dev). Select a ticker and date range to calculate new statistics in the browser. It loads the same four fixed snapshots directly from their listed public source, verifies the recorded hashes, and caches them locally when browser storage is available. No Python installation, backend or paid API is required. These are historical snapshots, not live prices.

## Run locally

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python server.py --port 8785
```

Open http://127.0.0.1:8785. Setup/training commands below are explicit; the server never trains or downloads on startup. Model artifacts are trusted local files only, never downloaded pickles.

## Fetch and analyze

```sh
python fetch.py
python analyze.py
```

The fixed four snapshots are downloaded once. Subsequent runs use the cache and verify its hashes. The app filters cached dates; it never refreshes prices or accesses a broker on startup.

## Learning concepts

Schema/date/OHLC validation, exact common-session alignment, adjusted-price simple returns, normalized growth, annualization, sample volatility, drawdown, return correlation, and historical tail risk. VaR is the inverse empirical loss CDF; ES integrates the exact worst 5% sample mass, including a fractional boundary observation. Returns already use the supplied Adj Close; adding dividend cash again would double-count the provider adjustment.

## Recorded results

251 aligned price observations from 2025-07-01 through 2026-06-30; no dates dropped and no missing-data fill. Values below describe the upstream-supplied historical snapshot, not independently verified live prices.

- AAPL: adjusted-price sample return 39.79%, annualized volatility 23.75%, maximum drawdown 13.80%, historical one-observation 95% VaR 1.97%, ES 3.25%.
- MSFT: adjusted-price sample return -23.59%, annualized volatility 26.99%, maximum drawdown 34.50%, historical one-observation 95% VaR 2.74%, ES 4.08%.
- AMZN: adjusted-price sample return 8.11%, annualized volatility 31.10%, maximum drawdown 21.74%, historical one-observation 95% VaR 3.10%, ES 4.38%.
- GOOGL: adjusted-price sample return 103.82%, annualized volatility 29.93%, maximum drawdown 20.37%, historical one-observation 95% VaR 2.39%, ES 3.11%.

![Recorded evaluation figure](docs/assets/evaluation.png)

## Data and attribution

Independent implementation inspired by [Sajal Sharma’s stock-analysis notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/Stock%20Market%20Analysis%20for%20Tech%20Stocks.ipynb), MIT. Data is downloaded explicitly from its data/stocks/AAPL.csv, MSFT.csv, AMZN.csv and GOOGL.csv snapshots; provenance records exact URLs, local UTC retrieval dates and SHA-256 identities. [Yahoo adjusted-close convention](https://help.yahoo.com/kb/SLN28256.html) describes applicable split/dividend adjustments. Dataset/provider rights remain theirs; code licensing does not imply rights to redistribute price archives.

Snapshots are cached from the upstream repository, whose notebook describes Yahoo/yfinance sourcing; they are not authenticated exchange observations or live quotes. The original vendor acquisition timestamp is unknown; our download timestamps and hashes are explicit. Price adjustment/history can be revised. This is a short, selected four-stock sample; annualization and historical tails are estimates, not forecasts, future-loss bounds, or stock recommendations. No portfolio optimization, backtest, fees/taxes or predictive model is presented. Raw daily data stays local; public chart series is month-end normalized growth.

See [full results](docs/RESULTS.md), [machine-readable evaluation](docs/evaluation.json), [portfolio copy](docs/PORTFOLIO.md), [scope](PROJECT_SCOPE.md), and [attribution](ATTRIBUTION.md).

## Checks

```sh
python -m unittest discover -s tests -v
node --check web/app.js
```

CI checks numerical/input behavior and real local HTTP routes. Raw data and local artifacts stay under ignored `runtime/`. The figure is generated from recorded evaluation, not a browser screenshot. Browser visual verification, when unavailable, is not claimed.

## Regenerate figures

```sh
python plot.py
```

Uses the recorded aggregate evaluation, without fetching data or retraining. Optional CNN example strips require the local training-produced fixture.

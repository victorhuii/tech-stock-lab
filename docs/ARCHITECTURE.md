# Architecture

Cached technology-stock analysis with explicit adjusted-price conventions, drawdown, correlation, and historical tail risk.

## Data flow

```mermaid
flowchart TD
    n0["Timestamped cached snapshot CSVs"]
    n1["Schema and common-date checks"]
    n2["Adjusted-price return statistics"]
    n3["Empirical risk and correlation"]
    n4["Local date filtering and aggregate figures"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
```

## Source map

- [fetch.py](../fetch.py)
- [analysis.py](../analysis.py)
- [analyze.py](../analyze.py)
- [server.py](../server.py)
- [web/app.js](../web/app.js)

## Evidence and boundaries

Four fixed snapshot series with source hashes and no missing-data fill. Historical snapshot estimates, not stock recommendations or predictive trading results.

See [setup and recorded results](../README.md), [design choices](DECISIONS.md), and [portfolio notes](PORTFOLIO.md).

## Browser application

`browser/api.mjs` loads source metadata and downloads the four public snapshots directly to the visitor’s browser. Each file must match its frozen SHA-256 before `browser/core.mjs` validates dates/OHLC and forms the exact common-session intersection. Selected ranges then use JavaScript implementations of the same return, sample-volatility, drawdown and empirical-tail formulas. User selections do not trigger additional source requests.

Raw daily files are not copied into the Pages bundle. Optional Cache Storage belongs to the visitor’s origin and stores only verified public snapshot data. Source/hash failures are visible rather than replaced with synthetic prices. The evaluation figure and historical report remain separate from new interactive calculations.

Twelve synthetic range references match Python within 0.000000000001; a separate one-time integration check verifies source CORS/hashes and twelve real snapshot date ranges to the same tolerance. Synthetic fixtures are test-only and are never bundled as application data.

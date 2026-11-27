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

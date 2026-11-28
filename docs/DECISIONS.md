# Design choices

Tech Stock Lab — implementation rationale and tradeoffs.

| Choice | Why it fits this project | Cost or boundary |
| --- | --- | --- |
| Cached fixed-stock snapshots | Keep the study reproducible without keys or repeated data-provider calls. | The upstream snapshot is not an authenticated live exchange feed. |
| Adjusted-close returns without extra dividend cash | Use one stated provider adjustment convention consistently. | History can be revised and does not define a tax/reinvestment model. |
| Historical risk with hand references | Make quantile and fractional-tail definitions explicit. | A short selected sample is not a forecast or worst-case loss bound. |

## Evidence and scope

Four fixed snapshot series with source hashes and no missing-data fill. Historical snapshot estimates, not stock recommendations or predictive trading results.

Ownership: **Independent educational study**. Attribution and source notices remain in the [README](../README.md).

See [architecture](ARCHITECTURE.md) and [portfolio notes](PORTFOLIO.md) for implementation details and existing evidence. This documentation update does not add a new benchmark or training run.

## Browser hosting

The existing analysis is small enough for browser JavaScript. Direct source loading with a pinned content hash avoids a hosted raw-data mirror and a Python API. Source requests occur once on loading; ticker/date changes are local calculations. The tradeoff is that first-time visitors need the original public source to be available. Hash changes fail explicitly rather than silently revising the historical study.

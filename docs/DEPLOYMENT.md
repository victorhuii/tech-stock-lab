# Deployment

[Open the working application](https://tech-stock-lab.pages.dev). The app calculates new statistics for selected tickers/date ranges in the browser; it is no longer a recorded-only report.

## Cloudflare Pages

- Root: repository root.
- Build: `python3 scripts/build_demo.py`.
- Output: `site`.
- Backend, database, keys and scheduled refresh: none.

The browser requests the four fixed CSV snapshots directly from the source URLs in `browser/source.json`, verifies their SHA-256 identities, and validates/aligns dates without filling missing observations. The source supports browser CORS. Raw daily data is not copied into the deployed bundle. Optional browser caching stores only verified public snapshots. Source availability remains a first-load dependency; source failure or revision shows an error, not fabricated prices.

```sh
npm ci --ignore-scripts
npm test
python3 scripts/build_demo.py
python3 scripts/check_demo.py
npx wrangler pages deploy --force site --project-name tech-stock-lab --branch main
```

Direct-upload deployments require publishing again after changes. CI runs self-contained synthetic numerical/form checks and packages the app; it does not download source prices on every push or store Cloudflare credentials. Run `node browser_tests/live-snapshot.mjs` explicitly when source identities or parsing change. The `--force` flag selects the existing Pages command path.

## Reproducibility

The same frozen source identities and historical window are retained. Twelve real date-range comparisons and twelve synthetic comparisons match Python statistics within 0.000000000001. Tests also cover alignment, malformed prices/dates, signed/fractional tails, changed selections and refused hash mismatches. Synthetic fixtures stay outside the public bundle.

The upstream snapshot is not an authenticated exchange feed. These descriptive historical estimates are not forecasts or trading recommendations. The code license does not confer provider data redistribution rights. Actual browser/device visual QA is separate from the numerical, DOM and HTTP checks.

# CoinTracking (cointracking.info), free version

Tester: Louisa · 28.11.2026 · desktop browser

CoinTracking offers five import routes for a generic file (search "gener" → no exchange match): Universal Import, CSV Import, File Converter (Expert, AI), Excel Template, Manual Entry. Evidence: `evidence/cointracking-import-options.png`

## Attempt 1: Universal Import, file v1 (ISO dates YYYY-MM-DD)
- Result: 10 trades found, 0 importable. All 10 "Missing trade date" (shown as 01.01.1970). T04-T06 staking read as Trade, "Missing sell currency".
- Evidence: `evidence/cointracking-import-attempt1.png`

## Attempt 2: Universal Import, file v2 (dates DD.MM.YYYY HH:MM:SS)
- Result: same failure, 0 of 10 importable.
- Cause visible in the screenshot: Universal Import maps columns by position, not by header. Its default mapping sets **Trade date = Column 1** (which holds "Type") and has no field for the type, so staking rows become trades. Remapping Trade date to Column 11 by hand would be needed. Not tried.
- Evidence: `evidence/cointracking-universal-import-v2-fails.png`

## Attempt 3: CSV Import (CoinTracking format), file v2: SUCCESS
- Result: "Your import data looks good." 10 datasets, 10 transactions, 0 duplicates, 0 empty timestamps, 0 empty values.
- All 10 recognised: T01-T03 Trade (buy), T04-T06 **(IN) Staking**, T07-T10 Trade; amounts, currencies and dates match `data/sample/transactions.csv`.
- Evidence: `evidence/cointracking-csv-import-v2-ok.png`

## Findings
- Error display (criterion I3): strong. Every rejected row is named with its reason, plus a summary report with counts.
- Beginner friction: two of five import routes look right for a generic file. The one listed first (Universal Import) fails on its defaults and needs manual column mapping. The working route is "CSV Import".
- Name confusion: a tester first signed up at CoinTracker (cointracker.io), a different product.
- The converter needed one fix (date format), noted in `code/convert.py`.

## Still to record
- Minutes: sign-up, attempts 1-3, total
- Holdings on 31.12.2025 with cost basis (BTC, ETH, SOL)
- Euro values CoinTracking assigns to T04-T06 and T08
- Correction test (edit T05, timed)
- Broken-file test: `imports/broken/cointracking-broken.csv` via CSV Import
- Free vs paid: what the free plan shows

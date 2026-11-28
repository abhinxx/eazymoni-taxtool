# Hands-on test log: CoinTracking

Track 3, crypto tax tools · Product: CoinTracking (cointracking.info), free account with 7-day trial of paid features · Date: 28.11.2026 · Device: MacBook, macOS · Desktop browser (Chrome)

Written by the tester (Louisa). No personal data. Machine-readable version: `observations/cointracking.json`.

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| Sign-up | not timed | E-mail sign-up. A 7-day trial of paid features started automatically. | First signed up at CoinTracker (cointracker.io), a different product with a similar name |
| Import, Universal Import (2 attempts: file v1 with ISO dates, v2 with DD.MM.YYYY) | not timed | Both times 10 rows found, 0 importable: "Missing trade date" (01.01.1970) on every row, staking rows "Missing sell currency". Universal Import maps columns by position: default Trade date = column 1 (which holds the type). Manual remapping not tried. | Universal Import is listed first and looks right for a generic file, but fails on its defaults. `evidence/cointracking-universal-import-v2-fails.png` |
| Import, CSV Import | 0:50 | Imports > other CSV file > choose file > continue import > start import. "Your import data looks good", 10/10. `evidence/cointracking-csv-import-v2-ok.png` | none |
| Transactions | | 10/10 with right type (3 buys, 3 **Staking**, swap ETH→SOL, 3 sells), amounts and dates. | |
| Holdings 31.12.2025 | | BTC 0.01, cost 754.40 · ETH 0.009, cost 17.85 · SOL 0. `evidence/cointracking-gains-cost-basis.png` | |
| Gains per sale | | Roll Forward / Audit Report: FIFO, T07 +277.58, T08 +2,540.74, T09 +780.28, T10 −369.34. `evidence/cointracking-audit-report.png` | |
| Free version | | Tax report 2025 not opened. Gains and audit pages seen during the trial, so it is not clear they stay free after 7 days. | |

## Overall impression

- User interface: acceptable
- What worked well: CSV Import, clear row-level error messages when an import fails
- What a beginner would struggle with: picking the right one of five import routes; SOL shown as "Sola Token" in the balance table (`evidence/cointracking-balances-sol-label.png`)
- What you could not test, and why: broken-file test and correction test (time); tax report (paid)

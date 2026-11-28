# Hands-on test log: Divly

Track 3, crypto tax tools · Product: Divly (app.divly.com), free · Date: 28.11.2026 · Device: MacBook, macOS · Desktop browser (Chrome)

Written by the tester (Abhinav). No personal data. Machine-readable version: `observations/divly.json`.

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| Sign-up | not timed | E-mail sign-up. | none |
| Import | 0:57 | Add Wallets & Exchanges > search "custom" > Import Custom File. 10/10 imported. | Very confusing: the list shows only exchange importers, no visible generic upload |
| Transactions | | 10/10 with right type, amounts, dates (`evidence/divly-transactions.png`). | |
| Holdings 31.12.2025 | | BTC 0.01 (ledger 0.06 → 0.01 at T10), ETH 0.009, SOL 0. Balance €561 ≈ market value. | |
| Gains per sale | | FIFO (Germany) on every sale: T07 +277.58, T08 +2,518.42, T09 +802.60. **T10 shows only the taxable 0.03 BTC: −31.09**, with the note that only coins bought within 365 days are taxable (`evidence/divly-T10-holding-rule.png`). | |
| Free version | | Tax report 2025: §23 and §22 amounts blurred behind "Declare 2025" (`evidence/divly-report-paywalled.png`). | |

## Overall impression

- User interface: clear once imported
- What worked well: one-year rule visible per sale in the free version
- What a beginner would struggle with: finding the generic upload
- What you could not test, and why: broken-file and correction test (time); tax report (paid)

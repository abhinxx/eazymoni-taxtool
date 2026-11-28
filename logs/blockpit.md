# Hands-on test log: Blockpit

Track 3, crypto tax tools · Product: Blockpit (app.blockpit.io), free licence with Blockpit Plus 14-day trial banner · Date: 28.11.2026 · Device: MacBook, macOS · Desktop browser (Chrome)

Written by the tester (Louisa). No personal data. Machine-readable version: `observations/blockpit.json`.

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| Sign-up | not timed | E-mail sign-up. | none |
| Import | 1:40 | Manual Integration, upload of the Blockpit template file. 10/10 imported. Pretty straightforward. | none |
| Transactions | | 10/10 with right type, amounts, dates; T04-T06 staking. Own transaction export matches the dataset 10/10 (`evidence/blockpit-export.csv`). | |
| Holdings 31.12.2025 | | BTC 0.01, ETH 0.009, SOL 0 (`evidence/blockpit-holdings.png`). Cost basis per coin not shown on the dashboard; derived from per-transaction cost. | |
| Gains per sale | | After "Calculate": cost and gain per transaction, T07 +277.58, T08 +2,530.21, T09 +790.81, T10 −369.34 (`evidence/blockpit-transactions-gains.png`) | had to trigger the calculation first |
| Free version | | Reports: licence FREE, all tax sections (§20, §22, §23, tax-free) locked with a padlock (`evidence/blockpit-report-locked.png`). | |

## Overall impression

- User interface: clear
- What worked well: import on first try; only tested tool with a transaction export
- What a beginner would struggle with: Reports page opens on 2026, not 2025; holding-period page stays empty until recalculation
- What you could not test, and why: broken-file and correction test (time); tax report (paid)

# Hands-on test log: Coinpanda

Track 3, crypto tax tools · Product: Coinpanda (app.coinpanda.io), free · Date: 28.11.2026 · Device: MacBook, macOS · Desktop browser (Chrome)

Written by the tester (Abhinav). No personal data. Machine-readable version: `observations/coinpanda.json`.

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| Sign-up | not timed | E-mail sign-up. | none |
| Import | 2:08 | Accounts > Custom > CSV upload. 10 transactions imported. Pretty straight. | none |
| Transactions | | 10/10 with right type, amounts, dates; staking values 4.82 / 6.70 / 6.22 (`evidence/coinpanda-transactions.png`). | |
| Holdings 31.12.2025 | | BTC 0.01, ETH 0.009, SOL 0 (`evidence/coinpanda-holdings.png`). | |
| Gains per sale | | T07 +277.58, T08 +2,401.22, T09 +919.80, T10 −369.34 (one figure, no holding-period split). | |
| Free version | | Settings: Germany, EUR, FIFO. Tax Reports page showed 2026 (all €0). Full report needs a paid plan. | |

## Overall impression

- User interface: clear
- What worked well: import on first try
- What a beginner would struggle with: portfolio shows "Cost basis €12,267" for a €3,028 portfolio (`evidence/coinpanda-portfolio-cost-basis.png`), probably sale proceeds counted as EUR cash at cost; not confirmed
- What you could not test, and why: broken-file and correction test (time); tax report (paid)

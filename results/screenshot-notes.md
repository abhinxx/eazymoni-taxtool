# Screenshot notes (agent reading log) - folder: /Users/abhinavsingh/Documents/light up hackathon

## Coinfox
- 3.29.10 app.coinfox.io/signup: "CoinFox has been discontinued. All CoinFox features are now available on CoinTracking. If you need assistance migrating your account to CoinTracking, please contact info@coinfox.io".

## CoinTracking
- 3.30.42 Universal Import (cointracking.info/import/custom/import.php): mapping Trade date = Column 1; all 10 rows "Missing trade date" (01.01.1970), T04-T06 "Missing sell currency"; Import Report: lines 12, trades found 10, missing trade date 10. (= evidence/cointracking-universal-import-v2-fails.png)

## Blockpit
- 3.44.29 Transactions list, T10 expanded: Imported Manual 28.11.2026 15:16:07; note "sell"; Transaction ID T10. Before calculation (no cost/gain shown yet).
- 3.44.37 Dashboard > Holdings: banner "Blockpit Plus - Your 14-day free trial is active!" (13 D left) + "Black Week Sale: Save up to 67% on Tax Year Licenses". Total Net Worth 3,030.19 €. Holdings: EUR 2,474.86 € (81.67 %), BTC 0.01 = 541.78 € (54,177.55 €/unit), ETH 0.009 = 13.56 € (1,506.19 €/unit). SOL not listed (0). Market value only, no cost basis on this screen. EUR 2,474.86 = net fiat flow of the 10 tx (checks).
- 3.44.48 Same holdings, EUR breakdown: Manual Integration balance 2,474.86 (100 %). Same BTC/ETH figures.
- 3.44.57 Reports, year 2026 (wrong year selected, 01.01.2026-31.12.2026): Authority Germany, Currency EUR, Cost Basis Tracking "Per Integration", Cost Basis Method FIFO, License FREE, Transactions (2026) 0/0. Tax Results sections all locked (padlock): §20 Kapitalerträge, §22 Nr.3 Sonstige Einkünfte, §23 private Veräußerungsgeschäfte; Tax-free: steuerfreie Veräußerungen §23 außerhalb Haltefrist, sonstige steuerfreie Veräußerungen, steuerfreie Zuflüsse. "Download Example Report" button.
- 3.45.06 Tax Optimization > Harvestable Losses 2026: "Please Recalculate first"; Quick Simulation menu (Maximum Losses / Tax-Free / Total Portfolio). No data.
- 3.45.13 Holding Period (date 28.11.2026): Asset Net Worth 0.00 €, Tax-free 0.00, Taxable 0.00, "No data available", "No assets found" (before recalculation).
- 3.45.33 Transactions after Calculation (28.11.2026 15:45, Account Health 100%). Times shown in local time (UTC+1/+2).
  - T10 15 Dec 2025: -0.05 BTC, cost 4,089.53, gain -369.34, +3,720.19 EUR
  - T09 15 Sep: -23.76701845 SOL, cost 3,966.63, gain +790.81, +4,757.44 EUR
  - T08 15 Aug: -1.00 ETH, cost 1,436.42, gain +2,530.21 -> +23.76701845 SOL value 3,966.63
  - T07 15 Jul: -0.03 BTC, cost 2,739.48, gain +277.58, +3,017.06 EUR
  - T06 01 Jul Staking +0.003 ETH value 6.34; T05 01 Jun 6.68; T04 01 May 4.76 ("External Crypto Received")
  - T03 15 Apr -1,436.42 EUR -> +1.00 ETH; T02 -3,017.61 EUR -> +0.04 BTC (T01 below fold)
- 3.45.41 same list, T06 expanded: Imported Manual 28.11.2026 15:16:07, note "staking_reward", Transaction ID T06.

## Divly
- 3.46.23 Overview: My balance EUR 561 ≈ 0.0102497 BTC; distribution BTC + ETH; "UPGRADE ACCOUNT"; "Undo (2) Import".
- 3.46.27 Wallets: Import Custom File, File Import, last tx 2025-12-15, 10 transactions, 0 transfers, EUR 561.
- 3.46.31 Transactions 10 of 10: Sell T10 -31.09; Sell T09 +802.60; Traded crypto T08 +2,518.42; Sell T07 +277.58; Staking Reward x3 (no EUR shown in list); Buy x3. Dates/amounts match.
- 3.46.35 T10 details: Tx hash T10, File Import, imported 2026-11-28 14:46, value 3,720.19 EUR.
- 3.46.39 T10 Tax: FIFO (Germany); sale 2,232.11 (= 0.03 BTC share of 3,720.19); cost 2,263.21; loss -31.09; BTC cost basis change -4,089.53; "In Germany, only cryptocurrencies acquired within 365 days prior to the sale are subject to taxation" -> 2024 lot excluded, taxable part matches expected exactly.
- 3.46.45 + 3.46.50 T10 Ledger: BTC pre 0.06 post 0.01 (this wallet and all wallets). 3.46.50 also shows T09 Tax (same as 3.47.02).
- 3.46.54 + 3.47.05 T08 Tax: FIFO; sale price 3,954.84; cost 1,436.42; profit +2,518.42; SOL cost basis +3,954.84, ETH -1,436.42.
- 3.47.02 T09 Tax: FIFO; sale 4,757.44; cost 3,954.84; profit +802.60.
- 3.47.28 T07 Tax: FIFO; sale 3,017.06; cost 2,739.48; profit +277.58 (exact). T06 staking: ETH cost basis +6.32 (expected 6.18).
- 3.47.31 T05 staking +6.69 (exp 6.64); T04 staking +4.77 (exp 4.89); T03 buy 1,436.42. Divly staking total 17.78 vs expected 17.71 (+0.4%).
- 3.47.41 T03 buy cost 1,436.42; T02 buy 3,017.61; T01 buy 4,565.80 (all FIFO Germany).
- 3.47.50 Tax report 2025: Exemption limit §23 1000 EUR; §22 256 EUR; income §23, §22 and total all BLURRED (paywall). Right panel: "Time to declare 2025", Anlage SO and KAP forms, Tax-free holding period, Submission Guide; "DECLARE 2025". Last update 2026-11-28 14:47:47 UTC.

## Coinpanda
- 3.48.05 Portfolio: Total Value €3,028; **Cost basis €12,267** (unexplained; expected crypto cost basis 772.11, or 3,246.97 incl. EUR cash); change 1D -€11 (-0.35%); chart 1Y. Right panel Tax Year 2026 (wrong year): all €0.00.
- 3.48.12 Accounts > Custom: Import history Nov 28 2026 03:09 PM, CSV, 10 txs imported. Holdings €3,029.74: EUR 2,474.86; BTC 0.01 = €541.35; ETH 0.009 = €13.53. SOL absent (0). Holdings amounts match.
- 3.48.48 + 3.48.52 Transactions (10): T10 Sell 0.05 BTC value 3,720.19 cost 4,089.53 gain -369.34 (whole sale, holding period split not shown here); T09 Sell SOL value 4,757.44 cost 3,837.64 gain +919.80; T08 Trade 1 ETH value 3,837.64 cost 1,436.42 gain +2,401.22 -> +23.767 SOL value 3,837.64 (own price, not our Net Worth 3,850.97); T07 Sell 0.03 BTC 3,017.06 cost 2,739.48 gain +277.58; staking Receive/Staking T06 6.22, T05 6.70, T04 4.82 (sum 17.74); buys T03 1,436.42, T02 3,017.61, T01 4,565.80. Expanded T10 line: price €74,403.80.
- 3.49.00 Tax reports for **2026** (wrong year shown): all €0.00; Plan Free; Settings: Germany, EUR, **FIFO**, tax year Jan 1-Dec 31 2026; Tax Reports: Complete Tax Report / Highest Balance / Transaction History / Capital Gains Report "Generate"; "View sample reports"; Flash Sale 30% banner. 2025 not screenshotted.

## CoinTracking (after import)
- 3.49.10 Dashboard: Trial ends in 7 days (Unlimited imports, 25+ reports); Black Weekend banner. Total Value €3.030,17. Holdings: EUR 2.474,86; BTC 0,01 = €541,77 (price €54.177,18); ETH 0,009 = €13,54 (price €1.504,74). SOL absent. Plan usage 10/∞ (trial). Tax Report 2025 tile.
- 3.49.20 + 3.49.23 Transactions (enter_coins.php): 10 of 10. Types: T01-T03 Trade (buy), T04-T06 **Staking** (green), T07, T09, T10 Trade (sell to EUR), T08 Trade SOL<-ETH. Amounts and dates all match. No EUR value column for staking/swap in this view. Balance table: EUR 2,474.86; BTC 0.01 = 541.77 EUR; ETH 0.009 = 13.54 EUR; **SOL shown as "Sola Token"** (amount 0, price 0 BTC / 0 EUR, 30d trend 9999.99 %) -> ticker SOL mapped to the wrong coin, not Solana. Risk: swap T08 and sale T09 valued with the wrong asset's price.
- 3.49.37 Analysis > Trade List: 10 of 10, same as above (Staking x3), Export button present.
- 3.49.42 Analysis > Trading Fees: no fees (correct, dataset has no fees), sum 0.00 EUR.

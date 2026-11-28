# How to run the import test (for Louisa and Abhinav)

Do not upload `data/sample/transactions.csv` directly. It is a neutral format that no tool reads as-is. Upload the converted file for your tool from `imports/`. How well that conversion works is part of the test.

| Tool | Who | File to upload | Where in the tool (guess from public docs, not yet verified in-app) |
|---|---|---|---|
| CoinTracking | Louisa | `imports/cointracking.csv` | Imports → search → **CSV Import** (works, 10/10). Not "Universal Import": it maps by column position and fails on defaults |
| Blockpit | Louisa | `imports/blockpit.csv` (`;` separated) | Add integration → Manual integration → upload template |
| Divly | Abhinav | `imports/divly.csv` | Wallets → search "Custom upload" → Upload CSV |
| Coinpanda | Abhinav | `imports/coinpanda.csv` | Add wallet → any wallet → Import file (generic file) |
| Coinfox | whoever finishes first | `imports/coinfox.csv` (CoinTracking format) | Custom Importer; if rejected, use Coinfox's own template |

Free account, email only. Synthetic data only. No real exchange or wallet connection. Agents never see your account: you type the observations yourself.

## Steps per tool (start a timer at step 1)

1. Sign up for the free version. Note the minutes.
2. Upload the file. Note: accepted first try? Error message (copy the text)? What you had to change?
3. Open the transaction list. For T01-T10 check: type, amount, date, euro value. The expected values are in `data/sample/README.md`.
4. Open the portfolio / holdings on 31.12.2025. Note the amount **and the cost basis** (Einstandswert / Anschaffungskosten) for BTC, ETH, SOL. Expected: 0.01 BTC €754.40, 0.009 ETH €17.71, 0 SOL.
5. Correction test: change one transaction (e.g. T05 amount) and back. Note the minutes.
6. Note what the free version shows and what is behind the paywall (tax report? preview? method setting FIFO?).
7. Screenshot the transaction list and the holdings. Blur your e-mail and name.

## Record it

Copy `observations/_template.json` to `observations/<tool>.json` and fill it in. If you prefer, paste your notes into the chat and the agent fills the JSON. Then run:

```
python3 code/check.py observations/<tool>.json
```

Why the cost basis matters: it reveals the method without paying. BTC €754.40 means FIFO (required in Germany). €913.16 means LIFO. ETH €0 means staking was not valued as income.

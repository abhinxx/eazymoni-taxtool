# Blockpit (blockpit.io), free version

Tester: Louisa · 28.11.2026

## Import
- File: `imports/blockpit.csv` (semicolon, DD.MM.YYYY dates) into a Manual Integration.
- Result: all 10 transactions imported.

## Transaction check (from the tool's own export)
- Blockpit is the only tested tool with a transaction export in the free version: `evidence/blockpit-export.csv` (exported by the tester, 28.11.2026).
- Compared field by field with `data/sample/transactions.csv` (date, amounts, assets, label): **10/10 match**. T04-T06 labelled Staking; T08 ETH->SOL kept as one trade.
- The export has no EUR value column, so the euro values Blockpit assigns to T04-T06 and T08 are not verified from the export.

## Still to record
- Minutes, holdings and cost basis on 31.12.2025, correction test, broken-file test, free vs paid

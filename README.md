# EazyMoni · Tax tool track · Focus B: sample dataset test

Team **EazyMoni** (Louisa, Abhinav) · Track 3, crypto tax tools · Focus B, sample dataset test · Test date 28.11.2026 · Matrix version: LIGHT UP taxtool matrix as published for the hackathon · Criteria worked on: *Quality of the tax report* (20 points), *Data import* (10 points), category weights · AI tools used: Claude (conversion code, checker, comparison, write-up). People did every import and took every screenshot; no agent logged into any account. The agent read the testers' screenshots (personal data blurred) to transcribe the numbers.

## Result in one paragraph

We imported the official ten-transaction sample into the four tools that still exist (Coinfox is discontinued). **All four recognised all ten transactions and got the holdings and FIFO cost basis on 31.12.2025 right** (BTC 0.01 at €754.40, ETH 0.009 at about €17.71, SOL 0). **None shows the 2025 tax result in the free version.** Only Divly shows the one-year rule for free: for T10 it taxes only the BTC bought in 2025 (−€31.09), exactly as expected. The pilot also showed that the official 1 % tolerance per figure marks every tool as wrong on staking and the swap just because each tool uses its own prices. The price-independent totals match in every tool (swap chain €3,321.02, staking about €17.71), so we revised two rules to check those totals.

| Tool | Import time | Transactions right (revised rule) | Holdings and cost basis 31.12.2025 | One-year rule visible for free | Tax report 2025 in free version |
|---|---|---|---|---|---|
| CoinTracking | 0:50 (CSV Import; Universal Import failed twice) | 10/10 | 3/3 | not seen | paid (tester; 2025 page not captured) |
| Blockpit | 1:40 | 10/10 | 3/3 | no | locked |
| Divly | 0:57 (generic upload hard to find) | 10/10 | 3/3 | **yes** (T10 −31.09) | blurred |
| Coinpanda | 2:08 | 10/10 | 3/3 | no | paid (tester; 2025 page not captured) |
| Coinfox | - | discontinued | - | - | - |

Average import time: **1:24** (stopwatch, rough). Every number above is generated from `observations/*.json` by `code/compare.py`. Full tables with 136 checks: [results/COMPARISON.md](results/COMPARISON.md); data in [results/comparison.csv](results/comparison.csv) and [results/comparison.json](results/comparison.json); screenshots in `evidence/`; test logs in `logs/`.

```
python3 code/convert.py        # sample dataset -> one import file per tool (imports/)
python3 code/make_reports.py   # 7 synthetic reports with known mistakes (reports/synthetic/)
python3 code/check.py          # scores every synthetic report and every hands-on observation
python3 code/compare.py        # hands-on observations vs expected result -> results/
```

Python 3.9+, standard library only. Machine-readable map of this repo: [AGENTS.md](AGENTS.md).

## Proposed change

| Current criterion, points or presentation | Proposed change | Why it helps the reader |
|---|---|---|
| Quality of the tax report, 20: good 20 / medium 10 / poor 0 | Six rules tied to the expected result: short-term gains 5, one-year rule 4, swap taxed 4, staking income 3, €1,000 Freigrenze 2, traceability 2 ([details](proposal/report-quality-test.md)) | Two testers get the same score; the reader sees which tax rule a tool gets wrong, not just "medium" |
| Data import, 10: import methods 5 · sync and API 2 · error display 1 · corrections 2 | Methods 3 (docs) + sample file recognised 3 + error display 2 + correction 2, the last three measured with the same files in every tool ([details](proposal/data-import-criteria.md)) | Measures whether an import works, not whether a feature is advertised |
| Category weights: scope 31, security 15, cost 14, usability 12, coverage 10, import 10, support 8 | Scope 36 (report quality 20→25), cost 14→9, others unchanged; total 100 | See weights answer |

### Weights answer

| Category | Now | Proposed | Change |
|---|---|---|---|
| Scope of services | 31 | 36 | report quality 20 → 25 |
| Security | 15 | 15 | |
| Cost structure | 14 | 9 | each of the four price tiers 2.5 → 1.25 pts; free version 2 and lifetime licence 2 unchanged |
| Usability | 12 | 12 | |
| Market coverage | 10 | 10 | |
| Data import | 10 | 10 | redefined, see above |
| Customer support | 8 | 8 | |
| **Total** | **100** | **100** | |

Why for beginners: a wrong report is the costliest failure for a beginner, who cannot spot it. In the LIGHT UP community poll (227 votes) 61 % chose a correct report, 18 % ease of use, 12 % price, 9 % automatic import (`evidence/poll-taxtool.jpg`, read 28.11.2026). Only cost is reduced, because the poll ranks price below ease of use and every tested tool has a free version to try first.

## Repeatable test

**Inputs:** the official sample dataset, unchanged in `data/sample/`. **Settings:** free versions, e-mail sign-up, Germany, EUR, FIFO. **Units:** EUR, 2 decimals. **Tolerance:** 1 % per figure (official README); staking and swap values are checked as totals (revision below). **Sources:** each tool's public import template, URLs in `code/convert.py`, retrieved 28.11.2026.

1. `python3 code/convert.py` writes `imports/<tool>.csv`, plus `imports/broken/<tool>-broken.csv` (T05 with month 13) for the error test.
2. A person signs up with e-mail only and uploads the file through the route below, timing it with a stopwatch from opening the import page to "imported". Note every error message.

   | Tool | Sign-up (track brief) | Import route that worked | File |
   |---|---|---|---|
   | CoinTracking | https://cointracking.info | Imports > CSV Import (not Universal Import) | `imports/cointracking.csv` |
   | Blockpit | https://blockpit.io | Manual Integration > upload template (as logged by the tester) | `imports/blockpit.csv` |
   | Divly | https://divly.com | Add Wallets & Exchanges > search "custom" > Import Custom File | `imports/divly.csv` |
   | Coinpanda | https://coinpanda.io | Accounts > Custom > upload CSV | `imports/coinpanda.csv` |

3. Check T01-T10: type, amount and date for all ten; euro value for buys and sells (T01-T03, T07, T09, T10). Staking (T04-T06) and the swap (T08) are judged by totals: staking income €17.71 and T08 + T09 gain €3,321.02, each ±1 %. This revised rule is the scoring rule; the strict 1 %-per-figure column in `results/COMPARISON.md` is shown only for transparency.
4. Record holdings and cost basis on 31.12.2025, and the gain per sale if shown. The cost basis reveals the method for free: BTC €754.40 = FIFO, €913.16 = LIFO.
5. Error test: upload the broken file and copy the error text. Correction test: change T05's amount from 0.003 to 0.004 ETH, confirm holdings show 0.010 ETH, change it back to 0.003; time from opening the transaction list until holdings show 0.009 ETH again.
6. Note what is free and what is paid.
7. Record the results in `observations/<tool>.json` (complete example: `observations/divly.json`) and `logs/<tool>.md`, then run `python3 code/check.py` and `python3 code/compare.py`.

**Recording:** *feature absent* = 0 points; *not verified* (paywalled, or not done) = no points, the cell says "not verified"; *not applicable* does not occur with this dataset. Scoring rules were written before any tool was opened (see git history); the two revisions after the pilot are marked in the proposal files.

| Product and version | Evidence and date | Observation | Points and calculation (proposed import criteria) | Limitation |
|---|---|---|---|---|
| CoinTracking, free account, 7-day trial | Louisa, 28.11.2026, [log](logs/cointracking.md), `evidence/cointracking-*.png` | CSV Import 10/10 in 0:50; Universal Import 0/10 twice (default column mapping). Holdings 3/3, FIFO, gains per sale shown. SOL labelled "Sola Token" in the balance table | I2 3/3 (10 × 0.3). I1, I3, I4 not verified. Report: not verified | Gains pages seen during the trial; may not stay free |
| Blockpit, free licence (Plus trial banner) | Louisa, 28.11.2026, [log](logs/blockpit.md), `evidence/blockpit-*` | Imported first try in 1:40. Own export matches the dataset 10/10. Holdings 3/3, gains per sale after "Calculate". Tax sections locked | I2 3/3. I1, I3, I4 not verified. Report: not verified (locked) | Cost basis derived from per-sale cost, not shown as a total |
| Divly, free | Abhinav, 28.11.2026, [log](logs/divly.md), `evidence/divly-*.png` | Imported in 0:57, but the generic upload was hard to find. Holdings 3/3. T10 taxes only 2025 coins (−31.09) | I2 3/3. I1, I3, I4 not verified. Report: not verified (blurred) | Free per-sale figures add up to §23 €3,567.51, but the report total itself is hidden |
| Coinpanda, free | Abhinav, 28.11.2026, [log](logs/coinpanda.md), `evidence/coinpanda-*.png` | Imported first try in 2:08. Holdings 3/3, gains per sale, T10 not split. Portfolio shows "cost basis €12,267" for €3,028 holdings | I2 3/3. I1, I3, I4 not verified. Report: not verified | 2025 tax page not captured |
| Coinfox | Abhinav, 28.11.2026, [log](logs/coinfox.md) | Discontinued; features moved to CoinTracking | - | - |

Validation of the report test on synthetic reports with one known mistake each (`python3 code/check.py`, output in [results/check-output.txt](results/check-output.txt)): correct 20/20 · swap treated as tax-neutral 16/20 · staking missing 17/20 · one-year rule ignored 9/20 · Freigrenze as allowance 18/20 · LIFO 9/20 · totals only, no per-sale list 14/20. `code/taxcalc.py` with default settings reproduces every figure of the official `expected-result.json`; the mistakes are switches on the same engine.

## What readers see

A score card per tool, each line traced to a file:

```
Divly (free, 28.11.2026)                  Data import (proposed)
  I2 sample file   10/10 recognised  3/3    observations/divly.json
  I3 error display not verified             broken-file test not run
Holdings 31.12.2025  3/3, FIFO              evidence/divly-transactions.png
One-year rule        shown per sale         evidence/divly-T10-holding-rule.png
Report quality       not verified (paid)    evidence/divly-report-paywalled.png
```

## Maintenance and peer check

- Minutes during the pilot: setup 3 (`convert.py`); import 0:50 to 2:08 per tool, average 1:24; full check including screenshots about 15 per tool.
- Full update: about 20 minutes per tool for a person; checking is one command.
- Trigger: a new tax year, a new BMF letter on crypto assets, or a tool changing its import template (step 2 fails).
- A tool can flag: wrong types, amounts, holdings, cost basis, per-sale gains and every R1-R6 deviation. A person must do the import, the error and correction tests and the screenshots, because agents do not log in.
- Pilot discrepancies and revisions: (1) a 1 % check on every euro value failed every tool on staking and swap values, so I2 now checks those as totals; (2) R3 checked T08 and T09 separately, so it now checks their sum, which was €3,321.02 in every tool.
- **Peer reproduction: passed.** Arhan Alp (team To_the_moon), 28.11.2026 16:41 CET, about 6 minutes, commit `6a4d221`, macOS on Apple M1, Python 3.14.6. Import files and synthetic reports rebuilt byte-identically; synthetic scores and the 136-check comparison matched; `expected-result.json` is identical to the official file (SHA-256 `767e91de…5fd92`); 3 of 3 screenshot spot-checks matched. Discrepancies: none. Full report: [results/peer-reproduction.md](results/peer-reproduction.md).
- **Revision after the peer check:** the peer found four unclear points, now fixed in "Repeatable test": sign-up URLs and import routes are in the steps (step 2), an example observation file is named (step 7), the correction test is defined exactly (step 5), and the revised totals rule is stated as the scoring rule (step 3).

## Possible press use

Editorial question: *"Do crypto tax tools get the German rules right? Four tools, the same ten transactions, one known answer."* Table: tool × (transactions recognised, holdings and cost basis right, one-year rule visible, what the free version hides). Citable source: this repo with dated observations and the official dataset. Sample: four tools, free versions, one synthetic portfolio. Limitation: no free version shows the tax result, so report quality needs paid licences.

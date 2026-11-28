# EazyMoni · Tax tool track · Focus B: sample dataset test

Team **EazyMoni** (Louisa, Abhinav) · Track 3, crypto tax tools · Focus B, sample dataset test · Test date 28.11.2026 · Matrix version: LIGHT UP Steuertool infosheet as published for the hackathon · Criteria worked on: *Quality of the tax report* (scope of services, 20 points), *Data import* (10 points), category weights · AI tools used: Claude (code, docs, public import documentation research). Agents never saw any account; hands-on observations are typed in by the testers.

**One-line result:** a 20-point report test and a measured data-import test, both checked by one command against the official expected result, with proof that the test catches the six typical German crypto tax mistakes.

```
python3 code/convert.py        # sample dataset -> one import file per tool (imports/)
python3 code/make_reports.py   # 7 synthetic reports with known mistakes (reports/synthetic/)
python3 code/check.py          # scores every report and every hands-on observation
```

Python 3.9+, standard library only. Machine-readable map of this repo: [AGENTS.md](AGENTS.md). Requirement-by-requirement status: [SPEC-CHECKLIST.md](SPEC-CHECKLIST.md).

## Proposed change

| Current criterion, points or presentation | Proposed change | Why it helps the reader |
|---|---|---|
| Quality of the tax report, 20: good 20 / medium 10 / poor 0 | Six rules R1-R6 tied to the expected result: short-term gains 5, one-year rule 4, swap taxed 4, staking income 3, Freigrenze 2, traceability 2 ([details](proposal/report-quality-test.md)) | Two testers get the same score; the reader sees which tax rule a tool gets wrong, not just "medium" |
| Data import, 10: seven feature checkboxes + adjustment good/medium/poor | Methods 3 (docs) + sample file recognised 3 + error display 2 + correction 2, the last three measured with the same files in every tool ([details](proposal/data-import-criteria.md)) | Measures whether an import works, not whether a feature is advertised |
| Category weights: scope 31, security 15, cost 14, usability 12, coverage 10, import 10, support 8 | Scope 36 (report quality 20→25), cost 14→9, others unchanged; total 100 | See weights answer below |

### Weights answer

| Category | Now | Proposed | Change |
|---|---|---|---|
| Scope of services | 31 | 36 | report quality 20 → 25 |
| Security | 15 | 15 | |
| Cost structure | 14 | 9 | each of the four price tiers 2.5 → 1.25 pts, free version 2 and lifetime licence 2 unchanged |
| Usability | 12 | 12 | |
| Market coverage | 10 | 10 | |
| Data import | 10 | 10 | redefined, see above |
| Customer support | 8 | 8 | |
| **Total** | **100** | **100** | |

Why for beginners: a wrong report is the costliest failure for a beginner, who cannot spot it. In the LIGHT UP community poll on what matters most in a tax tool (227 votes), 61 % chose a correct report, 12 % price, 18 % ease of use, 9 % automatic import (`evidence/poll-taxtool.jpg`, read 28.11.2026). Only cost is reduced, because the poll ranks price below ease of use and the free versions already let beginners test before paying.

## Repeatable test

**Inputs:** the official sample dataset, copied unchanged into `data/sample/` (ten synthetic transactions, real Kraken daily EUR prices, expected result for 2025, FIFO). **Settings:** free versions only, one account per tool, e-mail sign-up, German tax settings, FIFO if selectable. **Units:** EUR, 2 decimals; 1 % tolerance per figure (official README). **Sources:** each tool's public import documentation (URL in `code/convert.py`, retrieved 28.11.2026).

Procedure (per tool, [step-by-step for testers](HOW-TO-IMPORT.md)):
1. `python3 code/convert.py` produces `imports/<tool>.csv` from the neutral file.
2. Sign up (timed), upload the file, record errors and changes needed.
3. Check T01-T10 for type, amount, date, euro value.
4. Record holdings on 31.12.2025 with cost basis. The cost basis reveals the method for free: BTC €754.40 = FIFO, €913.16 = LIFO; ETH €0 = staking not valued as income.
5. Upload `imports/broken/<tool>-broken.csv` (one impossible date) and record the error shown.
6. Correct one transaction, timed.
7. Note what is free and what is paywalled.
8. Write `observations/<tool>.json` and run `python3 code/check.py observations/<tool>.json`.

**Recording:** *feature absent* = 0 points, verdict "not shown"; *not verified* (for example the tax report is paywalled) = no score, cell "not verified"; *not applicable* does not occur with this dataset.

| Product and version | Evidence and date | Observation | Points and calculation | Limitation |
|---|---|---|---|---|
| CoinTracking, free | observed, Louisa, 28.11.2026, `logs/cointracking.md` | CSV Import: 10/10 recognised incl. staking ("Your import data looks good"). Universal Import: 0/10 on default column mapping. Holdings PENDING | I2 provisional 3/3 (types, amounts, dates match; euro values of T04-T06, T08 not yet checked); I3 2/2 (names row and reason) | minutes and holdings pending |
| Blockpit, free | PENDING, Louisa, 28.11.2026 | | | |
| Divly, free | PENDING, Abhinav, 28.11.2026 | | | |
| Coinpanda, free | PENDING, Abhinav, 28.11.2026 | | | |
| Coinfox, free | PENDING, 28.11.2026 | | | |

Validation of the report test on synthetic reports (`python3 code/check.py`, output in [results/check-output.txt](results/check-output.txt)):

| Report | Score |
|---|---|
| 01 correct | 20/20 |
| 02 swap treated as tax-neutral (headline total still right) | 16/20 |
| 03 staking income missing | 17/20 |
| 04 one-year rule ignored | 9/20 |
| 05 €1,000 Freigrenze treated as allowance | 18/20 |
| 06 LIFO instead of FIFO | 9/20 |
| 07 correct totals, no per-sale list | 14/20 |

`code/taxcalc.py` with default settings reproduces every figure of the official `expected-result.json`; the mistakes are switches on the same engine.

## What readers see

A score card per tool, each point traced to one observation:

```
CoinTracking (free, 28.11.2026)        Data import  ?/10
  I1 methods      API, CSV, wallet      3/3   source: cointracking.info/imports
  I2 sample file  10/10 recognised      3/3   observations/cointracking.json
  I3 error        names row 6, "date"   2/2   screenshot
  I4 correction   1.5 min               2/2   hands-on log
Report quality    not verified (paywalled in free version)
```

## Maintenance and peer check

- Minutes spent on setup and per product during the pilot: setup 3 min (`convert.py`); per product PENDING.
- Estimated effort for a full update: about 20 minutes per tool for a person (sign-up, upload, check), the check itself is one command.
- Update trigger: a new tax year, a new BMF letter on crypto assets, or a tool changing its import template (the import in step 2 fails).
- What a tool can flag: wrong types, values, holdings, cost basis and every R1-R6 deviation. What a person must verify: the import itself, error messages and the time to correct, because agents never log in.
- Peer reproduction: PENDING.

## Possible press use

Editorial question: *"Do crypto tax tools get the German rules right? Five tools, the same ten transactions, one known answer."* Table: tool × (transactions recognised, holdings and cost basis correct, method revealed). Citable source: this repo, dated observations and the official dataset. Sample: five tools, free versions, one synthetic portfolio. Limitation: free versions do not show the tax result, so report quality needs a paid follow-up.

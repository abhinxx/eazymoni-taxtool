# Proposal: data import criteria (10 points)

**Today (10 points):** API 2, CSV 1, wallet address 1, manual 1, automatic sync 1, permanent API connection 1, display of import errors 1, manual transaction adjustment good 2 / medium 1 / poor 0. Seven of ten points come from feature lists on the provider's website. Nothing measures whether an import actually works.

**Proposed (still 10 points):** three points from public facts, seven points measured with the same sample dataset in every tool.

| Criterion | Rule | Points | Evidence |
|---|---|---|---|
| I1 Import methods | API 1 · generic CSV/Excel template 1 · wallet address 1 | 3 | provider docs, with URL and date |
| I2 Sample file recognised | 0.3 points per transaction (T01-T10) with the right type, amount, date and euro value (1 % tolerance) | 3 | `observations/<tool>.json`, `code/check.py` |
| I3 Error display | Upload `imports/broken/<tool>-broken.csv` (T05 has month 13). Names the row and the problem 2 · generic error 1 · silently skips or accepts 0 | 2 | screenshot + error text |
| I4 Correction | Edit T05's amount and back; holdings update. In 2 minutes or less 2 · more than 2 minutes or needs a re-import 1 · not possible in the free version 0 | 2 | timed, hands-on log |

Dropped: "automatic sync" and "permanent API connection" (both describe the same API feature twice) and "manual import" (every tool has it, so it does not separate tools).

**Beginner sentences.**
- I1: "Can you get your trades in without typing them by hand?"
- I2: "Does the tool understand your file correctly, so the tax figures start from the right data?"
- I3: "If something is wrong in your file, does the tool tell you where, or does it hide it?"
- I4: "Can you fix a wrong transaction quickly yourself?"

**Recording.** Not verified (for example, no time left) = empty cell with "not verified", no points. Feature absent = 0.

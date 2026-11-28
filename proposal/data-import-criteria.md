# Proposal: data import criteria (10 points)

**Today (10 points):** API 2, CSV 1, wallet address 1, manual 1, automatic sync 1, permanent API connection 1, display of import errors 1, manual transaction adjustment good 2 / medium 1 / poor 0. Seven of ten points come from feature lists on the provider's website. Nothing measures whether an import actually works.

**Proposed (still 10 points):** three points from public facts, seven points measured with the same sample dataset in every tool.

| Criterion | Rule | Points | Evidence |
|---|---|---|---|
| I1 Import methods | API 1 · generic CSV/Excel template 1 · wallet address 1 | 3 | provider docs, with URL and date |
| I2 Sample file recognised | 0.3 points per transaction (T01-T10) with the right type, amount and date, and the right euro value (1 %) where the dataset fixes it (buys and sells in EUR). Staking (T04-T06) and swap (T08) values are checked as totals: staking income €17.71 ±1 %, ETH cost basis €17.71 ±1 % | 3 | `observations/<tool>.json`, `code/check.py` |
| I3 Error display | Upload `imports/broken/<tool>-broken.csv` (T05 has month 13). Names the row and the problem 2 · generic error 1 · silently skips or accepts 0 | 2 | screenshot + error text |
| I4 Correction | Edit T05's amount and back; holdings update. In 2 minutes or less 2 · more than 2 minutes or needs a re-import 1 · not possible in the free version 0 | 2 | timed, hands-on log |

Dropped: "automatic sync" and "permanent API connection" (both describe the same API feature twice) and "manual import" (every tool has it, so it does not separate tools).

**Revision after the pilot (28.11.2026).** With a 1 % check on every euro value, all four tools lost points on staking and the swap only because they use intraday prices (T08 up to +3.3 %, T06 up to +3.1 %), not because anything was wrong. Their staking totals were all within 1 % (€17.74 to €17.85). The revised I2 scores what the tool got right or wrong, not its price provider.

**Beginner sentences.**
- I1: "Can you get your trades in without typing them by hand?"
- I2: "Does the tool understand your file correctly, so the tax figures start from the right data?"
- I3: "If something is wrong in your file, does the tool tell you where, or does it hide it?"
- I4: "Can you fix a wrong transaction quickly yourself?"

**Recording.** Not verified (for example, no time left) = empty cell with "not verified", no points. Feature absent = 0.

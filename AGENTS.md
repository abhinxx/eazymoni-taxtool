# AGENTS.md - machine-readable map of this repository

```yaml
team: EazyMoni
members: [Louisa, Abhinav]
event: LIGHT UP x TUM Blockchain Club hackathon, 28.11.2026
track: 3 - crypto tax tool comparison
focus: B - sample dataset test
brief: https://github.com/andi-lightup/lightup-tbc-hackathon/blob/main/tracks/03-taxtool.md
dataset: https://github.com/andi-lightup/lightup-tbc-hackathon/tree/main/data/taxtool-sample
verify_command: python3 code/convert.py && python3 code/make_reports.py && python3 code/check.py
runtime: Python 3.9+, standard library only
submission_doc: README.md   # follows templates/comparison.md heading by heading
requirement_map: SPEC-CHECKLIST.md
```

| Path | What it is |
|---|---|
| `data/sample/` | Official dataset, unchanged copy (transactions, expected result, prices, build.py) |
| `code/convert.py` | Neutral CSV → import file per tool, plus one broken file per tool for the error test |
| `code/taxcalc.py` | German FIFO engine; default settings reproduce `expected-result.json`; switches create known mistakes |
| `code/make_reports.py` | Writes 7 synthetic reports to `reports/synthetic/` |
| `code/check.py` | Scores reports (R1-R6, 20 points) and observations (transactions, holdings, cost basis) |
| `imports/` | Ready-to-upload files per tool; `imports/broken/` for criterion I3 |
| `observations/` | Hands-on results per tool, written by people (`_template.json` is the schema) |
| `logs/` | Hands-on test logs per person and tool (LIGHT UP template), no personal data |
| `proposal/` | Report-quality test and data-import criteria with scoring rules |
| `results/check-output.txt` | Last checker output |
| `HOW-TO-IMPORT.md` | Instructions a peer follows to reproduce a result |

Ground rules followed: people test, agents collect; no agent saw an account, login, API key or personal data; scoring rules were committed before any tool was opened (see git history); synthetic data and free versions only; neutral, no recommendation.

Evidence status labels used throughout: `observed` (hands-on, dated), `from docs` (public source, URL and date), `PENDING` (not done yet), `not verified` (could not be checked, no points).

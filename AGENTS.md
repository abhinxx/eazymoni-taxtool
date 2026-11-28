# AGENTS.md - machine-readable map of this repository

```yaml
team: EazyMoni
members: [Louisa, Abhinav]
event: LIGHT UP x TUM Blockchain Club hackathon, 28.11.2026
track: 3 - crypto tax tool comparison
focus: B - sample dataset test
brief: https://github.com/andi-lightup/lightup-tbc-hackathon/blob/main/tracks/03-taxtool.md
dataset: https://github.com/andi-lightup/lightup-tbc-hackathon/tree/main/data/taxtool-sample
verify_command: python3 code/convert.py && python3 code/make_reports.py && python3 code/check.py && python3 code/compare.py
runtime: Python 3.9+, standard library only
submission_doc: README.md   # follows templates/comparison.md heading by heading
results: results/COMPARISON.md   # generated; data in results/comparison.csv and .json
```

| Path | What it is |
|---|---|
| `data/sample/` | Official dataset, unchanged copy (transactions, expected result, prices, build.py) |
| `code/convert.py` | Neutral CSV → import file per tool, plus one broken file per tool for the error test |
| `code/taxcalc.py` | German FIFO engine; default settings reproduce `expected-result.json`; switches create known mistakes |
| `code/make_reports.py` | Writes 7 synthetic reports to `reports/synthetic/` |
| `code/check.py` | Scores reports (R1-R6, 20 points) and observations (transactions, holdings, cost basis) |
| `code/compare.py` | Every observation vs the expected result, 136 checks -> `results/` |
| `imports/` | Ready-to-upload files per tool; `imports/broken/` for criterion I3 |
| `observations/` | Hands-on results per tool: observed by the testers, numbers transcribed from their screenshots (`_template.json` is the schema) |
| `logs/` | Hands-on test logs per tool (LIGHT UP template), no personal data |
| `evidence/` | Screenshots named `<tool>-<what>.png`, referenced from observations; Blockpit's own export |
| `proposal/` | Report-quality test and data-import criteria with scoring rules |
| `results/` | COMPARISON.md (tables), comparison.csv/json (data), check-output.txt |

Ground rules followed: people test, agents collect; no agent logged into any account or saw a login, API key or personal data; the agent read tester screenshots with personal data blurred; scoring rules were committed before any tool was opened (see git history); synthetic data and free versions only; neutral, no recommendation.

Evidence status labels used throughout: `observed` (hands-on, dated), `from docs` (public source, URL and date), `not verified` (could not be checked, no points).

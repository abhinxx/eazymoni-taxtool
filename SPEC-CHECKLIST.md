# SPEC-CHECKLIST - every requirement of the brief and where it is met

Status: DONE, PENDING (needs hands-on or peer), PARTIAL. Source of each requirement in brackets.

| ID | Requirement (wording from the brief) | Where | Status |
|---|---|---|---|
| B1 | "Import the sample dataset into as many of the five tools as you can" [03-taxtool, focus B] | `imports/`, `observations/` | PENDING |
| B2 | Check 1 Import: "convert the file to the tool's import format and import it. Note how long it takes and which errors appear" [03-taxtool] | `code/convert.py`, `observations/*.json` → `import` | PARTIAL: converter done, imports pending |
| B3 | Check 2 Transactions: "all ten recognised with the right type, amount, date and euro value? How easy is it to correct one?" [03-taxtool] | `code/check.py` (free-version mode), `correction_test` | PARTIAL: checker done |
| B4 | Check 3 Holdings: "0.01 BTC, 0.009 ETH, 0 SOL" on 31.12.2025 [03-taxtool] | `code/check.py`, incl. cost basis | PARTIAL: checker done |
| B5 | Check 4 Free version: "what the free version shows and what it keeps behind a paywall" [03-taxtool] | `observations/*.json` → `free_vs_paid` | PENDING |
| B6 | "Propose clearer criteria for data import (import methods, error display, corrections)" [03-taxtool] | `proposal/data-import-criteria.md` | DONE |
| B7 | "Draft a test for the quality of the tax report (20 points)… what a correct report must show, which deviations count as errors, how many points each outcome" [03-taxtool] | `proposal/report-quality-test.md`, `code/check.py` | DONE |
| B8 | "Define every scoring rule before you look at any tool" [03-taxtool, ground rules] | git history: proposals committed before observations | DONE |
| S1 | "The current and proposed criteria side by side, with points" [What to submit 1] | `README.md` → Proposed change | DONE |
| S2 | "Results for the tools you tested, with sources, dates and your hands-on test logs" [2] | `README.md` table, `logs/` | PENDING |
| S3 | "Your data as CSV or JSON… with source and date" [3] | `observations/*.json`, `reports/synthetic/*.json`, `imports/*.csv` | PARTIAL |
| S4 | "Code, spreadsheet or mock-up, with three worked examples where it applies" [4] | `code/`; worked examples = 7 synthetic reports | DONE |
| S5 | "The outcome of a peer's attempt to reproduce one result using only your data and instructions" [5] | `README.md` → Maintenance and peer check | PENDING |
| W1 | Weights question, total stays 100 [repo README] | `README.md` → Weights answer | DONE |
| T1 | Submission follows `templates/comparison.md` [repo README] | `README.md` headings | DONE |
| T2 | Hands-on log per person and product, no personal data [templates/hands-on-test.md] | `logs/` | PENDING |
| G1 | People test, agents collect; agents never see accounts [ground rules] | `AGENTS.md` | DONE |
| G2 | Cite sources and test date [ground rules] | `code/convert.py` header, README | DONE |
| G3 | Explain, don't recommend [ground rules] | README wording | DONE |
| P1 | Upload repo and pitch deck by 17:00 [slides] | judge tool | PENDING |

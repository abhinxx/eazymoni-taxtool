# PEER REPRODUCTION - EazyMoni

Reproduced by: Arhan Alp, team To_the_moon, 2026-11-28 16:41 CET
Time spent: ~6 minutes
System: macOS 26.6.2 (build 25G83), Apple M1 (arm64), Python 3.14.6, git 2.50.1 (Apple Git-155)
Repo commit tested: 6a4d221

Step 2 import files rebuilt identically: PASS (5 imports + 5 broken files rebuilt, git status empty)
Step 3 synthetic scores match: PASS (01 20/20, 02 16/20, 03 17/20, 04 9/20, 05 18/20, 06 9/20, 07 14/20; blockpit/coinpanda/cointracking/divly "10/10 tx, 3/3 holdings"; coinfox "discontinued, not tested")
Step 4 comparison matches: PASS ("136 checks written"; CoinTracking 6/10, Blockpit 7/10, Divly 7/10, Coinpanda 9/10, all "hold 3/3 amt / 3/3 cb"; git status empty, so the step-3 reports were also byte-identical)
Step 5 expected result is the official file: PASS (byte-identical, SHA-256 767e91de5fa12dcf5f85b12de07f26d4d8e7d2cdb5741a86c37dd4b894d5fd92)
Step 6 screenshot spot-checks (3): PASS / PASS / PASS
- Divly T10: screenshot shows Loss -31.09 EUR (sale 2,232.11, cost 2,263.21); COMPARISON.md Divly "T10 taxable part" = -31.09
- Blockpit T08: screenshot shows +2,530.21 on the 1 ETH -> SOL trade; COMPARISON.md Blockpit "T08 gain" = 2,530.21
- Coinpanda holdings: screenshot shows BTC 0.01, ETH 0.009; COMPARISON.md Coinpanda BTC 0.01 / ETH 0.009

Step 7 instructions clear enough: mostly yes. A person could repeat the core test (convert, sign up, import, check T01-T10, record holdings, run check/compare). Unclear: the sign-up URLs and import menu routes are only in code/convert.py and COMPARISON.md, not in the steps; there's no schema or example for observations/<tool>.json; "Edit T05 and back, timed" is vague; it's not stated when to use the strict 1 % rule versus the revised totals rule.

Discrepancies: none

Notes:
- compare.py does not print the "(strict 1 % rule)" label, but its tx scores match the "strict 1 % rule" column in results/COMPARISON.md.
- make_reports.py / check.py don't run git status themselves; the clean status after step 4 confirms the reports were rebuilt identically.

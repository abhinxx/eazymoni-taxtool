"""Write the clearly labelled SYNTHETIC test reports used to prove the checker separates
correct from wrong reports. These are not outputs of any real tool.

Run: python3 code/make_reports.py   -> reports/synthetic/*.json
"""

import json
from decimal import Decimal
from pathlib import Path

from taxcalc import calculate

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "reports" / "synthetic"

CASES = {
    "01-correct": ({}, "Correct report: FIFO, swap taxed, staking income, one-year rule, Freigrenze."),
    "02-swap-tax-neutral": ({"swap_taxable": False}, "Swap ETH->SOL treated as tax-neutral. Headline total still 3,567.51."),
    "03-staking-missing": ({"staking_income": False}, "Staking rewards not reported as income."),
    "04-holding-rule-ignored": ({"holding_rule": False}, "One-year rule ignored: T10's 2024 lot counted as taxable."),
    "05-freigrenze-as-allowance": ({"freigrenze": "allowance"}, "EUR 1,000 treated as an allowance: only the excess taxed."),
    "06-lifo": ({"method": "LIFO"}, "LIFO instead of FIFO (BMF letter of 6 March 2025 requires FIFO)."),
    "07-summary-only": ({}, "Correct totals but no per-sale list (not traceable)."),
}


def clean(x):
    if isinstance(x, Decimal):
        return float(x)
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, list):
        return [clean(v) for v in x]
    return x


OUT.mkdir(parents=True, exist_ok=True)
for name, (kw, desc) in CASES.items():
    r = clean(calculate(**kw))
    if name == "07-summary-only":
        r.pop("disposals")
    doc = {"kind": "report", "tool": "SYNTHETIC " + name, "source": "synthetic (code/taxcalc.py)",
           "description": desc, "settings": kw, **r}
    (OUT / f"{name}.json").write_text(json.dumps(doc, indent=2) + "\n")
    print("wrote", (OUT / f"{name}.json").relative_to(ROOT))

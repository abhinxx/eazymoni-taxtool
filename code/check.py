"""EazyMoni checker: score a tax tool's output against the expected result of the sample dataset.

Usage
  python3 code/check.py                 # score everything: reports/**/*.json and observations/*.json
  python3 code/check.py <file.json>     # score one file

Two kinds of input (schema: observations/_template.json):
  * report JSON       -> the 20-point report-quality test (rules R1-R6, proposal/report-quality-test.md)
  * observation JSON  -> the free-version check (transactions recognised, holdings, cost basis)

Tolerance: 1 % on any euro figure (official README, "Differences you may see").
"not shown" (null / missing) is reported separately from "wrong".
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXP = json.load(open(ROOT / "data" / "sample" / "expected-result.json"))
TOL = 0.01

E = {
    "gain23": float(EXP["private_sales_section_23"]["gain_within_one_year_eur"]),   # 3567.51
    "free23": float(EXP["private_sales_section_23"]["gain_after_one_year_tax_free_eur"]),  # -338.24
    "tax23": float(EXP["private_sales_section_23"]["taxable_eur"]),                 # 3567.51
    "stake": float(EXP["other_income_section_22_no_3"]["staking_income_eur"]),      # 17.71
    "tax22": float(EXP["other_income_section_22_no_3"]["taxable_eur"]),             # 0.00
    "disp": {d["id"]: sum(float(l["gain_eur"]) for l in d["lots"]) for d in EXP["disposals"]},
    "hold": {a: (float(h["amount"]), float(h["cost_basis_eur"])) for a, h in EXP["holdings_31_12_2025"].items()},
}
EXPECTED_TYPES = {"T01": "buy", "T02": "buy", "T03": "buy", "T04": "staking_reward",
                  "T05": "staking_reward", "T06": "staking_reward", "T07": "sell", "T08": "swap",
                  "T09": "sell", "T10": "sell"}
EXPECTED_EUR = {"T01": 4565.80, "T02": 3017.61, "T03": 1436.42, "T04": 4.89, "T05": 6.64,
                "T06": 6.18, "T07": 3017.06, "T08": 3850.97, "T09": 4757.44, "T10": 3720.19}
PRICE_SENSITIVE = {"T04", "T05", "T06", "T08"}
# Known wrong cost bases and what they reveal (computed with code/taxcalc.py)
DIAGNOSIS = {("BTC", 913.16): "LIFO used instead of FIFO",
             ("ETH", 12.93): "LIFO used instead of FIFO",
             ("ETH", 0.0): "staking rewards not valued as income (cost basis 0)"}


def close(x, ref, tol=TOL):
    if x is None:
        return False
    if ref == 0:
        return abs(x) <= 0.5
    return abs(x - ref) <= abs(ref) * tol


def num(v):
    return None if v is None or v == "" else float(v)


# ---------------------------------------------------------------- report test (20 points)
def score_report(r):
    out = []  # (rule, max, points, verdict)
    g23, f23, t23 = num(r.get("section23_gain_within_one_year_eur")), num(r.get("section23_tax_free_gain_eur")), num(r.get("section23_taxable_eur"))
    st, t22 = num(r.get("staking_income_eur")), num(r.get("section22_taxable_eur"))
    disp = {d["id"]: d for d in (r.get("disposals") or [])}

    # R1 short-term gains, section 23 EStG
    if g23 is None:
        out.append(("R1 gains held <= 1 year (EUR 3,567.51)", 5, 0, "not shown"))
    elif close(g23, E["gain23"]):
        out.append(("R1 gains held <= 1 year (EUR 3,567.51)", 5, 5, "correct"))
    elif close(g23, E["gain23"], 0.05):
        out.append(("R1 gains held <= 1 year (EUR 3,567.51)", 5, 2.5, f"partial: {g23:.2f} (within 5 %)"))
    else:
        out.append(("R1 gains held <= 1 year (EUR 3,567.51)", 5, 0, f"wrong: {g23:.2f}"))

    # R2 one-year holding rule (T10 older lot tax-free, loss not offset)
    if f23 is not None and close(f23, E["free23"]) and close(g23, E["gain23"]):
        out.append(("R2 one-year rule: T10 lot from 2024 tax-free (-338.24)", 4, 4, "correct"))
    elif f23 is None and close(g23, E["gain23"]):
        out.append(("R2 one-year rule: T10 lot from 2024 tax-free (-338.24)", 4, 2, "partial: right total, tax-free part not shown"))
    elif g23 is not None and close(g23, E["gain23"] + E["free23"]):
        out.append(("R2 one-year rule: T10 lot from 2024 tax-free (-338.24)", 4, 0, "wrong: tax-free loss offset against taxable gains"))
    else:
        out.append(("R2 one-year rule: T10 lot from 2024 tax-free (-338.24)", 4, 0, "not shown" if f23 is None else f"wrong: {f23}"))

    # R3 swap is a disposal (revised after the pilot, see proposal/report-quality-test.md):
    # T08 must appear as a taxable sale (2 pts) and T08 + T09 must total 3,321.02 (2 pts).
    # The single figures depend on the tool's swap price; their sum does not.
    if not disp:
        out.append(("R3 swap taxed: T08 is a sale, T08 + T09 gain 3,321.02", 4, 0, "not shown (no per-sale list)"))
    else:
        p, notes = 0, []
        g8 = num(disp.get("T08", {}).get("gain_eur"))
        g9 = num(disp.get("T09", {}).get("gain_eur"))
        if g8 is not None and g8 > 0:
            p += 2
        else:
            notes.append("T08 missing (swap treated as tax-neutral)" if g8 is None else f"T08 {g8:.2f}")
        if g8 is not None and g9 is not None and close(g8 + g9, E["disp"]["T08"] + E["disp"]["T09"]):
            p += 2
        else:
            notes.append("T08 + T09 not 3,321.02")
        out.append(("R3 swap taxed: T08 is a sale, T08 + T09 gain 3,321.02", 4, p, "correct" if p == 4 else "wrong: " + "; ".join(notes)))

    # R4 staking income, section 22 no. 3 EStG, below EUR 256 Freigrenze
    if st is None or st == 0:
        out.append(("R4 staking income 17.71, taxable 0 (< EUR 256)", 3, 0, "missing: staking income not reported"))
    else:
        p = (2 if close(st, E["stake"]) else 0) + (1 if t22 is not None and close(t22, E["tax22"]) else 0)
        out.append(("R4 staking income 17.71, taxable 0 (< EUR 256)", 3, p, "correct" if p == 3 else f"partial: income {st}, taxable {t22}"))

    # R5 Freigrenze, not allowance
    if t23 is None:
        out.append(("R5 EUR 1,000 Freigrenze: taxable in full 3,567.51", 2, 0, "not shown"))
    elif close(t23, E["tax23"]):
        out.append(("R5 EUR 1,000 Freigrenze: taxable in full 3,567.51", 2, 2, "correct"))
    elif g23 is not None and close(t23, g23 - 1000):
        out.append(("R5 EUR 1,000 Freigrenze: taxable in full 3,567.51", 2, 0, "wrong: limit applied as an allowance (only excess taxed)"))
    else:
        out.append(("R5 EUR 1,000 Freigrenze: taxable in full 3,567.51", 2, 0, f"wrong: {t23}"))

    # R6 traceability: each sale lists its lots (date, cost, proceeds)
    if not disp:
        out.append(("R6 traceable: each sale lists lots with date, cost, proceeds", 2, 0, "not shown"))
    else:
        full = all(d.get("lots") and all(k in l for l in d["lots"] for k in ("acquired", "cost_eur", "proceeds_eur")) for d in disp.values())
        out.append(("R6 traceable: each sale lists lots with date, cost, proceeds", 2, 2 if full else 1, "correct" if full else "partial: sales listed without lots"))
    return out


# ---------------------------------------------------------------- free-version check
def score_observation(o):
    lines = []
    tx = o.get("transactions") or {}
    ok = 0
    for tid, typ in EXPECTED_TYPES.items():
        t = tx.get(tid)
        if not t:
            lines.append(f"  {tid}: not recorded")
            continue
        errs = []
        if t.get("type") != typ:
            errs.append(f"type {t.get('type')} (expected {typ})")
        if t.get("amount_ok") is False:
            errs.append("amount wrong")
        if t.get("date_ok") is False:
            errs.append("date wrong")
        v = num(t.get("eur_value"))
        # revised after the pilot: staking (T04-T06) and swap (T08) values depend on the tool's price
        # source; they are judged by the staking total and the T08 + T09 gain, not one by one
        if v is not None and tid not in PRICE_SENSITIVE and not close(v, EXPECTED_EUR[tid]):
            errs.append(f"EUR {v:.2f} vs {EXPECTED_EUR[tid]:.2f}")
        if errs:
            lines.append(f"  {tid}: " + ", ".join(errs))
        else:
            ok += 1
    hold = o.get("holdings_31_12") or {}
    hold_ok, hold_lines = 0, []
    for a, (amt, cb) in E["hold"].items():
        h = hold.get(a)
        if not h:
            hold_lines.append(f"  {a}: not recorded")
            continue
        ha, hc = num(h.get("amount")), num(h.get("cost_basis_eur"))
        amt_ok = ha is not None and abs(ha - amt) < 1e-8
        cb_ok = hc is None or close(hc, cb)
        hint = DIAGNOSIS.get((a, round(hc, 2))) if hc is not None else None
        if amt_ok and cb_ok:
            hold_ok += 1
            hold_lines.append(f"  {a}: ok" + ("" if hc is not None else " (cost basis not shown)"))
        else:
            hold_lines.append(f"  {a}: amount {ha} (exp {amt}), cost basis {hc} (exp {cb})" + (f" -> {hint}" if hint else ""))
    return ok, lines, hold_ok, hold_lines


def run(path):
    data = json.load(open(path))
    rel = Path(path).resolve().relative_to(ROOT)
    print(f"\n=== {rel}  [{data.get('tool', '?')}, {data.get('source', '?')}]")
    total = None
    if data.get("status") == "discontinued":
        print(f"Not tested: {data.get('note', 'discontinued')}")
        return rel, None, "discontinued, not tested"
    if data.get("kind") == "observation":
        ok, lines, hok, hlines = score_observation(data)
        print(f"Transactions recognised correctly: {ok}/10")
        for l in lines:
            print(l)
        print(f"Holdings 31.12.2025 correct: {hok}/3")
        for l in hlines:
            print(l)
        imp = data.get("import", {})
        print(f"Import: {imp.get('minutes')} min, first try: {imp.get('accepted_first_try')}, errors shown: {imp.get('errors_shown')}")
        if data.get("tax_report"):
            data = data["tax_report"]
        else:
            print("Tax report: not available in free version (report test not run)")
            return rel, None, f"{ok}/10 tx, {hok}/3 holdings"
    rules = score_report(data)
    total = sum(r[2] for r in rules)
    for name, mx, p, verdict in rules:
        print(f"  {p:>4}/{mx:<2} {name}: {verdict}")
    print(f"  REPORT QUALITY: {total}/20")
    return rel, total, ""


def main():
    files = sys.argv[1:] or sorted(str(p) for p in list(ROOT.glob("reports/**/*.json")) + list(ROOT.glob("observations/*.json")) if not p.name.startswith("_"))
    summary = [run(f) for f in files]
    print("\n=== SUMMARY")
    for rel, total, extra in summary:
        print(f"  {str(rel):<55} {('%s/20' % total) if total is not None else '-':>8}  {extra}")


if __name__ == "__main__":
    main()

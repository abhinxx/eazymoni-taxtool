"""Compare every hands-on observation with the official expected result.

Usage:  python3 code/compare.py
Reads:  data/sample/expected-result.json, observations/<tool>.json
Writes: results/comparison.json, results/comparison.csv, results/COMPARISON.md

Verdicts: match (within 1 %, official README) | deviation (> 1 %) | not visible (tool did not show it
in the free version or the testers did not capture it). "not visible" never counts as wrong.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXP = json.load(open(ROOT / "data/sample/expected-result.json"))
TOOLS = ["cointracking", "blockpit", "divly", "coinpanda"]
TOL = 0.01

EXP_EUR = {"T01": 4565.80, "T02": 3017.61, "T03": 1436.42, "T04": 4.89, "T05": 6.64, "T06": 6.18,
           "T07": 3017.06, "T08": 3850.97, "T09": 4757.44, "T10": 3720.19}
EXP_TYPE = {"T01": "buy", "T02": "buy", "T03": "buy", "T04": "staking_reward", "T05": "staking_reward",
            "T06": "staking_reward", "T07": "sell", "T08": "swap", "T09": "sell", "T10": "sell"}
G = {d["id"]: [float(l["gain_eur"]) for l in d["lots"]] for d in EXP["disposals"]}
EXP_GAIN = {"T07": G["T07"][0], "T08": G["T08"][0], "T09": G["T09"][0]}
T10_TAXABLE = sum(float(l["gain_eur"]) for d in EXP["disposals"] if d["id"] == "T10" for l in d["lots"] if not l["held_over_one_year"])
T10_FREE = sum(float(l["gain_eur"]) for d in EXP["disposals"] if d["id"] == "T10" for l in d["lots"] if l["held_over_one_year"])
HOLD = {a: (float(h["amount"]), float(h["cost_basis_eur"])) for a, h in EXP["holdings_31_12_2025"].items()}
GAIN23 = float(EXP["private_sales_section_23"]["gain_within_one_year_eur"])
STAKE = float(EXP["other_income_section_22_no_3"]["staking_income_eur"])


def verdict(obs, ref):
    if obs is None:
        return "not visible", None
    dev = 0.0 if ref == 0 else (obs - ref) / abs(ref) * 100
    ok = abs(obs - ref) <= 0.5 if ref == 0 else abs(obs - ref) <= abs(ref) * TOL
    return ("match" if ok else "deviation"), round(dev, 2)


rows = []  # flat comparison, one row per tool x check


def add(tool, group, check, expected, observed, ev, note=""):
    v, dev = verdict(observed, expected) if isinstance(expected, (int, float)) else (
        ("match" if observed == expected else ("not visible" if observed is None else "deviation")), None)
    rows.append({"tool": tool, "group": group, "check": check, "expected": expected, "observed": observed,
                 "deviation_pct": dev, "verdict": v, "evidence": ev, "note": note})


obs = {t: json.load(open(ROOT / f"observations/{t}.json")) for t in TOOLS}
for t, o in obs.items():
    ev = ", ".join(o["evidence"][:2])
    for tid in EXP_EUR:
        x = o["transactions"][tid]
        add(t, "1 transactions", f"{tid} type", EXP_TYPE[tid], x["type"], ev)
        add(t, "1 transactions", f"{tid} EUR value", EXP_EUR[tid], x["eur_value"], ev,
            "price-source sensitive (tool's own intraday price)" if tid in ("T04", "T05", "T06", "T08") else "")
    for a, (amt, cb) in HOLD.items():
        h = o["holdings_31_12"][a]
        add(t, "2 holdings 31.12.2025", f"{a} amount", amt, h["amount"], ev)
        add(t, "2 holdings 31.12.2025", f"{a} cost basis", cb, h["cost_basis_eur"], ev, h["cost_basis_source"])
    d = o["disposals"]
    for tid, g in EXP_GAIN.items():
        add(t, "3 gains per sale", f"{tid} gain", round(g, 2), d[tid], ev)
    add(t, "3 gains per sale", "T10 total gain (both lots)", round(T10_TAXABLE + T10_FREE, 2), d["T10"]["total"], ev)
    add(t, "3 gains per sale", "T10 taxable part (lot held < 1 year)", round(T10_TAXABLE, 2), d["T10"]["taxable"], ev,
        "shows whether the one-year rule is applied")
    # price-independent checks: swap value cancels out of T08 + T09; staking total is the reported figure
    s89 = None if d["T08"] is None or d["T09"] is None else round(d["T08"] + d["T09"], 2)
    add(t, "4 price-independent totals", "T08 + T09 gain (swap chain)", round(EXP_GAIN["T08"] + EXP_GAIN["T09"], 2), s89, ev,
        "swap price moves gain between T08 and T09; the sum must not change")
    st = [o["transactions"][k]["eur_value"] for k in ("T04", "T05", "T06")]
    add(t, "4 price-independent totals", "staking income total (section 22)", STAKE,
        None if None in st else round(sum(st), 2), ev)
    g23 = None
    if None not in (d["T07"], s89, d["T10"]["taxable"]):
        g23 = round(d["T07"] + s89 + d["T10"]["taxable"], 2)
    add(t, "4 price-independent totals", "short-term gains section 23 (derived from per-sale figures)", GAIN23, g23, ev,
        "needs the T10 split; tax report itself is paywalled")

# summary per tool
summary = {}
for t, o in obs.items():
    r = [x for x in rows if x["tool"] == t]
    tx_ok = sum(1 for tid in EXP_EUR if all(x["verdict"] == "match" for x in r if x["check"] in (f"{tid} type", f"{tid} EUR value")))
    tx_v2 = sum(1 for tid in EXP_EUR if all(x["verdict"] == "match" for x in r if x["check"] == f"{tid} type" or
                                         (x["check"] == f"{tid} EUR value" and tid not in ("T04", "T05", "T06", "T08"))))
    summary[t] = {
        "tool": o["tool"], "tester": o["tester"], "test_date": o["test_date"], "plan_seen": o["plan_seen"],
        "import_route": o["import"]["route"], "import_attempts": o["import"]["attempts"],
        "import_minutes": o["import"]["minutes"], "import_time": o["import"].get("time_raw"),
        "transactions_strict_1pct": f"{tx_ok}/10",
        "I2_points_strict": round(tx_ok * 0.3, 1),
        "transactions_revised_rule": f"{tx_v2}/10", "I2_points_revised": round(tx_v2 * 0.3, 1),
        "holdings_amounts": f"{sum(1 for x in r if x['check'].endswith('amount') and x['verdict'] == 'match')}/3",
        "holdings_cost_basis": f"{sum(1 for x in r if x['check'].endswith('cost basis') and x['verdict'] == 'match')}/3",
        "method_shown": o["method_shown"], "one_year_rule_visible_free": o["holding_period_split_shown"],
        "tax_report_2025": o["tax_report_2025"],
        "counts": {v: sum(1 for x in r if x["verdict"] == v) for v in ("match", "deviation", "not visible")},
        "anomalies": o["anomalies"], "evidence": o["evidence"],
    }

out = ROOT / "results"
json.dump({"expected_source": "data/sample/expected-result.json", "tolerance_pct": 1, "summary": summary, "rows": rows},
          open(out / "comparison.json", "w"), indent=2)
with open(out / "comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)


def fmt(v, check):
    return f"{v:g}" if check.endswith("amount") else f"{v:,.2f}"


def cell(t, check):
    x = next(x for x in rows if x["tool"] == t and x["check"] == check)
    if x["observed"] is None:
        return "not visible"
    val = x["observed"] if isinstance(x["observed"], str) else fmt(x["observed"], check)
    mark = {"match": "✅", "deviation": "❌"}[x["verdict"]]
    return f"{mark} {val}" + (f" ({x['deviation_pct']:+.1f} %)" if x["deviation_pct"] not in (None, 0.0) else "")


def table(checks, label):
    exp = {x["check"]: x["expected"] for x in rows}
    h = f"| {label} | Expected | " + " | ".join(summary[t]["tool"] for t in TOOLS) + " |\n|---|---|" + "---|" * len(TOOLS) + "\n"
    for c in checks:
        e = exp[c] if isinstance(exp[c], str) else fmt(exp[c], c)
        h += f"| {c} | {e} | " + " | ".join(cell(t, c) for t in TOOLS) + " |\n"
    return h


md = ["<!-- generated by code/compare.py from observations/*.json; do not edit by hand -->",
      "# Comparison: four tax tools vs the official expected result",
      "",
      "Generated tables. Verdict and scoring: `README.md`. "
      "Machine-readable: `results/comparison.json` (summary + every check), `results/comparison.csv` (one row per tool × check). "
      "✅ within 1 % · ❌ more than 1 % off · *not visible* = free version did not show it or it was not captured (never counted as wrong).",
      "",
      "## Summary",
      "",
      "| Tool | Tester | Import route | Import time (tester stopwatch) | Transactions, strict 1 % rule | Transactions, revised rule | Holdings amounts | Holdings cost basis | Method shown | One-year rule visible for free | Tax report 2025 |",
      "|---|---|---|---|---|---|---|---|---|---|---|"]
for t in TOOLS:
    s = summary[t]
    md.append(f"| {s['tool']} | {s['tester']} | {s['import_route']} | {s['import_time']} | {s['transactions_strict_1pct']} | {s['transactions_revised_rule']} | "
              f"{s['holdings_amounts']} | {s['holdings_cost_basis']} | {s['method_shown']} | {s['one_year_rule_visible_free']} | {s['tax_report_2025']} |")
md += ["", "Coinfox: discontinued, sign-up page says all features moved to CoinTracking (`evidence/coinfox-discontinued.png`).", ""]
md += ["## 1 Transactions (type and EUR value)", "", table([f"{k} type" for k in EXP_EUR], "Check"), "",
       table([f"{k} EUR value" for k in EXP_EUR], "Check"), "",
       "## 2 Holdings on 31.12.2025", "", table([f"{a} {k}" for a in HOLD for k in ("amount", "cost basis")], "Check"), "",
       "## 3 Gains per sale", "", table([f"{k} gain" for k in EXP_GAIN] + ["T10 total gain (both lots)", "T10 taxable part (lot held < 1 year)"], "Check"), "",
       "## 4 Price-independent totals", "",
       table(["T08 + T09 gain (swap chain)", "staking income total (section 22)", "short-term gains section 23 (derived from per-sale figures)"], "Check"), "",
       "## Anomalies", ""]
for t in TOOLS:
    for a in summary[t]["anomalies"]:
        md.append(f"- **{summary[t]['tool']}:** {a}")
(out / "COMPARISON.md").write_text("\n".join(md) + "\n")
print(f"{len(rows)} checks written")
for t in TOOLS:
    s = summary[t]
    print(f"{s['tool']:<13} tx {s['transactions_strict_1pct']} (strict 1 %), {s['transactions_revised_rule']} (revised)  hold {s['holdings_amounts']} amt / {s['holdings_cost_basis']} cb  {s['counts']}")

"""Small German crypto tax engine for the sample dataset, with switchable mistakes.

calculate(method="FIFO") reproduces data/sample/expected-result.json exactly (same rounding
as the official build.py). The other switches reproduce typical tool errors, so the checker
can be shown to catch them:

  method="LIFO"            last in, first out instead of FIFO
  swap_taxable=False       swap treated as tax-neutral (coin received inherits cost and date)
  staking_income=False     staking rewards not recorded as income (cost basis 0)
  holding_rule=False       one-year holding period ignored (everything taxable)
  freigrenze="allowance"   EUR 1,000 limit treated as an allowance (only the excess taxed)
"""

import csv
from collections import defaultdict
from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CENT = Decimal("0.01")


def eur(x):
    return x.quantize(CENT, ROUND_HALF_UP)


def one_year_later(d):
    try:
        return d.replace(year=d.year + 1)
    except ValueError:
        return d.replace(year=d.year + 1, day=28)


def load(path=ROOT / "data" / "sample" / "transactions.csv"):
    out = []
    for r in csv.DictReader(open(path, newline="")):
        for k in ("sent_amount", "received_amount", "eur_value"):
            r[k] = Decimal(r[k]) if r[k] else None
        r["date"] = datetime.fromisoformat(r["date_utc"].replace("Z", "+00:00")).date()
        out.append(r)
    return out


def calculate(method="FIFO", swap_taxable=True, staking_income=True, holding_rule=True,
              freigrenze="freigrenze", tax_year=2025):
    lots = defaultdict(list)  # asset -> [ [acquired, amount, cost] ]
    disposals, staking = [], []
    for t in load():
        d = t["date"]
        if t["type"] == "buy":
            lots[t["received_asset"]].append([d, t["received_amount"], t["sent_amount"]])
        elif t["type"] == "staking_reward":
            cost = t["eur_value"] if staking_income else Decimal(0)
            lots[t["received_asset"]].append([d, t["received_amount"], cost])
            if staking_income:
                staking.append({"id": t["id"], "date": d.isoformat(), "eur": t["eur_value"]})
        elif t["type"] == "swap" and not swap_taxable:
            # wrong treatment: move the ETH lots into SOL, keep cost and acquisition date
            moved = lots.pop(t["sent_asset"])[:]
            ratio = t["received_amount"] / t["sent_amount"]
            take, left = [], t["sent_amount"]
            for lot in moved:
                if left <= 0:
                    lots[t["sent_asset"]].append(lot)
                    continue
                part = min(left, lot[1])
                frac = part / lot[1]
                take.append([lot[0], part * ratio, lot[2] * frac])
                if part < lot[1]:
                    lots[t["sent_asset"]].append([lot[0], lot[1] - part, lot[2] * (1 - frac)])
                left -= part
            lots[t["received_asset"]].extend(take)
        else:  # sell, or swap treated correctly as a disposal
            proceeds, amount = t["eur_value"], t["sent_amount"]
            if t["type"] == "swap":
                lots[t["received_asset"]].append([d, t["received_amount"], t["eur_value"]])
            queue = lots[t["sent_asset"]]
            left, parts = amount, []
            while left > 0:
                lot = queue[0] if method == "FIFO" else queue[-1]
                part = min(left, lot[1])
                cost = lot[2] * part / lot[1]
                p = proceeds * part / amount
                over = d > one_year_later(lot[0])
                parts.append({"acquired": lot[0].isoformat(), "amount": part, "cost_eur": eur(cost),
                              "proceeds_eur": eur(p), "gain_eur": eur(p - cost),
                              "held_over_one_year": over,
                              "taxable": (not over) or (not holding_rule)})
                lot[1] -= part
                lot[2] -= cost
                left -= part
                if lot[1] == 0:
                    queue.remove(lot)
            disposals.append({"id": t["id"], "date": d.isoformat(), "type": t["type"],
                              "asset": t["sent_asset"], "amount": amount, "lots": parts})

    yr = [x for x in disposals if x["date"].startswith(str(tax_year))]
    gain_taxable_part = sum((p["gain_eur"] for x in yr for p in x["lots"] if p["taxable"]), Decimal(0))
    gain_free_part = sum((p["gain_eur"] for x in yr for p in x["lots"] if not p["taxable"]), Decimal(0))
    if freigrenze == "freigrenze":
        taxable23 = gain_taxable_part if gain_taxable_part >= 1000 else Decimal("0.00")
    else:
        taxable23 = max(gain_taxable_part - 1000, Decimal("0.00"))
    stake = sum((s["eur"] for s in staking if s["date"].startswith(str(tax_year))), Decimal(0))
    holdings = {a: {"amount": sum((l[1] for l in q), Decimal(0)),
                    "cost_basis_eur": eur(sum((l[2] for l in q), Decimal(0)))}
                for a, q in sorted(lots.items())}
    return {
        "section23_gain_within_one_year_eur": gain_taxable_part,
        "section23_tax_free_gain_eur": gain_free_part,
        "section23_taxable_eur": taxable23,
        "staking_income_eur": stake,
        "section22_taxable_eur": stake if stake >= 256 else Decimal("0.00"),
        "disposals": [{"id": x["id"], "gain_eur": sum((p["gain_eur"] for p in x["lots"]), Decimal(0)),
                       "lots": x["lots"]} for x in disposals],
        "holdings_31_12": holdings,
    }

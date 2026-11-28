"""Convert the neutral LIGHT UP sample dataset into each tax tool's import format.

Input:  data/sample/transactions.csv  (official, unchanged)
Output: imports/<tool>.csv            (one ready-to-upload file per tool)
Run:    python3 code/convert.py

Each mapping cites the public import documentation it follows (retrieved 2026-11-28).
A mapping marked UNVERIFIED has not yet been accepted by the tool; the hands-on log
records whether the import worked and what had to be changed.
"""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "sample" / "transactions.csv"
OUT = ROOT / "imports"

rows = list(csv.DictReader(open(SRC, newline="")))


def dt(t):
    """'2025-04-15T10:00:00Z' -> ('2025-04-15', '10:00:00')"""
    d, tm = t["date_utc"].rstrip("Z").split("T")
    return d, tm


def write(name, header, out_rows, delimiter=","):
    path = OUT / name
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter=delimiter)
        w.writerow(header)
        w.writerows(out_rows)
    print(f"{path.relative_to(ROOT)}: {len(out_rows)} rows")


# --- CoinTracking (also the first thing to try in Coinfox, a CoinTracking GmbH product) ---
# Source: https://cointracking.info/import/import_csv/ (11 fixed columns, date YYYY-MM-DD HH:MM:SS)
# Types used: Trade (buy, sell, swap), Staking (income).
ct = []
for t in rows:
    d, tm = dt(t)
    typ = "Staking" if t["type"] == "staking_reward" else "Trade"
    y, m, dd = d.split("-")
    # v2 (2026-11-28 hands-on): ISO dates were rejected ("Missing trade date" on all 10 rows);
    # CoinTracking shows DD.MM.YYYY HH:MM:SS, so use that.
    ct.append([typ, t["received_amount"], t["received_asset"], t["sent_amount"], t["sent_asset"],
               "", "", t["account"], "", t["id"], f"{dd}.{m}.{y} {tm}"])
ct_header = ["Type", "Buy Amount", "Buy Currency", "Sell Amount", "Sell Currency", "Fee",
             "Fee Currency", "Exchange", "Trade-Group", "Comment", "Date"]
write("cointracking.csv", ct_header, ct)
write("coinfox.csv", ct_header, ct)  # UNVERIFIED: Coinfox "Custom Importer"; fall back to its in-app template

# --- Coinpanda generic file ---
# Source: https://help.coinpanda.io/en/articles/3839231-import-of-generic-excel-file
# Type Trade (fiat side => imported as buy/sell), Receive + Label Staking. Net Worth = EUR value.
cp = []
for t in rows:
    d, tm = dt(t)
    if t["type"] == "staking_reward":
        cp.append([f"{d} {tm}", "Receive", "", "", t["received_amount"], t["received_asset"], "", "",
                   t["eur_value"], "EUR", "Staking", t["id"], ""])
    else:
        cp.append([f"{d} {tm}", "Trade", t["sent_amount"], t["sent_asset"], t["received_amount"],
                   t["received_asset"], "", "", t["eur_value"], "EUR", "", t["id"], ""])
write("coinpanda.csv", ["Timestamp (UTC)", "Type", "Sent Amount", "Sent Currency", "Received Amount",
                        "Received Currency", "Fee Amount", "Fee Currency", "Net Worth Amount",
                        "Net Worth Currency", "Label", "Description", "TxHash"], cp)

# --- Divly custom upload ---
# Source: https://divly.com/en/wallets-and-exchanges/Custom-Upload (Google Sheet template, CSV export)
# transaction_type Trade / Deposit with label "Staking Reward".
dv = []
for t in rows:
    d, tm = dt(t)
    hm = tm[:5]
    if t["type"] == "staking_reward":
        dv.append([d, hm, "Deposit", "Staking Reward", "", "", t["received_amount"], t["received_asset"],
                   "", "", t["id"], "staking reward"])
    else:
        dv.append([d, hm, "Trade", "", t["sent_amount"], t["sent_asset"], t["received_amount"],
                   t["received_asset"], "", "", t["id"], t["type"]])
write("divly.csv", ["date", "time (UTC)", "transaction_type", "label", "sent_amount", "sent_currency",
                    "received_amount", "received_currency", "fee_amount", "fee_currency", "tx_hash",
                    "custom_description"], dv)

# --- Blockpit Excel/CSV template (manual integration) ---
# Source: https://intercom.help/blockpit/en/articles/12137128 (template columns) and
# https://blockpit.io/help/en/q/custom-csv-import ("," or ";" separator). Labels: Trade, Staking.
# UNVERIFIED: date format; if rejected, download Blockpit's template in-app and paste these rows.
bp = []
for t in rows:
    d, tm = dt(t)
    y, m, dd = d.split("-")
    label = "Staking" if t["type"] == "staking_reward" else "Trade"
    bp.append([f"{dd}.{m}.{y} {tm}", "Exchange A", label, t["sent_asset"], t["sent_amount"],
               t["received_asset"], t["received_amount"], "", "", t["type"], t["id"]])
write("blockpit.csv", ["Date (UTC)", "Integration Name", "Label", "Outgoing Asset", "Outgoing Amount",
                       "Incoming Asset", "Incoming Amount", "Fee Asset (optional)",
                       "Fee Amount (optional)", "Comment (optional)", "Trx. ID (optional)"], bp,
      delimiter=";")

# --- Error-display test (criterion I3): same files with ONE deliberately broken row ---
# T05 gets an impossible date (month 13). A good tool names the row and the problem.
(OUT / "broken").mkdir(exist_ok=True)
for name in ("cointracking", "coinfox", "coinpanda", "divly", "blockpit"):
    src = (OUT / f"{name}.csv").read_text()
    bad = src.replace("2025-06-01", "2025-13-01").replace("01.06.2025", "01.13.2025")
    assert bad != src, name
    (OUT / "broken" / f"{name}-broken.csv").write_text(bad)
    print(f"imports/broken/{name}-broken.csv: T05 date set to month 13")

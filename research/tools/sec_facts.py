"""Pull a US filer's XBRL facts from SEC EDGAR and print the figures the
workbook's Inputs and Quality tabs need: trailing-twelve-month (TTM) income
lines and the latest balance-sheet lines.

    python3 sec_facts.py CIK TICKER [out_dir]

The download goes to out_dir/TICKER.json (default: a scratch folder of your
choice; do not commit it). SEC asks automated clients for a User-Agent with
contact details: a generic one is used here, so do not put personal details
in it.

TTM = latest fiscal year + year-to-date - prior year-to-date, picked from
10-K and 10-Q facts. Check every figure against the filing before relying on
it, and note on the sheet which lines are estimates.
"""
import json
import os
import sys
import urllib.request
from datetime import date

UA = "FundamentalValuation research script admin@example.com"

INCOME = {
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax"],
    "operating income": ["OperatingIncomeLoss"],
    "interest expense": ["InterestExpense", "InterestExpenseNonoperating", "InterestExpenseDebt"],
    "income tax": ["IncomeTaxExpenseBenefit"],
    "pre-tax income": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"],
    "net income": ["NetIncomeLoss"],
    "operating cash flow": ["NetCashProvidedByUsedInOperatingActivities"],
    "cost of revenue": ["CostOfRevenue", "CostOfGoodsAndServicesSold",
                        "CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization"],
    "gross profit": ["GrossProfit"],
}
BALANCE = [
    "CashAndCashEquivalentsAtCarryingValue",
    "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents",
    "ShortTermInvestments", "MarketableSecuritiesCurrent",
    "LongTermDebt", "LongTermDebtNoncurrent", "LongTermDebtCurrent", "DebtCurrent",
    "ShortTermBorrowings", "CommercialPaper",
    "OperatingLeaseLiability", "OperatingLeaseLiabilityNoncurrent",
    "OperatingLeaseLiabilityCurrent", "FinanceLeaseLiability",
    "ConstructionInProgressGross", "MinorityInterest",
    "Assets", "AssetsCurrent", "LiabilitiesCurrent",
]
PER_SHARE = ["EarningsPerShareDiluted", "WeightedAverageNumberOfDilutedSharesOutstanding"]


def fetch(cik, ticker, out_dir):
    path = os.path.join(out_dir, f"{ticker}.json")
    if not os.path.exists(path):
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json"
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req) as r, open(path, "wb") as f:
            f.write(r.read())
    return json.load(open(path))["facts"].get("us-gaap", {})


def series(facts, tag):
    if tag not in facts:
        return {}
    vals = list(facts[tag]["units"].values())[0]
    out = {}
    for x in sorted(vals, key=lambda x: x.get("filed", "")):
        if x.get("form") in ("10-K", "10-Q"):
            out[(x.get("start"), x["end"])] = x["val"]
    return out


def d(s):
    return date.fromisoformat(s)


def ttm(facts, tags):
    """TTM from the tag with the most recent data (companies switch tags)."""
    found = [r for r in (_ttm(facts, t) for t in tags) if r]
    return max(found, key=lambda r: r[1]) if found else None


def _ttm(facts, tag):
    for tag in [tag]:
        s = {k: v for k, v in series(facts, tag).items() if k[0]}
        if not s:
            continue
        latest = max(e for _, e in s)
        st, en = max((k for k in s if k[1] == latest), key=lambda k: (d(k[1]) - d(k[0])).days)
        span = (d(en) - d(st)).days
        if span > 350:
            return s[(st, en)], en, tag
        fy = [k for k in s if 350 < (d(k[1]) - d(k[0])).days < 380 and abs((d(k[1]) - d(st)).days) <= 3]
        py = [k for k in s if abs((d(k[1]) - d(en)).days + 365) <= 7
              and abs((d(k[1]) - d(k[0])).days - span) <= 7]
        if fy and py:
            return s[fy[-1]] + s[(st, en)] - s[py[-1]], en, tag
    return None


def main(cik, ticker, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    facts = fetch(cik, ticker, out_dir)
    print(f"== {ticker}: TTM ($m) ==")
    rows = {name: ttm(facts, tags) for name, tags in INCOME.items()}
    newest = max((r[1] for r in rows.values() if r), default="")
    for name, r in rows.items():
        flag = "" if r is None or r[1] == newest else "  STALE: no full-year figure for the latest period; estimate it"
        print(f"  {name:20s}", "n/a" if r is None else f"{r[0] / 1e6:12.1f}  to {r[1]}  ({r[2]}){flag}")
    print("== latest balance sheet ($m) ==")
    for tag in BALANCE:
        s = {k: v for k, v in series(facts, tag).items() if k[0] is None}
        if s:
            en = max(e for _, e in s)
            print(f"  {tag:60s} {s[(None, en)] / 1e6:12.1f}  at {en}")
    print("== per share (latest period) ==")
    for tag in PER_SHARE:
        s = series(facts, tag)
        if s:
            k = max(s, key=lambda k: (k[1], k[0] or ""))
            v = s[k]
            print(f"  {tag:60s} {v / 1e6 if v > 1e5 else v:12.3f}  {k[0]} to {k[1]}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "sec_facts")

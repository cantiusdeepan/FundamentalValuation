"""Independent engine for the workbook's Quality score v2 (Quality tab).

Recomputes every check and the blended 0-100 score from raw facts, so the
sheet's formulas can be verified. Run:  python3 quality_v2.py [data_dir]

Data (kept locally in data/, not in this public repo, because it includes
Intrinsiqq's proprietary quality scores): quality_data.json (Intrinsiqq score,
ROIC, gross margin, 5 annual operating margins), bal.json / inc.json /
cfo.json (statement lines, Powered by Intrinsiqq MCP) and sheet_inputs.json
(the workbook's Inputs G, J, K, AU, AV, AP, X, AA and the DCF base cost of
capital).

References for the checks:
- Intrinsiqq business quality score (intrinsiqq.com/methodology).
- Piotroski, J. (2000), "Value Investing: The Use of Historical Financial
  Statement Information to Separate Winners from Losers": F-score.
- Novy-Marx, R. (2013), "The Other Side of Value: The Gross Profitability
  Premium": gross profit / total assets.
- Asness, Frazzini and Pedersen, "Quality Minus Junk": profitability,
  growth, safety, payout.
- MSCI Quality Indexes methodology: ROE, debt to equity, earnings variability.

ROIC excludes construction in progress (Quality BP:BQ).
Weights and bands mirror Assumptions rows 56-104 of the workbook (OPINION).

Banks and lenders (a "bank" entry in quality_data.json; Assumptions rows
110-121, from 8 Dec 2026) keep the same weights with bank versions of the
checks that do not fit a bank: ROE minus cost of equity in the value-creation
slot, return on assets (net income / prior-year assets) in the gross
profitability slot, net margins in the durability slots, and equity / total
assets in the net-debt slot. Interest coverage and the F-score are left out.
"""
import json, os, sys

W = dict(intr=.40, roic=.15, gpa=.05, lvl=.04, trd=.03, stb=.03,
         nd=.05, cov=.05, f=.10, moat=.10)   # Assumptions B57:B66
MIN_FACT_CHECKS = 5
BANDS = {
    "roic": ([.15, .10, .05, 0], [100, 80, 60, 30, 0]),
    "gpa":  ([.50, .35, .20, .10], [100, 75, 50, 25, 0]),
    "lvl":  ([.30, .20, .10, .05], [100, 75, 50, 25, 0]),
    "trd":  ([.02, 0, -.02, -.05], [100, 75, 50, 25, 0]),
    "stb":  ([.90, .80, .65, .50], [100, 75, 50, 25, 0]),
    "nd":   ([0, 1, 2, 3], [100, 80, 60, 30, 0]),          # at most
    "cov":  ([20, 10, 5, 2.5], [100, 75, 50, 25, 0]),
    "roa":  ([.02, .015, .01, .005], [100, 75, 50, 25, 0]),   # banks
    "eqa":  ([.12, .10, .08, .06], [100, 75, 50, 25, 0]),     # banks
}
FLOAT_SET_ASIDE = {"BKNG": 11.67}   # $bn traveller float, BKNG Damodaran tab
NOT_MEANINGFUL_ROIC = {"BRK.B"}     # insurer


def ge(x, key):
    th, pts = BANDS[key]
    return next((p for t, p in zip(th, pts) if x >= t), pts[-1])


def le(x, key):
    th, pts = BANDS[key]
    return next((p for t, p in zip(th, pts) if x <= t), pts[-1])


def roic_ex_cip(roic, op_income, tax, cip):
    """ROIC with construction in progress (assets not yet in service) taken
    out of invested capital. Invested capital is implied from the reported
    ROIC: NOPAT / ROIC, with NOPAT = TTM operating income x (1 - tax)."""
    nopat = op_income * (1 - tax)
    if not cip or nopat <= 0:
        return roic
    ic = nopat / roic
    return roic if ic - cip <= 0 else nopat / (ic - cip)


def fscore(b, i, cfo, drop_ltd=False):
    """Piotroski's nine checks; missing data is skipped and the score is
    scaled to 9 (needs at least 7 checks)."""
    (TA, CA, CL, L, S), (TA1, CA1, CL1, L1, S1), (TA2, *_rest) = b
    (R, GP, NI), (R1, GP1, NI1) = i
    if drop_ltd:
        L = L1 = None
    have = lambda *v: all(x is not None for x in v)
    checks = [
        NI / TA1 > 0,
        cfo > 0,
        NI / TA1 > NI1 / TA2,
        cfo > NI,
        (L / TA <= L1 / TA1) if have(L, L1) else None,
        (CA / CL > CA1 / CL1) if have(CA, CL, CA1, CL1) else None,
        S <= S1,
        (GP / R > GP1 / R1) if have(GP, GP1) else None,
        R / TA1 > R1 / TA2,
    ]
    ok = [c for c in checks if c is not None]
    return None if len(ok) < 7 else sum(ok) / len(ok) * 9


def bank_score(x, X, AA):
    """Bank scorecard: om holds net margins; x["bank"] the bank facts."""
    b, p = x["bank"], {}
    if x["q"] is not None:
        p["intr"] = x["q"]
    p["roic"] = ge(b["roe"] - b["ke"], "roic")
    p["gpa"] = ge(b["ni"] / b["ta_prior"], "roa")
    om = x["om"]
    avg = sum(om) / len(om)
    p["lvl"] = ge(avg, "lvl")
    p["trd"] = ge(om[0] - avg, "trd")
    p["stb"] = ge(0 if avg <= 0 else max(0, min(om) / avg), "stb")
    p["nd"] = ge(b["equity"] / b["ta"], "eqa")
    p["moat"] = (X + AA) / 2 * 20
    if len([k for k in p if k != "moat"]) < MIN_FACT_CHECKS:
        return None, p
    return sum(p[k] * W[k] for k in p) / sum(W[k] for k in p), p


def score(t, d, bal, inc, cfo, sheet):
    x = d[t]
    G, J, K, AU, AV, AP, X, AA = sheet["inputs_G_J_K_AU_AV_AP_X_AA"][t]
    if "bank" in x:
        return bank_score(x, X, AA)
    wacc = sheet["wacc_years_1_5"][t]
    p = {}
    if x["q"] is not None:
        p["intr"] = x["q"]
    if x["roic"] is not None and t not in NOT_MEANINGFUL_ROIC:
        p["roic"] = ge(roic_ex_cip(x["roic"], G, sheet["tax_inputs_I"][t],
                                   sheet["construction_in_progress_bn"].get(t))
                       - wacc, "roic")
    if t in bal and inc[t][0][1] is not None:
        p["gpa"] = ge(inc[t][0][1] / bal[t][0][0], "gpa")
    if x["om"]:
        om = x["om"]
        avg = sum(om) / len(om)
        p["lvl"] = ge(avg, "lvl")
        p["trd"] = ge(om[0] - avg, "trd")
        p["stb"] = ge(0 if avg <= 0 else max(0, min(om) / avg), "stb")
    nd = K + AU + AV - J + FLOAT_SET_ASIDE.get(t, 0)
    p["nd"] = le(nd / G, "nd") if G > 0 else (100 if nd <= 0 else 0)
    if K <= 0.01 * G:
        p["cov"] = 100                    # debt immaterial
    elif AP is not None:
        p["cov"] = ge(AP, "cov")
    if t in bal:
        f = fscore(bal[t], inc[t], cfo[t], drop_ltd=t in NOT_MEANINGFUL_ROIC)
        if f is not None:
            p["f"] = f / 9 * 100
    p["moat"] = (X + AA) / 2 * 20
    if len([k for k in p if k != "moat"]) < MIN_FACT_CHECKS:
        return None, p
    return sum(p[k] * W[k] for k in p) / sum(W[k] for k in p), p


def main(data_dir):
    ld = lambda n: json.load(open(os.path.join(data_dir, n)))
    d, bal, inc, cfo, sheet = (ld("quality_data.json"), ld("bal.json"),
                               ld("inc.json"), ld("cfo.json"),
                               ld("sheet_inputs.json"))
    for t in d:
        s, _ = score(t, d, bal, inc, cfo, sheet)
        print(f"{t:6s} {'n/a' if s is None else f'{s:6.2f}'}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else
         os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))

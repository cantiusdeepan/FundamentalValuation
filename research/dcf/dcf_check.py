"""Independent check of a stock's three DCF rows in the workbook (DCF tab).

Recomputes bear / base / bull value per share and the weighted value with
Damodaran's exact mechanics (see CLAUDE.md), from the stock's Inputs facts and
its DCF story, so the sheet's formulas can be verified. Run:

    python3 dcf_check.py stock.json [more.json ...]

Each JSON file (keep it outside the repo, e.g. in a scratch folder) holds:

    {"ticker": "RMD", "price": 237.14,            # live price in USD
     "rf": 0.0474, "erp": 0.0419,                 # Assumptions RiskFree, ERP
     "country_debt_share": 0.6667,                # Assumptions CountryDebtShare
     "weights": [0.3, 0.5, 0.2],                  # WeightBear/Base/Bull
     "failure": [0, 0],                           # FailureProb, FailureProceeds
     "convergence_year": 5,
     "inputs": {"F": 5.733, "G": 1.893, "I": 0.208, "J": 1.011, "K": 0.41,
                "M": 0.1434, "Q": 0.0059, "AJ": 0.8569, "AK": 0.25,
                "AN": 0.002186, "AU": 0.201, "AV": 0, "AW": 0, "AX": 0,
                "AY": 0.011, "BC": 0},
     "story": {"Bear": [g1, g2_5, target_margin, s2c_1_5, s2c_6_10, roic],
               "Base": [...], "Bull": [...]}}

g1 may also be a list of the five growth rates for years 1-5 (g2_5 is then
ignored). Optional Inputs letters: R (country risk premium), AO (lambda;
leave out to let beta carry country risk), AL and AM (interest expense and
average maturity, for the market value of debt, Inputs AQ).

Inputs letters are the Inputs tab columns (USD bn, shares in bn). Leases signed but not started (BC) are deducted in the bridge
only, as CLAUDE.md requires.
"""
import json
import sys


def market_debt(s, kd):
    """Inputs AQ: market value of debt, Damodaran's way, when interest
    expense (AL) and average maturity (AM) are given; book debt otherwise."""
    K, AL, AM = s["K"], s.get("AL"), s.get("AM")
    if not K or not AL or not AM:
        return K
    return AL * (1 - (1 + kd) ** -AM) / kd + K / (1 + kd) ** AM


def wacc(s, price, rf, erp, cds):
    """Cost of equity = rf + beta x ERP + (lambda, or beta) x country risk
    premium (Inputs R, AO); terminal beta 1.0, with the same lambda."""
    kd = rf + cds * s["AN"] + s["Q"]
    debt = market_debt(s, kd) + s["AU"] + s.get("AV", 0)   # leases are debt
    mcap = price * s["M"]
    beta = s["AJ"] * (1 + (1 - s["AK"]) * debt / mcap)
    w = debt / (debt + mcap)
    crp, lam = s.get("R", 0), s.get("AO")
    w1 = ((1 - w) * (rf + beta * erp + (beta if lam is None else lam) * crp)
          + w * kd * (1 - s["AK"]))
    wt = ((1 - w) * (rf + erp + (1.0 if lam is None else lam) * crp)
          + w * kd * (1 - s["AK"]))
    return kd, w1, wt


def operating_value(g1, g25, m1, mt, s1, s2, roic, R0, te, tm, w1, wt, gt,
                    cy=5, p_fail=0.0, proceeds=0.0):
    """g1 is year-1 growth and g25 the growth for years 2-5, or g1 is a list
    of the five growth rates for years 1-5 (then g25 is ignored)."""
    g5 = list(g1) if isinstance(g1, (list, tuple)) else [g1] + [g25] * 4
    g = g5 + [g5[4] - (g5[4] - gt) * k / 5 for k in range(1, 6)]
    rev = [R0]
    for x in g:
        rev.append(rev[-1] * (1 + x))
    rev11 = rev[10] * (1 + gt)
    pv, df = 0.0, 1.0
    for t in range(1, 11):
        m = m1 if t == 1 else (mt + (m1 - mt) * (cy - t) / cy if t < cy else mt)
        tax = te if t <= 5 else te + (tm - te) * (t - 5) / 5
        ebit = rev[t] * m
        nxt = rev[t + 1] if t < 10 else rev11
        reinv = (nxt - rev[t]) / (s1 if t <= 5 else s2)
        w = w1 if t <= 5 else w1 + (wt - w1) * (t - 5) / 5
        df /= 1 + w
        pv += (ebit * (1 - tax) if ebit > 0 else ebit) * df - reinv * df
    roic = roic or wt
    tv = rev11 * mt * (1 - tm) * (1 - gt / roic) / (wt - gt)
    v = pv + tv * df
    return v * (1 - p_fail) + v * p_fail * proceeds


def run(cfg):
    s, rf = cfg["inputs"], cfg["rf"]
    kd, w1, wt = wacc(s, cfg["price"], rf, cfg["erp"], cfg["country_debt_share"])
    m1 = (s["G"] + s["AU"] * kd) / s["F"]          # lease interest added back
    bridge = (s["J"] + s.get("AW", 0) - s["K"] - s["AU"] - s.get("AV", 0)
              - s.get("AX", 0) - s.get("AY", 0) - s.get("BC", 0))
    p_fail, proceeds = cfg.get("failure", [0, 0])
    out = {}
    for k, (g1, g25, mt, s1, s2, roic) in cfg["story"].items():
        op = operating_value(g1, g25, m1, mt, s1, s2, roic, R0=s["F"],
                             te=s["I"], tm=s["AK"], w1=w1, wt=wt, gt=rf,
                             cy=cfg.get("convergence_year", 5),
                             p_fail=p_fail, proceeds=proceeds)
        out[k] = (op + bridge) / s["M"]
    wb, wm, wu = cfg["weights"]
    out["Weighted"] = wb * out["Bear"] + wm * out["Base"] + wu * out["Bull"]
    return dict(next_year_margin=m1, wacc_1_5=w1, wacc_terminal=wt, **out)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        cfg = json.load(open(path))
        r = run(cfg)
        print(cfg["ticker"], "  ".join(f"{k} {v:.4f}" if abs(v) < 1 else f"{k} {v:.2f}"
                                       for k, v in r.items()))

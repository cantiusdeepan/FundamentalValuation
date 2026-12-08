"""Independent check of the workbook's "Bank valuation" tab (equity model for
banks and lenders, from 8 Dec 2026).

For a bank, debt and deposits are raw material rather than funding, so the
firm DCF (research/dcf/dcf_check.py) does not fit. Following Damodaran's
approach to financial-service firms, the tab values equity directly:

- Book equity grows at the rate set for years 1-5, fading linearly to
  terminal growth (= risk-free rate) by year 10. At a steady capital ratio
  this is the growth in regulatory capital needed to fund loan growth.
- ROE: year 1 = today's ROE; then
  roe_t = target + (roe_1 - target) x (cy - t) / cy until the convergence
  year cy, target afterwards (the margin rule of the firm DCF).
- Net income_t = ROE_t x book equity_{t-1};
  FCFE_t = net income_t - (book equity_t - book equity_{t-1}).
- Cost of equity = rf + beta x ERP + (lambda, or beta) x country risk
  premium, flat in years 1-5, linear to the terminal cost of equity (beta
  1.0, same lambda) by year 10.
- Terminal value = ROE_T x book equity_10 x (1 - g / ROE_T) / (Ke_T - g);
  blank terminal ROE means ROE_T = Ke_T (growth adds no value).
- Failure: value x (1 - p) + value x p x proceeds.

Run:  python3 bank_equity_check.py bank.json [more.json ...]

Each JSON file (keep it outside the repo, e.g. in a scratch folder) holds:

    {"ticker": "NU", "rf": 0.0474, "erp": 0.0419, "beta": 0.97,
     "crp": 0.0305, "lambda": 1, "book_equity": 13.25, "roe_1": 0.319,
     "shares": 4.905, "weights": [0.3, 0.5, 0.2], "failure": [0, 0.5],
     "convergence_year": 5,
     "story": {"Bear": [[g1, g2, g3, g4, g5], target_roe, terminal_roe],
               "Base": [...], "Bull": [...]}}
"""
import json
import sys


def cost_of_equity(rf, erp, beta, crp, lam):
    ke1 = rf + beta * erp + (beta if lam is None else lam) * crp
    ket = rf + erp + (1.0 if lam is None else lam) * crp
    return ke1, ket


def equity_value(g5, roe1, roe_tgt, roe_term, bv0, ke1, ket, gt, cy=5,
                 p_fail=0.0, proceeds=0.0):
    g = list(g5) + [g5[4] + (gt - g5[4]) * k / 5 for k in range(1, 6)]
    bv = [bv0]
    for x in g:
        bv.append(bv[-1] * (1 + x))
    pv, df = 0.0, 1.0
    for t in range(1, 11):
        roe = roe1 if t == 1 else (roe_tgt if t >= cy
                                   else roe_tgt - (roe_tgt - roe1) * (cy - t) / cy)
        fcfe = roe * bv[t - 1] - (bv[t] - bv[t - 1])
        ke = ke1 if t <= 5 else ke1 + (ket - ke1) * (t - 5) / 5
        df /= 1 + ke
        pv += fcfe * df
    roe_t = roe_term or ket
    tv = 0.0 if ket <= gt else roe_t * bv[10] * (1 - gt / roe_t) / (ket - gt)
    v = pv + tv * df
    return v * (1 - p_fail) + v * p_fail * proceeds


def run(cfg):
    ke1, ket = cost_of_equity(cfg["rf"], cfg["erp"], cfg["beta"],
                              cfg.get("crp", 0), cfg.get("lambda"))
    p_fail, proceeds = cfg.get("failure", [0, 0])
    out = {}
    for k, (g5, tgt, term) in cfg["story"].items():
        out[k] = equity_value(g5, cfg["roe_1"], tgt, term, cfg["book_equity"],
                              ke1, ket, cfg["rf"], cfg.get("convergence_year", 5),
                              p_fail, proceeds) / cfg["shares"]
    wb, wm, wu = cfg["weights"]
    out["Weighted"] = wb * out["Bear"] + wm * out["Base"] + wu * out["Bull"]
    return dict(ke_1_5=ke1, ke_terminal=ket, **out)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        cfg = json.load(open(path))
        r = run(cfg)
        print(cfg["ticker"], "  ".join(f"{k} {v:.4f}" if abs(v) < 1 else f"{k} {v:.2f}"
                                       for k, v in r.items()))

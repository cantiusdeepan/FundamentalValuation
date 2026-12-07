"""Compare our original DCF mechanics with Damodaran's exact ones, on NVIDIA.

One FCFF engine with switches for each mechanical difference between the
original "Tech Value Buy Ladder" DCF and Damodaran's NvidiaJensenEffect.xlsx
(19 Nov 2026). It produces the numbers on the "Method comparison (NVDA)" tab:

  View 1 (Section A, column G): Damodaran's inputs, switching one of his
          mechanics at a time to ours (each item alone, and cumulative).
  View 2 (Section A, column H): our NVDA base inputs, moving step by step
          from our original mechanics to the ones the workbook now uses.
  View 3 (Section C): with the new mechanics, Damodaran's inputs changed
          one group at a time into our base inputs.

Credit: the method and Damodaran's inputs are Aswath Damodaran's, from
"The Cost of Human Frailty: Nvidia's Jensen Huang Test!" (Musings on
Markets, 19 Nov 2026) and the spreadsheet linked from it:
https://aswathdamodaran.blogspot.com/2026/11/the-cost-of-human-frailty-nvidias.html
This file is our independent re-implementation, not his code.

Units: $bn and bn shares; output is value per share in $.
Run: python method_comparison.py
"""


def value_per_share(p):
    """FCFF value per share with switchable mechanics.

    p['margin']  'dam': year-1 margin p['m1'], converging linearly to the
                 target by year p['cy'];  'old': linear from p['m0'] to the
                 target over 10 years.
    p['taxmove'] True: effective tax in years 1-5, linear to marginal by
                 year 10, terminal at marginal; False: effective throughout.
    p['lag']     True: reinvestment = (Rev[t+1] - Rev[t]) / S/C (one-year
                 lag); False: (Rev[t] - Rev[t-1]) / S/C.
    """
    rev0, gt = p["rev0"], p["rf"]
    w1, wT = p["w1"], p["wT"]
    g = p["g"]
    growth = [g[t - 1] if t <= 5 else g[4] + (gt - g[4]) * (t - 5) / 5 for t in range(1, 11)]
    rev = [rev0]
    for t in range(10):
        rev.append(rev[-1] * (1 + growth[t]))
    rev.append(rev[10] * (1 + gt))

    tm = p["tm"]
    pv, df = 0.0, 1.0
    for t in range(1, 11):
        if p["margin"] == "dam":
            if t == 1:
                m = p["m1"]
            elif t >= p["cy"]:
                m = tm
            else:
                m = tm + (p["m1"] - tm) * (p["cy"] - t) / p["cy"]
        else:
            m = p["m0"] + (tm - p["m0"]) * t / 10
        tx = p["te"] if (not p["taxmove"] or t <= 5) else p["te"] + (p["tmg"] - p["te"]) * (t - 5) / 5
        ebit = rev[t] * m
        after_tax = ebit * (1 - tx) if ebit > 0 else ebit  # losses are not taxed
        sc = p["sc1"] if t <= 5 else p["sc2"]
        reinvest = (rev[t + 1] - rev[t]) / sc if p["lag"] else (rev[t] - rev[t - 1]) / sc
        w = w1 if t <= 5 else w1 + (wT - w1) * (t - 5) / 5
        df /= 1 + w
        pv += (after_tax - reinvest) * df

    terminal_tax = p["tmg"] if p["taxmove"] else p["te"]
    tv = rev[11] * tm * (1 - terminal_tax) * (1 - gt / p["roic"]) / (wT - gt)
    operating = pv + tv * df
    equity = (operating + p["cash"] + p["stakes"] - p["debt"] - p["leases"]
              - p["commit"] - p["mi"] - p["other"])
    return equity / p["shares"]


# Damodaran's inputs, Jensen as CEO (NvidiaJensenEffect.xlsx); his published value is $199.49.
DAMODARAN = dict(
    rev0=302.970, rf=0.0495, w1=0.0979, wT=0.09, g=[0.45, 0.2, 0.2, 0.2, 0.2],
    tm=0.50, cy=5, margin="dam", m1=0.65, m0=0.6647,
    te=0.175, tmg=0.25, taxmove=True, sc1=1.2067, sc2=1.2067, lag=True, roic=0.12,
    cash=56.586, stakes=51.157, debt=33.366, leases=4.985, commit=446.513, mi=1.558,
    other=0, shares=24.315,
)

# Our NVDA base inputs (Q3 FY27) with our original mechanics.
M1_LEASE_ADJUSTED = 0.6615782035407362  # (239.1 + 5.0 x pre-tax Kd) / 361.808
OURS_ORIGINAL = dict(
    rev0=361.808, rf=0.0474, w1=0.11026871039440331, wT=0.08891936308396094,
    g=[0.7, 0.06, 0.06, 0.06, 0.06], tm=0.55, cy=5, margin="old",
    m1=239.1 / 361.808, m0=239.1 / 361.808,
    te=0.165, tmg=0.25, taxmove=False, sc1=2.0, sc2=2.0, lag=False, roic=0.20,
    cash=97.731, stakes=0, debt=32.371, leases=0, commit=0, mi=0, other=0, shares=24.186,
)


def view1():
    base = value_per_share(DAMODARAN)
    items = [("margin path", dict(margin="old")), ("tax stays effective", dict(taxmove=False)),
             ("no reinvestment lag", dict(lag=False)), ("leases not debt", dict(leases=0)),
             ("stakes not added", dict(stakes=0)), ("minority not deducted", dict(mi=0))]
    p, rows = dict(DAMODARAN), []
    for name, kw in items:
        alone = value_per_share(dict(DAMODARAN, **kw)) - base
        p = dict(p, **kw)
        rows.append((name, alone, value_per_share(p)))
    return base, rows


def view2():
    steps = [("margin converges by year 5", dict(margin="dam")),
             ("tax moves to marginal", dict(taxmove=True)),
             ("one-year reinvestment lag", dict(lag=True)),
             ("S/C 2.5 in years 6-10", dict(sc2=2.5)),
             ("leases as debt, lease interest added back", dict(leases=5.0, m1=M1_LEASE_ADJUSTED)),
             ("equity stakes outside cash flows", dict(stakes=64.805114)),
             ("minority interests", dict(mi=1.558)),
             ("expected loss on partner guarantee", dict(other=0.05 * 124))]
    p = dict(OURS_ORIGINAL)
    start = value_per_share(p)
    rows = []
    for name, kw in steps:
        p = dict(p, **kw)
        rows.append((name, value_per_share(p)))
    return start, rows


def view3():
    steps = [("commitments not debt (5% guarantee loss)", dict(commit=0, other=6.2)),
             ("Q3 balance sheet", dict(cash=53.512 - 10 + 44.219 + 9.27711, stakes=65.528,
                                       debt=32.371, leases=5.0, mi=1.558, shares=24.186)),
             ("risk-free 4.74%, tax 16.5%", dict(rf=0.0474, te=0.165)),
             ("cost of capital 11.03% / 8.89%", dict(w1=0.11026871039440331, wT=0.08891936308396094)),
             ("growth 70% then 6% on Q3 revenue", dict(rev0=361.808, g=[0.7, 0.06, 0.06, 0.06, 0.06])),
             ("margin 66% to 55%", dict(m1=M1_LEASE_ADJUSTED, tm=0.55)),
             ("sales-to-capital 2.0 / 2.5", dict(sc1=2.0, sc2=2.5)),
             ("terminal ROIC 20%", dict(roic=0.20))]
    p = dict(DAMODARAN)
    rows = [("Damodaran rebuilt", value_per_share(p))]
    for name, kw in steps:
        p = dict(p, **kw)
        rows.append((name, value_per_share(p)))
    return rows, p


if __name__ == "__main__":
    base, rows = view1()
    print(f"View 1: Damodaran's inputs and mechanics: {base:.2f}")
    for name, alone, cum in rows:
        print(f"  {name:28} alone {alone:+7.2f}   cumulative {cum:7.2f}")

    start, rows = view2()
    print(f"\nView 2: our NVDA base, original mechanics: {start:.2f}")
    prev = start
    for name, v in rows:
        print(f"  {name:45} {v:7.2f}  {v - prev:+6.2f}")
        prev = v

    rows, ours = view3()
    print("\nView 3: Damodaran's inputs to ours, new mechanics")
    prev = None
    for name, v in rows:
        change = "" if prev is None else f"{v - prev:+6.2f}"
        print(f"  {name:45} {v:7.2f}  {change}")
        prev = v
    print(f"\nHis cost of capital on our base: {value_per_share(dict(ours, w1=0.0979, wT=0.09)):.2f}")
    print(f"All commitments as debt on our base: {value_per_share(dict(ours, commit=446.513, other=0)):.2f}")

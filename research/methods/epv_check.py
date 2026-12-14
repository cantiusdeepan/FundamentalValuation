"""Independent check of the Methods tab's Greenwald EPV columns (AF:AI), added 14 Dec 2026.

Earnings power value (Bruce Greenwald, Value Investing: From Graham to Buffett and Beyond, 2001): what the
business is worth if it never grows. Here:
  normalised operating income = TTM revenue x 5-year average operating margin (Quality Q) + the lease add-back
                                the DCF uses (DCF R - Inputs G)
  EPV ($/share) = [normalised operating income x (1 - marginal tax) / cost of capital (years 1-5, DCF base row)
                   + the DCF base-case bridge (equity value - operating value)] / diluted shares
  Banks: net income / cost of equity / shares.
  Perpetual growth the price implies, at the base-case terminal ROIC r (Damodaran's value-of-growth formula):
      price x shares - bridge = NOPAT x (1 - g / r) / (WACC - g)  ->  g = (OV x WACC - NOPAT) / (OV - NOPAT / r)
Reference only: EPV is not in the blended fair value (see CLAUDE.md, Dashboard signal).
Inputs are the sheet values read on 14 Dec 2026; rerun with fresh values after a change.
Columns: ticker, revenue, 5-yr avg margin, lease add-back, marginal tax, WACC 1-5, bridge ($bn), shares (bn),
price, terminal ROIC | sheet EPV, sheet implied growth.  Bank row: ticker bank NI Ke shares price | sheet."""
D = """TSM 150.01 0.459000 0.000000 0.2 0.12373582 94.250000 5.186 330.97 0.150000 | 104.01 0.116
MSFT 346.445 0.441800 1.479838 0.25 0.09884392 -80.569555 7.446 439.91 0.200000 | 146.66 0.078
ASML 42.74 0.330200 0.022160 0.258 0.10557617 13.670000 0.3835 1313.11 0.180000 | 294.68 0.096
GOOG 471.098 0.297200 1.327547 0.25 0.08959734 107.127513 12.368 264.8 0.250000 | 104.32 0.065
AMZN 797.455 0.072200 5.501532 0.25 0.09015056 -131.891601 10.929 252.39 0.140000 | 35.95 0.084
NVDA 361.808 0.459800 0.347905 0.25 0.11022381 -443.204856 24.186 127.53 0.200000 | 28.58 0.091
META 241.605 0.365400 1.741241 0.25 0.08934644 -226.324514 2.573 687.34 0.180000 | 205.74 0.068
AVGO 89.104 0.370000 0.080636 0.25 0.10987080 -36.769000 4.887 350.8 0.150000 | 38.64 0.106
AAPL 478.834 0.313200 0.695406 0.25 0.10251232 42.456000 14.72 338.65 0.250000 | 77.77 0.088
AMD 45.436 0.094720 0.123352 0.25 0.11022041 6.565000 1.661 420.28 0.150000 | 22.09 0.109
COST 303.154 0.036100 0.141655 0.25 0.07983169 11.120000 0.4444 1048.88 0.180000 | 259.37 0.069
RMS 17.465 0.406900 0.000000 0.2583 0.08045178 11.794600 0.10497 1326.26595 0.250000 | 736.5 0.047
V 45.903 0.630820 0.048052 0.25 0.08081281 -8.778000 1.882 429.4 0.250000 | 138.37 0.061
MA 36.288 0.554600 0.046529 0.25 0.08066637 -14.307000 0.876 661.33 0.250000 | 197.76 0.061
ISRG 11.578 0.278860 0.009039 0.25 0.08328392 6.497000 0.3516 402.67 0.200000 | 101.4 0.072
CPRT 4.722 0.373460 0.004546 0.25 0.08112479 2.166000 0.9308 32.02 0.150000 | 19.89 0.049
BRK.B 381.073 0.128820 0.271787 0.25 0.08219617 447.723870 2.12835 560.72 0.100000 | 421.98 0.065
RACE 8.103 0.266960 0.000000 0.2781 0.08045840 0.201000 0.1759 409.04 0.250000 | 111.48 0.064
MCO 8.176 0.400560 0.033557 0.25 0.08030905 -6.015000 0.1733 474.99 0.250000 | 143.58 0.059
ORLY 18.988 0.202920 0.154990 0.25 0.07613815 -10.103000 0.8122 90.59 0.250000 | 36.17 0.047
BKNG 29.027 0.289120 0.036387 0.25 0.08210009 -17.661000 0.7526 155.47 0.240000 | 78.84 0.044
RYAAY 17.109 0.096100 0.000000 0.15 0.07916131 0.535000 0.5188 59.54 0.120000 | 35.06 0.054
NFLX 49.735 0.231000 0.127592 0.25 0.07855194 -10.941000 4.195 61.89 0.150000 | 23.83 0.059
RMD 5.733 0.298100 0.011006 0.25 0.08303392 0.389000 0.1434 237.14 0.180000 | 111.05 0.057
AMS 7.28 0.195640 0.007070 0.25 0.08307926 -2.866000 0.4313 66.8739953 0.140000 | 23.31 0.065
MELI 38.523 0.109020 0.235737 0.333 0.11967471 1.460000 0.0507 1456.27 0.180000 | 516.39 0.102
NU bank 3.61 0.118543 4.905 12.62 | 6.21 -"""

bad = 0
for line in D.splitlines():
    left, right = line.split('|')
    v = left.split(); s = right.split()
    t = v[0]
    if v[1] == 'bank':
        ni, ke, sh, px = map(float, v[2:6])
        epv, g = ni / ke / sh, None
    else:
        rev, m, lease, tm, w, br, sh, px, r = map(float, v[1:10])
        nopat = (rev * m + lease) * (1 - tm)
        epv = max(0.0, (nopat / w + br) / sh)
        ov = px * sh - br
        g = (ov * w - nopat) / (ov - nopat / r) if ov > nopat / r else None
    e_s = float(s[0]); g_s = None if s[1] == '-' else float(s[1])
    ok = abs(epv - e_s) < 0.01 and (g is None and g_s is None or g is not None and g_s is not None and abs(g - g_s) < 0.0006)
    bad += not ok
    gs = f"{g:6.1%}" if g is not None else '   n/a'
    print(f"{t:6} EPV {epv:9.2f} (sheet {e_s:9.2f})  price/EPV {px / epv:5.1f}x  implied growth {gs}  {'OK' if ok else 'MISMATCH'}")
print('mismatches:', bad)

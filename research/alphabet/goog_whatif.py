"""GOOG tab rebuilt from research/dcf/dcf_check.py mechanics plus the tab's bridge
(SpaceX at Damodaran's ~$98 a share with a bear haircut, Anthropic at Damodaran's $77, other stakes),
then the NVDA-style what-ifs on the Q3 2026 10-Q.
Run: python3 goog_whatif.py [price] [spacex value per share, default 98 = Damodaran's IPO valuation]
(pass the live SpaceX price as the second argument to value the stake at market, as before 12 Dec 2026)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'dcf'))
from dcf_check import wacc, operating_value

PRICE = float(sys.argv[1]) if len(sys.argv) > 1 else 268.34
SPACEX_VAL = float(sys.argv[2]) if len(sys.argv) > 2 else 98.0   # Damodaran, June 2026 (secondary sources)
S = dict(F=471.098, G=158.5, I=0.181, J=265.098, K=126.118, M=12.368, Q=0.006,
         AJ=1.0207, AK=0.25, AN=0.002186, AL=3.076, AM=13.7, AU=24.2, AV=0)
RF, ERP, CDS = 0.0474, 0.0419, 2 / 3
MKT_EQ, SPACEX_IN_J = 90.384, 75.2
SPACEX_SH, ANTH_SH, ANTH_VAL, ANTH_PAID = 0.55504356, 1.8, 77.0, 10.0
PRIVATE_ALL, ANTH_CARRY = 135.23, 124.3
PREF, NCI = 19.25, 6.9
LEASE_NS = (130.5, 2, 15)          # undiscounted, years to start, term
STORY = {'Bear': [0.10, 0.06, 0.22, 0.6, 1.2, None],
         'Base': [0.20, 0.14, 0.32, 0.7, 1.7, 0.25],
         'Bull': [0.25, 0.18, 0.35, 0.9, 2.0, 0.30]}
HAIRCUT = {'Bear': 0.20, 'Base': 0.0, 'Bull': 0.0}   # SpaceX only
W = {'Bear': 0.20, 'Base': 0.50, 'Bull': 0.30}


def value(story=STORY, w=W, G=None, rev_cut=0.0, margin_shift=0.0, s2c_shift=(0.0, 0.0),
          claims=None, roic=None):
    s = dict(S, G=G if G is not None else S['G'])
    kd, w1, wt = wacc(s, PRICE, RF, ERP, CDS)
    az, ba, bb = LEASE_NS
    lease_ns = az / bb * (1 - (1 + kd) ** -bb) / kd / (1 + kd) ** ba
    m1 = (s['G'] + s['AU'] * kd) / s['F']
    spacex = SPACEX_SH * SPACEX_VAL
    other = (MKT_EQ - SPACEX_IN_J) + (PRIVATE_ALL - ANTH_CARRY)
    out = {}
    for k, (g1, g25, mt, s1, s2, r) in story.items():
        if roic and k in roic:
            r = roic[k]
        g1x = (1 + g1) * (1 - rev_cut) - 1
        op = operating_value(g1x, g25, m1, mt + margin_shift, s1 + s2c_shift[0], s2 + s2c_shift[1], r,
                             R0=s['F'], te=s['I'], tm=s['AK'], w1=w1, wt=wt, gt=RF)
        bridge = (s['J'] - MKT_EQ - ANTH_PAID + spacex * (1 - HAIRCUT[k]) + ANTH_SH * ANTH_VAL + other
                  - s['K'] - s['AU'] - lease_ns - PREF - NCI - (claims or {}).get(k, 0))
        out[k] = (op + bridge) / s['M']
    out['Weighted'] = sum(w[k] * out[k] for k in story)
    return out


def show(label, r, ref=None):
    s = '  '.join(f"{k} {v:7.2f}" for k, v in r.items())
    d = f"  (weighted {r['Weighted'] - ref['Weighted']:+.2f}, base {r['Base'] - ref['Base']:+.2f})" if ref else ''
    print(f"{label:66s} {s}{d}")


def commitments_pv(sched, r):
    """Damodaran's lease converter (his NVIDIA spreadsheet): years 1-5 as given, 'year 6 and beyond'
    as an annuity of round(b6 / average of years 1-5) years after year 5, or one payment in year 6."""
    pv = sum(v / (1 + r) ** (i + 1) for i, v in enumerate(sched[:5]))
    b6 = sched[5]
    n = round(b6 / (sum(sched[:5]) / 5)) if b6 > 0 else 0
    return pv + ((b6 / n * (1 - (1 + r) ** -n) / r) / (1 + r) ** 5 if n > 0 else b6 / (1 + r) ** 6)


if __name__ == '__main__':
    KD = 0.054857                                   # pre-tax cost of debt (Inputs S8)
    REM = 924.4 - 213.4                             # purchase commitments after the first 12 months
    FWD = 21.1 / 3                                  # forward funding commitment, years 1-3
    own = [213.4 + FWD, 0.85 * REM / 4 + FWD, 0.85 * REM / 4 + FWD, 0.85 * REM / 4, 0.85 * REM / 4, 0.15 * REM]
    OWN, PART = commitments_pv(own, KD), commitments_pv([0] + [70.8 / 5] * 5, KD)
    print(f"Own commitments PV {OWN:.1f} (estimate), partner backstops PV {PART:.1f}")
    before = value()
    show('Before 10 Dec 2026', before)
    # 10 Dec 2026, normal-scrutiny treatment (your choice: Alphabet is not under NVIDIA's investigations):
    # accrued fines in every scenario; partner backstops at an expected loss of 100% / 5% / 0%;
    # further legal costs $10bn / $5bn / 0; Alphabet's own commitments a memo only.
    adopted = dict(G=157.976, claims={'Bear': 13.807 + 57.3 + 10, 'Base': 13.807 + 0.05 * 57.3 + 5,
                                      'Bull': 13.807})
    then = value(**adopted)
    show('Adopted 10-12 Dec (sheet 12 Dec at $264.80: 103.30 / 328.30 / 471.89 / 326.37)', then, before)
    # 15 Dec 2026 (your choice: no leniency on backstops): partner backstops counted in full in every scenario.
    adopted = dict(G=157.976, claims={'Bear': 13.807 + 57.3 + 10, 'Base': 13.807 + 57.3 + 5,
                                      'Bull': 13.807 + 57.3})
    now = value(**adopted)
    show('Adopted 15 Dec, backstops in full (sheet: 103.31 / 323.99 / 467.39 / 322.87)', now, then)
    show(' NVDA-style package (own commitments as debt everywhere), not adopted',
         value(G=157.976, claims={k: 13.807 + 57.3 + 800.9 + 10 for k in W}), now)
    print('\nOne at a time, from before (every scenario)')
    show(' operating income 157.98 (GAAP + $1.0bn DMA fines)', value(G=157.976), before)
    show(' accrued fines and settlements $13.8bn', value(claims={k: 13.807 for k in W}), before)
    show(' partner backstops and guarantees ($70.8bn)', value(claims={k: PART for k in W}), before)
    show(' own commitments ($924.4bn + $21.1bn forward funding)', value(claims={k: OWN for k in W}), before)
    show(' expected further legal costs $10bn', value(claims={k: 10 for k in W}), before)
    print('\nFurther what-ifs, from the adopted story')
    show(' search revenue -10% (about -5% of total)', value(rev_cut=0.05, **adopted), now)
    show(' search revenue -20% (about -10% of total)', value(rev_cut=0.10, **adopted), now)
    show(' sales-to-capital -0.2 in years 1-5 (overinvestment)', value(s2c_shift=(-0.2, 0), **adopted), now)
    show(' return on capital after year 10: 12% (his NVIDIA choice)', value(roic={'Base': 0.12, 'Bull': 0.12}, **adopted), now)
    show(' target margin 2 points lower (depreciation)', value(margin_shift=-0.02, **adopted), now)
    show(' default weights 30/50/20', value(w={'Bear': .3, 'Base': .5, 'Bull': .2}, **adopted), now)

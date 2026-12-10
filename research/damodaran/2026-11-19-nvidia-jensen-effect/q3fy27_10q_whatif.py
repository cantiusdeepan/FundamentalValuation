"""Run: python3 q3fy27_10q_whatif.py

NVDA tab rebuilt from research/dcf/dcf_check.py mechanics, plus the tab's
scenario haircut and guarantee cost; then what-ifs for the Q3 FY27 10-Q worries."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'dcf'))
from dcf_check import wacc, operating_value

S = dict(F=361.808, G=239.09, I=0.165, J=97.731, K=32.371, M=24.186, Q=0.006,
         AJ=1.5046, AK=0.25, AN=0.0022, AL=0.801, AM=10.7, AU=6.342, AV=0)
PRICE = float(sys.argv[1]) if len(sys.argv) > 1 else 126.31   # live price moves the beta a little
RF, ERP, CDS = 0.0474, 0.0419, 2 / 3
LISTED, PLACE_PAID, PLACE_VAL, PRIVATE = 44.219, 10.0, 0.120482 * 77, 65.528
STAKES = LISTED + PLACE_VAL + PRIVATE
STORY = {'Bear': [0.40, -0.05, 0.42, 2.0, 2.0, None],
         'Base': [0.50, 0.06, 0.55, 2.0, 2.5, 0.20],
         'Bull': [0.60, 0.12, 0.62, 2.5, 3.0, 0.25]}
HAIRCUT = {'Bear': 0.30, 'Base': 0.0, 'Bull': 0.0}
GUAR = {'Bear': 124.0, 'Base': 6.2, 'Bull': 0.0}
W = {'Bear': 0.35, 'Base': 0.50, 'Bull': 0.15}


def value(story=STORY, haircut=HAIRCUT, guar=GUAR, w=W, rev_cut=0.0,
          margin_shift=0.0, extra_claims=0.0, s2c_shift=0.0, minority=0.0):
    kd, w1, wt = wacc(S, PRICE, RF, ERP, CDS)
    lease_ns = 74 / 15 * (1 - (1 + kd) ** -15) / kd / (1 + kd) ** 3
    m1 = (S['G'] + S['AU'] * kd) / S['F']
    cash_debt = S['J'] - LISTED
    out = {}
    for k, (g1, g25, mt, s1, s2, roic) in story.items():
        g1x = (1 + g1) * (1 - rev_cut) - 1           # permanent revenue level cut
        op = operating_value(g1x, g25, m1, mt + margin_shift, s1 + s2c_shift,
                             s2 + s2c_shift, roic, R0=S['F'], te=S['I'], tm=S['AK'],
                             w1=w1, wt=wt, gt=RF)
        bridge = (cash_debt - PLACE_PAID + STAKES * (1 - haircut[k]) - guar[k]
                  - S['K'] - S['AU'] - lease_ns - minority - extra_claims)
        out[k] = (op + bridge) / S['M']
    out['Weighted'] = sum(w[k] * out[k] for k in story)
    return out


def show(label, r, ref=None):
    s = '  '.join(f"{k} {v:7.2f}" for k, v in r.items())
    d = f"  (weighted {r['Weighted'] - ref['Weighted']:+.2f}, base {r['Base'] - ref['Base']:+.2f})" if ref else ''
    print(f"{label:62s} {s}{d}")


# The story adopted on 10 Dec 2026 (the user's choice, at least as cautious as Damodaran):
# all China and South-East-Asia-headquartered revenue out (9%), his commitments method in every
# scenario on Q3 FY27 numbers (partners $121.5bn, NVIDIA's own $393.3bn excluding the leases
# already counted), $10bn of export-control fines, weights 35/50/15, November stake gain not counted.
PARTNERS_PV, OWN_PV, FINES = 121.5, 393.3, 10.0
CAUTIOUS = dict(story={'Bear': [1.4 * 0.91 - 1, -0.05, 0.42, 2.0, 2.0, None],
                       'Base': [1.5 * 0.91 - 1, 0.06, 0.55, 2.0, 2.5, 0.20],
                       'Bull': [1.6 * 0.91 - 1, 0.12, 0.62, 2.5, 3.0, 0.25]},
                guar={'Bear': PARTNERS_PV, 'Base': PARTNERS_PV, 'Bull': PARTNERS_PV},
                extra_claims=OWN_PV + FINES)


def commitments_pv(sched, r=0.0549):
    """Damodaran's lease converter: years 1-5 as given, 'year 6 and beyond' as an annuity of
    round(b6 / average of years 1-5) years after year 5, or one payment in year 6."""
    pv = sum(v / (1 + r) ** (i + 1) for i, v in enumerate(sched[:5]))
    b6 = sched[5]
    n = round(b6 / (sum(sched[:5]) / 5)) if b6 > 0 else 0
    return pv + ((b6 / n * (1 - (1 + r) ** -n) / r) / (1 + r) ** 5 if n > 0 else b6 / (1 + r) ** 6)


if __name__ == '__main__':
    # Q3 FY27 10-Q commitments by fiscal year (rem. FY27, FY28, FY29, FY30, FY31, FY32+), leases excluded
    own = [82, 221, 101, 18, 12, 10]
    print(f"NVIDIA's own commitments PV {commitments_pv(own):.1f}; partners ($150bn over years 2-6) PV "
          f"{commitments_pv([0, 30, 30, 30, 30, 30]):.1f}")
    show('Adopted 10 Dec 2026 (sheet: 44.30 / 147.81 / 251.37 / 127.12)', value(**CAUTIOUS))
    print()
    now = value()
    show('Sheet after 10-Q facts (should be 67.21/185.67/299.72/161.32)', now)
    show('Before: minority 1.6, no leases-not-started (old facts approx)', value(minority=1.558, extra_claims=-42.2), now)
    print()
    show('Weights 35/45/20 (CLAUDE.md, tab note)', value(w={'Bear': .35, 'Base': .45, 'Bull': .20}), now)
    print('\nChina / proxy clean-up')
    show(' A1 lose China DC + SE-Asia HQ revenue (~$16bn/yr, -3%)', value(rev_cut=0.03), now)
    show(' A2 lose all China + SE-Asia HQ revenue (~$50bn/yr, -9%)', value(rev_cut=0.09), now)
    show(' A3 A1 + target margin 1 point lower (tariff, compliance)', value(rev_cut=0.03, margin_shift=-0.01), now)
    show(' A4 export-control fine $10bn (not tax-deductible)', value(extra_claims=10), now)
    show(' A5 fine $25bn', value(extra_claims=25), now)
    print('\nCircular financing')
    show(' B1 expected guarantee loss 20% of $124bn in base (5% now)', value(guar={'Bear': 124, 'Base': 24.8, 'Bull': 0}), now)
    show(' B2 neocloud $32bn cloud commitments as debt (PV ~$25bn)', value(extra_claims=25), now)
    show(' B3 base stake haircut 20% (private marks, lock-ups)', value(haircut={'Bear': .3, 'Base': .2, 'Bull': 0}), now)
    show(' B4 receivables: 5% credit loss on $81bn', value(extra_claims=0.05 * 81.033), now)
    show(' B5 longer terms tie up capital: sales-to-capital -0.5', value(s2c_shift=-0.5), now)
    show(' B6 vendor-financed demand fades: revenue -10% every year', value(rev_cut=0.10), now)
    show(' B7 Damodaran: partner commitments in full in base ($124bn)', value(guar={'Bear': 124, 'Base': 124, 'Bull': 0}), now)
    print('\nCombined "worried" case: A1+A3 margin, A4, B1, B2, B3, B4')
    worried = value(rev_cut=0.03, margin_shift=-0.01, extra_claims=10 + 25 + 4.05,
                    guar={'Bear': 124, 'Base': 24.8, 'Bull': 0},
                    haircut={'Bear': .3, 'Base': .2, 'Bull': 0})
    show(' Worried', worried, now)
    show(' Worried + B6 (vendor-financed demand fades, -10%)', value(rev_cut=0.127, margin_shift=-0.01, extra_claims=39.05,
         guar={'Bear': 124, 'Base': 24.8, 'Bull': 0}, haircut={'Bear': .3, 'Base': .2, 'Bull': 0}), now)
    # what base path does $126 imply?
    print('\nWhat the price implies (base story, other inputs unchanged)')
    for g in (0.06, 0.03, 0.0, -0.03, -0.05):
        st = dict(STORY); st['Base'] = [0.50, g, 0.55, 2.0, 2.5, 0.20]
        print(f'   years 2-5 growth {g:+.0%}: base {value(story=st)["Base"]:.2f}')

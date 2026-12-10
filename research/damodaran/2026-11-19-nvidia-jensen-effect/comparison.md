# Damodaran's NVIDIA model (19 Nov 2026) vs our "NVDA Damodaran" tab

Credit: the method and every Damodaran figure below come from Aswath Damodaran,
[The Cost of Human Frailty: Nvidia's Jensen Huang Test!](https://aswathdamodaran.blogspot.com/2026/11/the-cost-of-human-frailty-nvidias.html)
(*Musings on Markets*, 19 Nov 2026), and the spreadsheet linked from it. See
`README.md`.

Written 6 Dec 2026. The same table, with live links, is Step 10 of the "NVDA Damodaran" tab in the Tech Value Buy Ladder Google Sheet.

## Inputs side by side

| Item | Damodaran: Jensen as CEO | Damodaran: replacement CEO | Our base |
|---|---|---|---|
| Numbers as of | 12 months to Jul 2026 (Q2 FY27) | same | 12 months to Oct 2026 (Q3 FY27) |
| Trailing revenue | $303.0bn | $303.0bn | $361.8bn |
| Revenue growth, next year | 45% | 40% | 70% |
| Revenue growth, years 2-5 | 20% a year | 20% a year | 6% a year |
| Revenue in year 10 | $1,527bn | $1,475bn | $1,003bn |
| Operating margin, next year to year 5 | 65% to 50% | 60% to 50% | 64% to 55% |
| Sales-to-capital | 1.21 (R&D capitalised, one-year lag) | 1.21 | 2.0, then 2.5 |
| Cost of capital, years 1-5 / after year 10 | 9.79% / 9.0% | same | 11.03% / 8.89% |
| Return on capital after year 10 | 12% | 12% | 20% |
| Debt deducted | $486.4bn, incl. $446.5bn PV of own and partner commitments | same | $45.1bn (debt, leases, minority interests, expected guarantee loss) |
| Cash and stakes added | $107.7bn | same | $162.5bn |
| **Value per share** | **$199.49** | **$190.57** | **$211.35** |

## Bridge from his $199.49 to our base

`method_comparison.py` rebuilds both models with his mechanics, which every stock in the workbook now uses; it reproduces his value at $199.54. Each step changes one group of inputs, and the order of the steps changes how the total splits between them. (`bridge_to_our_model.py` is the earlier bridge, built before we adopted his mechanics.)

| Step | Value | Change |
|---|---|---|
| Damodaran, Jensen as CEO (rebuilt) | $199.54 | |
| Commitments not counted as debt (5% expected loss on partner guarantee) | $217.65 | +$18.11 |
| Q3 balance sheet (cash, stakes, Anthropic placement) | $221.12 | +$3.47 |
| Risk-free 4.74% and tax 16.5% | $217.86 | -$3.26 |
| Cost of capital 11.03% to 8.89% | $207.07 | -$10.79 |
| Growth 70% then 6% on the Q3 base | $167.17 | -$39.91 |
| Margin 66% to 55% | $182.11 | +$14.94 |
| Sales-to-capital 2.0, then 2.5 | $185.97 | +$3.87 |
| Return on capital after year 10: 20% | $211.35 | +$25.38 |

## What we changed after reading his model

- **Minority interests:** $1.6bn is now deducted, taken from his inputs.
- **Partner commitments:** we use his $124bn present value. The base case expects a 5% loss on them; the bear case counts them in full as debt, as he does.
- **Not adopted, NVIDIA's own purchase commitments as debt** ($322.5bn present value): in our model these are future cost of goods, already inside the operating margin. Adopting this would cut our base by about $13 a share.
- **Not adopted, his 9.79% cost of capital:** it would add about $10 a share to our base.

Result at the time: our bear moved from $71.75 to $67.59, our base from $207.14 to $207.03, and our weighted value from $185.26 to $183.74.

## Adopting his mechanics for every stock (6 Dec 2026)

After this comparison we moved the whole workbook to his exact mechanics, keeping our conventions (three weighted scenarios, bottom-up beta, implied ERP, risk-free = 10-year Treasury minus the US default spread, terminal beta 1.0, explicit terminal ROIC, diluted shares). The "Method comparison (NVDA)" tab explains each difference and marks each parameter FACT or OPINION.

On our NVDA base inputs, step by step from our original mechanics (`method_comparison.py`, view 2):

| Step | Value | Change |
|---|---|---|
| Our original mechanics | $225.04 | |
| Margin: next-year margin, converging to the target by year 5 | $221.03 | -$4.01 |
| Tax moves from effective to marginal over years 6-10 | $204.85 | -$16.18 |
| Reinvestment one year ahead of growth | $208.74 | +$3.89 |
| Sales-to-capital 2.5 in years 6-10 | $209.17 | +$0.42 |
| Leases as debt, lease interest added back to operating income | $208.99 | -$0.18 |
| Equity stakes valued outside the cash flows | $211.67 | +$2.68 |
| Minority interests deducted | $211.61 | -$0.06 |
| Expected loss on the OpenAI lease guarantee | $211.35 | -$0.26 |

Now: NVDA bear $71.40, base $211.35, bull $337.80; weighted (35/45/20) $187.66; blended buy threshold $185.02. The Dashboard signal stays at Buy.

Still not adopted: R&D capitalisation, NVIDIA's own purchase commitments as debt (would take our base to $193.14) and his 9.79% cost of capital (would take it to $221.79).

## Q3 FY27 10-Q (filed 9 Dec 2026)

Facts updated on the NVDA tab and Inputs (10 Dec 2026), checked with
`q3fy27_10q_whatif.py`, which rebuilds the tab from `research/dcf/dcf_check.py`:

- Operating leases $6.342bn (was $5.0bn from the Q2 10-Q).
- $74bn of data-center leases signed but not yet started, counted as lease debt in the bridge only, as for Alphabet: 3 years to start and a 15-year term (opinions), present value $42.2bn.
- No minority interests on NVIDIA's balance sheet: the $1.6bn taken from Damodaran's inputs is removed.
- Interest expense $0.801bn TTM, average debt maturity 10.7 years; core EPS $8.35 (TTM diluted EPS $9.31 less $31.0bn of stake gains after 25% tax).

Result: bear $67.21, base $185.67, bull $299.72, weighted (35/50/15 as on the tab) $161.32, from $162.87. Blended fair value $171.18, buy price $154.06, strong buy $119.82; the signal stays Buy.

What-ifs for the concerns raised after the 10-Q (weighted value, change from $161.32):

| What-if | Weighted | Change |
|---|---|---|
| Lose China data-center and South-East-Asia-headquartered revenue (about 3%) | $156.51 | -$4.81 |
| Same, and target margin 1 point lower | $154.02 | -$7.30 |
| Lose all China and South-East-Asia-headquartered revenue (about 9%) | $146.88 | -$14.43 |
| Export-control fine of $10bn / $25bn | $160.90 / $160.28 | -$0.41 / -$1.03 |
| Expected guarantee loss 20% in the base case (5% now) | $160.93 | -$0.38 |
| Neocloud cloud-service commitments as debt (about $25bn) | $160.28 | -$1.03 |
| Base stake haircut 20% | $160.83 | -$0.49 |
| Vendor-financed demand fades: revenue 10% lower every year | $145.28 | -$16.04 |
| Partner commitments counted in full in the base case, as Damodaran does | $158.88 | -$2.44 |
| Combined "worried" case (first two rows, $10bn fine, guarantees, neocloud, haircut, 5% receivables loss) | $151.53 | -$9.79 |
| Worried case plus vendor-financed demand fading | $136.22 | -$25.10 |
| Scenario weights 35/45/20 instead of 35/50/15 | $167.02 | +$5.70 |

At a price of $126.31 the base story is worth the price only if revenue falls about 3% a year in years 2-5 after next year's 50% growth.

## Adopted on 10 Dec 2026: at least as cautious as Damodaran

The user chose to match Damodaran on financing and to keep two of the what-ifs:

- **His commitments method, in every scenario**, on Q3 FY27 numbers with his converter (`commitments_pv` in `q3fy27_10q_whatif.py`), discounted at our pre-tax cost of debt (5.49%):
  - NVIDIA's own commitments, leaving out the $74bn of leases already counted: $444bn, present value $393.3bn (his $322.5bn on Q2 numbers).
  - Partner guarantees ($118.0bn) and neocloud cloud-service commitments ($32bn): $150bn over years 2-6, present value $121.5bn (his $124bn).
  - With the $48.6bn of leases, about $563bn is deducted, against his $446.5bn. On Q3 numbers his converter would put the leases at about $55bn instead of our $42bn (it puts the $63bn due after FY2031 in a single year), a difference of about $0.50 a share.
- **All revenue from customers headquartered in China and the five South-East Asian countries out** (9%, year-1 growth x 0.91), in every scenario.
- **$10bn of export-control fines**, in every scenario.
- Weights stay 35/50/15; the $12.7bn November stake gain is not counted.

Result: bear $44.30, base $147.81, bull $251.37, weighted $127.12 (price $125.57). Blended fair value $146.21, buy price $131.59, strong buy $102.34; the signal stays Buy.

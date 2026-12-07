# Damodaran's NVIDIA model (19 Nov 2026) vs our "NVDA Damodaran" tab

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
| **Value per share** | **$199.49** | **$190.57** | **$207.03** |

## Bridge from his $199.49 to our base

`bridge_to_our_model.py` rebuilds both models; it reproduces his value at $199.54. Each step changes one input, and the order of the steps changes how the total splits between them.

| Step | Value | Change |
|---|---|---|
| Damodaran, Jensen as CEO (rebuilt) | $199.54 | |
| Commitments not counted as debt | $217.70 | +$18.16 |
| Q3 balance sheet (cash, stakes, Anthropic placement) | $221.23 | +$3.53 |
| Risk-free 4.74% and tax 16.5% | $217.98 | -$3.26 |
| Cost of capital 11.03% to 8.89% | $207.22 | -$10.76 |
| Growth 70% then 6% on the Q3 base | $167.30 | -$39.92 |
| Margin 66% to 55% | $181.82 | +$14.52 |
| Sales-to-capital 2.0/2.5, no lag | $181.79 | -$0.03 |
| Return on capital after year 10: 20% | $207.18 | +$25.39 |

## What we changed after reading his model

- **Minority interests:** $1.6bn is now deducted, taken from his inputs.
- **Partner commitments:** we use his $124bn present value. The base case expects a 5% loss on them; the bear case counts them in full as debt, as he does.
- **Not adopted, NVIDIA's own purchase commitments as debt** ($322.5bn present value): in our model these are future cost of goods, already inside the operating margin. Adopting this would cut our base by about $13 a share.
- **Not adopted, his 9.79% cost of capital:** it would add about $10 a share to our base.

Result: our bear moved from $71.75 to $67.59, our base from $207.14 to $207.03, and our weighted value from $185.26 to $183.74. NVIDIA's Dashboard signal stays at Buy.

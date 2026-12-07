# Quality score v2 (7 Dec 2026)

The workbook's Quality tab gives each company a 0-100 quality score, shown
next to the old /20 score (four 1-5 judgements on Inputs X:AA). The Dashboard
shows both.

## Parts and weights (OPINION, Assumptions rows 56-104)

| Part | Check | Weight | Source |
|---|---|---|---|
| Business quality | Intrinsiqq quality score (0-100) | 40% | [Intrinsiqq](https://intrinsiqq.com/methodology), from filings |
| Profitability | ROIC excl. construction in progress, minus our cost of capital (DCF base, years 1-5) | 15% | Intrinsiqq ROIC; 10-K property notes; workbook |
| Profitability | Gross profit / total assets | 5% | Novy-Marx (2013) |
| Durability | 5-year average operating margin | 4% | filings |
| Durability | Margin trend: latest minus 5-year average | 3% | filings |
| Durability | Stability: worst / average margin | 3% | MSCI Quality (earnings variability) |
| Safety | Net debt incl. leases / operating income | 5% | workbook Inputs |
| Safety | Interest coverage | 5% | workbook Inputs |
| Safety | Piotroski F-score, scaled to 9 if a check lacks data | 10% | Piotroski (2000) |
| Moat and management | Average of your two 1-5 judgements x 20 | 10% | OPINION |

### Why Intrinsiqq gets 40%, not 50%

- About 40% of Intrinsiqq's score is growth: revenue and free-cash-flow growth.
- Three of its six checks overlap with checks above: margin trend, net debt and ROIC.
- At 50% it would dominate. Change Assumptions B57 to test 50%.

The safety part follows the safety leg of AQR's Quality Minus Junk. Payout
(share count) is already in Intrinsiqq's score.

## Rules

- **ROIC excludes construction in progress.** Data centres and fabs that
  are not yet in service carry no return yet, so they come out of invested
  capital. Invested capital is implied from Intrinsiqq's ROIC (NOPAT / ROIC,
  with NOPAT = TTM operating income x (1 - tax)), then reduced by
  construction in progress from the latest 10-K. Effect at 7 Dec 2026:
  Amazon 8.9% -> 9.6% (54 -> 57), Meta 21.8% -> 25.4% (84 -> 86). Microsoft
  and TSMC show no separate line in the sources found, so they are not
  adjusted yet; asset-light companies are left out as immaterial.

- **Bands:** each check scores through five bands (best first).
- **Missing data:** a check without data is left out, and the other weights
  scale up.
- **Minimum data:** with fewer than 5 of the 9 fact checks, the score shows
  n/a.
- **Ryanair:** Intrinsiqq does not cover it, so its Intrinsiqq-style score
  (74) is an estimate. Intrinsiqq's six published checks are applied by hand
  to Ryanair's FY23-FY26 20-F figures, with the partial-credit grades read
  from Intrinsiqq's own sub-scores for COST, ISRG and AMZN. Its v2 score is 77.
- **No debt:** debt below 1% of operating income scores full coverage points.
- **Debt without interest:** debt with no reported interest expense (Apple)
  leaves coverage out.
- **Booking:** net debt adds back the traveller float, as on the BKNG
  Damodaran tab.
- **Berkshire:** as an insurer it has no ROIC, gross-profit or F-score check.
- **Ferrari:** Intrinsiqq's FY2024 figures appear to be in USD. They are
  divided by 1.1814 (7,888 / 6,677 reported revenue) to restore EUR.

## Verification

`quality_v2.py` recomputes every score from the raw facts and matches the
sheet for all 24 stocks. Its data lives in `data/`, which is kept locally and
listed in `.git/info/exclude`: it contains Intrinsiqq's proprietary scores.
Figures: Powered by Intrinsiqq MCP, from company filings for the latest
fiscal year. They are information, not investment advice.

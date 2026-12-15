# Valuation approach (standard from 6 Dec 2026)

Use this approach for every new valuation and every update, in the
"Tech Value Buy Ladder" Google Sheet (tabs Inputs, DCF, Methods, the
"<TICKER> Damodaran" deep-dive tabs) and in any code in this repo.

## DCF mechanics: Damodaran's exact method

Credit: Aswath Damodaran, [The Cost of Human Frailty: Nvidia's Jensen Huang
Test!](https://aswathdamodaran.blogspot.com/2026/11/the-cost-of-human-frailty-nvidias.html) (*Musings on
Markets*, 19 Nov 2026), and the NvidiaJensenEffect.xlsx linked from it. The
`research/damodaran/2026-11-19-nvidia-jensen-effect/method_comparison.py`
engine implements it and reproduces his value to the cent.

- **Revenue:** growth set year by year for years 1-5; years 6-10 fade
  linearly to terminal growth = risk-free rate. Year 11 = year 10 x (1 + g).
- **Margin:** year 1 = next-year margin; then
  `m_t = target + (m1 - target) x (cy - t) / cy` until the convergence year
  `cy` (default 5), target afterwards.
- **Tax:** effective rate in years 1-5, linear to the marginal rate by
  year 10, marginal in the terminal year. Losses are not taxed.
- **Reinvestment:** `(Rev_{t+1} - Rev_t) / sales-to-capital` (one-year lag),
  with one sales-to-capital ratio for years 1-5 and one for years 6-10.
- **Cost of capital:** flat in years 1-5, linear to the terminal WACC by
  year 10.
- **Terminal value:** `Rev_11 x target margin x (1 - marginal tax)
  x (1 - g / ROIC) / (WACC_T - g)`. Blank ROIC means ROIC = terminal WACC.
- **Failure:** operating value = `PV x (1 - p) + PV x p x proceeds`.
- **Equity bridge:** operating value + cash + equity stakes - debt - lease
  liabilities - minority interests and preferred - options, divided by
  diluted shares.
- **Leases are debt:** add lease liabilities to debt, to market D/E (beta)
  and to the debt weight; add lease liabilities x pre-tax cost of debt back
  to operating income. Count signed leases that have not started yet too:
  Inputs AZ (undiscounted future payments, FACT), BA:BB (years until they
  start and average term, OPINION) and BC (present value at the pre-tax cost
  of debt). BC is deducted in the equity bridge only: it is NOT counted in
  the debt weight, market D/E or beta (the user's choice, 7 Dec 2026:
  leases that do not fund the business yet should not lower the cost of
  capital), and nothing is added back to operating income (no cost in the
  trailing numbers yet). Deep-dive tabs do the same (GOOG: D48 excludes D31).
- **Equity stakes** (OpenAI, Anthropic, SpaceX and the like) are valued
  outside the cash flows and added in the bridge.

## The user's conventions (keep these)

- Three scenarios (bear, base, bull) with weights, not one story.
- Bottom-up beta: industry unlevered beta from Damodaran's dataset,
  relevered with market D/E (incl. leases). Terminal beta 1.0.
- Risk-free = 10-year Treasury minus the US default spread.
- Damodaran's implied ERP for the month.
- Cost of equity = Rf + beta x ERP + (lambda, or beta) x country risk premium.
- Pre-tax cost of debt = Rf + 2/3 x country default spread + company spread.
- Explicit terminal ROIC per scenario.
- Diluted share count.
- Methods tab blend: the Damodaran weight is set on Assumptions B26
  (W_Damodaran, 70% at 7 Dec 2026); the other five methods share the rest
  in the ratio on Assumptions D27:D31.

Not adopted from Damodaran: R&D capitalisation, counting a company's own
purchase commitments as debt (except NVDA, below), and his single WACC from
industry averages.

## Settings shared by every stock (Assumptions tab)

Any opinion that applies to every stock lives on the Assumptions tab as a
named range, and the DCF rows and deep-dive tabs link to it. Never type one
of these into a stock's row; a stock that differs gets a typed override with
a note (NVDA keeps scenario weights of 35/50/15, confirmed 10 Dec 2026).

- Scenario weights: WeightBear, WeightBase, WeightBull (B47:B49).
- ConvergenceYear (B51), FailureProb (B52), FailureProceeds (B53).
- TerminalGrowth (B54), linked to RiskFree.

## Dashboard signal

Each method on the Methods tab gives a fair value with no safety margin
(Marks / Klarman's is the DCF fair value, since their discipline is the
margin of safety itself). Methods W = blended fair value (weights on
Assumptions rows 26-31). The safety margins are settings on Assumptions,
applied once to the blended fair value:

- Blended buy, the bargain price (Methods X, Dashboard E 'My buy price') = fair value x
  (1 - MOS_FairBuy, B39; 10% at 7 Dec 2026).
- Strong buy (Methods Y, Dashboard F 'My strong-buy price') = fair value x (1 - MOS_FairStrong,
  B40; 30% at 7 Dec 2026); the buy margin is used if B40 is lower.

Each method's own strong-buy rule (B14, B15, B17, B19, B21, B22) stays on
Methods for reference only and does not feed the signal. Never stack one
safety margin on another.

Forward-EPS methods (from 7 Dec 2026):

- Forward EPS used (Methods AD) = the lower of forward EPS and core EPS x
  (1 + growth). The forward consensus is non-GAAP and can sit far above
  core EPS (AMD, AVGO, NVDA, INTC); the cap keeps that gap out.
- Buffett / Munger fair value = forward EPS used x a P/E linked to the
  quality v2 score (Methods AE): BuffettPE (B18, 12x) at a score of 50 or
  less, rising in a straight line to BuffettPE100 (B107, 20x; the user's choice, 7 Dec 2026) at 100. "A
  wonderful company at a fair price": Berkshire paid about 20-30x trailing
  earnings for Alphabet in 2025-26.
- Lynch fair value = forward EPS used x growth (%) x LynchPEGBuy.
- Graham keeps the plain formula with core EPS and its 10% growth cap
  (GrahamGrowthCap, B16; the user's conservative choice). Do not tie the cap
  to rates or inflation: the 4.4 / Aaa-yield term already adjusts for both.

Verify with `research/methods/forward_eps_methods.py`.

Greenwald EPV (reference only, Methods AF:AI, from 14 Dec 2026; the user
asked whether to adopt it after a Reddit EPV write-up of ACN):

- EPV = TTM revenue x 5-year average operating margin (Quality Q) + the
  DCF lease add-back, x (1 - marginal tax) / cost of capital (years 1-5,
  DCF base row), + the DCF base case's bridge (CM - CL), / diluted shares.
  Depreciation is taken as maintenance capex. Banks: net income / cost of
  equity.
- Also shown: price / EPV and the perpetual growth the price implies at the
  base-case terminal ROIC (price x shares - bridge = NOPAT x (1 - g / ROIC)
  / (WACC - g)).
- Not in the blend: it leaves out growth by design (16-77% of the DCF value
  for every growing stock on 14 Dec 2026), so blending it in would be a
  second safety margin. It is a floor and a check, and the Stock Valuation
  Tracker scores it (Log W).
- Add new columns to Methods only after AE: the tracker's Snapshot tab
  reads Methods, Dashboard, Inputs and DCF by column position.

Verify with `research/methods/epv_check.py`.

Macro stress test (reference only, from 15 Dec 2026; the user asked after a
Reddit post on Mag 7 debt at the peak of the debt cycle):

- StressCoC (Assumptions B124, OPINION, 1 point) is added to every DCF row's
  cost of capital in every year, terminal included; a terminal ROIC equal to
  the cost of capital (blank) follows the stressed rate. The story is
  unchanged. DCF CP = CN less the fall in operating value per share, so
  deep-dive rows keep their own bridge (it matches the tabs' "Extra cost of
  capital" row).
- Methods AJ = scenario-weighted CP; AK = W with the Damodaran and Marks /
  Klarman values replaced by AJ (P/E-based methods unstressed, so the stress
  is understated); AL = AK x (1 - MOS_FairBuy). Banks: blank.
- Dashboard Y:Z and Dashboard EUR AA:AB show the stressed buy price and the
  price against it. Not in the signal: never stack safety margins.

Verify with `research/methods/stress_check.py`.

Signal, with bands from Assumptions measured from the blended buy:

- Strong buy: price <= strong buy.
- Buy: price <= blended buy.
- Accumulate: up to blended buy x (1 + AccumulateBand, B36).
- Wait / hold: up to blended buy x (1 + HoldBand, B37).
- Overvalued: up to blended buy x (1 + VeryOvervalued, B38).
- Otherwise Very overvalued.

LadderPosition (B35) only places the Suggested buy column; it does not drive
the signal.

Dashboard layout (7 Dec 2026, made readable for sharing): A ticker, B company,
C deep dive done, D current price, E my buy price, F my strong-buy price,
G signal, H price vs my buy price, I lowest fair value, then method values
(J-P), context (Q-T), sort columns (U-V) and, for reference, Greenwald EPV
and price / EPV (W-X, from 14 Dec 2026), then the stressed buy price and
price against it (Y-Z, from 15 Dec 2026). Dashboard EUR is the same with the
IBKR listing in C, so everything from D shifts one column right (price E,
buy F, strong buy G, signal H; rank V, sort W, euro price source X, EPV and
price / EPV Y-Z, stress AA-AB). The filters span A:Z and A:AB.

The Dashboard and Dashboard EUR are one table each (rows 6-32, one row per
company, filter on row 5) so the user can sort and filter. Keep them flat: no
section header rows. A new company is a new row at the bottom; widen the
filter and conditional formats with it. The top-8 count sits in row 3.

Default order: the filter sorts on "Sort order" (Dashboard V, EUR W): signal
rank (Dashboard U, EUR V: 1 Strong buy ... 6 Very overvalued), then higher
quality v2 first, then deep dive done first (a tie-breaker on equal quality).
"Deep dive done" (Dashboard C, EUR D; the user's choice, 7 Dec 2026, in place
of "In top 8") is Yes when a "<TICKER> Damodaran" tab exists
(ISREF(INDIRECT(...))). The top-8 selection stays on Inputs D and still feeds
the count in Dashboard G3. Each Dashboard EUR row looks up its Dashboard row by ticker
(column A links to Inputs), so the two tables sort independently. The sort
formulas use rows 6-32: widen them with a new company.

Dashboard EUR prices are live quotes of the euro listing, never converted
US prices: Inputs BD holds the Google Finance symbol (ETR: = Xetra = IBKR
IBIS for most; home markets for ASML, RMS, RACE, AMS; FRA:TSFA; Ryanair
ETR:RY4C) and BE the euro shares per tracked share (2 for the RYAAY ADR).
Only a stock with no euro quote falls back to USD x UsdToEur, flagged in
EUR column X. Fair values and thresholds are the USD figures x UsdToEur;
the EUR signal is worked out from the euro price. A new company needs its
BD:BE cells.

## Quality score v2 (Quality tab, from 7 Dec 2026)

A 0-100 score shown next to the old /20 score (Inputs AB, which still drives
the top-8 rule). Weights and bands are OPINION settings on Assumptions rows
56-104:

- Intrinsiqq business quality score, 40%. Use the Intrinsiqq connector
  (get_stock_overview).
- ROIC minus our cost of capital, 15%. ROIC excludes construction in
  progress (assets not yet in service, Quality BP:BQ), so a build phase
  does not count against it; the same rule applies to every stock.
- Gross profit / total assets (Novy-Marx 2013), 5%.
- Durability, 10% in total, from five annual operating margins:
  - level, 4%;
  - trend, 3%;
  - worst / average, 3%.
- Net debt incl. leases / operating income, 5%.
- Interest coverage, 5%.
- Piotroski F-score, 10%.
- Moat and management (Inputs X, AA), 10%.

How missing data is handled:

- A check without data drops out and the other weights scale up.
- With fewer than 5 fact checks, the score shows n/a.
- A stock that Intrinsiqq does not cover (Ryanair) gets Intrinsiqq's six
  checks applied by hand from its filings. Mark the result "Estimate".

Intrinsiqq data rules:

- Credit "Powered by Intrinsiqq MCP".
- Name the fiscal year.
- Present the figures as information, not investment advice.
- Keep the raw Intrinsiqq data out of the public repo, in
  research/quality/data/, which is excluded.

Verify with `research/quality/quality_v2.py`.

The Quality tab's filter must span the whole row (A:BT). Until 8 Dec 2026 it
covered only A:AK, so a sort by score separated the scores from their
statement facts (AM:BT) and the F-score and gross-profitability checks ran on
another company's figures. Never sort part of a row.

Banks and lenders (NU; Assumptions rows 110-121) use a bank scorecard with
the same weights: ROE minus cost of equity (value creation), return on assets
(gross profitability slot), net margins (durability), equity / total assets
(net-debt slot); interest coverage and the F-score drop out. Quality F holds
ROE, G the cost of equity from the Bank valuation tab, BR book equity.

## Banks (from 8 Dec 2026)

A bank's debt and deposits are raw material, so the firm DCF does not fit.
Value it on the "Bank valuation" tab, an equity model in Damodaran's style:
net income = ROE x book equity at the start of the year; book equity grows
at a rate set for years 1-5 (loan growth at a steady capital ratio), fading
to terminal growth by year 10; ROE moves from today's to the target by the
convergence year; FCFE = net income - growth in book equity; cost of equity
= Rf + beta x ERP + lambda x CRP, flat in years 1-5, linear to the terminal
(beta 1.0) by year 10; terminal value = NI_11 x (1 - g / terminal ROE) /
(Ke_T - g). The bank's DCF rows keep only A:C and CN (linked to the tab).
On Inputs: G = net income (interest is operating), J = K = 0, AJ = the
industry's equity beta used as is. Verify with
`research/banks/bank_equity_check.py`.

A lender inside a non-bank (MELI's Mercado Pago credit book): when the
funding cost sits in cost of revenue, treat that funding as an operating
liability (only corporate debt counts as debt), and net customer balances
out of cash.

## Facts vs opinions (colour code)

- **Green fill = FACT:** from filings or market data (risk-free rate, ERP,
  revenue, operating income, cash, debt, leases, minority interests, share
  count, tax rates, industry beta for the chosen industry). Refresh after
  each report; never change one to make a story work. Give each a source
  note; start the note with "Estimate" if it is approximate.
- **Yellow fill = OPINION:** the user's judgement, which can differ from
  Damodaran's (growth, next-year and target margin, convergence year,
  sales-to-capital, terminal ROIC, scenario weights, industry choice,
  synthetic rating/company spread, lambda, failure chance and proceeds,
  stake valuations, method weights, safety margins and signal bands).
- White = calculated. Font: blue = typed, black = formula, green = link.

## Deep dives

A "<TICKER> Damodaran" tab follows the NVDA/GOOG layout: Step 2 operating
data (leases), Step 3 cost of capital, Step 4 story inputs per scenario,
projections, Step 6 balance-sheet bridge, Step 7 value, Step 8 sensitivity.
The ticker's three DCF rows then link to the tab (inputs C:P, results
CH:CO). Normalise cash for money owed to customers (for example deferred
merchant bookings and traveller prepayments at an online travel agency):
it is operating float, not excess cash.


Deep-dive tabs exist for GOOG, NVDA, BKNG, RYAAY, RMS, NFLX and AMS. Story caution:
NVDA at least as cautious as Damodaran (the user's choice, 10 Dec 2026, after
the Q3 FY27 10-Q): his commitments method in every scenario on the latest 10-Q
(partner guarantees and commitments, and NVIDIA's own commitments excluding the
leases already counted, discounted at the pre-tax cost of debt; bridge only, not
in the cost of capital); all revenue from customers headquartered in China and
Brazil, Indonesia, Malaysia, Singapore and Thailand removed (9%, year-1 growth
x 0.91); $10bn of export-control fines; November 2026 stake gain not counted.
GOOG under normal scrutiny (the user's choice, 10 Dec 2026: Alphabet is not in
NVIDIA's troubled waters): $13.8bn of accrued fines in every scenario; partner
backstops and guarantees ($71bn, PV $57bn by Damodaran's method) counted in
full in every scenario (the user's choice, 15 Dec 2026: no leniency on
backstops; 100% / 5% / 0% from 10 Dec); further legal costs $10bn / $5bn /
0; its own $924bn of purchase commitments a memo only; the SpaceX stake at
Damodaran's June 2026 IPO value (about $98 a share, 12 Dec 2026, as for
Anthropic's $77; type the market price in the tab's C138 to switch back),
cut 20% in the bear case (what-ifs in research/alphabet/).
BKNG cautious (agentic-AI disintermediation), RYAAY moderately cautious
(cyclical, fuel and Boeing risk), RMS cautious (priced far above a
conservative story), NFLX very cautious (the user's own story, 7 Dec 2026:
growth 4-11%, target margin 26% / 30% / 32% (bear / base / bull; today 31%),
sales-to-capital 1.0-1.4 in years 1-5 and 0.9-1.3 in years 6-10, terminal
ROIC 10-20%, terminal growth per scenario (bear 3%, base 4%, bull blank =
risk-free 4.74%); deferred revenue treated as owed to customers), AMS cautious like BKNG
(NDC and AI agents squeeze Air Distribution: growth 1/4/6-7%, margin 21/25/29%,
sales-to-capital 1.0/1.5/2.0, terminal ROIC 10/14/18%; reported in EUR and
converted to USD at the rate in the Inputs F29 note; no customer float).

Rows without a deep dive follow the same slightly cautious stance (cautious
pass, 7 Dec 2026, the user's go-ahead; reasons in each base row's J note):
base target margin at or below today's margin (AMD 22% is the one exception:
its 18% GAAP margin is depressed by Xilinx amortisation), base growth below
the analyst consensus, AMZN sales-to-capital 1.0/1.2/1.5 for its AI build,
CPRT year-1 growth 5%. TSM, ASML, AMZN, AVGO, AMD, COST, ISRG, CPRT, RACE
and RMD were trimmed; MSFT, META, AAPL, V, MA, MCO, ORLY and BRK.B were
already cautious. MELI (8 Dec 2026): growth 15-6 / 25-14 / 30-16%, target
margin 6 / 10 / 13% (today 7.4%, 5-year average 10.9%), sales-to-capital
2.0 / 2.5 / 3.0, terminal ROIC 12 / 18 / 24%, lambda 1. NU (Bank valuation
tab): book equity growth 12-5 / 22-11 / 28-15%, ROE from 31.9% to 18 / 24 /
28%, terminal ROE 12 / 16 / 20%, beta 0.97 (non-bank financial services,
the cautious choice over Damodaran's money-center bank 0.76), lambda 1.

## Tracker (7 Dec 2026)

INTC was dropped (quality v2 score 29), then INTU, ADBE and ACN at the
user's request (not interested in them). NFLX, RMD and AMS (Amadeus) were
added (now Inputs/Methods/Quality rows 27-29, DCF rows 71-79), picked from
Intrinsiqq screens by combined quality and value rank. MELI (row 30, DCF
80-82) and NU (row 31, DCF 83-85) were added on 8 Dec 2026 at the user's
request. The tracker holds 27 companies; the dashboards use rows 6-32. The RMD row went ADSK (overvalued) -> GDDY -> RMD the
same day: the user wanted a non-tech name, and RMD had the best quality of
the non-tech runners-up. Others to consider next: EXPE, ZTS, FICO, TEL.
Saved Intrinsiqq data (trial) lives in research/quality/data/
(excluded), with a candidate list in watchlist_candidates.csv.

## Working in this project (Claude Code)

The workbook is the Google Sheet "Tech Value Buy Ladder" (find it with Drive
search; edit it with the Google Sheets connector). Facts come from SEC
filings and the Intrinsiqq connector. Project skills in `.claude/skills/`:

- `verify-sheet`: check the sheet against the Python engines (run after
  every sheet change).
- `add-company`: add or swap a stock across every tab.
- `quarterly-refresh`: update facts after a report, or the monthly market
  inputs.
- `deep-dive`: build a `<TICKER> Damodaran` tab and link the DCF rows.
- `screen-candidates`: Intrinsiqq screens for new quality-and-value names.

Engines and tools: `research/quality/quality_v2.py` (quality v2),
`research/methods/forward_eps_methods.py` (forward-EPS methods and blend),
`research/methods/epv_check.py` (Greenwald EPV reference columns),
`research/methods/stress_check.py` (macro stress columns),
`research/dcf/dcf_check.py` (a stock's three DCF rows; year-by-year growth
and country risk), `research/banks/bank_equity_check.py` (Bank valuation
tab), and
`research/tools/sec_facts.py` (TTM and balance-sheet facts from SEC XBRL,
generic User-Agent). Keep inputs that contain third-party data in scratch
folders or `research/quality/data/` (excluded), never in the repo.

## Method tracker and the next run (from 13 Dec 2026)

- "Stock Valuation Tracker" (Google Sheet) logs every method's value per
  stock at each snapshot (Log tab; June and December) and scores the
  methods against later prices (Stock, Outlook, Forecasts, Scorecard). Its
  Snapshot tab imports an analysis sheet by link and checks the column
  positions (B4 must say OK). Columns A:T, W (Greenwald EPV) and X:Y
  (stressed buy price and stressed DCF, from 15 Dec 2026; Scorecard I scores
  the stressed DCF) are pasted as values; Log U:V fill themselves. Never edit old Log rows.
- "Feb 2027 - Stocks - Quality and Value check" is the copy for the next
  run. Make a method or layout change in both this workbook and the Feb
  copy, and in the tracker if it logs the change.

## Housekeeping

- The repo is public. Keep third-party content (Damodaran's spreadsheets and
  post text) out of it: keep it locally, listed in `.git/info/exclude`. Credit
  the author and link to the source in the repo instead. Confirm any other
  third-party content with the user before publishing it.
- Verify every sheet change against an independent Python engine.

---
name: add-company
description: Add a company to (or swap one into) the "Tech Value Buy Ladder" workbook - Inputs, DCF, Methods, Quality, Dashboard and Dashboard EUR - with facts from SEC filings and Intrinsiqq and a proposed three-scenario DCF story. Use when the user asks to add, track, replace or swap a stock.
---

# Add or replace a company

Read CLAUDE.md first: it holds the valuation standard, the colour code and the
settings every stock shares. Work in this order and verify at the end.

## 1. Facts (green, each with a source note)

- **US filers:** `python3 research/tools/sec_facts.py <CIK> <TICKER> <scratch_dir>`
  gives TTM revenue, operating income, tax, interest, cash, debt, leases,
  CIP and diluted shares. Lines flagged STALE need an estimate: say so in the
  note ("Estimate").
- **Intrinsiqq connector:** `get_stock_overview` (quality score, ROIC, margins,
  price), `get_financials` (income, balance, cash flow: 5 years of operating
  margins, 2-3 years of statement lines for the F-score), and
  `get_analyst_estimates` (forward EPS = the fiscal year after the one in
  progress). Credit "Powered by Intrinsiqq MCP", name the fiscal year, say
  it is information, not investment advice. Save raw results only under
  `research/quality/data/` (git-excluded).
- Check Intrinsiqq's gross profit against the 10-K (it can be wrong, as it
  was for GoDaddy); use revenue less cost of revenue from the filing then.
- **Damodaran industry:** look the company up in his `indname.xlsx` and take
  the unlevered beta corrected for cash from `betas.xls` (Jan dataset of the
  year). Keep these downloads out of the repo.
- **Euro quote:** Inputs BD = Google Finance symbol of the euro listing
  (ETR:<Xetra symbol> for US stocks; home market for European ones), BE =
  euro shares per tracked share (2 for an ADR of 2 shares). Test the symbol
  with `GOOGLEFINANCE(symbol,"price")` in a temporary tab, then delete the tab.

## 1b. Banks and lenders

A bank (deposits and debt are raw material) is valued on the "Bank
valuation" tab, not on the firm DCF: copy its last three rows, set book
equity, today's ROE, growth, target and terminal ROE, and link the bank's
DCF rows' CN to the tab's value per share (clear the rest of those rows).
On Inputs set G = net income, J = K = 0, AJ = the industry equity beta.
Give its Quality row the bank formulas (copy NU's row: F = ROE, G = cost of
equity from the tab, J = ROA, L:P = net margins, Z = equity / assets from
BR). Add the ticker to Assumptions B121 and a "bank" entry to the quality
engine's data. A lender inside a non-bank (MELI): treat credit funding whose
cost is in cost of revenue as operating, and net customer balances out of
cash. Non-US operations: set Inputs R (revenue-weighted country risk
premium), AN (country default spread) and AO (lambda 1 when nearly all
revenue is abroad).

## 2. Opinions (yellow, Claude's proposal with a note the user can change)

Growth years 1 and 2-5, target margin, sales-to-capital (1-5, 6-10), terminal
ROIC per scenario; company spread (synthetic rating or actual rating, say
which); moat, balance sheet, durability and management scores (Inputs X:AA);
EPS growth (Inputs P). Scenario weights, convergence year and failure inputs
link to Assumptions (never type them in a row).

## 3. Rows

- Replacing a stock: overwrite its Inputs row (A:AY plus BD:BE), Quality row,
  and DCF rows; Methods, Dashboard and Dashboard EUR follow by ticker.
- New stock: copy the last row on Inputs, Methods and Quality; copy the last
  three DCF rows; insert a row inside the Dashboard and Dashboard EUR tables
  (above the last row) so filters and colour rules widen, point column A at
  the new Inputs row, and widen the rows 6-32 ranges (rows 6 to the last company) in the Sort order
  formulas (Dashboard V, EUR W) and the top-8 count (Dashboard G3). Dashboard C / EUR D
  (Deep dive done) fill in automatically.
- Update notes on Inputs F (sources), Q (spread), AI (industry), and Quality
  AK; update Read me (tracker list) and the Tracker section of CLAUDE.md.

## 4. Verify and finish

Run the `verify-sheet` skill for the stock (quality v2, methods, DCF). Then
re-sort both dashboards on Sort order (a sort range on Dashboard col V and
EUR col W, in two separate calls so formulas recalculate first), and report
the bear / base / bull / weighted values, quality v2, signal, the opinions to
review and any estimates. Commit repo changes (never the data folder).

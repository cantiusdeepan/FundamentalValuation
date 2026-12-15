---
name: verify-sheet
description: Check the "Tech Value Buy Ladder" Google Sheet against the repo's independent Python engines (quality v2, forward-EPS methods and blend, DCF rows). Use after any sheet change, before reporting numbers to the user, or when asked to verify, check or reconcile the workbook.
---

# Verify the workbook against the Python engines

CLAUDE.md requires every sheet change to be verified against an independent
Python engine. Find the sheet with Google Drive search
(`title contains 'Tech Value Buy Ladder'`) and read it with the Google Sheets
connector; read `effectiveValue` (unformatted) when a check needs more than
two decimals.

## 1. Quality score v2

1. Read Quality!A5:AH31 (and check each row's facts in AM:BD belong to the
   ticker in A: the filter must span A:BT so sorting keeps rows whole) and the stock rows on Inputs (G, J, K, AU, AV, AP, X,
   AA) and the DCF base cost of capital (years 1-5).
2. Check `research/quality/data/` (git-excluded, Intrinsiqq data) holds the
   same facts: quality_data.json, bal.json ([total assets, current assets,
   current liabilities, long-term debt, shares] x 3 years), inc.json
   ([revenue, gross profit, net income] x 2), cfo.json, sheet_inputs.json.
   Update the JSON for any stock that changed.
3. Run `python3 research/quality/quality_v2.py` and compare with Quality AH.
   Weights in the script must equal Assumptions B57:B66.

Watch the Quality column order: AP:AR total assets, AS:AT long-term debt,
AU:AV current assets, AW:AX current liabilities.

## 2. Forward-EPS methods and the blend

1. Read Methods B:W for each row (effective values).
2. Update the stock's line in `D` inside `research/methods/forward_eps_methods.py`
   (core EPS, forward EPS, growth, DCF, Graham, Greenblatt, Marks, quality v2,
   then the sheet's Buffett, Lynch and blend).
3. Run it: it must print `mismatches: 0`. Its P/E settings must match
   Assumptions B18 and B107, the PEG Assumptions LynchPEGBuy.

## 2b. Greenwald EPV (reference columns)

1. Read Methods AF:AI (EPV, normalised margin, price / EPV, implied growth)
   and, for each stock, DCF base-row Q, R, U, W, Z, CL, CM, Inputs G and U,
   Quality Q (and Quality G for a bank).
2. Update the stock's line in `D` inside `research/methods/epv_check.py`
   (revenue, 5-year average margin, lease add-back = DCF R - Inputs G,
   marginal tax, cost of capital years 1-5, bridge = CM - CL, shares, price,
   terminal ROIC | sheet EPV and implied growth).
3. Run it: it must print `mismatches: 0`. EPV is not in the blend, so it
   needs no change to `forward_eps_methods.py`.

## 2c. Macro stress (reference columns)

1. Read DCF A:B, C, D:Q, T, U, W:Y, AG, CN and CP for every row, and Methods
   AJ for the names you report (effective values, not rounded).
2. Update `D` (and `AJ`) inside `research/methods/stress_check.py`, and `S`
   if StressCoC (Assumptions B124) changed.
3. Run it: it must print `mismatches: 0`. It revalues each row with
   `research/dcf/dcf_check.py`, not with the sheet's formula.

## 3. DCF rows

For each stock whose DCF changed, write a small JSON (in a scratch folder,
never in the repo) as described in `research/dcf/dcf_check.py` from Inputs
and the DCF story (DCF C:P), then run
`python3 research/dcf/dcf_check.py file.json`. Compare with DCF CH:CO
(value per share by scenario) and Methods B (weighted). Small differences
(cents) come from the live price moving the beta; anything larger is a bug.
Deep-dive tabs (`<TICKER> Damodaran`) are checked the same way from the tab's
Step 4 inputs. Growth may be given year by year (a list of five) and
non-US operations need Inputs R, AN and AO in the JSON.

## 3b. Banks

For a bank (Bank valuation tab, e.g. NU) write a JSON as described in
`research/banks/bank_equity_check.py` (book equity, today's ROE, beta, CRP,
lambda, shares, stories) and compare with the tab's CH (value per share)
and Methods B. Bank quality rows use the bank scorecard: a "bank" entry in
quality_data.json (roe, ke, ni, ta_prior, equity, ta) with net margins in
"om".

## 4. Report

State which checks ran, the result of each (matches / mismatches with the
cell and both values) and fix the sheet or the data, never the engine, unless
the user changed a setting on Assumptions; then update the engine's setting
and say so.

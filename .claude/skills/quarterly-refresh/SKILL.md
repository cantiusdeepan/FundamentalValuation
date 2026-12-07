---
name: quarterly-refresh
description: Refresh a stock's facts in the "Tech Value Buy Ladder" workbook after it reports a quarter or year (TTM revenue, operating income, cash, debt, leases, shares, EPS, forward EPS, quality facts), or refresh the market inputs (risk-free rate, ERP, FX). Use when the user says a company reported, asks to update numbers, or asks for a monthly market refresh.
---

# Refresh after a report

Only green (FACT) cells change in a refresh. Never change a fact to make a
story work, and never change a yellow opinion without the user's say-so:
flag where the new facts argue for a different story instead.

## Company report

1. Find what was reported: Intrinsiqq `get_recent_filings` / `get_earnings_results`
   (US filers) or the company's release.
2. Pull TTM figures: `python3 research/tools/sec_facts.py <CIK> <TICKER> <scratch>`
   (US), or the interim report (others). Update Inputs E (latest quarter
   label), F, G, I, J, K, M, N, AL, AU:AY, AZ:BB if new leases were signed,
   and O from `get_analyst_estimates`.
3. Update the Quality row facts if a new fiscal year closed (Intrinsiqq
   `get_stock_overview` and `get_financials`) and the git-excluded JSON in
   `research/quality/data/`.
4. Rewrite each changed cell's source note (period, source, "Estimate" if
   approximate) and the Near-term pressure text (Inputs AC) if the story moved.
5. If the stock has a `<TICKER> Damodaran` deep-dive tab, update its Step 2
   and Step 6 facts there (its DCF rows link to it).

## Market inputs (monthly)

Assumptions: 10-year Treasury and US default spread (risk-free), Damodaran's
implied ERP for the month, Aaa yield; country default spreads and industry
betas when Damodaran publishes a new dataset (January). TerminalGrowth links
to RiskFree.

## Finish

Run the `verify-sheet` skill for every stock touched, re-sort both
dashboards on Sort order, and report what moved: fair value, signal and
quality v2 before and after, with the reason.

---
name: deep-dive
description: Build a "<TICKER> Damodaran" deep-dive tab in the "Tech Value Buy Ladder" workbook (operating data, cost of capital, three-scenario story, projections, bridge, value, sensitivity) and link the ticker's DCF rows to it. Use when the user asks for a deep dive, a separate valuation tab, or a closer look at one company's DCF.
---

# Deep-dive tab

Follow the NVDA / GOOG / BKNG layout exactly (copy the closest existing tab
with duplicateSheet, then replace facts and story):

- Step 2 operating data: revenue, operating income, leases (and lease
  interest added back), signed-not-started leases.
- Step 3 cost of capital: bottom-up beta, Rf, ERP, lambda/CRP, cost of debt,
  weights (leases in debt; not-started leases excluded).
- Step 4 story per scenario (yellow): growth, margins, convergence,
  sales-to-capital, terminal ROIC; weights link to Assumptions.
- Projections, Step 6 balance-sheet bridge, Step 7 value, Step 8 sensitivity,
  and a history table (5-10 years) where data allows.

Normalise cash for money owed to customers (traveller prepayments, deferred
merchant bookings, customer deposits): operating float is not excess cash.

## Story caution

Ask how cautious the user wants the story if they have not said. Existing
calibration: BKNG cautious (AI-agent disintermediation), RYAAY moderately
cautious, RMS cautious, NFLX very cautious, AMS cautious
(like BKNG). After duplicating a tab, also repoint its price cell (B35) to
Inputs U of the new row: the copied GOOGLEFINANCE symbol does not follow. Explain each yellow input in a note.

## Link and verify

Link the ticker's three DCF rows to the tab (inputs C:P from the tab's Step 4,
results CH:CO from Step 7). After copying a tab, search it for the source
ticker's name and stale notes and fix them. Check the tab with
`research/dcf/dcf_check.py` (bear/base/bull to the cent), run `verify-sheet`,
and add the tab to the Deep dives list in CLAUDE.md and the Read me.

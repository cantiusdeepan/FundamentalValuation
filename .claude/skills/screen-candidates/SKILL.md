---
name: screen-candidates
description: Find new high-quality, near-value stocks for the "Tech Value Buy Ladder" tracker using Intrinsiqq screens, ranked the user's way (quality first, then value), and suggest which weak tracked names to drop. Use when the user asks for new ideas, candidates, a screen, or what to add or remove.
---

# Screen for candidates

1. Run Intrinsiqq `screen_stocks` presets (quality_value, wide_moat,
   quality_compounders, tech_compounders, growth_compounders) and a custom
   screen: quality 75+, ROIC 15%+, operating margin 20%+, P/FCF 22 or less.
   Leave out cyclical memory, oil and mining names unless asked.
2. Drop names already tracked (Inputs A). Respect stated preferences (for
   example "not tech", or not a second online travel agent next to BKNG).
3. Rank by Intrinsiqq quality rank + value rank (free-cash-flow yield plus
   forward earnings yield). Then check the top names with
   `get_stock_overview` and `get_analyst_estimates`.
4. A candidate is only "close to value" once its DCF says so: run
   `research/dcf/dcf_check.py` with a proposed story before recommending it,
   and say plainly when a high-quality name is not cheap.
5. Weak tracked names to drop: quality v2 below about 65 and Very overvalued
   (never the large core holdings the user keeps, such as Amazon, without
   asking).
6. Save useful raw results under `research/quality/data/intrinsiqq/` and
   refresh `research/quality/data/watchlist_candidates.csv` (both
   git-excluded).

Report the shortlist as a table (quality, FCF yield, P/E, why), credit
"Powered by Intrinsiqq MCP", name the fiscal year and say it is information,
not investment advice. Add a company only after the user picks it (then use
`add-company`).

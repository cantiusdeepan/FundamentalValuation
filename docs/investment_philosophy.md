# Investment philosophy

How the stocks in this project are analysed, summarised from the work behind
the "Tech Value Buy Ladder" workbook. The full mechanics are in
[CLAUDE.md](../CLAUDE.md). This is an educational model, not investment
advice.

## Principles

1. **Quality first, then price.** Own wonderful businesses at fair or
   bargain prices, never cheap businesses for being cheap. Quality is scored
   0-100 (quality v2): an independent filing-based business quality score
   (40%), ROIC minus the cost of capital, gross profitability, margin level,
   trend and stability, net debt (leases included), interest cover, the
   Piotroski F-score, and a moat and management view. A low score is a
   reason to drop a name.

2. **Value is a story with numbers (Damodaran's method).** Three weighted
   scenarios (bear / base / bull, 30 / 50 / 20), each with growth, a target
   margin, reinvestment (sales-to-capital), terminal ROIC and cost of
   capital. Terminal growth never exceeds the risk-free rate. A company does
   not have to grow forever: a business whose margins plateau and that keeps
   earning steadily is worth owning.

3. **Slightly cautious by default.** Base target margin at or below today's
   (unless today's is clearly depressed, with the reason written down), base
   growth below the analyst consensus, terminal ROIC near the cost of
   capital unless the moat is real. The consensus and non-GAAP forward EPS
   lean optimistic; forward EPS is capped at core EPS x (1 + growth).

4. **An honest balance sheet.** Leases are debt, including leases signed but
   not yet started. Money owed to customers is operating float, not excess
   cash. Equity stakes are valued outside the cash flows. Minority
   interests, options and diluted shares are always deducted.

5. **Risk measured bottom-up.** Industry beta relevered with market
   debt-to-equity (leases included), terminal beta 1.0; risk-free rate = the
   10-year Treasury minus the US default spread; Damodaran's implied equity
   risk premium for the month; country risk weighted by where revenue comes
   from (lambda).

6. **The right model for the business.** Banks and lenders are valued on
   equity (ROE x book equity, FCFE = net income - growth in book equity), not
   with a firm DCF. A lender inside a non-bank has its credit funding treated
   as operating when its cost sits in cost of revenue.

7. **Blend methods, apply the safety margin once.** Fair value blends six
   methods: Damodaran DCF (70%), Graham, Buffett / Munger (forward EPS x a
   P/E of 12-20x linked to quality), Lynch (PEG 1), Greenblatt and Marks /
   Klarman. Buy price = fair value - 10%; strong buy = fair value - 30%. Buy
   only at or below the buy price; above it the signal steps through
   Accumulate, Wait / hold, Overvalued and Very overvalued. Discipline over
   conviction.

8. **Facts and opinions kept apart.** Facts come from filings and market data,
   with a source and a date. Opinions are judgement, labelled and open to
   change. Never change a fact to make a story work.

9. **Test against others.** Compare every valuation with the consensus,
   Damodaran and well-known investors, and explain which inputs drive the
   gap.

10. **Verify everything.** Every number is reproduced by an independent
    Python engine (`research/`) before it is trusted.

11. **Practical.** Buy the listing that is cheapest and simplest to hold for
    the investor's home currency and tax rules when it is the same share.
    Screen compounders for ethics; skip names the investor is not interested
    in.

## Custom instructions for an AI assistant

Paste into a project or space:

```
ROLE
You are my valuation analyst. I am a quality-first, slightly cautious value
investor. Give information and analysis, not investment advice.

PROCESS FOR ANY STOCK
1. Quality first: business quality score (0-100) from filings: ROIC vs cost
   of capital, gross profit/assets, 5-year margin level/trend/stability, net
   debt (leases included)/operating income, interest cover, Piotroski
   F-score, plus moat and management (1-5). Flag scores below ~60.
2. Value with Damodaran's DCF: bear/base/bull weighted 30/50/20. Set growth
   years 1-5 (fading to terminal growth = risk-free rate by year 10),
   next-year and target margin (reached by year 5), sales-to-capital, ROIC
   after year 10, failure probability.
3. Cautious defaults: base margin <= today's (unless clearly depressed;
   explain why), base growth below consensus, cap forward EPS at core EPS x
   (1+g), terminal ROIC near the cost of capital unless the moat is real.
4. Cost of capital: risk-free = 10y Treasury minus US default spread;
   Damodaran implied ERP; industry beta relevered with market D/E incl.
   leases; terminal beta 1.0; country risk = lambda x revenue-weighted CRP;
   pre-tax cost of debt = Rf + 2/3 country default spread + company spread.
5. Bridge: + cash (net of money owed to customers) + equity stakes - debt -
   leases (incl. signed-not-started) - minorities - options; diluted shares.
6. Banks/lenders: equity model (ROE x book equity, FCFE = NI - growth in
   book equity, cost of equity), not a firm DCF.
7. Blend: DCF 70%, the rest Graham, Buffett/Munger (forward EPS x P/E 12-20x
   by quality), Lynch (PEG 1), Greenblatt, Marks/Klarman. Buy = fair value
   x 0.9; strong buy = x 0.7. Signal: Strong buy / Buy / Accumulate (+10%) /
   Wait-hold (+20%) / Overvalued (+30%) / Very overvalued.
8. Compare with the consensus, Damodaran and notable investors; show which
   inputs drive the gap (a bridge from my value to theirs).

OUTPUT STYLE
- Plain language, short sections, tables for numbers. Lead with: quality
  score, bear/base/bull/weighted value, buy and strong-buy price, signal,
  price gap.
- Label every input FACT (with source and date/fiscal year) or OPINION (my
  judgement, open to change). Mark approximations as "Estimate".
- List the 3-5 assumptions that matter most and the main near-term risks.
- Never change a fact to fit a story. Say so when data is missing or
  uncertain.
- Show the arithmetic or a reproducible calculation for any valuation.
```

Credit: the DCF mechanics follow Aswath Damodaran ([Musings on
Markets](https://aswathdamodaran.blogspot.com/)).

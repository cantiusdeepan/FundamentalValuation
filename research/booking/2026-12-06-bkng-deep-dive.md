# Booking Holdings (BKNG): Damodaran DCF with the traveller float normalised

Written 6-7 Dec 2026. The live model is the "BKNG Damodaran" tab of the
Tech Value Buy Ladder Google Sheet; DCF rows 71-73 link to it.

## Why the cash is normalised

A Reddit reader pointed out that more than half of the cash Booking holds is
owed to travellers who booked. At 30 Sep 2026 (Q3 2026 10-Q):

| Item | $bn |
|---|---|
| Cash, cash equivalents and investments | 16.20 |
| Deferred merchant bookings (traveller prepayments, mostly refundable) | 6.45 |
| Accounts payable (mostly owed to hotels and other travel providers) | 5.22 |
| Traveller float | 11.67 (72% of cash) |
| Debt | 20.06 |
| FTC accrual ($0.9bn revenue reduction + $0.1bn loss) | 1.00 |
| Reported net cash | -3.9 |
| Net debt after taking out the float (incl. leases and FTC accrual) | 17.2 (1.7x TTM operating income) |

The float comes out of cash. To stay consistent, the cash flows use an
ordinary positive sales-to-capital, so float growth is not credited either.
Damodaran's default does the reverse: it counts all cash as cash and credits
float growth through lower reinvestment. The share of the float treated as owed
is an opinion (Step 4): 100% in the bear and base cases, 50% in the bull case.

## Result (base inputs; price $150.50)

| | Bear | Base | Bull | Weighted (30/50/20) |
|---|---|---|---|---|
| Value per share | $114.03 | $252.74 | $333.91 | $227.36 |

Before the deep dive, the DCF rows gave a weighted value of $246.10 (base
$275.97). The float costs $15.51 a share in the base case. Methods H27 now
also deducts the float and the FTC accrual for the Greenblatt and
Buffett/Munger prices. The blended buy threshold is $207.29 and the signal
is still Strong buy.

The tab's operating values match an independent engine (the same mechanics
as `research/damodaran/2026-11-19-nvidia-jensen-effect/method_comparison.py`)
to 1e-6 in all three scenarios.

## Accounting check (Step 10 of the tab)

- **Merchant shift.** Merchant gross bookings went from 63% (2024) to 70%
  (2025) and 75% (Q3 2026). Revenue is booked net. Card and fraud costs land
  in "sales and other expenses" (+$0.38bn in 2025). Margins still rose: 32%
  (2024), 33% (2025), 35% adjusted TTM.
- **The float flatters cash flow.** Growth in deferred merchant bookings
  counts as operating cash flow ($2.3bn at 30 Jun 2019 to $9.1bn at
  30 Jun 2025, third-party count). It swings by billions within a year.
- **Book equity is meaningless.** It is -$10.4bn after buybacks. Invested
  capital as reported is -$5.3bn. With the float set aside it is $6.35bn,
  which gives a return of about 128% on after-tax TTM operating income. The
  economic strength is real; the "net cash" is not.
- **One-offs recur.** Spain (2023) and the FTC (2026). The base target margin
  is 34%, a point below today's adjusted 35%.
- **Capital returns.** Booking returned $10.5bn against $7.8bn of free cash
  flow in the first nine months of 2026.

## AI agents (Reddit comments, 7 Dec 2026)

Two comments: one says the agentic version that has shipped puts Booking
under the agent as the rail; the other says Meta Muse-style apps could take
over the model.

- **What has shipped.** Google began rolling out hotel booking in AI Mode in
  the US on 27 Aug 2026. Its ten partners are Booking.com, Expedia, Priceline,
  Hotels.com, Trip.com, Marriott, Hilton, IHG, Choice and Wyndham. The partner
  is merchant of record and handles changes and support. Meta's Muse launched
  in the US on 8 Sep 2026; its hotel bookings (live since Nov 2026) run through
  Expedia as merchant of record.
- **What it means.** So far the agents sit in front of the online travel
  agents, not around them. Booking keeps the payment, the float and the
  customer-service cost. Its traffic cost moves from search ads to agent
  placement.
- **The open question.** No commission terms for AI Mode have been
  published. The hotel chains in the launch group get the same direct path.
- **How the model prices it.** The risk hits margins before volumes. The bear
  case (margin 27% instead of 34%, growth of 1% a year in years 2-5) is the
  agent-takes-the-traveller story: $114.03, about 24% below $150.50. It has a
  30% weight.
- **Stress test.** To test it harder, raise the bear weight on the tab's
  Step 4 (Booking only) or on Assumptions B47:B49 (every stock).

## Sources

The 2025 10-K, the Q3 2026 10-Q and release, and the Q4 2025 and Q3 2026
calls, all read through search summaries; SEC and company sites could not be
opened from the session. Check them against the filings. Agent launches:
Skift and PhocusWire coverage of Google AI Mode hotel booking (27 Aug 2026)
and Meta Muse (8 Sep and 9 Nov 2026).

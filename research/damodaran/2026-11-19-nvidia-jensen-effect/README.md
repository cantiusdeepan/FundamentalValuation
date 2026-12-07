# Credit: Aswath Damodaran's NVIDIA valuation (19 Nov 2026)

The DCF method used in this repo and in the Tech Value Buy Ladder sheet is
Aswath Damodaran's. It comes from his blog post
[The Cost of Human Frailty: Nvidia's Jensen Huang Test!](https://aswathdamodaran.blogspot.com/2026/11/the-cost-of-human-frailty-nvidias.html)
(*Musings on Markets*, 19 November 2026) and the `NvidiaJensenEffect.xlsx`
spreadsheet linked from that post. The method, his inputs and his valuation
are his work, not ours.

What is ours: the files in this folder re-implement his mechanics
independently in Python, check our sheet against his numbers and compare his
inputs with ours.

- `comparison.md`: his inputs and values next to our NVDA tab.
- `method_comparison.py`: one engine with a switch for each difference
  between our original DCF and his method.
- `bridge_to_our_model.py`: walks his value to ours step by step.

His spreadsheet and the text of his post are not in this repo. Read the post
and download the spreadsheet from his blog.

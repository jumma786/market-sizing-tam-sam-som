# TAM / SAM / SOM Market-Sizing Case Study — UK Online Language Tutoring

A market-sizing exercise for an online 1:1 language-tutoring marketplace
considering UK expansion, built to demonstrate a skill (TAM/SAM/SOM,
market-sizing) that recurs on strategy/expansion-analyst job descriptions
but that I hadn't formally practised.

**Read the full write-up:** [`analysis/market_sizing_report.md`](analysis/market_sizing_report.md)

## What's here

- Two independent sizing methods (top-down from published market research,
  bottom-up from a UK population funnel), cross-checked against each other
- Every unverifiable number is explicitly labelled `ASSUMPTION` with the
  reasoning behind it — nothing is presented as a fact unless it's cited
- A sensitivity analysis showing how much the answer moves when the two
  weakest assumptions are varied, instead of reporting one point estimate
- All figures reproducible from [`analysis/tam_sam_som_calculator.py`](analysis/tam_sam_som_calculator.py)

## How to reproduce

```bash
python analysis/tam_sam_som_calculator.py
```

Writes `output/tam_sam_som_summary.csv`, `output/bottom_up_funnel.csv`,
`output/sam_sensitivity_table.csv`, and two PNG charts to `output/`.

## Key finding

The top-down and bottom-up methods disagree by ~3x (£0.57bn vs £1.68bn SAM).
The report's main value isn't the headline number — it's the analysis of
*why* they disagree and which assumption to go validate first with real
data access. See §4 of the report.

## Tech

Python (pandas, numpy, matplotlib). Public sources cited throughout —
see §8 of the report for links.

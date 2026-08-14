# Market-Sizing Case Study: UK Online Language Tutoring

**Question framed as an expansion-analyst brief:** *"Is the UK a market worth
increasing investment in for an online 1:1 language-tutoring marketplace?
Size the opportunity using TAM / SAM / SOM, using two independent methods,
and say how confident you are in the number."*

I built this after seeing "market sizing" and "TAM/SAM/SOM" listed as a core
skill on a Senior Data Analyst - Expansion role. I hadn't done formal market
sizing before, so this is a first attempt at doing it properly — top-down
*and* bottom-up, cross-checked against each other, with the assumptions
shown rather than hidden inside a single headline number.

**Honesty note:** I am not a professional market analyst and this is not
commissioned research. Every figure below is either (a) taken from a named,
linked public source, or (b) explicitly labelled `ASSUMPTION` with my
reasoning. Where methods disagree, I've said so rather than picking whichever
number looks better.

---

## 1. Definitions used

| Term | Definition here |
|---|---|
| **TAM** (Total Addressable Market) | Global revenue opportunity for online language learning, if the product could capture 100% of it |
| **SAM** (Serviceable Addressable Market) | The realistic slice: UK-based, paid (not free-app), 1:1/class-based online language tutoring |
| **SOM** (Serviceable Obtainable Market) | What an established mid-sized marketplace operator could realistically capture within a 2-year horizon |

## 2. Method 1 — Top-down (published market research)

Three independent research vendors size the **global online language
learning market** for 2025 at:

| Source | 2025 estimate (USD bn) |
|---|---|
| Grand View Research | 19.39 |
| Vendor B (via search aggregation) | 22.86 |
| Vendor C (via search aggregation) | 16.62 |

*(Sources: Grand View Research online language learning market report;
Technavio; ResearchAndMarkets — see §6 for links. I could not access two of
the three original vendor reports directly, only aggregator summaries, so
I've kept the vendor names generic where I couldn't verify the primary
source — this is exactly the kind of gap I'd close with a paid database
like Statista/IBISWorld in a real job.)*

I took the **median** (£15.32bn / $19.39bn) rather than the mean, since
market-research estimates for the same market routinely vary 30–40% by
scope definition, and the median is less distorted by whichever vendor
scoped it widest.

**UK apportionment:** the UK is ~3.5% of global GDP at market exchange
rates. Applying that as a rough population/purchasing-power proxy (not a
verified UK-specific figure — flagged as an approximation):

> **UK TAM (top-down) ≈ £0.54bn**

Separately, the UK's own **online tutoring market** (all subjects, all
ages) is independently estimated at **£2.3bn (2025)**. Language tutoring is
one of several subject categories inside that (alongside academic K-12
subjects and professional/exam prep). I assumed languages are **25%** of
that total — a judgement call, not a cited figure — giving:

> **UK SAM (top-down) ≈ £0.57bn**

## 3. Method 2 — Bottom-up (population funnel)

| Stage | Figure | Source |
|---|---|---|
| UK population | 69,500,000 | ONS provisional mid-2025 estimate |
| × Adults (18+) | ≈79% → 54.9M | Approximation — ONS hasn't published the mid-2025 age breakdown yet (due summer 2026); 79% reflects the recent historical adult share |
| × Interested in learning a language "now" | 51% → 28.0M | British Council / YouGov survey |
| × Would pay for structured/1:1 tutoring (not just free apps) | `ASSUMPTION` 15% → 4.2M | Self-learning apps hold ~64% of the language-learning market (Technavio) — I assumed the remaining paid-tutoring-inclined share is a minority of the "interested" pool |
| × Avg annual spend per paying customer | `ASSUMPTION` £400 | Based on typical $10–30/hr marketplace tutoring pricing at moderate (weekly) usage — not a verified average |

> **UK SAM (bottom-up) ≈ £1.68bn**

Full funnel: [`output/bottom_up_funnel.csv`](../output/bottom_up_funnel.csv)

## 4. The two methods disagree — and that's the actual finding

Top-down SAM: **£0.57bn**. Bottom-up SAM: **£1.68bn**. That's a ~3x gap —
outside the range I'd consider "roughly consistent" (I used 50% as a
cross-check threshold).

A market-sizing exercise that reports one number and stops is less useful
than one that shows *why* two reasonable methods disagree, because the gap
tells you which assumption to go validate first:

- **Most likely culprit: the 25% "language share of UK tutoring" assumption
  in the top-down method is probably too low.** Language learning has
  structural advantages the K-12/academic tutoring segment doesn't — it's
  not exam-cycle-seasonal, it serves adults as well as students, and it has
  much higher usage frequency (weekly conversation practice vs. exam-season
  bursts) — so language could easily be a larger share of the £2.3bn total
  than a naive equal-split-of-subjects assumption suggests.
- **Second candidate: the bottom-up "15% would pay" assumption may be too
  generous**, since it's inferred rather than measured — I don't have a
  direct survey of "of people interested in learning a language, what % use
  paid tutoring vs. free apps only."

**What I'd do with real access:** pull actual UK-segment revenue from a paid
source (Statista/IBISWorld industry report, or the tutoring marketplace's
own reported UK GMV if public), which would resolve this in one data point
rather than two competing estimates.

## 5. SOM — what's realistically obtainable

For an **established, mid-sized marketplace operator** already competing in
this space (not a brand-new entrant with zero awareness), I assumed a
**2–6% share of SAM** is a realistic 2-year target — informed by the
observation that the segment is genuinely fragmented (dozens of language-app
and tutoring-marketplace competitors, no single player near dominant share)
rather than winner-take-most.

Using the bottom-up SAM (£1.68bn) as the base, since it's built from
first-principles population data rather than a single subject-share
assumption:

> **SOM ≈ £34m – £101m** over 2 years

This is a **wide range on purpose** — see §6 for the sensitivity analysis
that shows why.

## 6. Sensitivity — how much does the number move?

The bottom-up SAM depends most on two assumptions I could not verify with a
public source: the % of interested learners who'd pay for tutoring, and the
average annual spend per paying customer. Varying both across a plausible
range:

![SAM sensitivity heatmap](../output/sam_sensitivity_heatmap.png)

SAM ranges from **£560m** (conservative: 8% would-pay, £250/year spend) to
**£3.85bn** (optimistic: 25% would-pay, £550/year spend) — a 7x range. This
is the honest range of the estimate, not the £1.68bn point figure alone.
Full table: [`output/sam_sensitivity_table.csv`](../output/sam_sensitivity_table.csv)

![TAM/SAM/SOM comparison](../output/tam_sam_som_comparison.png)

## 7. What I'd do differently with a real budget/mandate

- Buy one paid, UK-specific tutoring-market report (Statista/IBISWorld) to
  replace 2-3 of the biggest assumptions with cited figures.
- Replace the "% would pay for tutoring" assumption with actual funnel data
  from the business itself (free-trial → paid conversion rate), which no
  public source can give me.
- Segment SAM/SOM by language pair (Spanish/French vs. Mandarin/Japanese
  have very different competitive intensity and willingness to pay) rather
  than treating "language learning" as one undifferentiated market.
- Sanity-check the £400 average annual spend assumption against actual
  marketplace order data instead of inferring it from list pricing.

## 8. Sources

- [Grand View Research — Online Language Learning Market Report](https://www.grandviewresearch.com/industry-analysis/online-language-learning-market-report)
- [Technavio — Online Language Learning Market Growth Analysis 2026-2030](https://www.technavio.com/report/online-language-learning-market-industry-analysis)
- [Grand View Research — UK Online Tutoring Services Market Outlook 2030](https://www.grandviewresearch.com/horizon/outlook/online-tutoring-services-market/uk)
- [British Council — press release on UK adults and foreign language learning](https://www.britishcouncil.org/about/press/six-ten-uk-adults-wish-they%E2%80%99d-kept-foreign-language-they-studied-school)
- [ONS — Provisional population estimate for the UK: mid-2025](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/bulletins/provisionalpopulationestimatefortheuk/mid2025)

All other figures marked `ASSUMPTION` above are my own estimates, not
sourced — the calculator (`analysis/tam_sam_som_calculator.py`) makes every
one of them a named, editable variable so the model can be re-run under
different assumptions in seconds.

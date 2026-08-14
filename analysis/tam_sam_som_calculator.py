"""
TAM / SAM / SOM calculator for the UK online language-tutoring market-sizing
case study (see market_sizing_report.md for full write-up and sources).

Two independent methods are computed and cross-checked against each other:
  1. Top-down: published market-research estimates, apportioned to the UK
  2. Bottom-up: a population -> interest -> willingness-to-pay -> spend funnel

A sensitivity table is also produced, since the two "soft" assumptions in the
bottom-up funnel (willingness-to-pay rate and average annual spend) are the
ones most likely to be wrong, and a market-sizing case study is only useful
if it shows how sensitive the conclusion is to its weakest assumptions.
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(exist_ok=True)

# -----------------------------------------------------------------------------
# 1. TOP-DOWN — published market-research figures (see report for citations)
# -----------------------------------------------------------------------------
# Global online language-learning market, 2025 (three independent vendor
# estimates, shown to make the point that these numbers disagree by ~40%
# depending on scope — this is normal and worth flagging, not hiding)
global_market_estimates_usd_bn = {"Grand View Research": 19.39, "Vendor B": 22.86, "Vendor C": 16.62}
global_market_mid_usd_bn = np.median(list(global_market_estimates_usd_bn.values()))

UK_SHARE_OF_GLOBAL = 0.035  # UK ~3.4-3.6% of global GDP at market exchange rates; used as an apportionment proxy
uk_topdown_tam_usd_bn = global_market_mid_usd_bn * UK_SHARE_OF_GLOBAL

# UK online tutoring market (all subjects, all ages), published estimate, GBP
uk_online_tutoring_market_gbp_bn = 2.3
LANGUAGE_SHARE_OF_TUTORING = 0.25  # assumption: languages are one of several major subject categories (academic, professional, languages)
uk_topdown_sam_gbp_bn = uk_online_tutoring_market_gbp_bn * LANGUAGE_SHARE_OF_TUTORING

# -----------------------------------------------------------------------------
# 2. BOTTOM-UP — population funnel
# -----------------------------------------------------------------------------
UK_POPULATION = 69_500_000          # ONS provisional mid-2025 estimate
ADULT_SHARE = 0.79                   # approximation pending ONS mid-2025 age breakdown (due summer 2026)
PCT_INTERESTED_IN_LEARNING = 0.51    # British Council / YouGov survey: adults "interested in learning a language now"
PCT_WOULD_PAY_FOR_TUTORING = 0.15    # ASSUMPTION: share of interested learners who'd pay for structured/1:1 tutoring vs free self-study apps (self-learning apps hold ~64% of the language-learning market per Technavio)
AVG_ANNUAL_SPEND_GBP = 400            # ASSUMPTION: blended annual spend for an active paying online-tutoring customer (based on typical $10-30/hr marketplace pricing at moderate weekly usage)

adults = UK_POPULATION * ADULT_SHARE
interested = adults * PCT_INTERESTED_IN_LEARNING
would_pay = interested * PCT_WOULD_PAY_FOR_TUTORING
uk_bottomup_sam_gbp = would_pay * AVG_ANNUAL_SPEND_GBP

funnel = pd.DataFrame([
    {"stage": "UK population", "count": UK_POPULATION},
    {"stage": "Adults (18+)", "count": round(adults)},
    {"stage": "Interested in learning a language now", "count": round(interested)},
    {"stage": "Would pay for online tutoring (not just free apps)", "count": round(would_pay)},
])
funnel["pct_of_population"] = (funnel["count"] / UK_POPULATION * 100).round(2)
funnel.to_csv(OUT / "bottom_up_funnel.csv", index=False)

# -----------------------------------------------------------------------------
# 3. SOM — realistic 2-year obtainable share for a mid-sized marketplace
#    operator entering/growing in this segment (not a single tutor)
# -----------------------------------------------------------------------------
SOM_SHARE_OF_SAM_LOW, SOM_SHARE_OF_SAM_HIGH = 0.02, 0.06  # 2-6% of SAM: realistic range for an established #2/#3 marketplace player, not a new entrant with 0% brand awareness
som_low_gbp_bn = uk_bottomup_sam_gbp / 1e9 * SOM_SHARE_OF_SAM_LOW
som_high_gbp_bn = uk_bottomup_sam_gbp / 1e9 * SOM_SHARE_OF_SAM_HIGH

# -----------------------------------------------------------------------------
# 4. Sensitivity table — vary the two weakest assumptions
# -----------------------------------------------------------------------------
pay_rates = [0.08, 0.12, 0.15, 0.20, 0.25]
spend_levels = [250, 325, 400, 475, 550]

sens_rows = []
for pr in pay_rates:
    for spend in spend_levels:
        sam = interested * pr * spend
        sens_rows.append({"pct_would_pay": pr, "avg_annual_spend_gbp": spend, "sam_gbp_m": round(sam / 1e6, 1)})
sensitivity = pd.DataFrame(sens_rows)
sensitivity_pivot = sensitivity.pivot(index="pct_would_pay", columns="avg_annual_spend_gbp", values="sam_gbp_m")
sensitivity_pivot.to_csv(OUT / "sam_sensitivity_table.csv")

# -----------------------------------------------------------------------------
# 5. Summary output
# -----------------------------------------------------------------------------
summary = pd.DataFrame([
    {"metric": "TAM (top-down, global online language learning, median of 3 vendor estimates)", "value_gbp_bn": round(global_market_mid_usd_bn * 0.79, 2), "method": "top-down"},  # USD->GBP approx conversion noted in report
    {"metric": "TAM (top-down, UK apportioned by GDP share)", "value_gbp_bn": round(uk_topdown_tam_usd_bn * 0.79, 2), "method": "top-down"},
    {"metric": "SAM (top-down, UK online tutoring x language share)", "value_gbp_bn": round(uk_topdown_sam_gbp_bn, 2), "method": "top-down"},
    {"metric": "SAM (bottom-up, population funnel)", "value_gbp_bn": round(uk_bottomup_sam_gbp / 1e9, 2), "method": "bottom-up"},
    {"metric": "SOM (2-6% of bottom-up SAM, 2-year horizon)", "value_gbp_bn": f"{som_low_gbp_bn:.3f} - {som_high_gbp_bn:.3f}", "method": "bottom-up"},
])
summary.to_csv(OUT / "tam_sam_som_summary.csv", index=False)

print(summary.to_string(index=False))
print(f"\nCross-check: top-down SAM £{uk_topdown_sam_gbp_bn:.2f}bn vs bottom-up SAM £{uk_bottomup_sam_gbp/1e9:.2f}bn "
      f"({'within' if abs(uk_topdown_sam_gbp_bn - uk_bottomup_sam_gbp/1e9) / uk_topdown_sam_gbp_bn < 0.5 else 'outside'} 50% of each other)")

# -----------------------------------------------------------------------------
# 6. Charts
# -----------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7, 6))
sizes = [uk_topdown_sam_gbp_bn, uk_bottomup_sam_gbp / 1e9, (som_low_gbp_bn + som_high_gbp_bn) / 2]
labels = [f"SAM (top-down)\n£{uk_topdown_sam_gbp_bn:.2f}bn", f"SAM (bottom-up)\n£{uk_bottomup_sam_gbp/1e9:.2f}bn",
          f"SOM (mid-point)\n£{(som_low_gbp_bn+som_high_gbp_bn)/2:.2f}bn"]
ax.bar(labels, sizes, color=["#2e6da4", "#1a3a5c", "#27ae60"])
ax.set_ylabel("£ billion")
ax.set_title("UK Online Language Tutoring: SAM (two methods) vs SOM")
plt.tight_layout()
plt.savefig(OUT / "tam_sam_som_comparison.png", dpi=150)
plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
im = ax.imshow(sensitivity_pivot.values, cmap="YlGnBu", aspect="auto")
ax.set_xticks(range(len(sensitivity_pivot.columns)))
ax.set_xticklabels([f"£{c}" for c in sensitivity_pivot.columns])
ax.set_yticks(range(len(sensitivity_pivot.index)))
ax.set_yticklabels([f"{r*100:.0f}%" for r in sensitivity_pivot.index])
ax.set_xlabel("Avg annual spend per paying customer")
ax.set_ylabel("% of interested learners who'd pay for tutoring")
ax.set_title("SAM sensitivity (£m) to the two weakest assumptions")
for i in range(len(sensitivity_pivot.index)):
    for j in range(len(sensitivity_pivot.columns)):
        ax.text(j, i, f"{sensitivity_pivot.values[i, j]:.0f}", ha="center", va="center", fontsize=8)
plt.colorbar(im, ax=ax, label="SAM (£m)")
plt.tight_layout()
plt.savefig(OUT / "sam_sensitivity_heatmap.png", dpi=150)
plt.close()

print(f"\nOutputs written to {OUT}")

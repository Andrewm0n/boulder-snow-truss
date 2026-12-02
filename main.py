"""Run the whole project: data -> sweep -> best design -> summary and plots."""
import os
import matplotlib.pyplot as plt
import pandas as pd
from params import SPAN, WIDER_SPAN, HEIGHTS, SNOW_DENSITY, G
from fetch_snow import fetch_snow, design_depth
from fetch_price import lumber_price
from truss import design
from sweep import height_sweep, best_height, self_weight_change
from plots import draw_truss, plot_sweep, plot_snow_history, summary_text

if not os.path.exists("data/snow.csv"):    # fetch once; reruns work offline
    fetch_snow()
depth = design_depth()
sweep = height_sweep(SPAN, depth, HEIGHTS)
best = best_height(sweep)
d = design(SPAN, best["height_m"], depth)
wider = best_height(height_sweep(WIDER_SPAN, depth, HEIGHTS))    # S4 what-if

os.makedirs("results", exist_ok=True)
sweep.to_csv("results/sweep.csv", index=False)

change = self_weight_change(SPAN, best["height_m"], depth)
print(f"Design snow: {depth:.2f} m deep = {SNOW_DENSITY * G * depth:.0f} Pa on the roof\n")
print(summary_text(d, depth, SNOW_DENSITY, best["height_m"], change, lumber_price()))
print(f"\nWhat if: {WIDER_SPAN:.0f} m span: best height {wider['height_m']:.1f} m, "
      f"weight {wider['weight_kg']:.1f} kg")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 8))
draw_truss(ax1, d)
ax1.set_ylim(-0.6, best["height_m"] + 0.5)    # room for the joint numbers
plot_sweep(ax2, sweep, best, lumber_price())
fig.tight_layout()
fig.savefig("results/plots.png", dpi=200, bbox_inches="tight")

fig2, ax3 = plt.subplots(figsize=(8, 3.5))    # the data behind the design load
plot_snow_history(ax3, pd.read_csv("data/snow.csv"))
fig2.savefig("results/snow_history.png", dpi=200, bbox_inches="tight")
plt.show()

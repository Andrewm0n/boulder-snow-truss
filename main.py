"""Run the whole project: data -> sweep -> best design -> summary and plots."""
import os
import matplotlib.pyplot as plt
from params import SPAN, WIDER_SPAN, HEIGHTS, SNOW_DENSITY, G
from fetch_snow import fetch_snow, design_depth
from truss import design, left_half
from sweep import height_sweep, best_height, self_weight_change
from plots import draw_truss, plot_sweep

if not os.path.exists("data/snow.csv"):    # fetch once; reruns work offline
    fetch_snow()
depth = design_depth()
sweep = height_sweep(SPAN, depth, HEIGHTS)
best = best_height(sweep)
d = design(SPAN, best["height_m"], depth)
wider = best_height(height_sweep(WIDER_SPAN, depth, HEIGHTS))    # S4 what-if

os.makedirs("results", exist_ok=True)
sweep.to_csv("results/sweep.csv", index=False)

print(f"Design snow: {depth:.2f} m deep = {SNOW_DENSITY * G * depth:.0f} Pa on the roof")
print(f"Best height: {best['height_m']:.1f} m, truss weight {best['weight_kg']:.1f} kg, "
      f"all members {1000 * d['side']:.0f} mm square")
print("Member lengths, left side (the right side mirrors it):")
for i, j, L in left_half(d):
    print(f"  joints {i}-{j}: {L:.3f} m")
print(f"Largest tension {d['forces'].max():.0f} N, compression {d['forces'].min():.0f} N")
print(f"Self-weight changes the design weight by {self_weight_change(SPAN, best['height_m'], depth):.1f}%")
print(f"{WIDER_SPAN:.0f} m span: best height {wider['height_m']:.1f} m, weight {wider['weight_kg']:.1f} kg")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 8))
draw_truss(ax1, d)
plot_sweep(ax2, sweep, best)
fig.tight_layout()
fig.savefig("results/plots.png", dpi=200)
plt.show()

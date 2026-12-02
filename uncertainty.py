"""A3 add-on: how far the answer moves when snow density moves."""
import matplotlib.pyplot as plt
from params import SPAN, HEIGHTS
from fetch_snow import design_depth
from sweep import height_sweep, best_height

depth = design_depth()
fig, ax = plt.subplots(figsize=(8, 4))
for density in (100, 200, 300):
    sweep = height_sweep(SPAN, depth, HEIGHTS, density)
    best = best_height(sweep)
    print(f"snow {density} kg/m^3: best height {best['height_m']:.1f} m, "
          f"weight {best['weight_kg']:.1f} kg")
    ax.plot(sweep["height_m"], sweep["weight_kg"], label=f"{density} kg/m³ (lightest at {best['height_m']:.1f} m)")
    ax.plot(best["height_m"], best["weight_kg"], "ko")
ax.set_xlabel("Truss height (m)")
ax.set_ylabel("Truss weight (kg)")
ax.legend(title="Snow density")
fig.savefig("results/density.png", dpi=200, bbox_inches="tight")
plt.show()

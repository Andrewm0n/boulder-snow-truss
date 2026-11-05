"""A3 add-on: how far the answer moves when snow density moves."""
from params import SPAN, HEIGHTS
from fetch_snow import design_depth
from sweep import height_sweep, best_height

depth = design_depth()
for density in (100, 200, 300):
    best = best_height(height_sweep(SPAN, depth, HEIGHTS, density))
    print(f"snow {density} kg/m^3: best height {best['height_m']:.1f} m, "
          f"weight {best['weight_kg']:.1f} kg")

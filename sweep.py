"""The S4 height sweep and the S2 self-weight test, both built on truss.design."""
import pandas as pd
from params import SNOW_DENSITY
from truss import design


def height_sweep(span, depth, heights, snow_density=SNOW_DENSITY):
    """Truss weight (kg) at every height (m), as a table."""
    rows = [{"height_m": h, "weight_kg": design(span, h, depth, snow_density)["weight"]}
            for h in heights]
    return pd.DataFrame(rows)


def best_height(sweep):
    """The row of the sweep with the lightest truss."""
    return sweep.loc[sweep["weight_kg"].idxmin()]


def self_weight_change(span, height, depth, snow_density=SNOW_DENSITY):
    """% change in truss weight when the wood's own weight is included (S2)."""
    without = design(span, height, depth, snow_density)["weight"]
    with_wood = design(span, height, depth, snow_density, self_weight=True)["weight"]
    return 100 * (with_wood - without) / without

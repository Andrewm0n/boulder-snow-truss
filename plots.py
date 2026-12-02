"""The figures, and the text summary shared by main.py and slider.py."""
from itertools import zip_longest
import pandas as pd
from truss import cut_list, lumber_cost


def draw_truss(ax, d):
    """Members colored tension red / compression blue / zero gray, width by real size."""
    ax.clear()
    for (i, j), F in zip(d["members"], d["forces"]):
        x = [d["nodes"][i][0], d["nodes"][j][0]]
        y = [d["nodes"][i][1], d["nodes"][j][1]]
        color = "gray" if abs(F) < 1 else ("red" if F > 0 else "blue")
        ax.plot(x, y, color=color, linewidth=100 * d["side"])    # 50 mm draws 5 points wide
    for k, (x, y) in enumerate(d["nodes"]):    # joint numbers, matching truss.py
        ax.annotate(str(k), (x, y), xytext=(0, -13 if k < 5 else 7), textcoords="offset points",
                    ha="center", fontsize=8, color="dimgray")
    ax.set_aspect("equal")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_title(f"All members {1000 * d['side']:.0f} mm square, truss weight {d['weight']:.1f} kg\n"
                 "(red tension, blue compression, gray zero)")


def plot_sweep(ax, sweep, best, price):
    """Weight vs height with the lightest design marked, and lumber cost on the right axis."""
    ax.clear()
    ax.plot(sweep["height_m"], sweep["weight_kg"], "k.-")
    ax.axvline(best["height_m"], color="green", linestyle="--", linewidth=1)
    ax.plot(best["height_m"], best["weight_kg"], "o", color="green", markersize=14,
            fillstyle="none", markeredgewidth=2)
    cost = lumber_cost(best["weight_kg"], price)
    ax.annotate(f"Wholesale lumber cost: ${cost:.0f}", (best["height_m"], best["weight_kg"]),
                xytext=(30, 45), textcoords="offset points", arrowprops={"arrowstyle": "->"},
                bbox={"boxstyle": "round", "facecolor": "lightyellow"})
    dollars = ax.secondary_yaxis("right", functions=(lambda w: lumber_cost(w, price),
                                                      lambda c: c / lumber_cost(1, price)))
    dollars.set_ylabel("Lumber cost ($)")
    ax.set_title(f"Lightest truss: {best['height_m']:.1f} m tall, {best['weight_kg']:.1f} kg")
    ax.set_xlabel("Truss height (m)")
    ax.set_ylabel("Truss weight (kg)")


def plot_snow_history(ax, snow):
    """Daily snow depth (m) for the whole history, with the design day marked."""
    dates = pd.to_datetime(snow["time"])
    worst = snow["snow_depth_max"].idxmax()
    ax.plot(dates, snow["snow_depth_max"], color="steelblue", linewidth=0.7, label="Daily maximum depth")
    ax.plot(dates[worst], snow["snow_depth_max"][worst], "ro",
            label=f"Design depth: {snow['snow_depth_max'][worst]:.2f} m on {snow['time'][worst]}")
    ax.set_xlabel("Date")
    ax.set_ylabel("Snow depth (m)")
    ax.legend()


def summary_text(d, depth, density, height, self_weight, price):
    """Three labeled columns: the design, its forces, and a cut list for the whole truss."""
    design = ["DESIGN",
              f"Height      {height:.1f} m (lightest)",
              f"Thickness   {1000 * d['side']:.0f} mm square",
              f"Weight      {d['weight']:.1f} kg",
              f"Cost        ${lumber_cost(d['weight'], price):.0f} (wholesale)",
              f"Snow        {depth:.2f} m deep at {density:.0f} kg/m^3"]
    forces = ["FORCES",
              f"Max tension      {d['forces'].max():,.0f} N",
              f"Max compression  {-d['forces'].min():,.0f} N",
              f"Self-weight      +{self_weight:.1f}%"]
    cuts = ["CUT LIST (joint to joint)"] + [f"{count} x {name:<13}{L:.2f} m"
                                         for name, count, L in cut_list(d)]
    rows = zip_longest(design, forces, cuts, fillvalue="")
    return "\n".join(a.ljust(39) + b.ljust(29) + c for a, b, c in rows)

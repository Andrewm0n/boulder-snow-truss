"""The two figures: the truss itself, and weight vs height."""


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


def plot_sweep(ax, sweep, best):
    """Weight vs height with the lightest design marked."""
    ax.clear()
    ax.plot(sweep["height_m"], sweep["weight_kg"], "k.-")
    ax.plot(best["height_m"], best["weight_kg"], "go", markersize=10,
            label=f"best: {best['height_m']:.1f} m, {best['weight_kg']:.1f} kg")
    ax.set_xlabel("Truss height (m)")
    ax.set_ylabel("Truss weight (kg)")
    ax.legend()

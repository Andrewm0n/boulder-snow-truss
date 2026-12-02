"""One window: set span and snow density; the lightest height is chosen automatically."""
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from params import SPAN, HEIGHTS, SNOW_DENSITY
from fetch_snow import design_depth
from fetch_price import lumber_price
from truss import design
from sweep import height_sweep, best_height, self_weight_change
from plots import draw_truss, plot_sweep, summary_text

depth = design_depth()
price = lumber_price()
fig, (ax_truss, ax_curve) = plt.subplots(2, 1, figsize=(9, 10))
fig.subplots_adjust(left=0.1, right=0.88, top=0.95, bottom=0.34, hspace=0.45)
readout = fig.text(0.04, 0.265, "", family="monospace", fontsize=9, va="top")
span_slider = Slider(fig.add_axes([0.28, 0.10, 0.52, 0.025]), "Span (m)", 6, 12,
                     valinit=SPAN, valstep=0.1, initcolor="none")
density_slider = Slider(fig.add_axes([0.28, 0.06, 0.52, 0.025]), "Snow density (kg/m³)",
                        100, 300, valinit=SNOW_DENSITY, initcolor="none")


def update(_):
    """Find the lightest height for the slider values, then redraw everything."""
    span, density = span_slider.val, density_slider.val
    sweep = height_sweep(span, depth, HEIGHTS, density)
    best = best_height(sweep)
    d = design(span, best["height_m"], depth, density)
    change = self_weight_change(span, best["height_m"], depth, density)

    draw_truss(ax_truss, d)
    ax_truss.set_xlim(-0.5, span + 0.5)    # truss fills the width; the height scale stays fixed
    ax_truss.set_ylim(-0.5, 4)
    plot_sweep(ax_curve, sweep, best, price)
    readout.set_text(summary_text(d, depth, density, best["height_m"], change, price))
    fig.canvas.draw_idle()


for slider in (span_slider, density_slider):
    slider.on_changed(update)
update(None)
fig.savefig("results/window.png", dpi=200, bbox_inches="tight")    # the window, saved from code
plt.show()

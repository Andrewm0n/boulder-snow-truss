"""One window: drag span, height and snow density; everything updates live."""
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from params import SPAN, HEIGHTS, SNOW_DENSITY
from fetch_snow import design_depth
from truss import design, left_half
from sweep import height_sweep, best_height, self_weight_change
from plots import draw_truss, plot_sweep

depth = design_depth()
fig, (ax_truss, ax_curve) = plt.subplots(2, 1, figsize=(9, 9))
fig.subplots_adjust(left=0.12, right=0.95, top=0.95, bottom=0.27, hspace=0.35)
readout = fig.text(0.03, 0.15, "", family="monospace")
span_slider = Slider(fig.add_axes([0.2, 0.10, 0.6, 0.025]), "Span (m)", 6, 12, valinit=SPAN)
height_slider = Slider(fig.add_axes([0.2, 0.06, 0.6, 0.025]), "Height (m)",
                       HEIGHTS[0], HEIGHTS[-1], valinit=1.8)
density_slider = Slider(fig.add_axes([0.2, 0.02, 0.6, 0.025]), "Snow (kg/m^3)",
                        100, 300, valinit=SNOW_DENSITY)


def update(_):
    """Redraw the truss, the weight curve and the numbers for the slider values."""
    span, height, density = span_slider.val, height_slider.val, density_slider.val
    d = design(span, height, depth, density)
    sweep = height_sweep(span, depth, HEIGHTS, density)
    best = best_height(sweep)
    change = self_weight_change(span, height, depth, density)

    draw_truss(ax_truss, d)
    ax_truss.set_xlim(-0.5, 12.5)
    ax_truss.set_ylim(-0.5, 5.5)
    plot_sweep(ax_curve, sweep, best)
    ax_curve.plot(height, d["weight"], "ro", label=f"current: {height:.1f} m")
    ax_curve.legend()
    readout.set_text(f"Snow {depth:.2f} m deep   Largest tension {d['forces'].max():.0f} N   "
                     f"compression {d['forces'].min():.0f} N\n"
                     f"All members {1000 * d['side']:.0f} mm square   "
                     f"Self-weight changes this design by {change:.1f}%\n"
                     "Left side lengths (m), by joints: " +
                     "  ".join(f"{i}-{j} {L:.2f}" for i, j, L in left_half(d)))
    fig.canvas.draw_idle()


for slider in (span_slider, height_slider, density_slider):
    slider.on_changed(update)
update(None)
plt.show()

"""A3 add-on: check our member forces against an independent truss calculator.

Steps: run this file, enter the printed joints, members and loads into an
online truss calculator, paste its 13 forces into REFERENCE, run again.
"""
from params import SPAN, SNOW_DENSITY
from fetch_snow import design_depth
from truss import pratt_truss, snow_loads, solve_truss

HEIGHT = 1.8      # the best height, which we check (m)
REFERENCE = []    # calculator forces (N, + = tension), same member order as truss.py

nodes, members, supports = pratt_truss(SPAN, HEIGHT)
loads = snow_loads(nodes, SPAN, design_depth(), SNOW_DENSITY)
forces, _ = solve_truss(nodes, members, supports, loads)

print("joints (m):", nodes.round(3).tolist())
print("downward joint loads (N):", abs(loads[1::2]).round(1).tolist())
for k, (i, j) in enumerate(members):
    line = f"member {i}-{j}: ours {forces[k]:9.1f} N"
    if REFERENCE:
        diff = 100 * (forces[k] - REFERENCE[k]) / abs(forces).max()
        line += f"   calculator {REFERENCE[k]:9.1f} N   diff {diff:5.1f}% of largest force"
    print(line)

"""Verification: the code must reproduce cases we solved by hand."""
import numpy as np
from truss import pratt_truss, snow_loads, solve_truss, member_side, common_side, design, left_half

# 1. Triangle from the brief, solved by the method of joints
nodes = np.array([[0, 0], [2, 0], [1, 1]])
members = [(0, 1), (0, 2), (1, 2)]
loads = np.array([0, 0, 0, 0, 0, -1000])
forces, reactions = solve_truss(nodes, members, [0, 1, 3], loads)
assert np.allclose(forces, [500, -707.1, -707.1], atol=0.1), forces
assert np.allclose(reactions, [0, 500, 500]), reactions
print("triangle: OK", forces.round(1), reactions.round(1))

# 2. Hand sizing: 10 kN tension, and 10 kN compression in a 2 m member
assert abs(member_side(10000, 2) - 0.05025) < 1e-4       # sqrt(F/Ft)
assert abs(member_side(-10000, 2) - 0.05905) < 1e-4      # Euler buckling governs
assert abs(member_side(-10000, 0.1) - 0.03277) < 1e-4    # short member: crushing governs
assert abs(common_side([10000, -10000], [2, 2]) - 0.05905) < 1e-4    # worst member sets it
assert common_side([10, -10], [2, 2]) == 0.038                        # lumber minimum
print("hand sizing: OK")

# 3. Pratt truss: supports carry all the snow; all 13 forces match hand section cuts
nodes, members, supports = pratt_truss(span=8, height=1.5)
loads = snow_loads(nodes, span=8, depth=0.5, snow_density=200)
forces, reactions = solve_truss(nodes, members, supports, loads)
total_snow = 200 * 9.81 * 0.5 * 0.6 * 8                  # density*g*depth*spacing*span
assert np.isclose(reactions[1] + reactions[2], total_snow)
assert np.isclose(reactions[1], reactions[2])            # symmetric
P, p, h = total_snow / 4, 2, 1.5                         # joint load, panel width, height
sin = (h / 2) / np.hypot(p, h / 2)                       # top chord slope
expected = [3 * P * p / h] * 4 + [-1.5 * P / sin, -P / sin, -P / sin, -1.5 * P / sin]   # chords
expected += [0, P, 0, -0.5 * P / sin, -0.5 * P / sin]    # verticals, diagonals
assert np.allclose(forces, expected, atol=1e-6), forces
lengths = {(i, j): L for i, j, L in left_half(design(8, 1.5, 0.5))}
assert len(lengths) == 7 and np.isclose(lengths[0, 5], np.hypot(p, h / 2))    # end top chord
print(f"Pratt forces: OK, supports carry {total_snow:.0f} N")

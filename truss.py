"""Core model: build a Pratt roof truss, solve member forces, size members."""
import numpy as np
from params import G, SPACING, FT, FC, E_MIN, WOOD_DENSITY, SNOW_DENSITY, MIN_SIDE, BOARD_FOOT

# What each member is, in the same order as members in pratt_truss
MEMBER_TYPES = ["bottom chord"] * 4 + ["top chord"] * 4 + ["side post", "center post", "side post"] + ["diagonal"] * 2


def pratt_truss(span, height):
    """Joints (m), members (joint pairs), and supported directions for 4 panels."""
    p = span / 4
    nodes = np.array([[0, 0], [p, 0], [2*p, 0], [3*p, 0], [4*p, 0],   # bottom 0-4
                      [p, height/2], [2*p, height], [3*p, height/2]])  # top 5-7
    members = [(0, 1), (1, 2), (2, 3), (3, 4),    # bottom chord
               (0, 5), (5, 6), (6, 7), (7, 4),    # top chord
               (1, 5), (2, 6), (3, 7),            # verticals
               (5, 2), (7, 2)]                    # diagonals
    supports = [0, 1, 9]    # pin at joint 0 (x and y), roller at joint 4 (y)
    return nodes, members, supports


def snow_loads(nodes, span, depth, snow_density):
    """Downward load (N) at each roof joint from snow on one truss's strip."""
    total = snow_density * G * depth * SPACING * span
    loads = np.zeros(2 * len(nodes))
    for joint, share in {0: 0.5, 5: 1, 6: 1, 7: 1, 4: 0.5}.items():
        loads[2*joint + 1] = -share * total / 4    # y direction, 4 panels
    return loads


def solve_truss(nodes, members, supports, loads):
    """Member forces (N, + = tension) and support reactions (N)."""
    A = np.zeros((2 * len(nodes), len(members) + len(supports)))
    for k, (i, j) in enumerate(members):
        dx, dy = nodes[j] - nodes[i]
        L = np.hypot(dx, dy)
        A[2*i:2*i+2, k] = [dx/L, dy/L]      # member pulls joint i toward j
        A[2*j:2*j+2, k] = [-dx/L, -dy/L]    # and joint j toward i
    for k, dof in enumerate(supports):
        A[dof, len(members) + k] = 1        # reaction at a support
    x = np.linalg.solve(A, -loads)          # forces sum to zero at every joint
    return x[:len(members)], x[len(members):]


def member_side(force, length):
    """Side (m) of the smallest square wood section that carries force (N)."""
    if force >= 0:
        return np.sqrt(force / FT)                                # tension
    crush = np.sqrt(-force / FC)
    buckle = (12 * -force * length**2 / (np.pi**2 * E_MIN)) ** 0.25  # Euler
    return max(crush, buckle)


def common_side(forces, lengths):
    """Side (m) of the one square section used for every member in the truss."""
    needed = [member_side(F, L) for F, L in zip(forces, lengths)]
    return max(needed + [MIN_SIDE])    # the worst member sets it; never below real lumber


def self_weight_loads(nodes, members, side, lengths):
    """Each member's weight (N), split half to each end joint."""
    loads = np.zeros(2 * len(nodes))
    for (i, j), L in zip(members, lengths):
        w = WOOD_DENSITY * side**2 * L * G
        loads[2*i + 1] -= w / 2
        loads[2*j + 1] -= w / 2
    return loads


def design(span, height, depth, snow_density=SNOW_DENSITY, self_weight=False):
    """Solve and size one truss. Returns a dict; weight in kg."""
    nodes, members, supports = pratt_truss(span, height)
    lengths = np.array([np.linalg.norm(nodes[j] - nodes[i]) for i, j in members])
    loads = snow_loads(nodes, span, depth, snow_density)
    forces, _ = solve_truss(nodes, members, supports, loads)
    side = common_side(forces, lengths)
    if self_weight:    # one more pass with the wood's own weight added
        loads = loads + self_weight_loads(nodes, members, side, lengths)
        forces, _ = solve_truss(nodes, members, supports, loads)
        side = common_side(forces, lengths)
    weight = WOOD_DENSITY * side**2 * lengths.sum()
    return {"nodes": nodes, "members": members, "forces": forces, "lengths": lengths,
            "side": side, "weight": weight}


def cut_list(d):
    """(member type, how many, length in m) for the whole truss."""
    types = list(dict.fromkeys(MEMBER_TYPES))    # each type once, in order
    return [(t, MEMBER_TYPES.count(t), d["lengths"][MEMBER_TYPES.index(t)]) for t in types]


def lumber_cost(weight, price):
    """Lumber cost ($) for a truss weight (kg), at a price in $ per board foot."""
    return weight / WOOD_DENSITY / BOARD_FOOT * price

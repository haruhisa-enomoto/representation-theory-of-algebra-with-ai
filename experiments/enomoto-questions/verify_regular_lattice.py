"""Verify the twelve-element lattice in the inbound Enomoto Q20 answer.

Pure finite-order calculation; no algebra/module engine is used.
Run from the repository root with uv run python <this file>.
"""

import json
import platform
from datetime import datetime
from itertools import product
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def order_from_covers(covers):
    n = len(covers)
    le = [[i == j or j in covers[i] for j in range(n)] for i in range(n)]
    for k, i, j in product(range(n), repeat=3):
        le[i][j] |= le[i][k] and le[k][j]
    check(all(not (le[i][j] and le[j][i]) for i in range(n) for j in range(i)),
          "Cover relation contains a cycle")
    actual = [[j for j in range(n) if i != j and le[i][j]
               and not any(k not in (i, j) and le[i][k] and le[k][j]
                           for k in range(n))] for i in range(n)]
    check(actual == covers, "Input includes a non-cover or omits a cover")
    return le


def lattice_operations(le):
    n = len(le)
    meet, join = {}, {}
    for a, b in product(range(n), repeat=2):
        lo = [x for x in range(n) if le[x][a] and le[x][b]]
        hi = [x for x in range(n) if le[a][x] and le[b][x]]
        m = [x for x in lo if all(le[y][x] for y in lo)]
        j = [x for x in hi if all(le[x][y] for y in hi)]
        check(len(m) == len(j) == 1, "Not a lattice")
        meet[a, b], join[a, b] = m[0], j[0]
    return meet, join


def generated_congruence(a, b, meet, join, n):
    roots = list(range(n))

    def root(x):
        while roots[x] != x:
            x = roots[x]
        return x

    def merge(x, y):
        x, y = root(x), root(y)
        if x == y:
            return False
        roots[max(x, y)] = min(x, y)
        return True

    merge(a, b)
    changed = True
    while changed:
        changed = False
        for x, y, z in product(range(n), repeat=3):
            if root(x) == root(y):
                changed |= merge(meet[x, z], meet[y, z])
                changed |= merge(join[x, z], join[y, z])
    return tuple(root(x) for x in range(n))


def main():
    covers = [[1, 3, 8], [2, 5], [7, 9], [4, 5], [6, 10], [6],
              [7], [11], [9, 10], [11], [11], []]
    expected_core = [[], [1], [2], [3], [4], [1, 3], [1, 4],
                     [2, 3, 4], [8], [1, 2, 8], [3, 4, 8], [1, 2, 3, 4, 8]]
    le = order_from_covers(covers)
    n = len(le)
    meet, join = lattice_operations(le)
    lower = [[x for x in range(n) if y in covers[x]] for y in range(n)]
    jirr = [x for x in range(n) if len(lower[x]) == 1]
    mirr = [x for x in range(n) if len(covers[x]) == 1]
    for x, y, z in product(range(n), repeat=3):
        check(join[x, y] != join[x, z] or join[x, meet[y, z]] == join[x, y],
              "Join semidistributivity failed")
        check(meet[x, y] != meet[x, z] or meet[x, join[y, z]] == meet[x, y],
              "Meet semidistributivity failed")
    edge_con = {(x, y): generated_congruence(x, y, meet, join, n)
                for x in range(n) for y in covers[x]}
    jc = [edge_con[lower[j][0], j] for j in jirr]
    mc = [edge_con[m, covers[m][0]] for m in mirr]
    # In a finite lattice, these are the canonical surjections onto the
    # join-irreducible congruences. Bijectivity on both sides is precisely CU.
    check(len(set(jc)) == len(jc) == len(set(mc)) == len(mc)
          and set(jc) == set(mc) == set(edge_con.values()),
          "Congruence uniformity failed")
    labels = {}
    for (x, y), con in edge_con.items():
        candidates = [j for j in jirr if le[j][y] and not le[j][x]]
        minimal = [j for j in candidates if all(le[j][k] for k in candidates)]
        check(len(minimal) == 1, "Canonical join label is not unique")
        labels[x, y] = minimal[0]
        check(con == jc[jirr.index(minimal[0])], "Edge congruence label mismatch")
    cores = []
    for x in range(n):
        if not lower[x]:
            cores.append([])
            continue
        bottom = lower[x][0]
        for y in lower[x][1:]:
            bottom = meet[bottom, y]
        cores.append(sorted({lab for (a, b), lab in labels.items()
                             if le[bottom][a] and le[b][x]}))
    check(cores == expected_core, "Core-label table differs from attachment")
    degrees = [len(covers[x]) + len(lower[x]) for x in range(n)]
    check(degrees == [3] * n, "Hasse graph is not 3-regular")
    common = [x for x in range(n) if set(cores[x]) <= set(cores[7]) & set(cores[10])]
    check(common == [0, 3, 4], "Wrong common lower bounds")
    check(not set(cores[3]) <= set(cores[4]) and not set(cores[4]) <= set(cores[3]),
          "The alleged incomparable maximal lower bounds are comparable")
    result = {"date": datetime.now().astimezone().isoformat(),
              "agent": "/root", "python": platform.python_version(),
              "scope": "One explicitly supplied twelve-element lattice",
              "upper_covers": covers, "join_irreducibles": jirr,
              "edge_labels": [[x, y, lab] for (x, y), lab in labels.items()],
              "core_label_sets": cores, "hasse_degrees": degrees,
              "congruence_uniform": True, "semidistributive": True,
              "core_order_nonmeet_pair": [7, 10], "common_lower_bounds": common,
              "passed": True}
    target = Path("data/enomoto-questions/regular-lattice.json")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"passed": True, "elements": n, "covers": len(labels),
                      "degree": 3, "core_order_is_lattice": False,
                      "output": str(target), "python": platform.python_version()}))


if __name__ == "__main__":
    main()

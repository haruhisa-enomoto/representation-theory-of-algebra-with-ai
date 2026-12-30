"""Exact finite diagnostics for arrow gluing and changes of projective marking.

Algebraic realization uses the sign-decomposition theorem. No module
operations or experimental algebra engines are implemented here.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from itertools import permutations, product
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from sympy import Matrix
import sympy
from lib.g_fan_geometry import canonical, check_geometry, direct_product, normalize

AXES = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
PAIRS = tuple(permutations(range(3), 2))


def as_fan(row):
    return tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))


def encoded(fan):
    return dict(rays=fan[0], maximal_cones=fan[1])


def orthant_piece(fan, signs):
    rays, cones = fan
    selected = [[rays[i] for i in c] for c in cones
                if all(signs[j]*rays[i][j] >= 0 for i in c for j in range(3))]
    return normalize({v for c in selected for v in c}, selected)


def arrow_fan(arrows, fork):
    """Sign decomposition of kQ/(all paths of length two), in rank three."""
    cones = []
    pieces = {}
    for signs in product((-1, 1), repeat=3):
        active = [(i, j) for i, j in arrows if signs[i] == 1 and signs[j] == -1]
        axes = [tuple(signs[i]*v for v in AXES[i]) for i in range(3)]
        if not active:
            selected = [axes]
        elif len(active) == 1:
            i, j = active[0]
            k = next(k for k in range(3) if k not in (i, j))
            s = tuple(AXES[i][l]-AXES[j][l] for l in range(3))
            selected = [[axes[i], s, axes[k]], [s, axes[j], axes[k]]]
        else:
            assert len(active) == 2
            if active[0][0] == active[1][0]:
                order = (active[0][0], active[0][1], active[1][1])
                sign = 1
            else:
                assert active[0][1] == active[1][1]
                order = (active[0][1], active[0][0], active[1][0])
                sign = -1
            transformed = []
            for v in fork[0]:
                w = [0]*3
                for old, new in enumerate(order):
                    w[new] = sign*v[old]
                transformed.append(tuple(w))
            image = normalize(transformed,
                              [[transformed[i] for i in c] for c in fork[1]])
            piece = orthant_piece(image, signs)
            selected = [[piece[0][i] for i in c] for c in piece[1]]
            assert len(selected) == 5
        pieces[signs] = normalize({v for c in selected for v in c}, selected)
        cones.extend(selected)
    return normalize({v for c in cones for v in c}, cones), pieces


def remarked(fan, cone):
    rays, cones = fan
    basis = Matrix.hstack(*(Matrix(rays[i]) for i in cone))
    inverse = basis.inv()
    transformed = [tuple(int(x) for x in inverse*Matrix(v)) for v in rays]
    return normalize(transformed, [[transformed[i] for i in c] for c in cones]), inverse


def sign_coherent(fan):
    rays, cones = fan
    return all(not (min(rays[i][j] for i in c) < 0 < max(rays[i][j] for i in c))
               for c in cones for j in range(3))


def normal_signs(fan):
    rays, cones = fan
    for c in cones:
        inverse = Matrix.hstack(*(Matrix(rays[i]) for i in c)).inv()
        for j in range(3):
            row = tuple(inverse.row(j))
            if min(row) < 0 < max(row):
                return False
    return True


def chain_fan(m):
    chain = [(1, 0), *((1, -j) for j in range(1, m+1)), (0, -1)]
    cones = [chain[i:i+2] for i in range(len(chain)-1)]
    cones += [[(0, -1), (-1, 0)], [(-1, 0), (0, 1)], [(0, 1), (1, 0)]]
    return normalize({v for c in cones for v in c}, cones)


def connected_family(m):
    line = normalize([(-1,), (1,)], [[(-1,)], [(1,)]])
    left = direct_product(chain_fan(m), line)
    right = direct_product(line, chain_fan(1))
    cones = [[f[0][i] for i in c] for f, sign in ((left, -1), (right, 1))
             for c in f[1] if all(sign*f[0][i][1] >= 0 for i in c)]
    return normalize({v for c in cones for v in c}, cones)


def verify_witness(certificate):
    sources = {x["source_table_number"]: as_fan(x) for x in certificate["source_fans"]}
    lookup = {canonical(f) for f in sources.values()}
    witness = certificate["remarking_counterexample"]
    result, inverse = remarked(sources[witness["source"]], witness["old_cone"])
    assert result == as_fan(witness)
    assert [[int(x) for x in inverse.row(i)] for i in range(3)] == witness["coordinate_matrix"]
    check_geometry(result)
    assert normal_signs(result)
    assert canonical(result) not in lookup
    built, _ = arrow_fan(((0, 1), (0, 2)), sources[10])
    assert built == sources[10]
    for m in (1, 2, 3, 4):
        family = connected_family(m)
        assert len(family[0]) == m+7 and len(family[1]) == 2*m+10
        assert sign_coherent(family) and normal_signs(family)
    return dict(remarking_nonrealizable=True, fork_arrow_construction=True,
                family_ray_and_cone_counts_checked_through_m=4)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path,
                        default=Path("data/g-fan-classification/rank-four-products.json"))
    parser.add_argument("--subdivisions", type=Path,
                        default=Path("data/g-fan-rank-three-realization/subdivision-probe.json"))
    parser.add_argument("--out", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        print(json.dumps(verify_witness(json.loads(args.verify.read_text())), indent=2))
        return
    if args.out is None:
        parser.error("--out is required")
    source_rows = json.loads(args.source.read_text())["rank_three_fans"]
    fans = {x["source_table_number"]: as_fan(x) for x in source_rows}
    assert set(fans) == set(range(1, 62))
    lookup = {canonical(f): n for n, f in fans.items()}
    arrow_records = []
    all_fans = {}
    for bits in product((0, 1), repeat=6):
        arrows = tuple(a for a, present in zip(PAIRS, bits) if present)
        fan, pieces = arrow_fan(arrows, fans[10])
        assert canonical(fan) in lookup
        all_fans[arrows] = fan, pieces
        arrow_records.append(dict(arrows=arrows, source_table_number=lookup[canonical(fan)],
                                  **encoded(fan)))
    insertions = []
    for arrows, (_, pieces) in all_fans.items():
        for arrow in PAIRS:
            if arrow in arrows:
                continue
            new_arrows = tuple(sorted((*arrows, arrow)))
            _, new_pieces = all_fans[new_arrows]
            changed = {s for s in pieces if pieces[s] != new_pieces[s]}
            assert changed == {s for s in pieces if s[arrow[0]] == 1 and s[arrow[1]] == -1}
            insertions.append(dict(old_arrows=arrows, added_arrow=arrow,
                                   changed_orthants=sorted(changed)))
    reachable = {x["source_table_number"] for x in arrow_records}
    seed_classes = sorted(reachable)
    operations = json.loads(args.subdivisions.read_text())["operations"]
    while True:
        new = reachable | {x["target"] for x in operations
                           if x["source"] in reachable and x["target"] is not None}
        if new == reachable:
            break
        reachable = new
    markings = []
    counterexample = None
    for number, fan in fans.items():
        rays, cones = fan
        index = {v: i for i, v in enumerate(rays)}
        for cone in cones:
            negative = [index.get(tuple(-x for x in rays[i])) for i in cone]
            if None in negative or tuple(sorted(negative)) not in cones:
                continue
            image, inverse = remarked(fan, cone)
            coherent = sign_coherent(image)
            normals = normal_signs(image) if coherent else False
            match = lookup.get(canonical(image)) if coherent and normals else None
            row = dict(source=number, old_cone=cone, sign_coherent=coherent,
                       wall_normals=normals, target=match)
            markings.append(row)
            if counterexample is None and coherent and normals and match is None:
                counterexample = dict(**row, coordinate_matrix=[
                    [int(x) for x in inverse.row(i)] for i in range(3)], **encoded(image))
    assert counterexample is not None
    summary = dict(labelled_arrow_fans=len({f for f, _ in all_fans.values()}),
                   arrow_fan_classes=seed_classes, arrow_insertions=len(insertions),
                   convex_subdivision_closure=sorted(reachable),
                   marking_candidates=len(markings),
                   marking_counts=[dict(sign_coherent=a, wall_normals=b, classified=c, count=count)
                                   for (a,b,c), count in sorted(Counter(
                                       (x["sign_coherent"], x["wall_normals"], x["target"] is not None)
                                       for x in markings).items())])
    result = dict(date=datetime.now().astimezone().isoformat(), python=platform.python_version(),
                  sympy=sympy.__version__, command=[sys.executable, *sys.argv],
                  scope="All 64 loopless simple directed quivers on three labelled vertices; all 192 missing-arrow insertions; every opposite maximal-cone marking of the 61 published convex fans",
                  conventions="Elementary radical-square-zero algebras over an arbitrary field via sign decomposition; exact integer/rational fan combinatorics; no algebra or module computation",
                  summary=summary, source_fans=source_rows, arrow_fans=arrow_records,
                  arrow_insertions=insertions, markings=markings,
                  remarking_counterexample=counterexample,
                  connected_nonconvex_example=dict(m=3, **encoded(connected_family(3))))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

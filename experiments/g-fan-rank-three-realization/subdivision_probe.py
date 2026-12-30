"""Exact rank-three edge-subdivision diagnostic and two witness verifications.

This performs integral fan combinatorics, not algebra/module computations.
The source catalog is the previously checked AHIKM III rank-three table.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.g_fan_geometry import canonical, check_geometry, normalize


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def invrows(u, v, w):
    determinant = dot(u, cross(v, w))
    assert abs(determinant) == 1, "Non-unimodular cone"
    return tuple(tuple(x // determinant for x in row)
                 for row in (cross(v, w), cross(w, u), cross(u, v)))


def walls(fan):
    _, cones = fan
    result = defaultdict(list)
    for cone in cones:
        for edge in combinations(cone, 2):
            result[edge].append(next(i for i in cone if i not in edge))
    assert all(len(v) == 2 for v in result.values()), "Wall incidence"
    return result


def coefficients(fan, edge, link):
    rays, _ = fan
    u, v = (rays[i] for i in edge)
    w, z = (rays[i] for i in link)
    a, b, t = (dot(row, add(w, z)) for row in invrows(u, v, w))
    assert t == 0
    return a, b


def audit(fan):
    """Local checks; completeness comes from a source fan and subdivision."""
    rays, cones = fan
    positive = normals = convex = True
    for cone in cones:
        assert all(not (min(rays[i][j] for i in cone) < 0 <
                        max(rays[i][j] for i in cone)) for j in range(3))
        rows = invrows(*(rays[i] for i in cone))
        normals &= all(min(row) >= 0 or max(row) <= 0 for row in rows)
        support = tuple(sum(row[j] for row in rows) for j in range(3))
        convex &= all(dot(support, v) <= 1 for v in rays)
    edges = walls(fan)
    for edge, link in edges.items():
        positive &= min(coefficients(fan, edge, link)) >= 0
    cone_set = set(cones)
    flag = all(t in cone_set for t in combinations(range(len(rays)), 3)
               if all(e in edges for e in combinations(t, 2)))
    flag &= not any(all(e in edges for e in combinations(t, 2))
                    for t in combinations(range(len(rays)), 4))
    return dict(positive=bool(positive), wall_normals=bool(normals),
                convex=bool(convex), flag=bool(flag))


def subdivide(fan, edge):
    rays, cones = fan
    s = add(*(rays[i] for i in edge))
    assert s not in rays
    result = []
    for cone in cones:
        if set(edge) <= set(cone):
            w = next(i for i in cone if i not in edge)
            result.extend([[rays[edge[0]], s, rays[w]],
                           [rays[edge[1]], s, rays[w]]])
        else:
            result.append([rays[i] for i in cone])
    return normalize([*rays, s], result)


def order_check(fan):
    """Verify the oriented adjacency is the Hasse graph of a semidistributive lattice."""
    rays, cones = fan
    incidence = defaultdict(list)
    for j, cone in enumerate(cones):
        for edge in combinations(cone, 2):
            incidence[edge].append((j, next(i for i in cone if i not in edge)))
    adj = [set() for _ in cones]
    for edge, ((i, x), (j, _)) in incidence.items():
        normal = cross(*(rays[k] for k in edge))
        assert min(normal) >= 0 or max(normal) <= 0
        if max(normal) <= 0:
            normal = tuple(-v for v in normal)
        if dot(normal, rays[x]) > 0:
            adj[i].add(j)
        else:
            adj[j].add(i)
    reach = [set(s) for s in adj]
    for k in range(len(cones)):
        for i in range(len(cones)):
            if k in reach[i]:
                reach[i] |= reach[k]
    if any(i in reach[i] for i in range(len(cones))):
        return "cycle"
    if any(j in reach[k] for i in range(len(cones))
           for j in adj[i] for k in adj[i] if j != k):
        return "not_hasse"
    down = [s | {i} for i, s in enumerate(reach)]
    up = [{j for j, s in enumerate(down) if i in s} for i in range(len(cones))]
    positive_cone = next(i for i, c in enumerate(cones) if all(min(rays[j]) >= 0 for j in c))
    negative_cone = next(i for i, c in enumerate(cones) if all(max(rays[j]) <= 0 for j in c))
    if len(down[positive_cone]) != len(cones) or len(up[negative_cone]) != len(cones):
        return "wrong_extrema"
    meet = [[None]*len(cones) for _ in cones]
    join = [[None]*len(cones) for _ in cones]
    for i in range(len(cones)):
        meet[i][i] = join[i][i] = i
    for i, j in combinations(range(len(cones)), 2):
        common = down[i] & down[j]
        choices = [k for k in common if common <= down[k]]
        if len(choices) != 1:
            return "not_lattice"
        meet[i][j] = meet[j][i] = choices[0]
        common = up[i] & up[j]
        choices = [k for k in common if common <= up[k]]
        if len(choices) != 1:
            return "not_lattice"
        join[i][j] = join[j][i] = choices[0]
    for x in range(len(cones)):
        for y, z in combinations(range(len(cones)), 2):
            if join[x][y] == join[x][z] and join[x][meet[y][z]] != join[x][y]:
                return "lattice_not_semidistributive"
            if meet[x][y] == meet[x][z] and meet[x][join[y][z]] != meet[x][y]:
                return "lattice_not_semidistributive"
    return "semidistributive_lattice"


def as_fan(row):
    return tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))


def encoded(fan):
    return dict(rays=fan[0], maximal_cones=fan[1])


def inverse_candidates(fan):
    """Exhaust all possible last mixed-edge subdivisions in fixed coordinates."""
    rays, cones = fan
    result = []
    for s, ray in enumerate(rays):
        if sum(abs(x) for x in ray) == 1:
            continue  # Distinguished coordinate rays cannot be inserted.
        star = [c for c in cones if s in c]
        if len(star) != 4:
            continue
        neighbours = sorted(set().union(*(set(c)-{s} for c in star)))
        link_edges = {tuple(i for i in c if i != s) for c in star}
        for edge in combinations(neighbours, 2):
            if edge in link_edges or add(*(rays[i] for i in edge)) != ray:
                continue
            other = [i for i in neighbours if i not in edge]
            if len(other) != 2:
                continue
            predecessor = normalize([v for i, v in enumerate(rays) if i != s],
                [[rays[i] for i in c] for c in cones if s not in c] +
                [[rays[edge[0]], rays[edge[1]], rays[j]] for j in other])
            previous_edge = tuple(sorted(predecessor[0].index(rays[i]) for i in edge))
            assert subdivide(predecessor, previous_edge) == fan
            bad = [dict(wall=[predecessor[0][i] for i in e],
                        exchanged=[predecessor[0][i] for i in link],
                        coefficients=coefficients(predecessor, e, link))
                   for e, link in walls(predecessor).items()
                   if min(coefficients(predecessor, e, link)) < 0]
            result.append(dict(removed=ray, edge=[rays[i] for i in edge],
                               negative_walls=bad, **encoded(predecessor)))
    return result


def verify_witnesses(certificate):
    """Small verification independent of the 1,710-case sweep."""
    source_rows = certificate["source_fans"]
    fans = {x["source_table_number"]: as_fan(x) for x in source_rows}
    assert set(fans) == set(range(1, 62))
    source, target = fans[8], as_fan(certificate["excluded_subdivision"])
    edge = tuple(sorted(source[0].index(v) for v in ((0, 0, -1), (1, -1, 0))))
    assert subdivide(source, edge) == target
    check_geometry(source)
    check_geometry(target)  # Existing SymPy implementation checks exact supporting planes and mutations.
    assert all(audit(target).values())
    assert order_check(target) == "semidistributive_lattice"
    assert canonical(target) not in {canonical(f) for f in fans.values()}
    inverse = inverse_candidates(fans[10])
    assert len(inverse) == 2 and all(x["negative_walls"] for x in inverse)
    assert json.loads(json.dumps(inverse)) == certificate["irreducible_fan_inverse_candidates"]
    for entry in inverse:
        predecessor = as_fan(entry)
        assert not audit(predecessor)["positive"]
    return dict(excluded_subdivision_rays=len(target[0]),
                excluded_subdivision_cones=len(target[1]),
                irreducible_source_table_number=10, inverse_candidates=2,
                status="verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path,
                        default=Path("data/g-fan-classification/rank-four-products.json"))
    parser.add_argument("--out", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        print(json.dumps(verify_witnesses(json.loads(args.verify.read_text())), indent=2))
        return
    if args.out is None:
        parser.error("--out is required unless --verify is supplied")
    source_rows = json.loads(args.input.read_text())["rank_three_fans"]
    fans = {x["source_table_number"]: as_fan(x) for x in source_rows}
    assert set(fans) == set(range(1, 62))
    lookup = {canonical(f): n for n, f in fans.items()}
    assert len(lookup) == 61
    records = []
    for number, fan in fans.items():
        assert all(audit(fan).values())
        for edge, link in walls(fan).items():
            vectors = [fan[0][i] for i in edge]
            if all(min(v) >= 0 for v in vectors) or all(max(v) <= 0 for v in vectors):
                continue
            a, b = coefficients(fan, edge, link)
            target = subdivide(fan, edge)
            checks = audit(target)
            assert checks["positive"] == (a == b)
            assert checks["flag"]
            good = checks["positive"] and checks["wall_normals"]
            match = lookup.get(canonical(target)) if good and checks["convex"] else None
            record = dict(source=number, edge=vectors, link=[fan[0][i] for i in link],
                          coefficients=[a, b], **checks, target=match, **encoded(target))
            if good:
                record["order"] = order_check(target)
            records.append(record)
    reachable = {1}
    while True:
        new = reachable | {x["target"] for x in records
                           if x["source"] in reachable and x["target"] is not None}
        if new == reachable:
            break
        reachable = new
    excluded = [x for x in records if x["positive"] and x["wall_normals"]
                and x["convex"] and x["target"] is None]
    signatures = Counter((x["positive"], x["wall_normals"], x["convex"],
                          x["target"] is not None) for x in records)
    summary = dict(edge_subdivisions=len(records),
                   check_counts=[dict(positive=a, wall_normals=b, convex=c,
                                      classified=d, count=count)
                                 for (a,b,c,d), count in sorted(signatures.items())],
                   convex_reachable_from_coordinate_fan=sorted(reachable),
                   convex_excluded_operations=len(excluded),
                   convex_excluded_classes=len({canonical(as_fan(x)) for x in excluded}),
                   geometric_pass_order_counts=dict(Counter(x["order"] for x in records if "order" in x)))
    result = dict(date=datetime.now().astimezone().isoformat(),
                  python=platform.python_version(), command=[sys.executable, *sys.argv],
                  input=str(args.input),
                  scope="Every nonprojective two-dimensional face of each of the 61 published convex rank-three fans, one representative per class; one sum-ray subdivision per face",
                  conventions="Primitive projective coordinates; coordinate permutations and simultaneous sign reversal; exact integer fan arithmetic; no algebra computation or field sampling",
                  summary=summary, source_fans=source_rows, operations=records,
                  excluded_subdivision=next(x for x in excluded if x["source"] == 8),
                  irreducible_fan_inverse_candidates=inverse_candidates(fans[10]))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

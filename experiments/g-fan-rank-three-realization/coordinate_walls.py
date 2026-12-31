"""Coordinate wall and gluing certificates for the September subdivisions."""

import argparse
from collections import Counter
from datetime import datetime
from fractions import Fraction
import hashlib
from itertools import combinations, permutations, product
import json
from math import gcd
from pathlib import Path
import platform

ROOT = Path("data/g-fan-rank-three-realization")
INPUT = ROOT / "subdivision-probe.json"
OUT = ROOT / "coordinate-walls.json"
AXES = range(3)
PAIRS = tuple(permutations(AXES, 2))
SIGNS = tuple(product((-1, 1), repeat=3))


def cones(fan, sign=1, perm=(0, 1, 2)):
    rays = [tuple(sign * v[i] for i in perm) for v in fan["rays"]]
    return frozenset(tuple(sorted(rays[i] for i in c)) for c in fan["maximal_cones"])


def axis(i, sign):
    return tuple(sign if j == i else 0 for j in AXES)


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def project(a, i):
    result = a[:i] + a[i + 1 :]
    divisor = gcd(*result) or 1
    return tuple(x // divisor for x in result)


def obstruction(cells):
    for i in AXES:
        def link(sign):
            e = axis(i, sign)
            return {project(x, i) for c in cells if e in c for x in c if x != e}

        pos, neg = link(1), link(-1)
        if pos != neg:
            direction = min(pos ^ neg)
            return {
                "type": "unequal_links", "axis": i, "projection": direction,
                "missing_sign": 1 if direction in neg else -1,
            }
        for c in sorted(cells):
            for u, v in combinations(c, 2):
                a, b = project(u, i), project(v, i)
                if a == b and any(a) and a not in pos:
                    return {
                        "type": "interior_wall", "axis": i,
                        "projection": a, "wall": (u, v),
                    }
    return None


def mixed_pieces(cells):
    rays = set().union(*cells)
    blocks = {}
    for i, j in PAIRS:
        chain = sorted(
            (v for v in rays if v[i] > 0 > v[j] and v[3 - i - j] == 0),
            key=lambda v: Fraction(-v[j], v[i]),
        )
        if chain:
            blocks[i, j] = [axis(i, 1), *chain, axis(j, -1)]
    return blocks


def active(edges, signs):
    return any(signs[i] > 0 > signs[j] for i, j in edges)


def orthants(cells):
    masks = {}
    for c in cells:
        s = tuple(1 if sum(v[i] for v in c) > 0 else -1 for i in AXES)
        assert all(v[i] * s[i] >= 0 for v in c for i in AXES)
        masks.setdefault(s, set()).add(c)
    assert masks.keys() == set(SIGNS)
    return {s: frozenset(part) for s, part in masks.items()}


def build_catalog(sources):
    catalog = {}
    for source in sources:
        assert obstruction(cones(source)) is None
        for sign, perm in product((1, -1), permutations(AXES)):
            cells = cones(source, sign, perm)
            key = frozenset(mixed_pieces(cells)), cells
            catalog.setdefault(key, (source["source_table_number"], sign, perm))
    return catalog


def gluing(cells, catalog):
    pieces = mixed_pieces(cells)
    isolated = sorted((i, j) for i, j in pieces if
                      (i, 3-i-j) not in pieces and (3-i-j, j) not in pieces)
    if not isolated:
        return None
    remaining = frozenset(pieces).difference(isolated)
    seed = set()
    for s, part in orthants(cells).items():
        if active(remaining, s):
            assert not active(isolated, s)
            seed.update(part)
            continue
        coordinate = tuple(sorted(axis(i, s[i]) for i in AXES))
        seed.add(coordinate)
        if not active(isolated, s):
            if part != {coordinate}:
                return None
            continue
        [(i, j)] = [(i, j) for i, j in isolated if s[i] > 0 > s[j]]
        k = 3 - i - j
        chain = pieces[i, j]
        consecutive = list(zip(chain, chain[1:]))
        assert all(det((a[i], -a[j]), (b[i], -b[j])) == 1 for a, b in consecutive)
        target = {tuple(sorted((a, b, axis(k, s[k])))) for a, b in consecutive}
        if target != part:
            return None
    witness = catalog.get((remaining, frozenset(seed)))
    if witness is not None:
        return {"type": "glued", "seed": witness,
                "isolated_chains": [(p, pieces[p]) for p in isolated]}
    return None


def classify(raw):
    data = json.loads(raw)
    catalog = build_catalog(data["source_fans"])
    assert len(catalog) == 486
    records = []
    controls = Counter()
    for number, fan in enumerate(data["operations"]):
        if not (fan["positive"] and fan["wall_normals"]):
            continue
        cells = cones(fan)
        obstruction_info = obstruction(cells)
        if fan["convex"]:
            assert (obstruction_info is None) == (fan["target"] is not None)
            controls["source" if obstruction_info is None else obstruction_info["type"]] += 1
            continue
        certificate = gluing(cells, catalog)
        assert not (certificate and obstruction_info)
        records.append({
            "operation": number, "source": fan["source"], "edge": fan["edge"],
            "certificate": obstruction_info or certificate or {"type": "undecided"},
        })
    assert len(records) == 351
    assert controls == {"source": 76, "unequal_links": 36}
    return {
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "controls": dict(controls),
        "counts": dict(Counter(r["certificate"]["type"] for r in records)),
        "records": records,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    report = classify(INPUT.read_bytes())
    if args.verify:
        saved = json.loads(OUT.read_text())
        assert saved["results"] == json.loads(json.dumps(report))
    else:
        OUT.write_text(json.dumps({
            "date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "results": report,
        }, indent=2) + "\n")
    print(report["counts"], report["input_sha256"])
    print("seed numbers", sorted({r["certificate"]["seed"][0] for r in report["records"]
                                  if r["certificate"]["type"] == "glued"}))

"""Exact incidence test for the path construction and multiplication pairing."""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import platform

DATA = Path("data/g-fan-rank-three-realization")
INPUT = DATA / "subdivision-probe.json"
PREVIOUS = DATA / "coordinate-walls.json"
OUT = DATA / "path-profiles.json"
INDICES = range(3)
PAIRS = tuple(permutations(INDICES, 2))
DUAL = str.maketrans("LRlruvmncd", "RLrlvunmdc")


def axis(i, sign):
    return tuple(sign if i == j else 0 for j in INDICES)


def cones(f):
    return frozenset(
        frozenset(tuple(f["rays"][j]) for j in c) for c in f["maximal_cones"]
    )


def rank_obstruction(cells):
    edges = {frozenset(edge) for c in cells for edge in combinations(c, 2)}
    rays = set().union(*cells)

    def mixed(i, j):
        return {(x[i], -x[j]) for x in rays if x[i] > 0 > x[j] and x[3 - i - j] == 0}

    for i, j in PAIRS:
        if mixed(i, j) != {(1, 1)}:
            continue
        k = 3 - i - j
        a = max((p for p, q in mixed(i, k) if q == 1), default=0)
        b = max((q for p, q in mixed(k, j) if p == 1), default=0)
        if not a or not b:
            continue
        x = tuple(a * (d == i) - (d == k) for d in INDICES)
        y = tuple((d == k) - b * (d == j) for d in INDICES)
        left = frozenset((x, axis(j, -1))) in edges
        right = frozenset((y, axis(i, 1))) in edges
        if left and a > b or right and b > a or a == b and left != right:
            return {
                "type": "pairing",
                "pair": [i, j],
                "a": a,
                "b": b,
                "left": left,
                "right": right,
            }
    return None


def two_ray_obstruction(cells):
    edges = {frozenset(edge) for c in cells for edge in combinations(c, 2)}
    rays = set().union(*cells)
    for s in (1, -1):

        def mixed(i, j):
            return {
                (s * x[i], -s * x[j])
                for x in rays
                if s * x[i] > 0 > s * x[j] and x[3 - i - j] == 0
            }

        for i, j, k in permutations(INDICES):
            if mixed(i, j) != {(1, 1), (1, 2)}:
                continue
            if max((p for p, q in mixed(i, k) if q == 1), default=0) != 2:
                continue
            if max((q for p, q in mixed(k, j) if p == 1), default=0) != 2:
                continue

            def point(a, b, c):
                return tuple(
                    s * (a * (d == i) + b * (d == j) + c * (d == k)) for d in INDICES
                )

            a, f = point(1, -1, 0), point(0, -2, 1)
            h, u = point(1, -1, -1), point(2, -2, -1)
            jray, kray = point(0, -1, 0), point(0, 0, -1)
            if u not in rays or any(
                frozenset((h, t)) not in edges for t in (jray, kray)
            ):
                continue
            left = frozenset((a, f)) in edges
            right = frozenset((u, jray)) in edges
            if left != right:
                return {
                    "type": "two_ray",
                    "sign": s,
                    "indices": [i, j, k],
                    "left": left,
                    "right": right,
                }
    return None


def shape(cells, i, j):
    k = 3 - i - j
    rays = set().union(*cells)
    ij = {(x[i], -x[j]) for x in rays if x[i] > 0 > x[j] and x[k] == 0}
    link = {
        (x[i], -x[j]) for c in cells if axis(k, 1) in c for x in c if x[i] > 0 > x[j]
    }
    if not ij and not link:
        return "0"
    if ij == {(1, 1)}:
        return {(False, True): "p", (True, False): "s"}.get((link == ij, not link))
    for v, lower, upper in [((1, 2), "l", "L"), ((2, 1), "r", "R")]:
        if ij == {(1, 1), v}:
            if not link:
                return "u" if v == (1, 2) else "v"
            if link == ij:
                return lower
            if link == {(1, 1)}:
                return upper
    return None


def table(word, turn):
    # Columns after sign adjustment: anchor, first branch, second branch.
    low = {
        "00": "PJK",
        "0s": "PJB JBK",
        "0l": "PJB JBD JDK",
        "0r": "PJF JFB JBK",
        "ps": "PAB JAB JBK",
        "pR": "PAF ABF JAB JBK",
        "pl": "PAB JAB JBD JDK",
        "pr": "PAF JAF JFB JBK",
        "ss": "PAB ABH AJH BKH JKH",
        "Ls": "PAB ABH ACH CJH BKH JKH",
        "Rs": "PEB EAB ABH AJH BKH JKH",
        "LL": "PAB ABH ACH CJH BDH DKH JKH",
        "LR": "PAF ABF ABH ACH CJH BKH JKH",
        "ul": "PAB ABC BCH CJH BDH DJH DJK",
        "um": "PAB ABC BCH CJH BDH DJH DJG GJK",
        "vs": "PEB EAB JAB JBK",
        "vl": "PEB EAB JAB JBD JDK",
        "u1": "PAF ABF ABC BCH CJH BDH DJH DJK",
        "u2": "PAB ABC BCH CJH BVH VDH DJH DJK",
        "s1": "PAF AFT BFT BTU ATU BHU AJU JHU BDH DKH JKH",
        "s2": "PAF AFT BRT RFT BTU ATU BHU AJU JHU BKH JKH",
        "L1": "PAF AFT BFT BTU ATU BHU ACU CJU JHU BDH DKH JKH",
        "L2": "PAF AFT BRT RFT BTU ATU BHU ACU CJU JHU BKH JKH",
        "0n": "PJN JNF JFB JBK",
        "tied": "PAF AFT BFT BTU ATQ TUQ ACQ CUQ CJU JHU BKH JKH BHU",
        "Lr": "PAF AFT BFT BTU ATU BHU ACU CJU JHU BKH JKH",
        "wl": "PAB ABC BCH CHM JMH BDH DJH DJK",
        "WR": "PLF EFL BEF ABE JAB JBK",
        "vR2": "PEF BEF EAB JAB JBK",
        "vR": "PEF AEF ABF JAB JBK",
        "us": "PAB ABC BCJ JBK",
        "uR": "PAF ABF ABC BCJ JBK",
        "sr": "PAF AFT BFT BTU ATU BHU AJU JHU BKH JKH",
    }
    if word not in low or turn and word not in ("Ls", "LL"):
        return None
    v = {
        "P": (1, 0, 0),
        "J": (0, 1, 0),
        "K": (0, 0, 1),
        "A": (1, 1, 0),
        "B": (1, 0, 1),
        "H": (1, 1, 1),
        "C": (1, 2, 0),
        "D": (1, 0, 2),
        "E": (2, 1, 0),
        "F": (2, 0, 1),
        "T": (2, 1, 1),
        "U": (2, 2, 1),
        "G": (1, 0, 3),
        "M": (1, 3, 0),
        "L": (3, 1, 0),
        "N": (3, 0, 1),
        "Q": (3, 3, 1),
        "V": (2, 0, 3),
        "R": (3, 0, 2),
    }
    spec = low[word]
    if turn:
        spec = spec.replace("ABH ACH", "ABU BHU ACU CHU")
    return frozenset(frozenset(v[x] for x in t) for t in spec.split())


def match(cells, labels, turn):
    orthants = []
    for s, i in product((1, -1), INDICES):
        for j, k in permutations(sorted(set(INDICES) - {i})):
            a, b = (i, j) if s == 1 else (j, i)
            c, d = (i, k) if s == 1 else (k, i)
            word = labels[a, b] + labels[c, d]
            if s == -1:
                word = word.translate(DUAL)
            if word in ("ul", "um", "vs", "vl", "Lr"):
                continue
            flipped = turn == (s, i, k)
            expected = table(word, flipped)
            if expected is None:
                continue
            if turn is not None and turn[:2] == (s, i) and not flipped:
                continue
            local = {
                frozenset((s * x[i], -s * x[j], -s * x[k]) for x in cell)
                for cell in cells
                if all(min(s * x[i], -s * x[j], -s * x[k]) >= 0 for x in cell)
            }
            if expected == local:
                orthants.append([s, i, j, k, word, int(flipped)])
                break
        else:
            return None
    return orthants


def construction(cells):
    labels = {p: shape(cells, *p) for p in PAIRS}
    if None in labels.values():
        return None
    extended = [(i, j) for (i, j), x in labels.items() if x in "uv"]
    if len(extended) > 1:
        return None
    if extended:
        i, j = extended[0]
        s = 1 if labels[i, j] == "v" else -1
        if s == -1:
            i, j = j, i

        def oriented(a, b):
            return labels[a, b] if s == 1 else labels[b, a].translate(DUAL)

        k = 3 - i - j
        if (
            oriented(i, k) != "R"
            or oriented(k, j) not in "sL"
            or oriented(j, k) not in "sR"
            or any(t in "lr" for t in labels.values())
        ):
            return None
    working = {pair: ("p" if t in "uv" else t) for pair, t in labels.items()}
    high = set()
    for i, j in PAIRS:
        if working[i, j] == "p":
            k = 3 - i - j
            a, b = working[i, k], working[k, j]
            if a not in "sLRlr" or b not in "sLRlr":
                return None
            if a == "r" or b == "l":
                if (a, b) != ("r", "l"):
                    return None
                high.add((i, j))
    for i, j in PAIRS:
        if working[i, j] in "LR":
            k = 3 - i - j
            a, b = working[i, k], working[k, j]
            if "0" in (a, b) or (i, k) in high or (k, j) in high:
                return None
            if working[i, j] == "L" and a == "p" or working[i, j] == "R" and b == "p":
                return None
    turns = [None]
    for s in () if extended else (1, -1):

        def branch(i, j):
            return labels[i, j] if s == 1 else labels[j, i].translate(DUAL)

        for i, j, k in permutations(INDICES):
            if (
                branch(i, j) == "L"
                and branch(i, k) in "sL"
                and branch(k, j) == "p"
                and branch(k, i) in "sLR"
            ):
                turns.append((s, i, k))
    for turn in turns:
        matches = match(cells, labels, turn)
        if matches is not None:
            return {
                "type": "realized",
                "labels": "".join(labels.values()),
                "high": sorted(high),
                "turn": turn,
                "templates": matches,
            }
    return None


# Additional templates. The mixed-chain entries are ordered from the
# positive stalk toward the negative stalk.
CHAINS = {
    "s": [(1, 1)],
    "l": [(1, 1), (1, 2)],
    "r": [(2, 1), (1, 1)],
    "m": [(1, 1), (1, 2), (1, 3)],
    "n": [(3, 1), (2, 1), (1, 1)],
    "b": [(2, 1), (1, 1), (1, 2)],
    "c": [(2, 1), (3, 2), (1, 1)],
    "d": [(1, 1), (2, 3), (1, 2)],
}


def direct_letter(cells, i, j):
    k = 3 - i - j
    ij = {(x[i], -x[j]) for x in set().union(*cells) if x[i] > 0 > x[j] and not x[k]}
    link = {
        (x[i], -x[j]) for c in cells if axis(k, 1) in c for x in c if x[i] > 0 > x[j]
    }
    if ij and ij == link:
        return next((key for key, chain in CHAINS.items() if set(chain) == ij), None)
    t = shape(cells, i, j)
    return t if t in ("0", "p", "u", "v") else None


def chain_piece(a, b):
    if a == "0" and b in CHAINS:
        chain = [(1, 0, 0), *((p, 0, q) for p, q in CHAINS[b]), (0, 0, 1)]
        return {frozenset((x, y, (0, 1, 0))) for x, y in zip(chain, chain[1:])}
    if a == "p" and b in CHAINS:
        first, *rest = [(p, 0, q) for p, q in CHAINS[b]]
        chain = [first, *rest, (0, 0, 1)]
        piece = {frozenset((x, y, (0, 1, 0))) for x, y in zip(chain, chain[1:])}
        piece.add(frozenset(((1, 0, 0), (1, 1, 0), first)))
        piece.add(frozenset(((1, 1, 0), (0, 1, 0), first)))
        return piece
    if a + b in ("00", "ss", "sr", "ul", "um", "vs", "vl"):
        return table(a + b, False)
    return None


def chain_construction(cells):
    labels = {p: direct_letter(cells, *p) for p in PAIRS}
    if None in labels.values():
        return None
    for (i, j), tag in labels.items():
        k = 3 - i - j
        a, b = labels[i, k], labels[k, j]
        if tag == "p":
            if a not in CHAINS or b not in CHAINS:
                return None
            left, right = CHAINS[a][0][0], CHAINS[b][-1][1]
            if left != right or left > 2:
                return None
        if tag == "u" and (a not in "lm" or b not in "sr"):
            return None
        if tag == "v" and (b not in "rn" or a not in "sl"):
            return None
    matches = []
    for s, i in product((1, -1), INDICES):
        for j, k in permutations(sorted(set(INDICES) - {i})):

            def at(v):
                return labels[i, v] if s == 1 else labels[v, i].translate(DUAL)

            a, b = at(j), at(k)
            expected = chain_piece(a, b)
            local = {
                frozenset((s * x[i], -s * x[j], -s * x[k]) for x in c)
                for c in cells
                if all(min(s * x[i], -s * x[j], -s * x[k]) >= 0 for x in c)
            }
            if expected == local:
                matches.append([s, i, j, k, a + b])
                break
        else:
            return None
    return {"type": "chains", "labels": "".join(labels.values()), "templates": matches}


def two_vertex(cells):
    # Extra tables for the columns and rows attached to a two-vertex algebra.
    for s in (1, -1):
        for i, j, k in permutations(INDICES):

            def piece(t, a, b, c, key):
                sign = t * s

                def embed(v):
                    p, q, r = v
                    return tuple(
                        sign * (p * (d == a) - q * (d == b) - r * (d == c))
                        for d in INDICES
                    )

                local = {
                    frozenset(embed(v) for v in cone) for cone in table(key, False)
                }
                actual = {
                    cone
                    for cone in cells
                    if all(
                        min(sign * x[a], -sign * x[b], -sign * x[c]) >= 0 for x in cone
                    )
                }
                return actual == local

            for mode in ("small", "single", "both"):
                low0, low1, low2, low3 = {
                    "small": ("0s", "vs", "00", "0s"),
                    "single": ("Lr", "vR2", "0l", "0s"),
                    "both": ("Lr", "vR2", "ul", "vR2"),
                }[mode]
                if not (
                    piece(1, i, k, j, "0s")
                    if mode == "small"
                    else piece(1, i, j, k, low0)
                ):
                    continue
                if not (
                    piece(-1, j, k, i, low1)
                    and piece(-1, k, j, i, low2)
                    and piece(1, j, k, i, low3)
                ):
                    continue
                for size in ("1", "2"):
                    row = ("L" if mode == "both" else "s") + size
                    if piece(1, k, j, i, "u" + size) and piece(-1, i, j, k, row):
                        return {
                            "type": "linked",
                            "sign": s,
                            "order": [i, j, k],
                            "mode": mode,
                            "size": int(size),
                        }
            for mode in ("base", "stretch", "extra", "tied"):
                if not piece(1, i, j, k, "tied" if mode == "tied" else "Lr"):
                    continue
                if not piece(
                    1, k, j, i, {"stretch": "um", "extra": "wl"}.get(mode, "ul")
                ):
                    continue
                if not piece(-1, j, k, i, "WR" if mode == "extra" else "vR2"):
                    continue
                allowed = {
                    "base": ["short"],
                    "stretch": ["none"],
                    "extra": ["none", "simple", "double"],
                    "tied": ["none", "simple", "double"],
                }[mode]
                for rev in allowed:
                    by = {
                        "none": ("0n" if mode == "stretch" else "0r", "0l", "00"),
                        "simple": ("sr", "0l", "0s"),
                        "short": ("sr", "pl", "ps"),
                        "double": ("Lr", "ul", "vR2"),
                    }
                    p, q, r = by[rev]
                    if (
                        piece(-1, i, j, k, p)
                        and piece(-1, k, j, i, q)
                        and piece(1, j, k, i, r)
                    ):
                        return {
                            "type": "two_vertex",
                            "sign": s,
                            "order": [i, j, k],
                            "mode": mode,
                            "reverse": rev,
                        }
    return None


def certify():
    raw = INPUT.read_bytes()
    previous = PREVIOUS.read_bytes()
    data = json.loads(raw)
    earlier = json.loads(previous)["results"]
    assert sha256(raw).hexdigest() == earlier["input_sha256"]
    sources = data["source_fans"]
    assert len(sources) == 61
    assert all(rank_obstruction(cones(f)) is None for f in sources)
    assert all(two_ray_obstruction(cones(f)) is None for f in sources)
    operations = data["operations"]
    assert len(operations) == 1710
    candidates = {
        i
        for i, f in enumerate(operations)
        if f["positive"] and f["wall_normals"] and not f["convex"]
    }
    assert len(candidates) == len(earlier["records"]) == 351
    assert candidates == {entry["operation"] for entry in earlier["records"]}
    assert Counter(entry["certificate"]["type"] for entry in earlier["records"]) == {
        "glued": 58,
        "unequal_links": 106,
        "interior_wall": 9,
        "undecided": 178,
    }
    convex = [
        f for f in operations if f["positive"] and f["wall_normals"] and f["convex"]
    ]
    assert len(convex) == 112
    assert sum(f["target"] is not None for f in convex) == 76
    for f in convex:
        cells = cones(f)
        if f["target"] is not None:
            assert (
                rank_obstruction(cells) is None and two_ray_obstruction(cells) is None
            )
        else:
            assert not (
                construction(cells) or chain_construction(cells) or two_vertex(cells)
            )
    records = []
    for entry in earlier["records"]:
        f = data["operations"][entry["operation"]]
        assert f["source"] == entry["source"] and f["edge"] == entry["edge"]
        cells = cones(f)
        yes = construction(cells) or chain_construction(cells) or two_vertex(cells)
        no = rank_obstruction(cells) or two_ray_obstruction(cells)
        assert not (yes and no)
        old = entry["certificate"]["type"]
        if old != "undecided":
            assert not (yes if old != "glued" else no)
            continue
        records.append(
            {
                "operation": entry["operation"],
                "certificate": yes or no or {"type": "undecided"},
            }
        )
    assert len(records) == 178
    counts = Counter(x["certificate"]["type"] for x in records)
    assert counts == {
        "realized": 129,
        "chains": 15,
        "two_vertex": 10,
        "linked": 8,
        "pairing": 8,
        "two_ray": 8,
    }
    assert (
        sum(
            bool(set(x["certificate"]["labels"]) & set("uv"))
            for x in records
            if x["certificate"]["type"] == "realized"
        )
        == 25
    )
    return {
        "sha256": sha256(raw).hexdigest(),
        "previous_sha256": sha256(previous).hexdigest(),
        "pair_order": PAIRS,
        "counts": dict(counts),
        "records": records,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--verify", action="store_true")
    p.add_argument("--output", type=Path, default=OUT)
    args = p.parse_args()
    report = certify()
    print(report["counts"])
    if args.verify:
        assert json.loads(args.output.read_bytes())["results"] == json.loads(
            json.dumps(report)
        )
    else:
        result = {
            "date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "results": report,
        }
        args.output.write_text(json.dumps(result, indent=2) + "\n")

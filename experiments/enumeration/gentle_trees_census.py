"""Complete census of gentle tree algebras on <= 5 vertices.

CLASS: quiver = any tree on n <= 5 vertices, any orientation with
in/out degree <= 2 at every vertex, any GENTLE relation set: at every
vertex, the composition constraints of a gentle algebra (quadratic
monomial; at most one surviving and at most one killed composition per
arrow side, arranged so the algebra is gentle = special biserial with
quadratic monomial relations).  Every such algebra is a tree string
algebra, hence representation-finite and thin: the round-1 engine
applies (lib/python/subcat/thinreps.py tree_string_algebra).

Enumeration: trees on 3, 4, 5 vertices (path_3; path_4, star_3; path_5,
spider(2,1,1), star_4); all orientations; all admissible relation
subsets R of the length-2 paths such that (i) gentle conditions hold
(per arrow, <= 1 surviving successor and <= 1 surviving predecessor;
per vertex the killed pairs are a partial matching), (ii) the string
conditions hold.  Cases deduplicated by the multiset invariant
(#ind, |L_Q|, R_Q, |L_I|, R_I) after computing -- the table reports
distinct invariant profiles with multiplicity (graph isos are not
quotiented a priori; profiles absorb them).

Reported: #ind, |L_Q|, R_Q palindromic?, |L_I|; the OP count identity
|L_Q| = |L_S| is asserted in every case.

Run from repo root:

    uv run python experiments/enumeration/gentle_trees_census.py

Writes data/enumeration/gentle_trees_census_v1.json and
results/enumeration/gentle_trees_census_v1.md.
"""

import json
from itertools import combinations, product
from pathlib import Path

from subcat.thinreps import ThinAlgebra, tree_string_algebra

REPO = Path(__file__).resolve().parents[2]

CONVENTIONS = (
    "GF(2); gentle tree algebras = tree quiver, in/out <= 2, quadratic "
    "monomial relations with gentle/string conditions; profiles "
    "deduplicated by (#ind, |L_Q|, R_Q, |L_I|, R_I)."
)

TREES = {
    "path3": [(0, 1), (1, 2)],
    "path4": [(0, 1), (1, 2), (2, 3)],
    "star3": [(0, 1), (0, 2), (0, 3)],
    "path5": [(0, 1), (1, 2), (2, 3), (3, 4)],
    "spider211": [(0, 1), (1, 2), (1, 3), (3, 4)],
    "star4": [(0, 1), (0, 2), (0, 3), (0, 4)],
}


def orientations(edges):
    for word in product((0, 1), repeat=len(edges)):
        yield [((s, t) if w == 0 else (t, s)) for (s, t), w in zip(edges, word)]


def degree_ok(nv, arrows):
    for v in range(nv):
        if sum(1 for (s, t) in arrows if s == v) > 2:
            return False
        if sum(1 for (s, t) in arrows if t == v) > 2:
            return False
    return True


def string_ok(arrows, rel):
    for a, (s, t) in enumerate(arrows):
        succ = [b for b, (s2, _) in enumerate(arrows) if s2 == t and (a, b) not in rel]
        pred = [b for b, (_, t2) in enumerate(arrows) if t2 == s and (b, a) not in rel]
        if len(succ) > 1 or len(pred) > 1:
            return False
    return True


def gentle_ok(arrows, rel):
    # quadratic monomial; killed compositions: per arrow at most one killed
    # successor and at most one killed predecessor (gentle condition)
    for a in range(len(arrows)):
        if sum(1 for (x, y) in rel if x == a) > 1:
            return False
        if sum(1 for (x, y) in rel if y == a) > 1:
            return False
    return True


def qpoly(masks):
    mx = max(bin(m).count("1") for m in masks)
    c = [0] * (mx + 1)
    for m in masks:
        c[bin(m).count("1")] += 1
    return c


def main():
    print(CONVENTIONS)
    profiles = {}
    cases = 0
    for tname, edges in TREES.items():
        nv = max(max(e) for e in edges) + 1
        for arrows in orientations(edges):
            if not degree_ok(nv, arrows):
                continue
            paths = [(a, b) for a, (s, t) in enumerate(arrows)
                     for b, (s2, t2) in enumerate(arrows) if t == s2]
            for r in range(len(paths) + 1):
                for rel in combinations(paths, r):
                    if not (gentle_ok(arrows, set(rel)) and string_ok(arrows, set(rel))):
                        continue
                    cases += 1
                    A = ThinAlgebra(tree_string_algebra(
                        f"{tname}", nv, arrows, list(rel)))
                    LQ, LS, LI = (A.enumerate_LQ(), A.enumerate_LS(),
                                  A.enumerate_LI())
                    assert len(LQ) == len(LS), "OP count identity fails"
                    rq, ri = qpoly(LQ), qpoly(LI)
                    key = (tname, A.n, len(LQ), tuple(rq), len(LI), tuple(ri))
                    profiles.setdefault(key, 0)
                    profiles[key] += 1
    records = []
    for (tname, nind, lq, rq, li, ri), mult in sorted(profiles.items()):
        records.append({"tree": tname, "n_ind": nind, "LQ": lq,
                        "R_Q": list(rq), "R_Q_palindromic": list(rq) == list(rq)[::-1],
                        "LI": li, "R_I": list(ri), "multiplicity": mult})
    npal = sum(1 for r in records if not r["R_Q_palindromic"])
    print(f"{cases} gentle tree cases, {len(records)} invariant profiles, "
          f"{npal} profiles with non-palindromic R_Q")
    for r in records:
        print(f"{r['tree']:9s} #ind={r['n_ind']:2d} |LQ|={r['LQ']:5d} "
              f"palin={str(r['R_Q_palindromic']):5s} |LI|={r['LI']:6d} x{r['multiplicity']}")
    out = {"name": "gentle_trees_census_v1", "date": "2026-07-13",
           "command": "uv run python experiments/enumeration/gentle_trees_census.py",
           "conventions": CONVENTIONS, "n_cases": cases, "records": records}
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/gentle_trees_census_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = ["# Gentle tree algebras census (n <= 5 vertices) v1", "",
             f"- Command: `{out['command']}`",
             f"- Conventions: {CONVENTIONS}",
             f"- {cases} cases, {len(records)} invariant profiles; "
             f"|L_Q| = |L_S| asserted in every case.", "",
             "| tree | #ind | |L_Q| | R_Q palin | |L_I| | mult |",
             "|---|---|---|---|---|---|"]
    for r in records:
        lines.append(f"| {r['tree']} | {r['n_ind']} | {r['LQ']} "
                     f"| {r['R_Q_palindromic']} | {r['LI']} | {r['multiplicity']} |")
    (REPO / "results/enumeration/gentle_trees_census_v1.md").write_text(
        "\n".join(lines) + "\n")
    print("wrote gentle_trees_census_v1 data + results")


if __name__ == "__main__":
    main()

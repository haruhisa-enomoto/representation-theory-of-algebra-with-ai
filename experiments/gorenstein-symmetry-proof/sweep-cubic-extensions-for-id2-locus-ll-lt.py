#!/usr/bin/env python3
"""P-37: sweep single cubic-line extensions of ALL non-Gorenstein GS-2
quadratic points (LL, LT) for the id-<=-2 locus, via a two-sided pd-filter.

Territory: ideals `<Q> + <line> + J^4` on the LL/LT quivers over GF(2),
where Q runs over the 642 computed non-Gorenstein GS-2 rows (179 LL +
463 LT; the 11 Gorenstein rows were extension-probed in GS-2E). This is
the mixed-degree homogeneous territory the census never entered from
non-anchor points.

Filter per extension algebra A (Loewy length exactly 4 enforced):
- left: minimal projective resolution of DA_A to step 3; P_3 = 0 iff
  id(_A A) = pd(DA_A) <= 2 (exact value read off from P_1, P_2);
- right: the mirror over B = A^op decides id(A_A) <= 2.

Outcomes:
- both sides pass: new Gorenstein id-<=-2 anchor (Zaks: ids equal);
  record Cartan matrix, vertex balance, chi (claim 44 census extension);
- exactly one side passes: LIVE GSC COUNTEREXAMPLE CANDIDATE (finite
  side certified exactly; other side has id > 2, and if any finite id
  existed Zaks would force it equal, contradiction — so infinite or
  engine error). The full census verdict (bound 8) is run for
  confirmation and the row is recorded loudly.
- neither passes: outside the id-<=-2 locus; counted only.

Scope is exact and closed: every quotient line of every degree-3
component of every source row (no extension-level opposite folding;
duplicates occur only over self-opposite Q, at most a factor 2 there).

Output: data/gorenstein-symmetry-proof/cubic-extension-id2-locus-ll-lt-gf2.json
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import gorenstein_symmetry_verdict  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "stratum1",
    ROOT / "experiments/gorenstein-symmetry-counterexample/stratum1-two-vertex-three-arrow-loewy4-gf2.py",
)
stratum1 = importlib.util.module_from_spec(_spec)
sys.modules["stratum1"] = stratum1
_spec.loader.exec_module(stratum1)

DATA_DIR = ROOT / "data/gorenstein-symmetry-counterexample"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/cubic-extension-id2-locus-ll-lt-gf2.json"


def quotient_lines(space_dimension, subspace):
    basis = sorted(
        stratum1.xor_basis(sorted(subspace)), key=int.bit_length, reverse=True
    )

    def reduce(vector):
        for pivot in basis:
            high = pivot.bit_length() - 1
            if vector >> high & 1:
                vector ^= pivot
        return vector

    seen = set()
    for vector in range(1, 1 << space_dimension):
        reduced = reduce(vector)
        if reduced == 0 or reduced in seen:
            continue
        seen.add(reduced)
        yield reduced


def pd_le_2_profile(algebra):
    """(passes, betti) for pd of the sum of indecomposable injectives."""
    injs = algebra.indecomposable_injectives()
    DA = qpa.MatrixModule.direct_sum(injs)
    res = DA.projective_resolution()
    if res.object(3).dimension != 0:
        return False, None
    return True, [res.object(i).dimension for i in range(3)]


def cartan_chi(A):
    projs = A.indecomposable_projectives()
    C = [list(P.dimension_vector) for P in projs]
    det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    chi = None
    if det:
        b = [sum(C[0]), sum(C[1])]
        x0 = Fraction(b[0] * C[1][1] - C[1][0] * b[1], det)
        x1 = Fraction(C[0][0] * b[1] - b[0] * C[0][1], det)
        chi = [str(x0), str(x1)]
    balanced = [sum(C[0]), sum(C[1])] == [C[0][0] + C[1][0], C[0][1] + C[1][1]]
    return C, det, chi, balanced


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiver", choices=("LL", "LT"), required=True)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--output", type=Path, default=OUT_FILE)
    args = parser.parse_args()

    source = json.loads(
        (DATA_DIR / f"stratum2-quiver-{args.quiver}-quadratic-loewy4-gf2.json").read_text()
    )
    configuration = stratum1.QUIVERS[args.quiver]
    arrows = configuration["arrows"]
    stratum1._OP_SWAPS_VERTICES = configuration["op_swaps_vertices"]
    spaces = stratum1.build_spaces(arrows)
    quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(stratum1.FIELD, quiver)
    generators = {name: parent.generator(name) for name, _, _ in arrows}
    components3 = sorted(spaces[3])
    dim3 = sum(spaces[3][c].dimension for c in components3)

    rows_in = [r for r in source["rows"] if r["status"] != "gorenstein"]
    counters = Counter()
    hits = []
    candidates = []
    started = time.time()
    for point_index, point in enumerate(rows_in):
        choice2 = {tuple(c): frozenset(m) for c, m in point["key"][0]}
        choice3 = {tuple(c): frozenset(m) for c, m in point["key"][1]}
        for component in components3:
            space = spaces[3][component]
            for line in quotient_lines(space.dimension, choice3[component]):
                extended = dict(choice3)
                extended[component] = stratum1.span(
                    sorted(choice3[component] | {line}), space.dimension
                )
                counters["enumerated"] += 1
                total3 = sum(
                    stratum1.subspace_dimension(extended[c])
                    for c in components3
                )
                if total3 == dim3:
                    counters["loewy_excluded"] += 1
                    continue
                A = stratum1.build_algebra(
                    parent, generators, spaces, choice2, extended
                )
                left_ok, left_betti = pd_le_2_profile(A)
                B = A.opposite
                B = B() if callable(B) else B
                right_ok, right_betti = pd_le_2_profile(B)
                counters["computed"] += 1
                if not left_ok and not right_ok:
                    counters["outside_id2_locus"] += 1
                    continue
                C, det, chi, balanced = cartan_chi(A)
                row = {
                    "quiver": args.quiver,
                    "point_index": point_index,
                    "anchor_key": point["key"],
                    "component": list(component),
                    "line": line,
                    "dim": int(str(A.dimension())),
                    "left_pd_le_2": left_ok,
                    "right_pd_le_2": right_ok,
                    "left_betti": left_betti,
                    "right_betti": right_betti,
                    "cartan": C,
                    "det_cartan": det,
                    "chi": chi,
                    "balanced": balanced,
                }
                if left_ok and right_ok:
                    counters["gorenstein_id_le_2"] += 1
                    hits.append(row)
                    print("ANCHOR:", json.dumps(row), flush=True)
                else:
                    counters["one_sided_CANDIDATE"] += 1
                    verdict = gorenstein_symmetry_verdict(
                        A, bound=8, dimension_cap=200
                    )
                    row["census_verdict"] = verdict.status
                    row["census_left_id"] = verdict.left_id
                    row["census_right_id"] = verdict.right_id
                    candidates.append(row)
                    print("CANDIDATE:", json.dumps(row), flush=True)
        if (point_index + 1) % 25 == 0:
            print(
                f"[{args.quiver}] points {point_index + 1}/{len(rows_in)} "
                f"{dict(counters)} {round(time.time() - started, 1)}s",
                flush=True,
            )
        if args.limit and point_index + 1 >= args.limit:
            break
    payload = {
        "schema": "cubic-extension-id2-locus-v1",
        "engine": {
            "name": "qpa rust port (python binding)",
            "port_git_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
        },
        "field": "GF(2)",
        "quiver": args.quiver,
        "scope": (
            f"all single cubic-line extensions of the {len(rows_in)} "
            f"non-Gorenstein computed GS-2 {args.quiver} quadratic points"
        ),
        "counters": dict(counters),
        "anchors": hits,
        "candidates": candidates,
        "elapsed_seconds": round(time.time() - started, 2),
    }
    args.output.write_text(json.dumps(payload, indent=1))
    print("wrote", args.output, dict(counters))


if __name__ == "__main__":
    main()

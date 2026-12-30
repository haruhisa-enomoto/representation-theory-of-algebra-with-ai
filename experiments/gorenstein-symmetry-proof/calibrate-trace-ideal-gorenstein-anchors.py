#!/usr/bin/env python3
"""P-25 calibration: trace-ideal and dead-vertex data on Gorenstein anchors.

Rebuilds the certified Gorenstein algebras with left self-injective
dimension >= 2 from the sibling thread's GF(2) Loewy-4 two-vertex strata
(GS-1, GS-2 data files) and computes, per algebra:

- `zeta = tr_{E(A_A)}(A) = {h(1) : h : E(A_A) -> A}` (dimension, top
  support), its right annihilator `r(zeta)`, the projective-injective
  right vertices, and the dominant dimension;
- the multiplicity table `m_{j,v}` of `P(v)` in the minimal projective
  resolution of `DA_A` (j = 0..id), hence `V_soc`, `V_dead`, `W_+`.

Theory assertions checked per algebra (claim 32, FF3):

- II1: top support of `zeta` equals the projective-injective vertex set;
- II1(4): no projective-injective right module implies `r(zeta) != 0`;
- FF3(5)/II3: `V_dead` is empty on a Gorenstein algebra;
- claim 22: `domdim >= 1` never occurs with a non-Gorenstein profile here
  (all inputs are Gorenstein; recorded, not assumed).

Output: one JSON per data file under data/gorenstein-symmetry-proof/, and
a printed summary table.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    bounded_pd_by_syzygy_termination,
    dual_regular_module,
)

FIELD = qpa.Field.prime(2)

QUIVERS = {
    "L": (("x", 1, 1), ("a", 1, 2), ("b", 2, 1)),
    "T": (("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
    "2L": (("x", 1, 1), ("y", 1, 1), ("a", 1, 2), ("b", 2, 1)),
    "LT": (("x", 1, 1), ("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
    "LL": (("x", 1, 1), ("y", 2, 2), ("a", 1, 2), ("b", 2, 1)),
    "DD": (("a", 1, 2), ("b", 1, 2), ("c", 2, 1), ("d", 2, 1)),
    "3T": (("a", 1, 2), ("b", 1, 2), ("c", 1, 2), ("d", 2, 1)),
}

DATA_DIR = ROOT / "data" / "gorenstein-symmetry-counterexample"
OUT_DIR = ROOT / "data" / "gorenstein-symmetry-proof"

FILES = [
    ("L", "stratum1-quiver-L-three-arrow-loewy4-gf2.json"),
    ("T", "stratum1-quiver-T-three-arrow-loewy4-gf2.json"),
    ("LL", "stratum2-quiver-LL-quadratic-loewy4-gf2.json"),
    ("LT", "stratum2-quiver-LT-quadratic-loewy4-gf2.json"),
    ("DD", "stratum2-quiver-DD-quadratic-loewy4-gf2.json"),
    ("3T", "stratum2-quiver-3T-quadratic-loewy4-gf2.json"),
    ("2L", "stratum2-quiver-2L-main-dim-le21-quadratic-loewy4-gf2.json"),
    ("2L", "stratum2-quiver-2L-tail-dim22plus-quadratic-loewy4-gf2.json"),
]


def paths_of_degree(arrows, degree):
    by_source = {}
    endpoints = {n: (s, t) for n, s, t in arrows}
    for n, s, t in arrows:
        by_source.setdefault(s, []).append((n, t))
    answer = []

    def extend(prefix, position):
        if len(prefix) == degree:
            answer.append(tuple(prefix))
            return
        for n, t in by_source.get(position, ()):
            extend(prefix + [n], t)

    for n, s, t in arrows:
        extend([n], t)
    answer = [p for p in answer if len(p) == degree]
    answer.sort()
    components = {}
    for p in answer:
        components.setdefault(
            (endpoints[p[0]][0], endpoints[p[-1]][1]), []
        ).append(p)
    return components


def xor_basis(vectors):
    basis = {}
    for vector in vectors:
        while vector:
            leading = vector.bit_length() - 1
            if leading in basis:
                vector ^= basis[leading]
            else:
                basis[leading] = vector
                break
    return [basis[leading] for leading in sorted(basis, reverse=True)]


def rebuild_algebra(arrows, key):
    spaces = {deg: paths_of_degree(arrows, deg) for deg in (2, 3, 4)}
    choice = {2: {}, 3: {}}
    for deg, part in ((2, key[0]), (3, key[1])):
        for comp, members in part:
            choice[deg][tuple(comp)] = set(members)
    quiver = qpa.Quiver.indexed(2, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(FIELD, quiver)
    gens = {n: parent.generator(n) for n, _, _ in arrows}
    relations = []
    for deg in (2, 3):
        for comp, paths in spaces[deg].items():
            for mask in xor_basis(sorted(choice[deg].get(comp, {0}))):
                element = None
                for pos in range(len(paths)):
                    if mask >> pos & 1:
                        term = None
                        for name in paths[pos]:
                            factor = gens[name]
                            term = factor if term is None else term * factor
                        element = term if element is None else element + term
                relations.append(element)
    for comp, paths in spaces[4].items():
        for p in paths:
            term = None
            for name in p:
                factor = gens[name]
                term = factor if term is None else term * factor
            relations.append(term)
    return parent.quotient(relations)


def compose_towards(first, second):
    """first: X -> Y, second: Y -> Z; return the composite X -> Z."""

    for left, right in ((first, second), (second, first)):
        try:
            candidate = left.compose(right)
        except Exception:
            continue
        if (
            candidate.source.dimension == first.source.dimension
            and candidate.range.dimension == second.range.dimension
        ):
            return candidate
    raise RuntimeError("no valid composition order found")


def calibrate(algebra, expected_left_id, bound=10):
    projs = algebra.indecomposable_projectives()
    n_vertices = len(projs)
    a_mod = qpa.MatrixModule.direct_sum(projs)
    dim_a = a_mod.dimension

    proj_inj = [i + 1 for i, p in enumerate(projs) if p.is_injective]

    dom_dim = a_mod.dominant_dimension(bound)

    da = dual_regular_module(algebra)
    left_run = bounded_pd_by_syzygy_termination(da, bound)
    left_id = left_run.value
    if left_id != expected_left_id:
        raise RuntimeError(
            f"left id recheck {left_id} != recorded {expected_left_id}"
        )

    # multiplicity table m_{j,v}: tops along the minimal projective
    # resolution of DA (right modules)
    m_table = []
    current = da
    for _j in range(left_id + 1):
        m_table.append(
            tuple(int(x) for x in current.top().dimension_vector)
        )
        if _j < left_id:
            current = current.first_syzygy()
    v_soc = [v + 1 for v in range(n_vertices) if m_table[0][v]]
    v_dead = [
        v + 1
        for v in range(n_vertices)
        if all(row[v] == 0 for row in m_table)
    ]
    w_plus = [
        v + 1
        for v in range(n_vertices)
        if m_table[0][v] == 0 and any(row[v] for row in m_table[1:])
    ]

    # trace ideal: zeta = sum of images of h∘iota (= left multiplication
    # by h(1)), h running over a basis of Hom(I^0, A); r(zeta) = the
    # intersection of their kernels.
    iota = a_mod.injective_envelope()
    i0 = iota.range
    i0_proj = i0.is_projective
    homs = i0.hom_basis_to(a_mod)
    lams = [compose_towards(iota, h) for h in homs]
    lams = [lam for lam in lams if not lam.is_zero]
    if lams:
        zeta_incl = qpa.ModuleHomomorphism.sum_list(
            [lam.image_inclusion() for lam in lams]
        )
        zeta_dim = zeta_incl.source.dimension
        r_zeta_incl = qpa.ModuleHomomorphism.intersection_list(
            [lam.kernel_inclusion() for lam in lams]
        )
        r_zeta_dim = r_zeta_incl.source.dimension
        top_proj = a_mod.top_projection()
        zeta_to_top = compose_towards(zeta_incl, top_proj)
        top_image_vector = tuple(
            int(x) for x in zeta_to_top.image_module().dimension_vector
        )
        zeta_top = [
            v + 1 for v in range(n_vertices) if top_image_vector[v]
        ]
    else:
        zeta_dim = 0
        r_zeta_dim = dim_a
        zeta_top = []

    # theory assertions
    checks = {
        "II1_top_support_equals_proj_inj": zeta_top == proj_inj,
        "II1_4_no_projinj_implies_r_zeta_nonzero": bool(proj_inj)
        or r_zeta_dim > 0,
        "FF3_5_v_dead_empty_on_gorenstein": not v_dead,
        "zeta_proper_on_non_selfinjective": zeta_dim < dim_a,
    }

    return {
        "algebra_dimension": dim_a,
        "left_id": left_id,
        "dominant_dimension": dom_dim,
        "envelope_projective": bool(i0_proj),
        "envelope_dimension": i0.dimension,
        "hom_i0_a_dimension": len(homs),
        "proj_inj_vertices": proj_inj,
        "zeta_dimension": zeta_dim,
        "zeta_top_support": zeta_top,
        "zeta_in_rad": not zeta_top,
        "r_zeta_dimension": r_zeta_dim,
        "m_table": [list(r) for r in m_table],
        "v_soc": v_soc,
        "v_dead": v_dead,
        "w_plus": w_plus,
        "checks": checks,
        "all_checks_pass": all(checks.values()),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--classes", type=str, default=None)
    parser.add_argument("--min-id", type=int, default=2)
    args = parser.parse_args()

    wanted = set(args.classes.split(",")) if args.classes else None
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    started = time.time()
    all_rows = []
    counters = Counter()
    for quiver_name, filename in FILES:
        if wanted and quiver_name not in wanted:
            continue
        path = DATA_DIR / filename
        if not path.exists():
            print(f"[skip] missing {filename}")
            continue
        data = json.loads(path.read_text())
        anchors = [
            r
            for r in data["rows"]
            if r["status"] == "gorenstein"
            and (r["left_selfinjective_dimension"] or 0) >= args.min_id
        ]
        if args.limit:
            anchors = anchors[: args.limit]
        print(f"[{quiver_name}] {filename}: {len(anchors)} anchors")
        for idx, row in enumerate(anchors):
            algebra = rebuild_algebra(QUIVERS[quiver_name], row["key"])
            result = calibrate(
                algebra, row["left_selfinjective_dimension"]
            )
            result["quiver_class"] = quiver_name
            result["source_file"] = filename
            result["key"] = row["key"]
            all_rows.append(result)
            counters["total"] += 1
            counters[f"id_{result['left_id']}"] += 1
            if result["proj_inj_vertices"]:
                counters["has_proj_inj"] += 1
            if result["zeta_in_rad"]:
                counters["zeta_in_rad"] += 1
            if result["r_zeta_dimension"] == 0:
                counters["r_zeta_zero"] += 1
            if result["dominant_dimension"] == 0:
                counters["domdim_zero"] += 1
            if not result["all_checks_pass"]:
                counters["CHECK_FAILURES"] += 1
                print("  CHECK FAILURE:", result["checks"], row["key"])

    elapsed = time.time() - started
    payload = {
        "schema": "gorenstein-symmetry-proof/trace-ideal-calibration/v1",
        "engine": f"qpa rust port, python binding, PORT_GIT_COMMIT="
        f"{getattr(qpa, 'PORT_GIT_COMMIT', 'unknown')}",
        "field": "GF(2)",
        "conventions": (
            "right modules; A basic; zeta = {h(1) : h in Hom(E(A_A), A)}; "
            "r(zeta) via annihilator of zeta as right submodule of A_A; "
            "m_table[j][v] = multiplicity of P(v+1) in term j of the "
            "minimal projective resolution of DA_A"
        ),
        "scope": (
            "all certified Gorenstein rows with left id >= 2 from the "
            "listed GS-1/GS-2 GF(2) Loewy-4 data files"
        ),
        "counters": dict(counters),
        "elapsed_seconds": round(elapsed, 2),
        "rows": all_rows,
    }
    out_path = OUT_DIR / "trace-ideal-calibration-gf2-loewy4.json"
    out_path.write_text(json.dumps(payload, indent=1))
    print(f"\nwrote {out_path}")
    print("counters:", dict(counters))
    print(f"elapsed: {elapsed:.1f}s")

    # summary table by (class, id, domdim, proj-inj?, zeta-in-rad?, r0?)
    profile = Counter()
    for r in all_rows:
        profile[
            (
                r["quiver_class"],
                r["left_id"],
                r["dominant_dimension"],
                bool(r["proj_inj_vertices"]),
                r["zeta_in_rad"],
                r["r_zeta_dimension"] == 0,
                tuple(r["w_plus"]),
            )
        ] += 1
    print("\nclass id domdim projinj zeta<rad r(zeta)=0 W+ : count")
    for k, c in sorted(profile.items()):
        print(" ", k, ":", c)


if __name__ == "__main__":
    main()

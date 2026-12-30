"""Generate and verify all-characteristic unimodular 3D g-fan certificates
for the 18 residual parameter-free upper algebras on five-arrow looped
three-vertex quivers of cocenter excess one (Q3, Q2, Q1).

Usage from repository root:
    uv run python experiments/brick-semibrick-bicompact/verify_looped_five_arrow_cocenter_one.py
    uv run python experiments/brick-semibrick-bicompact/verify_looped_five_arrow_cocenter_one.py --verify
"""
from __future__ import annotations

import argparse
from collections import deque
from datetime import datetime
from fractions import Fraction
from functools import reduce
import hashlib
import importlib.metadata
import json
from math import gcd
from pathlib import Path
import random
import sys

import qpa
from sympy import Matrix
from sympy.matrices.normalforms import invariant_factors
from sympy.polys.domains import ZZ

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension as shifted_hom

DEFAULT_OUTPUT = ROOT / "data/brick-semibrick-bicompact/looped-five-arrow-cocenter-one.json"
SEED = 20261128

Q3_ARROWS = [("0", "0", "x"), ("0", "1", "a"), ("1", "0", "b"), ("1", "2", "c"), ("2", "0", "d")]
Q2_ARROWS = [("0", "0", "x"), ("0", "1", "a"), ("1", "0", "b"), ("1", "2", "c"), ("2", "1", "d")]
Q1_ARROWS = [("0", "0", "x"), ("0", "1", "a1"), ("1", "0", "b1"), ("0", "2", "a2"), ("2", "0", "b2")]

# Each relation is a list of (integer_coeff, tuple_of_arrow_names) in QPA traversal order.
ALGEBRA_SPECS: list[dict] = [
    {
        "id": "Q3_1",
        "quiver": "Q3",
        "arrows": Q3_ARROWS,
        "nilpotency_bound": 7,
        "relations": [
            [(1, ("c", "d")), (-1, ("b", "x"))],
            [(1, ("b", "a"))],
            [(1, ("x", "x"))],
            [(1, ("d", "a"))],
        ],
    },
    {
        "id": "Q3_2",
        "quiver": "Q3",
        "arrows": Q3_ARROWS,
        "nilpotency_bound": 7,
        "relations": [
            [(1, ("c", "d")), (-1, ("b", "x"))],
            [(1, ("b", "a"))],
            [(1, ("x", "x"))],
            [(1, ("d", "x", "a"))],
            [(1, ("d", "a", "b"))],
            [(1, ("d", "a", "c"))],
        ],
    },
    {
        "id": "Q3_3",
        "quiver": "Q3",
        "arrows": Q3_ARROWS,
        "nilpotency_bound": 7,
        "relations": [
            [(1, ("c", "d")), (-1, ("b", "x"))],
            [(1, ("b", "a"))],
            [(1, ("x", "x"))],
            [(1, ("d", "x", "a"))],
            [(1, ("d", "a", "b"))],
            [(1, ("x", "a", "b"))],
        ],
    },
    {
        "id": "Q3_4",
        "quiver": "Q3",
        "arrows": Q3_ARROWS,
        "nilpotency_bound": 6,
        "relations": [
            [(1, ("c", "d"))],
            [(1, ("d", "x"))],
            [(1, ("b", "a"))],
            [(1, ("x", "x"))],
            [(1, ("d", "a"))],
            [(1, ("x", "a", "b"))],
        ],
    },
    {
        "id": "Q3_5",
        "quiver": "Q3",
        "arrows": Q3_ARROWS,
        "nilpotency_bound": 7,
        "relations": [
            [(1, ("c", "d"))],
            [(1, ("d", "x"))],
            [(1, ("b", "a"))],
            [(1, ("x", "x"))],
            [(1, ("d", "x", "a"))],
            [(1, ("x", "a", "b"))],
        ],
    },
    {
        "id": "Q2_1",
        "quiver": "Q2",
        "arrows": Q2_ARROWS,
        "nilpotency_bound": 9,
        "relations": [
            [(1, ("d", "c"))],
            [(1, ("b", "a")), (-1, ("c", "d"))],
            [(1, ("x", "x"))],
            [(1, ("x", "a", "b"))],
        ],
    },
    {
        "id": "Q2_2",
        "quiver": "Q2",
        "arrows": Q2_ARROWS,
        "nilpotency_bound": 7,
        "relations": [
            [(1, ("d", "c"))],
            [(1, ("b", "a")), (-1, ("c", "d"))],
            [(1, ("x", "x"))],
            [(1, ("b", "x", "a"))],
        ],
    },
    {
        "id": "Q2_3",
        "quiver": "Q2",
        "arrows": Q2_ARROWS,
        "nilpotency_bound": 8,
        "relations": [
            [(1, ("d", "c"))],
            [(1, ("b", "a"))],
            [(1, ("x", "x"))],
            [(1, ("x", "a", "b"))],
            [(1, ("x", "a", "c", "d"))],
            [(1, ("c", "d", "b", "x"))],
        ],
    },
    {
        "id": "Q2_4",
        "quiver": "Q2",
        "arrows": Q2_ARROWS,
        "weights": {"x": 2, "a": 2, "b": 2, "c": 3, "d": 3},
        "nilpotency_bound": 16,
        "relations": [
            [(1, ("d", "c"))],
            [(1, ("b", "a"))],
            [(1, ("x", "x"))],
            [(1, ("c", "d")), (-1, ("b", "x", "a"))],
        ],
    },
    {
        "id": "Q2_5",
        "quiver": "Q2",
        "arrows": Q2_ARROWS,
        "nilpotency_bound": 8,
        "relations": [
            [(1, ("d", "c"))],
            [(1, ("a", "b"))],
            [(1, ("x", "x"))],
            [(1, ("x", "a", "b", "a"))],
            [(1, ("x", "a", "c", "d"))],
            [(1, ("b", "a", "b", "x"))],
            [(1, ("c", "d", "b", "x"))],
            [(1, ("b", "x", "a", "c"))],
            [(1, ("d", "b", "x", "a"))],
            [(1, ("a", "c", "d", "b"))],
        ],
    },
    {
        "id": "Q2_6",
        "quiver": "Q2",
        "arrows": Q2_ARROWS,
        "nilpotency_bound": 8,
        "relations": [
            [(1, ("d", "c"))],
            [(1, ("a", "b"))],
            [(1, ("x", "x"))],
            [(1, ("x", "a", "b", "a"))],
            [(1, ("x", "a", "c", "d"))],
            [(1, ("b", "a", "b", "x"))],
            [(1, ("c", "d", "b", "x"))],
            [(1, ("b", "x", "a", "c"))],
            [(1, ("d", "b", "x", "a"))],
            [(1, ("d", "b", "a", "c"))],
        ],
    },
    {
        "id": "Q2_7",
        "quiver": "Q2",
        "arrows": Q2_ARROWS,
        "nilpotency_bound": 8,
        "relations": [
            [(1, ("d", "c"))],
            [(1, ("a", "b"))],
            [(1, ("x", "x"))],
            [(1, ("x", "a", "b", "a"))],
            [(1, ("x", "a", "c", "d"))],
            [(1, ("b", "a", "b", "x"))],
            [(1, ("c", "d", "b", "x"))],
            [(1, ("b", "x", "a", "c"))],
            [(1, ("d", "b", "x", "a"))],
            [(1, ("b", "a", "c", "d"))],
        ],
    },
    {
        "id": "Q1_1",
        "quiver": "Q1",
        "arrows": Q1_ARROWS,
        "nilpotency_bound": 8,
        "relations": [
            [(1, ("b1", "a1"))],
            [(1, ("b2", "a2"))],
            [(1, ("x", "x")), (-1, ("a2", "b2"))],
            [(1, ("x", "a2"))],
            [(1, ("b2", "x"))],
            [(1, ("x", "a1", "b1"))],
        ],
    },
    {
        "id": "Q1_2",
        "quiver": "Q1",
        "arrows": Q1_ARROWS,
        "nilpotency_bound": 9,
        "relations": [
            [(1, ("b1", "a1"))],
            [(1, ("b2", "a2"))],
            [(1, ("x", "x")), (-1, ("a2", "b2"))],
            [(1, ("x", "a2"))],
            [(1, ("b2", "x"))],
            [(1, ("b1", "x", "a1"))],
            [(1, ("b1", "a2", "b2", "a1"))],
        ],
    },
    {
        "id": "Q1_3",
        "quiver": "Q1",
        "arrows": Q1_ARROWS,
        "nilpotency_bound": 9,
        "relations": [
            [(1, ("b1", "a1"))],
            [(1, ("b2", "a2"))],
            [(1, ("x", "x")), (-1, ("a2", "b2"))],
            [(1, ("x", "a2"))],
            [(1, ("b2", "x"))],
            [(1, ("b1", "x", "a1"))],
            [(1, ("b2", "a1", "b1", "a2"))],
        ],
    },
    {
        "id": "Q1_4",
        "quiver": "Q1",
        "arrows": Q1_ARROWS,
        "nilpotency_bound": 9,
        "relations": [
            [(1, ("b1", "a1"))],
            [(1, ("b2", "a2"))],
            [(1, ("x", "x")), (-1, ("a2", "b2"))],
            [(1, ("x", "a2"))],
            [(1, ("b2", "x"))],
            [(1, ("b1", "x", "a1"))],
            [(1, ("x", "a1", "b1", "x"))],
        ],
    },
    {
        "id": "Q1_5",
        "quiver": "Q1",
        "arrows": Q1_ARROWS,
        "nilpotency_bound": 9,
        "relations": [
            [(1, ("b1", "a1"))],
            [(1, ("b2", "a2"))],
            [(1, ("x", "x")), (-1, ("a2", "b2"))],
            [(1, ("x", "a2"))],
            [(1, ("b2", "x"))],
            [(1, ("b1", "x", "a1"))],
            [(1, ("a2", "b2", "a1", "b1"))],
        ],
    },
    {
        "id": "Q1_6",
        "quiver": "Q1",
        "arrows": Q1_ARROWS,
        "weights": {"x": 2, "a1": 2, "b1": 2, "a2": 3, "b2": 3},
        "nilpotency_bound": 16,
        "relations": [
            [(1, ("b1", "a1"))],
            [(1, ("b2", "a2"))],
            [(1, ("a2", "b2")), (-1, ("x", "a1", "b1"))],
            [(1, ("x", "x"))],
            [(1, ("x", "a2"))],
            [(1, ("b2", "x"))],
        ],
    },
]


def to_int(val) -> int:
    f = Fraction(str(val))
    assert f.denominator == 1, f"Non-integer rational entry: {f}"
    return int(f.numerator)


def check_int_matrices(mats) -> None:
    for m in mats:
        for row in m:
            for x in row:
                to_int(x)


def det3(u, v, w) -> int:
    return (
        u[0] * (v[1] * w[2] - v[2] * w[1])
        - u[1] * (v[0] * w[2] - v[2] * w[0])
        + u[2] * (v[0] * w[1] - v[1] * w[0])
    )


def solve_in_cone(u, v, w, p) -> tuple[int, int, int]:
    return (det3(p, v, w), det3(u, p, w), det3(u, v, p))


def build_qpa_algebra(field, arrows, relations):
    pa = qpa.PathAlgebra(field, qpa.Quiver(["0", "1", "2"], arrows))
    gens = {a[2]: pa.generator(a[2]) for a in arrows}
    qpa_rels = []
    for rel in relations:
        acc = None
        for coeff, word in rel:
            term = gens[word[0]]
            for ch in word[1:]:
                term = term * gens[ch]
            term = term.scale_left(field.element(coeff))
            acc = term if acc is None else (acc + term)
        qpa_rels.append(acc)
    return pa.quotient(qpa_rels)


def verify_z_path_quotient_freeness(spec: dict) -> dict:
    """Verify by positive arrow-weight homogeneous components over Z that
    ZQ / (defining relations) has zero high-weight tail (hence J^N = 0 over Z)
    and every (i, j, weight) component is a free Z-module (all SNF invariant factors == 1).
    """
    arrows = spec["arrows"]
    weights = spec.get("weights") or {a[2]: 1 for a in arrows}
    min_w = min(weights.values())
    max_wt = spec["nilpotency_bound"]
    relations = spec["relations"]
    start_of = {a[2]: a[0] for a in arrows}
    end_of = {a[2]: a[1] for a in arrows}

    # Check every relation is homogeneous with respect to weights:
    rel_weights = []
    for rel in relations:
        wts = {sum(weights[ch] for ch in w) for _, w in rel}
        assert len(wts) == 1, f"Non-homogeneous relation in {spec['id']}: {rel}"
        rel_weights.append(next(iter(wts)))

    # Enumerate all paths of weight <= max_wt + max(weights.values()):
    top_wt = max_wt + max(weights.values())
    paths_by_wt: dict[int, list[tuple[str, str, tuple[str, ...]]]] = {
        0: [(v, v, ()) for v in ("0", "1", "2")]
    }
    for wt in range(1, top_wt + 1):
        cur = []
        for a_s, a_t, a_n in arrows:
            aw = weights[a_n]
            if wt - aw in paths_by_wt:
                for sv, ev, word in paths_by_wt[wt - aw]:
                    if ev == a_s:
                        cur.append((sv, a_t, word + (a_n,)))
        paths_by_wt[wt] = cur

    cartan_z = [[0] * 3 for _ in range(3)]
    for wt in range(0, top_wt + 1):
        comp_paths: dict[tuple[str, str], list[tuple[str, ...]]] = {
            (u, v): [] for u in ("0", "1", "2") for v in ("0", "1", "2")
        }
        for sv, ev, word in paths_by_wt[wt]:
            comp_paths[(sv, ev)].append(word)
        comp_idx = {k: {w: i for i, w in enumerate(ws)} for k, ws in comp_paths.items()}
        comp_rows: dict[tuple[str, str], list[list[int]]] = {k: [] for k in comp_paths}

        for rel, r_wt in zip(relations, rel_weights):
            if r_wt > wt:
                continue
            r_sv = start_of[rel[0][1][0]]
            r_ev = end_of[rel[0][1][-1]]
            for l_wt in range(0, wt - r_wt + 1):
                r_rem = wt - r_wt - l_wt
                for l_sv, l_ev, lw in paths_by_wt[l_wt]:
                    if l_ev != r_sv:
                        continue
                    for r_sv2, r_ev2, rw in paths_by_wt[r_rem]:
                        if r_sv2 != r_ev:
                            continue
                        bkey = (l_sv, r_ev2)
                        idx_map = comp_idx[bkey]
                        row = [0] * len(comp_paths[bkey])
                        for c, w in rel:
                            row[idx_map[lw + w + rw]] += c
                        if any(row):
                            comp_rows[bkey].append(row)

        for ui, u in enumerate(("0", "1", "2")):
            for vi, v in enumerate(("0", "1", "2")):
                bkey = (u, v)
                ws = comp_paths[bkey]
                if not ws:
                    continue
                rows = comp_rows[bkey]
                invs = [abs(int(x)) for x in invariant_factors(Matrix(rows), domain=ZZ) if x != 0] if rows else []
                assert all(d == 1 for d in invs), (spec["id"], bkey, wt, [d for d in invs if d != 1])
                rem = len(ws) - len(invs)
                if wt >= max_wt:
                    assert rem == 0, (spec["id"], bkey, wt, f"Nonzero component at weight {wt} >= {max_wt}")
                else:
                    cartan_z[vi][ui] += rem

    # Since every arrow has weight >= min_w, vanishing for all weights in [max_wt, max_wt + max(w)]
    # implies every path of weight >= max_wt vanishes over Z by induction!
    assert min_w >= 1
    return {
        "total_dim_z": sum(sum(r) for r in cartan_z),
        "cartan_hom_z": cartan_z,
    }


def verify_qpa_z_lattice(alg, arrows) -> dict:
    """Verify QPA projective modules and Hom(P_i, P_j) bases are Z-integral and unimodular."""
    projs = alg.indecomposable_projectives()
    for p in projs:
        check_int_matrices(p.arrow_matrices)

    # Check that acting by words from the top generator spans each P_i over Z!
    for idx_p, p in enumerate(projs):
        top = p.top_projection()
        gen = next(v for v in p.basis_elements() if not top.image(v).is_zero)
        # BFS words over Z from gen:
        q = deque([gen])
        vecs = []
        seen_rows = set()
        while q:
            cur_v = q.popleft()
            row = tuple(to_int(c) for c in cur_v.basis_coefficients)
            if not any(row) or row in seen_rows:
                continue
            seen_rows.add(row)
            vecs.append(list(row))
            if len(vecs) <= 4 * len(row):
                for _, _, a_name in arrows:
                    q.append(cur_v.act_by(alg.generator(a_name)))
        invs = [abs(int(x)) for x in invariant_factors(Matrix(vecs), domain=ZZ) if x != 0]
        assert len(invs) == len(projs[idx_p].basis_elements()) and all(d == 1 for d in invs), (idx_p, invs)

    base_hom = {}
    for i in range(3):
        for j in range(3):
            hb = projs[i].hom_basis_to(projs[j]) or []
            for h in hb:
                check_int_matrices(h.vertex_matrices)
            base_hom[(i, j)] = hb
    return base_hom


def z_coboundary_index(scalar_alg, base_hom, u_data, v_data) -> tuple[int, int, str]:
    """Return (target_dim, index_of_snf, sha256_of_matrix) for Hom_{K^b}(C_u, C_v[1]).
    index_of_snf == 1 certifies surjectivity over every field of every characteristic.
    """
    neg_u, pos_u, src_u, tgt_u, inc_su, prj_su, inc_tu, prj_tu, du = u_data
    neg_v, pos_v, src_v, tgt_v, inc_sv, prj_sv, inc_tv, prj_tv, dv = v_data
    if not neg_u or not pos_v:
        return (0, 1, "")
    hom = src_u.hom_basis_with_coefficients_to(tgt_v)
    n = hom.dimension
    if n == 0:
        return (0, 1, "")
    canon = [
        prj_su[a_i].compose(h).compose(inc_tv[b_i])
        for a_i, st in enumerate(neg_u)
        for b_i, tt in enumerate(pos_v)
        for h in base_hom[(st, tt)]
    ]
    assert len(canon) == n
    space = scalar_alg.module_from_integer_matrices([n], [])
    vecs = [space.element([hom.coefficients(h)]) for h in canon]
    cbasis = space.element_space(vecs).basis_from_vectors(vecs)
    assert cbasis is not None

    maps = []
    if neg_v:
        h_mm = [
            prj_su[a_i].compose(h).compose(inc_sv[b_i])
            for a_i, st in enumerate(neg_u)
            for b_i, tt in enumerate(neg_v)
            for h in base_hom[(st, tt)]
        ]
        maps += [h.compose(dv) for h in h_mm]
    if pos_u:
        h_pp = [
            prj_tu[a_i].compose(h).compose(inc_tv[b_i])
            for a_i, st in enumerate(pos_u)
            for b_i, tt in enumerate(pos_v)
            for h in base_hom[(st, tt)]
        ]
        maps += [du.compose(h) for h in h_pp]

    rows = []
    for m in maps:
        vec = space.element([hom.coefficients(m)])
        coords = cbasis.coefficients(vec)
        rows.append([to_int(c) for c in coords])
    if len(rows) < n:
        return (n, 0, "")
    invs = [abs(int(x)) for x in invariant_factors(Matrix(rows), domain=ZZ) if x != 0]
    if len(invs) < n:
        return (n, 0, "")
    prod = 1
    for d in invs:
        prod *= d
    digest = hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()
    return (n, prod, digest)


def build_ray_data(alg, projs, base_hom, ray: tuple[int, int, int], coeffs: list[int]):
    neg_types = [i for i in range(3) for _ in range(max(-ray[i], 0))]
    pos_types = [i for i in range(3) for _ in range(max(ray[i], 0))]
    src = qpa.MatrixModule.direct_sum([projs[t] for t in neg_types]) if neg_types else alg.zero_module()
    tgt = qpa.MatrixModule.direct_sum([projs[t] for t in pos_types]) if pos_types else alg.zero_module()
    inc_s = src.direct_sum_inclusions() if neg_types else []
    prj_s = src.direct_sum_projections() if neg_types else []
    inc_t = tgt.direct_sum_inclusions() if pos_types else []
    prj_t = tgt.direct_sum_projections() if pos_types else []
    for h in inc_s + prj_s + inc_t + prj_t:
        check_int_matrices(h.vertex_matrices)
    canon_basis = [
        prj_s[a_i].compose(h).compose(inc_t[b_i])
        for a_i, st in enumerate(neg_types)
        for b_i, tt in enumerate(pos_types)
        for h in base_hom[(st, tt)]
    ]
    assert len(coeffs) == len(canon_basis), (ray, len(coeffs), len(canon_basis))
    field = alg.ground_field if hasattr(alg, "ground_field") else qpa.Field.rational()
    d = src.zero_map_to(tgt)
    for c_val, h in zip(coeffs, canon_basis):
        if c_val:
            d = d + h.scale(field.element(c_val))
    return (neg_types, pos_types, src, tgt, inc_s, prj_s, inc_t, prj_t, d)


def discover_fan(alg, projs, base_hom, scalar_alg, rng: random.Random, max_box: int = 8):
    field = qpa.Field.rational()
    rays_q: dict[tuple[int, int, int], object] = {}

    def get_rigid(gv: tuple[int, int, int]):
        if gv in rays_q:
            return rays_q[gv]
        if gv == (0, 0, 0) or reduce(gcd, (abs(gv[0]), abs(gv[1]), abs(gv[2]))) != 1:
            rays_q[gv] = None
            return None
        if all(x >= 0 for x in gv):
            tgt = qpa.MatrixModule.direct_sum([projs[j] for j in range(3) for _ in range(gv[j])])
            rays_q[gv] = alg.zero_module().zero_map_to(tgt)
            return rays_q[gv]
        if all(x <= 0 for x in gv):
            src = qpa.MatrixModule.direct_sum([projs[j] for j in range(3) for _ in range(-gv[j])])
            rays_q[gv] = src.zero_map_to(alg.zero_module())
            return rays_q[gv]
        src = qpa.MatrixModule.direct_sum([projs[j] for j in range(3) for _ in range(max(-gv[j], 0))])
        tgt = qpa.MatrixModule.direct_sum([projs[j] for j in range(3) for _ in range(max(gv[j], 0))])
        hb = src.hom_basis_to(tgt) or []
        for _ in range(12):
            d = src.zero_map_to(tgt)
            for h in hb:
                d = d + h.scale(field.element(rng.randrange(-19, 20)))
            if shifted_hom(d, d) == 0:
                rays_q[gv] = d
                return d
        rays_q[gv] = None
        return None

    def is_compat(gv, da, db) -> bool:
        dg = get_rigid(gv)
        return (
            dg is not None
            and shifted_hom(dg, da) == 0
            and shifted_hom(da, dg) == 0
            and shifted_hom(dg, db) == 0
            and shifted_hom(db, dg) == 0
        )

    start = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
    assert det3(*start) == 1
    for r in start:
        get_rigid(r)
    cones = {start}
    q = deque([start])
    while q:
        u, v, w = q.popleft()
        for a, b_ray, opp in ((u, v, w), (v, w, u), (w, u, v)):
            da, db = get_rigid(a), get_rigid(b_ray)
            w2 = None
            for s in range(0, 2 * max_box + 1):
                for m1 in range(0, s + 1):
                    m2 = s - m1
                    cand = (
                        m1 * a[0] + m2 * b_ray[0] - opp[0],
                        m1 * a[1] + m2 * b_ray[1] - opp[1],
                        m1 * a[2] + m2 * b_ray[2] - opp[2],
                    )
                    if is_compat(cand, da, db):
                        while True:
                            ca = (cand[0] - a[0], cand[1] - a[1], cand[2] - a[2])
                            if is_compat(ca, da, db):
                                cand = ca
                                continue
                            cb = (cand[0] - b_ray[0], cand[1] - b_ray[1], cand[2] - b_ray[2])
                            if is_compat(cb, da, db):
                                cand = cb
                                continue
                            break
                        w2 = cand
                        break
                if w2 is not None:
                    break
            assert w2 is not None, f"Failed wall mutation at {(a, b_ray, opp)}"
            tri = tuple(sorted((b_ray, a, w2)))
            if det3(*tri) == -1:
                tri = (tri[0], tri[2], tri[1])
            assert det3(*tri) == 1
            if tri not in cones:
                cones.add(tri)
                q.append(tri)

    used_rays = sorted({r for c in cones for r in c})
    ray_index = {r: idx for idx, r in enumerate(used_rays)}
    indexed_cones = sorted([[ray_index[u], ray_index[v], ray_index[w]] for u, v, w in cones])

    # Find {0, 1, -1} unit-minor differentials for each ray:
    coeffs_by_ray = []
    for r in used_rays:
        neg_types = [i for i in range(3) for _ in range(max(-r[i], 0))]
        pos_types = [i for i in range(3) for _ in range(max(r[i], 0))]
        nbasis = sum(len(base_hom[(st, tt)]) for st in neg_types for tt in pos_types)
        if nbasis == 0:
            coeffs_by_ray.append([])
            continue
        found_cs = None
        for trial in range(100):
            cs = [rng.choice([0, 1, -1, 0]) if trial < 70 else rng.randint(-2, 2) for _ in range(nbasis)]
            rdata = build_ray_data(alg, projs, base_hom, r, cs)
            if shifted_hom(rdata[-1], rdata[-1]) != 0:
                continue
            _, idx_z, _ = z_coboundary_index(scalar_alg, base_hom, rdata, rdata)
            if idx_z == 1:
                found_cs = cs
                break
        assert found_cs is not None, f"No unit-SNF differential found for ray {r}"
        coeffs_by_ray.append(found_cs)

    return [list(r) for r in used_rays], indexed_cones, coeffs_by_ray


def verify_certificate_entry(spec: dict, cert_entry: dict) -> dict:
    """Deterministically verify one algebra's Z-freeness, complete unimodular fan,
    unit Z-Smith normal forms on all rays and cone edges, and F_2 / F_3 sanity replay.
    """
    assert spec["id"] == cert_entry["id"]
    z_info = verify_z_path_quotient_freeness(spec)
    field_q = qpa.Field.rational()
    alg = build_qpa_algebra(field_q, spec["arrows"], spec["relations"])
    assert int(alg.dimension()) == z_info["total_dim_z"] == cert_entry["dimension"]

    base_hom = verify_qpa_z_lattice(alg, spec["arrows"])
    projs = alg.indecomposable_projectives()
    cartan_q = [[len(base_hom[(i, j)]) for j in range(3)] for i in range(3)]
    assert cartan_q == z_info["cartan_hom_z"] == cert_entry["cartan"]

    rays = [tuple(r) for r in cert_entry["rays"]]
    cones = [tuple(c) for c in cert_entry["cones"]]
    coeffs_list = cert_entry["differential_coefficients"]
    assert len(rays) == len(coeffs_list)

    # 1. Verify topological and geometric completeness of the unimodular fan on R^3:
    edge_map = {}
    for ci_u, ci_v, ci_w in cones:
        u, v, w = rays[ci_u], rays[ci_v], rays[ci_w]
        assert det3(u, v, w) == 1, f"Non-unimodular cone {(u, v, w)}"
        for x, y, z in ((ci_u, ci_v, ci_w), (ci_v, ci_w, ci_u), (ci_w, ci_u, ci_v)):
            assert (x, y) not in edge_map, f"Duplicate oriented facet {(x, y)}"
            edge_map[(x, y)] = z
    for x, y in edge_map:
        assert (y, x) in edge_map, f"Unpaired facet {(x, y)}"
    v_cnt, f_cnt, e_cnt = len(rays), len(cones), len(edge_map) // 2
    assert 3 * f_cnt == 2 * e_cnt and v_cnt - e_cnt + f_cnt == 2

    # Connectedness of dual graph + degree 1 at (1, 1, 1) and (-1, -1, -1) cone presence:
    cone_set = set(cones)
    pos_unit = tuple(sorted([rays.index((1, 0, 0)), rays.index((0, 1, 0)), rays.index((0, 0, 1))]))
    if det3(rays[pos_unit[0]], rays[pos_unit[1]], rays[pos_unit[2]]) == -1:
        pos_unit = (pos_unit[0], pos_unit[2], pos_unit[1])
    neg_unit = tuple(sorted([rays.index((-1, 0, 0)), rays.index((0, -1, 0)), rays.index((0, 0, -1))]))
    if det3(rays[neg_unit[0]], rays[neg_unit[1]], rays[neg_unit[2]]) == -1:
        neg_unit = (neg_unit[0], neg_unit[2], neg_unit[1])
    assert pos_unit in cone_set and neg_unit in cone_set

    visited = {pos_unit}
    dq = deque([pos_unit])
    cone_by_edge = {(cu, cv): (cu, cv, cw) for cu, cv, cw in cones}
    cone_by_edge.update({(cv, cw): (cu, cv, cw) for cu, cv, cw in cones})
    cone_by_edge.update({(cw, cu): (cu, cv, cw) for cu, cv, cw in cones})
    while dq:
        cu, cv, cw = dq.popleft()
        for x, y in ((cu, cv), (cv, cw), (cw, cu)):
            nbr = cone_by_edge[(y, x)]
            if nbr not in visited:
                visited.add(nbr)
                dq.append(nbr)
    assert len(visited) == f_cnt, "Disconnected fan components"

    hits_pos = [
        c for c in cones
        if all(val >= 0 for val in solve_in_cone(rays[c[0]], rays[c[1]], rays[c[2]], (1, 1, 1)))
    ]
    assert hits_pos == [pos_unit], f"Degree != 1 at (1,1,1): {hits_pos}"

    # 2. Verify every ray and adjacent-ray coboundary has Smith normal form index == 1 over Z:
    scalar_alg = qpa.PathAlgebra(field_q, qpa.Quiver(["s"], []))
    ray_objs = []
    for r, cs in zip(rays, coeffs_list):
        ro = build_ray_data(alg, projs, base_hom, r, cs)
        obs_g = tuple(
            a_d - b_d
            for a_d, b_d in zip(
                ro[3].top().dimension_vector if ro[1] else [0, 0, 0],
                ro[2].top().dimension_vector if ro[0] else [0, 0, 0],
            )
        )
        assert obs_g == r, (obs_g, r)
        ray_objs.append(ro)

    pairs = {(i, i) for i in range(len(rays))}
    for cu, cv, cw in cones:
        for a_i, b_i in ((cu, cv), (cv, cu), (cv, cw), (cw, cv), (cw, cu), (cu, cw)):
            pairs.add((a_i, b_i))

    nonzero_targets = 0
    for i, j in sorted(pairs):
        tdim, idx_z, _ = z_coboundary_index(scalar_alg, base_hom, ray_objs[i], ray_objs[j])
        assert idx_z == 1, f"{spec['id']} pair {(rays[i], rays[j])} had SNF index {idx_z} != 1"
        if tdim > 0:
            nonzero_targets += 1

    # 3. Direct QPA sanity replay in characteristics 2 and 3:
    for p_char in (2, 3):
        fp = qpa.Field.prime(p_char)
        alg_p = build_qpa_algebra(fp, spec["arrows"], spec["relations"])
        assert int(alg_p.dimension()) == cert_entry["dimension"]
        projs_p = alg_p.indecomposable_projectives()
        bhom_p = {(i, j): (projs_p[i].hom_basis_to(projs_p[j]) or []) for i in range(3) for j in range(3)}
        # Rebuild differentials over F_p using identical canonical Hom bases:
        diffs_p = []
        for r, cs in zip(rays, coeffs_list):
            neg_t = [i for i in range(3) for _ in range(max(-r[i], 0))]
            pos_t = [i for i in range(3) for _ in range(max(r[i], 0))]
            src_p = qpa.MatrixModule.direct_sum([projs_p[t] for t in neg_t]) if neg_t else alg_p.zero_module()
            tgt_p = qpa.MatrixModule.direct_sum([projs_p[t] for t in pos_t]) if pos_t else alg_p.zero_module()
            prj_sp = src_p.direct_sum_projections() if neg_t else []
            inc_tp = tgt_p.direct_sum_inclusions() if pos_t else []
            cbasis_p = [
                prj_sp[a_i].compose(h).compose(inc_tp[b_i])
                for a_i, st in enumerate(neg_t)
                for b_i, tt in enumerate(pos_t)
                for h in bhom_p[(st, tt)]
            ]
            dp = src_p.zero_map_to(tgt_p)
            for c_val, h in zip(cs, cbasis_p):
                if c_val:
                    dp = dp + h.scale(fp.element(c_val))
            diffs_p.append(dp)
        for i, j in sorted(pairs):
            assert shifted_hom(diffs_p[i], diffs_p[j]) == 0, (spec["id"], p_char, rays[i], rays[j])

    return {
        "id": spec["id"],
        "dimension": cert_entry["dimension"],
        "rays": v_cnt,
        "edges": e_cnt,
        "cones": f_cnt,
        "checked_pairs": len(pairs),
        "nonzero_coboundary_maps": nonzero_targets,
    }


def generate_all(output_path: Path) -> None:
    rng = random.Random(SEED)
    field_q = qpa.Field.rational()
    scalar_alg = qpa.PathAlgebra(field_q, qpa.Quiver(["s"], []))
    entries = []
    summaries = []

    for spec in ALGEBRA_SPECS:
        alg = build_qpa_algebra(field_q, spec["arrows"], spec["relations"])
        projs = alg.indecomposable_projectives()
        base_hom = {(i, j): (projs[i].hom_basis_to(projs[j]) or []) for i in range(3) for j in range(3)}
        cartan = [[len(base_hom[(i, j)]) for j in range(3)] for i in range(3)]
        rays, cones, coeffs = discover_fan(alg, projs, base_hom, scalar_alg, rng)
        entry = {
            "id": spec["id"],
            "quiver": spec["quiver"],
            "dimension": int(alg.dimension()),
            "nilpotency_bound": spec["nilpotency_bound"],
            "cartan": cartan,
            "relations": [
                [[c, list(w)] for c, w in rel]
                for rel in spec["relations"]
            ],
            "rays": rays,
            "cones": cones,
            "differential_coefficients": coeffs,
        }
        summary = verify_certificate_entry(spec, entry)
        entries.append(entry)
        summaries.append(summary)
        print(
            f"CERTIFIED {spec['id']} ({spec['quiver']}, dim={entry['dimension']}): "
            f"V={summary['rays']}, E={summary['edges']}, F={summary['cones']}, "
            f"pairs={summary['checked_pairs']} (all SNF=1 over Z + F_2/F_3 OK)",
            flush=True,
        )

    payload = {
        "generated_at": datetime.now().astimezone().isoformat(),
        "generator": "experiments/brick-semibrick-bicompact/verify_looped_five_arrow_cocenter_one.py",
        "seed": SEED,
        "engine": "qpa-rust",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "sympy_version": importlib.metadata.version("sympy"),
        "python_version": sys.version.split()[0],
        "conventions": (
            "Vertices 0,1,2 with unique loop x at 0; paths in QPA traversal order; "
            "right QPA modules P_i = e_i A so Hom_A(P_i, P_j) = e_j A e_i (paths j -> i); "
            "two-term complexes in cohomological degrees -1, 0 with g(P^-1 -> P^0) = [P^0] - [P^-1]."
        ),
        "algebra_count": len(entries),
        "total_cones": sum(s["cones"] for s in summaries),
        "total_checked_pairs": sum(s["checked_pairs"] for s in summaries),
        "total_nonzero_coboundary_maps": sum(s["nonzero_coboundary_maps"] for s in summaries),
        "all_characteristics_certified": True,
        "named_conjecture_counterexample": False,
        "algebras": entries,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(payload, indent=2) + "\n"
    output_path.write_text(raw)
    sha = hashlib.sha256(raw.encode()).hexdigest()
    print(f"WROTE {output_path.relative_to(ROOT)} ({len(raw)} bytes, SHA-256 {sha})", flush=True)


def verify_all(input_path: Path) -> None:
    raw = input_path.read_text()
    sha = hashlib.sha256(raw.encode()).hexdigest()
    payload = json.loads(raw)
    entries = payload["algebras"]
    assert len(entries) == len(ALGEBRA_SPECS)
    summaries = []
    for spec, entry in zip(ALGEBRA_SPECS, entries):
        s = verify_certificate_entry(spec, entry)
        summaries.append(s)
        print(
            f"VERIFIED {s['id']}: dim={s['dimension']}, V={s['rays']}, E={s['edges']}, F={s['cones']}, "
            f"pairs={s['checked_pairs']} (SNF=1 over Z + F_2/F_3 OK)",
            flush=True,
        )
    assert sum(s["cones"] for s in summaries) == payload["total_cones"]
    assert sum(s["checked_pairs"] for s in summaries) == payload["total_checked_pairs"]
    print(
        f"ALL {len(summaries)} ALGEBRAS VERIFIED ({payload['total_cones']} cones, "
        f"{payload['total_checked_pairs']} integral pairs, SHA-256 {sha})",
        flush=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Verify saved JSON certificate without search")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Certificate JSON path")
    args = parser.parse_args()
    if args.verify:
        verify_all(args.output)
    else:
        generate_all(args.output)


if __name__ == "__main__":
    main()

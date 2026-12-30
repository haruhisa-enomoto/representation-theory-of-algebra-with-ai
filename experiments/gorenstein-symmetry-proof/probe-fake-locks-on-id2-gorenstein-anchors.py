#!/usr/bin/env python3
"""P-30 probe: do Gorenstein id-2 anchors carry fake locked lines?

A GSC counterexample at id(_A A) = 2 carries a locked socle line
U ⊆ soc(_A A) with U·a = 0 (a in the defect annihilator, which
contains the left trace zeta' by claim 37) and U·D(P') = 0 for
P' in P_0 = add{P projective right : Ext^2(DA, P) = 0} (claims 23,
24(d), 37). The computable weak-lock space is

  L = soc(_A A) ∩ l(zeta') ∩ ⋂_{v in P_0} ann_A(D(e_vA)),

a SUPERSET home for true locked lines. This probe computes L on all
certified Gorenstein anchors with id = 2 from the GF(2) Loewy-4
two-vertex strata (9 algebras: LL 6, LT 3). If L = 0 there, Gorenstein
id-2 algebras carry no fake weak locks in this stratum.

Everything is computed over B = A^op with right B-modules:
- l_A(zeta') = r_B(zeta'_B) = ∩ ker of the lambda-maps of B's trace;
- ann_A(D(e_vA)) = ann_B(I_B(v)) = ∩_{g : B -> I_B(v)} ker g;
- v in P_0 iff Ext^2_{mod-A}(DA, e_vA) = 0 iff
  Ext^2_{mod-B}(I_B(v), B) = 0 (k-duality), computed by the minimal
  projective resolution dimension formula;
- soc(_A A) = soc(B_B) = ∩ ker of the arrow action matrices of B_B.

Subspaces are intersected as explicit GF(2) subspaces of B_B.
"""

from __future__ import annotations

import json
import sys
import time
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
    "LT": (("x", 1, 1), ("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
    "LL": (("x", 1, 1), ("y", 2, 2), ("a", 1, 2), ("b", 2, 1)),
}

DATA_DIR = ROOT / "data" / "gorenstein-symmetry-counterexample"
FILES = [
    ("LL", "stratum2-quiver-LL-quadratic-loewy4-gf2.json"),
    ("LT", "stratum2-quiver-LT-quadratic-loewy4-gf2.json"),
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


def as_int(x):
    try:
        return int(x) & 1
    except Exception:
        return int(str(x).split()[0]) & 1


def parse_vertex(name):
    m = __import__("re").search(r"(\d+)", name)
    return int(m.group(1))


def row_space_basis(rows):
    basis = []
    for row in rows:
        row = list(row)
        for b in basis:
            lead = next(i for i, x in enumerate(b) if x)
            if row[lead]:
                row = [(r ^ s) & 1 for r, s in zip(row, b)]
        if any(row):
            basis.append(row)
    return basis


def offsets_of(module):
    dv = [int(x) for x in module.dimension_vector]
    offs = [0]
    for d in dv:
        offs.append(offs[-1] + d)
    return dv, offs


def global_matrix(morphism):
    """Row-per-source-basis matrix of a module morphism in global
    vertex-blocked coordinates (module maps are vertex-diagonal)."""

    src, tgt = morphism.source, morphism.range
    sdv, soffs = offsets_of(src)
    tdv, toffs = offsets_of(tgt)
    vm = morphism.vertex_matrices
    rows = [[0] * tgt.dimension for _ in range(src.dimension)]
    for v, block in enumerate(vm):
        if sdv[v] == 0 or tdv[v] == 0:
            continue
        blk = [[as_int(x) for x in r] for r in block]
        if len(blk) != sdv[v] or len(blk[0]) != tdv[v]:
            raise RuntimeError(
                f"vertex {v + 1} block {len(blk)}x{len(blk[0])} vs "
                f"weights {sdv[v]}x{tdv[v]}"
            )
        for i in range(sdv[v]):
            for j in range(tdv[v]):
                rows[soffs[v] + i][toffs[v] + j] = blk[i][j]
    return rows


def subspace_from_inclusion(incl, ambient_dim):
    rows = global_matrix(incl)
    if rows and len(rows[0]) != ambient_dim:
        raise RuntimeError("ambient mismatch")
    return row_space_basis(rows)


def left_null_space(rows, n):
    """Basis of {v in k^n : sum_i v_i rows[i] = 0} over GF(2)."""

    m = len(rows[0]) if rows else 0
    work = [list(rows[i]) + [1 if j == i else 0 for j in range(n)]
            for i in range(n)]
    rank = 0
    for col in range(m):
        pivot = next((r for r in range(rank, n) if work[r][col]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for r in range(n):
            if r != rank and work[r][col]:
                work[r] = [(a ^ b) & 1 for a, b in zip(work[r], work[rank])]
        rank += 1
    return [w[m:] for w in work[rank:]]


def intersect(space_a, space_b, dim):
    """Intersection of two GF(2) row-spaces via Zassenhaus."""

    if not space_a or not space_b:
        return []
    rows = [list(a) + list(a) for a in space_a] + [
        list(b) + [0] * dim for b in space_b
    ]
    basis = []
    for row in rows:
        row = list(row)
        for b in basis:
            lead = next(i for i, x in enumerate(b) if x)
            if row[lead]:
                row = [(r ^ s) & 1 for r, s in zip(row, b)]
        if any(row):
            basis.append(row)
    return row_space_basis(
        [b[dim:] for b in basis if not any(b[:dim]) and any(b[dim:])]
    )


def global_arrow_operators(module):
    """Right-action operator of each arrow, row-per-basis-vector in
    global coordinates."""

    dim = module.dimension
    dv, offs = offsets_of(module)
    alg = module.right_acting_algebra
    quiver = alg.quiver
    arrows = quiver.arrows
    mats = module.arrow_matrices
    if len(arrows) != len(mats):
        raise RuntimeError("arrow count mismatch")
    ops = []
    for (sname, tname, _aname), block in zip(arrows, mats):
        sv, tv = parse_vertex(sname) - 1, parse_vertex(tname) - 1
        rows = [[0] * dim for _ in range(dim)]
        if dv[sv] and dv[tv]:
            blk = [[as_int(x) for x in r] for r in block]
            if len(blk) != dv[sv] or len(blk[0]) != dv[tv]:
                raise RuntimeError("arrow block shape mismatch")
            for i in range(dv[sv]):
                for j in range(dv[tv]):
                    rows[offs[sv] + i][offs[tv] + j] = blk[i][j]
        ops.append(rows)
    return ops


def hom_dim_to_regular(module, reg):
    return len(module.hom_basis_to(reg))


def cover_hom_dim(module, reg):
    top_vec = [int(x) for x in module.top().dimension_vector]
    reg_vec = [int(x) for x in reg.dimension_vector]
    return sum(t * w for t, w in zip(top_vec, reg_vec))


def ext2_to_regular(module, reg):
    """dim Ext^2(module, reg) via two minimal syzygy steps."""

    if module.is_projective:
        return 0
    omega1 = module.first_syzygy()
    if omega1.is_zero or omega1.is_projective:
        return 0
    omega2 = omega1.first_syzygy()
    return (
        hom_dim_to_regular(omega2, reg)
        - cover_hom_dim(omega1, reg)
        + hom_dim_to_regular(omega1, reg)
    )


def probe(algebra):
    b = algebra.opposite
    if callable(b):
        b = b()
    projs_b = b.indecomposable_projectives()
    injs_b = b.indecomposable_injectives()
    b_mod = qpa.MatrixModule.direct_sum(projs_b)
    dim_b = b_mod.dimension
    n_vertices = len(projs_b)

    left_proj_inj = [i + 1 for i, p in enumerate(projs_b) if p.is_injective]

    # left trace zeta' of A = right trace of B
    iota = b_mod.injective_envelope()
    i0 = iota.range
    homs = i0.hom_basis_to(b_mod)
    lams = [compose_towards(iota, h) for h in homs]
    lams = [lam for lam in lams if not lam.is_zero]
    if lams:
        zeta_incl = qpa.ModuleHomomorphism.sum_list(
            [lam.image_inclusion() for lam in lams]
        )
        zeta_dim = zeta_incl.source.dimension
        l_zeta_incl = qpa.ModuleHomomorphism.intersection_list(
            [lam.kernel_inclusion() for lam in lams]
        )
        l_zeta = subspace_from_inclusion(l_zeta_incl, dim_b)
    else:
        zeta_dim = 0
        l_zeta = [[1 if j == i else 0 for j in range(dim_b)] for i in range(dim_b)]

    # soc(B_B) = joint kernel of the arrow right-actions
    soc = None
    for op in global_arrow_operators(b_mod):
        ker = left_null_space(op, dim_b)
        soc = ker if soc is None else intersect(soc, ker, dim_b)
    if soc is None:
        soc = [[1 if j == i else 0 for j in range(dim_b)] for i in range(dim_b)]

    # P_0 membership and annihilator subspaces
    p0 = []
    ann_spaces = []
    for v in range(n_vertices):
        e2 = ext2_to_regular(injs_b[v], b_mod)
        if e2 == 0:
            p0.append(v + 1)
            gs = b_mod.hom_basis_to(injs_b[v])
            gs = [g for g in gs if not g.is_zero]
            if gs:
                ann_incl = qpa.ModuleHomomorphism.intersection_list(
                    [g.kernel_inclusion() for g in gs]
                )
                ann_spaces.append(subspace_from_inclusion(ann_incl, dim_b))

    lock = intersect(soc, l_zeta, dim_b)
    for sp in ann_spaces:
        lock = intersect(lock, sp, dim_b)

    return {
        "dim_A": dim_b,
        "left_proj_inj": left_proj_inj,
        "dim_zeta_prime": zeta_dim,
        "dim_l_zeta_prime": len(l_zeta),
        "dim_soc_left": len(soc),
        "P0_vertices": p0,
        "dim_weak_lock_space": len(lock),
    }


def main() -> None:
    t0 = time.time()
    results = []
    for cls, fname in FILES:
        payload = json.loads((DATA_DIR / fname).read_text())
        rows = [
            r
            for r in payload["rows"]
            if r.get("status") == "gorenstein"
            and r.get("left_selfinjective_dimension") == 2
        ]
        print(f"[{cls}] {fname}: {len(rows)} id-2 anchors")
        for row in rows:
            algebra = rebuild_algebra(QUIVERS[cls], row["key"])
            da = dual_regular_module(algebra)
            left_id = bounded_pd_by_syzygy_termination(da, 10).value
            assert left_id == 2, left_id
            res = probe(algebra)
            res["class"] = cls
            res["key"] = row["key"]
            results.append(res)
            print(
                f"  dimA={res['dim_A']} left-proj-inj={res['left_proj_inj']}"
                f" dim zeta'={res['dim_zeta_prime']}"
                f" dim l(zeta')={res['dim_l_zeta_prime']}"
                f" dim soc={res['dim_soc_left']} P0={res['P0_vertices']}"
                f" dim LOCK={res['dim_weak_lock_space']}"
            )

    out_dir = ROOT / "data" / "gorenstein-symmetry-proof"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "fake-lock-probe-id2-gf2-loewy4.json"
    out.write_text(
        json.dumps(
            {
                "schema": "fake-lock-probe-v1",
                "engine": "qpa rust port, python binding, "
                f"PORT_GIT_COMMIT={getattr(qpa, 'PORT_GIT_COMMIT', 'unknown')}",
                "field": "GF(2)",
                "scope": "all certified Gorenstein id-2 rows, LL+LT strata",
                "results": results,
            },
            indent=1,
        )
    )
    print(f"\nwrote {out}")
    nonzero = [r for r in results if r["dim_weak_lock_space"] > 0]
    print(
        f"anchors: {len(results)}; with nonzero weak-lock space:"
        f" {len(nonzero)}; elapsed {time.time() - t0:.1f}s"
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Verify the drift bi-orthogonality closures for the Boundedness front.

Background (see the note of the same date).  Over the quantum exterior
corner L_q = k<u,v>/(u^2, v^2, vu - q uv) the drift modules
Z_lambda = L_q/(u - lambda v)L_q satisfy Omega Z_lambda = Z_{-q lambda},
and the stable Hom computation gives the adjacency law

    Ext^i(Z_lambda, Z_mu) != 0  <=>  (-q)^i lambda in {mu, -q mu},

each nonzero space being one-dimensional.  Distinct (-q)-orbits are fully
bi-orthogonal while the orbits stay separated; only the diagonal degree-1
class (the socle map Z_{-q lambda} -> Z_lambda) is unremovable.  Part A
closes this law on an exact stratum of ordered pairs.

Part B: over the two-vertex funnel host A(t) (P41 relations, t = 2) the
drift letters keep diagonal profile [1, 0, ..., 0] and identically zero
cross profiles in the computed range -- a self-orthogonal family of
arbitrary size is blocked by exactly one dimension of Ext^1 per letter.
The universal self-extension E_lambda (pushout along the degree-1 class)
does not repair this: E is indecomposable of dimension vector [4,4] but
has diagonal Ext^1 of dimension 2.

Part C: the cubic corner k<u,v>/(u^3, v^3, vu - q uv) shows the same
signature (diagonal [1, 0, ...], cross zero), as predicted by the
linear-part rigidity lemma: any factoring element xi with
xi * r-ann(u - lambda v) = 0 has linear part proportional to
u - lambda v itself, so the through-space misses the radical-degree-1
socle class in every quantum plane corner.

Caveat recorded in the note: over GF(1009) the multiplier -q has finite
order, so the orbit-separation is only checked in degrees 1..12; an
all-degree statement needs infinite multiplicative order of -q and is a
hand proof via the drift recursion, not a machine sweep.
"""

from __future__ import annotations

import json
import platform
from importlib.metadata import version

import qpa

PRIME = 1009
Q = 11
T = 2
DEPTH = 12
LAW_RANGE = 20


def _field():
    return qpa.Field.prime(PRIME)


def _sc(field, x, k):
    return x.scale_left(field.element(k % PRIME))


def build_pure_corner():
    field = _field()
    quiver = qpa.Quiver.indexed(1, [(1, 1, "u"), (1, 1, "v")])
    path = qpa.PathAlgebra(field, quiver)
    u = path.generator("u")
    v = path.generator("v")
    return path.quotient([u * u, v * v, v * u - _sc(field, u * v, Q)])


def build_cubic_corner():
    field = _field()
    quiver = qpa.Quiver.indexed(1, [(1, 1, "u"), (1, 1, "v")])
    path = qpa.PathAlgebra(field, quiver)
    u = path.generator("u")
    v = path.generator("v")
    return path.quotient([u * u * u, v * v * v, v * u - _sc(field, u * v, Q)])


def build_funnel_host():
    field = _field()
    quiver = qpa.Quiver.indexed(
        2,
        [(1, 1, "a"), (1, 2, "b"), (2, 1, "c"), (2, 2, "u"), (2, 2, "v")],
    )
    path = qpa.PathAlgebra(field, quiver)
    a = path.generator("a")
    b = path.generator("b")
    c = path.generator("c")
    u = path.generator("u")
    v = path.generator("v")
    tinv = pow(T, PRIME - 2, PRIME)
    return path.quotient(
        [
            u * u,
            v * v,
            v * u - _sc(field, u * v, Q),
            a * a - b * c,
            a * b - b * u - b * v,
            c * a - _sc(field, u * c, T) - _sc(field, v * c, tinv),
            c * b - _sc(field, u * v, 1 + Q),
        ]
    )


def pure_drift(corner, lam: int):
    return corner.module_from_integer_matrices(
        [2],
        [("u", [[0, lam % PRIME], [0, 0]]), ("v", [[0, 1], [0, 0]])],
    )


def cubic_drift(corner, lam: int):
    lam %= PRIME
    return corner.module_from_integer_matrices(
        [3],
        [
            ("u", [[0, lam, 0], [0, 0, (Q * lam) % PRIME], [0, 0, 0]]),
            ("v", [[0, 1, 0], [0, 0, 1], [0, 0, 0]]),
        ],
    )


def host_drift(host, lam: int):
    tinv = pow(T, PRIME - 2, PRIME)
    coef = (T * lam + tinv) % PRIME
    return host.module_from_integer_matrices(
        [2, 2],
        [
            ("a", [[0, coef], [0, 0]]),
            ("b", [[0, 0], [0, 0]]),
            ("c", [[1, 0], [0, 1]]),
            ("u", [[0, lam % PRIME], [0, 0]]),
            ("v", [[0, 1], [0, 0]]),
        ],
    )


def ext_profile(src, tgt, depth: int) -> list[int]:
    vals = []
    current = src
    for _ in range(depth):
        vals.append(int(current.ext1(tgt).dimension))
        current = current.first_syzygy()
    return vals


def law_predicts(lam: int, mu: int, degree: int) -> int:
    mult = (-Q) % PRIME
    aligned = (pow(mult, degree, PRIME) * lam) % PRIME
    return 1 if aligned in {mu % PRIME, (mult * mu) % PRIME} else 0


def close_adjacency_law() -> dict[str, object]:
    corner = build_pure_corner()
    mismatches: list[dict[str, object]] = []
    checked = 0
    for lam in range(1, LAW_RANGE + 1):
        src = pure_drift(corner, lam)
        for mu in range(1, LAW_RANGE + 1):
            tgt = pure_drift(corner, mu)
            got = ext_profile(src, tgt, DEPTH)
            want = [law_predicts(lam, mu, i + 1) for i in range(DEPTH)]
            checked += 1
            if got != want:
                mismatches.append(
                    {"lambda": lam, "mu": mu, "got": got, "want": want}
                )
    return {
        "scope": (
            f"all {LAW_RANGE * LAW_RANGE} ordered pairs (lambda, mu) in "
            f"{{1..{LAW_RANGE}}}^2, Ext degrees 1..{DEPTH}"
        ),
        "corner_dimension": int(corner.dimension()),
        "pairs_checked": checked,
        "mismatches": mismatches,
        "verified": not mismatches,
    }


def close_funnel_host() -> dict[str, object]:
    host = build_funnel_host()
    lams = [1, 3, 9]
    letters = {lam: host_drift(host, lam) for lam in lams}
    diag_ok = True
    diag = {}
    for lam, mod in letters.items():
        prof = ext_profile(mod, mod, DEPTH)
        diag[str(lam)] = prof
        diag_ok = diag_ok and prof == [1] + [0] * (DEPTH - 1)
    cross_ok = True
    cross = {}
    for lam in lams:
        for mu in lams:
            if lam == mu:
                continue
            prof = ext_profile(letters[lam], letters[mu], DEPTH)
            cross[f"{lam}->{mu}"] = prof
            cross_ok = cross_ok and prof == [0] * DEPTH
    ext = letters[1].ext1(letters[1])
    pushout = ext.syzygy_inclusion.push_out_with(ext.basis[0])
    middle = pushout[0].range
    pieces = [list(p.dimension_vector) for p in middle.decompose()]
    e_diag = int(middle.ext1(middle).dimension)
    repair_failed = pieces == [[4, 4]] and e_diag == 2
    return {
        "scope": (
            "funnel host A(t=2), drift letters lambda in {1,3,9}: three "
            f"diagonal and six cross profiles, Ext degrees 1..{DEPTH}; "
            "plus the universal self-extension of Z_1"
        ),
        "host_dimension": int(host.dimension()),
        "letter_dimension_vectors": {
            str(lam): list(m.dimension_vector) for lam, m in letters.items()
        },
        "diagonal_profiles": diag,
        "cross_profiles": cross,
        "universal_extension": {
            "summands": pieces,
            "diagonal_ext1": e_diag,
            "repair_failed": repair_failed,
        },
        "verified": diag_ok and cross_ok and repair_failed,
    }


def close_cubic_corner() -> dict[str, object]:
    corner = build_cubic_corner()
    m1 = cubic_drift(corner, 1)
    m3 = cubic_drift(corner, 3)
    syz = m1.first_syzygy()
    syz_pieces = [list(p.dimension_vector) for p in syz.decompose()]
    diag1 = ext_profile(m1, m1, DEPTH)
    diag3 = ext_profile(m3, m3, DEPTH)
    c13 = ext_profile(m1, m3, DEPTH)
    c31 = ext_profile(m3, m1, DEPTH)
    protected = [1] + [0] * (DEPTH - 1)
    ok = (
        int(corner.dimension()) == 9
        and syz_pieces == [[6]]
        and diag1 == protected
        and diag3 == protected
        and c13 == [0] * DEPTH
        and c31 == [0] * DEPTH
    )
    return {
        "scope": (
            "cubic corner u^3, v^3, vu - q uv: drift modules M_1, M_3, "
            f"diagonal and both cross profiles, Ext degrees 1..{DEPTH}"
        ),
        "corner_dimension": int(corner.dimension()),
        "syzygy_of_M1": syz_pieces,
        "diagonal_M1": diag1,
        "diagonal_M3": diag3,
        "cross_M1_M3": c13,
        "cross_M3_M1": c31,
        "verified": ok,
    }


# --- Part D: matrix-drift letters N_C = L^n / (uI - vC) L^n ------------------
#
# For any n x n scalar matrix C the identity (uI - vC)(uI + qvC) = 0 makes
# the family syzygy-closed with drift C |-> -qC.  Diagonalizable C gives the
# direct sum of the eigenvalue drift modules (socle-level deformations of a
# split generator matrix are changes of basis, not new letters).  The new
# letters are the Jordan blocks J_n(lambda): indecomposable of dimension 2n
# with diagonal Ext^1 of dimension exactly n -- the wall scales with the
# rank of the presentation and never falls.

RU_TABLE = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, Q], [0, 0, 0, 0]]
RV_TABLE = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]]


def _vec_mul(vec, table, n):
    out = [0] * (4 * n)
    for blk in range(n):
        for i in range(4):
            coef = vec[4 * blk + i]
            if coef:
                for j in range(4):
                    out[4 * blk + j] = (out[4 * blk + j] + coef * table[i][j]) % PRIME
    return out


def _matrix_drift_module(corner, cmat):
    n = len(cmat)
    span = []
    for i in range(n):
        gen = [0] * (4 * n)
        gen[4 * i + 1] = 1
        for j in range(n):
            gen[4 * j + 2] = (gen[4 * j + 2] - cmat[i][j]) % PRIME
        span.append(gen)
        span.append(_vec_mul(gen, RU_TABLE, n))
        span.append(_vec_mul(gen, RV_TABLE, n))
        span.append(_vec_mul(_vec_mul(gen, RU_TABLE, n), RV_TABLE, n))
    basis: list[list[int]] = []
    pivots: list[int] = []
    for row in span:
        row = row[:]
        for piv, brow in zip(pivots, basis):
            if row[piv]:
                f = row[piv]
                row = [(x - f * y) % PRIME for x, y in zip(row, brow)]
        lead = next((i for i, x in enumerate(row) if x), None)
        if lead is None:
            continue
        inv = pow(row[lead], PRIME - 2, PRIME)
        row = [(x * inv) % PRIME for x in row]
        for k, brow in enumerate(basis):
            if brow[lead]:
                f = brow[lead]
                basis[k] = [(x - f * y) % PRIME for x, y in zip(brow, row)]
        basis.append(row)
        pivots.append(lead)
    free = [i for i in range(4 * n) if i not in pivots]

    def reduce(vec):
        vec = vec[:]
        for piv, brow in zip(pivots, basis):
            if vec[piv]:
                f = vec[piv]
                vec = [(x - f * y) % PRIME for x, y in zip(vec, brow)]
        return [vec[i] for i in free]

    def action(table):
        rows = []
        for i in free:
            unit = [0] * (4 * n)
            unit[i] = 1
            rows.append(reduce(_vec_mul(unit, table, n)))
        return rows

    return corner.module_from_integer_matrices(
        [len(free)], [("u", action(RU_TABLE)), ("v", action(RV_TABLE))]
    )


def _jordan(lam, n):
    return [
        [(lam if i == j else 1 if j == i + 1 else 0) for j in range(n)]
        for i in range(n)
    ]


def close_matrix_drift() -> dict[str, object]:
    corner = build_pure_corner()
    failures: list[dict[str, object]] = []

    split_checked = 0
    for l1 in range(1, 6):
        for l2 in range(1, 6):
            mod = _matrix_drift_module(corner, [[l1, 0], [0, l2]])
            want = sum(
                law_predicts(a, b, 1) for a in (l1, l2) for b in (l1, l2)
            )
            got = int(mod.ext1(mod).dimension)
            split_checked += 1
            if got != want:
                failures.append({"case": f"diag({l1},{l2})", "got": got, "want": want})

    deform_checked = 0
    for b in range(3):
        for c in range(3):
            mod = _matrix_drift_module(corner, [[1, b], [c, 3]])
            got = int(mod.ext1(mod).dimension)
            deform_checked += 1
            if got != 2:
                failures.append({"case": f"[[1,{b}],[{c},3]]", "got": got, "want": 2})

    jordan_report = {}
    for lam in (1, 3):
        for n in (2, 3):
            mod = _matrix_drift_module(corner, _jordan(lam, n))
            pieces = [list(p.dimension_vector) for p in mod.decompose()]
            prof = ext_profile(mod, mod, DEPTH)
            jordan_report[f"J{n}({lam})"] = {"summands": pieces, "diagonal": prof}
            if pieces != [[2 * n]] or prof != [n] + [0] * (DEPTH - 1):
                failures.append({"case": f"J{n}({lam})", "got": prof, "want": n})

    j1 = _matrix_drift_module(corner, _jordan(1, 2))
    j3 = _matrix_drift_module(corner, _jordan(3, 2))
    cross = {
        "J2(1)->J2(3)": ext_profile(j1, j3, DEPTH),
        "J2(3)->J2(1)": ext_profile(j3, j1, DEPTH),
    }
    if any(any(p) for p in cross.values()):
        failures.append({"case": "Jordan cross", "got": cross, "want": 0})

    return {
        "scope": (
            "matrix-drift letters over the pure corner: all 25 split spectra "
            "diag(l1,l2) in {1..5}^2 against the pairwise adjacency law; all "
            "9 socle deformations [[1,b],[c,3]], b,c in {0..2}; Jordan blocks "
            f"J2, J3 at lambda in {{1,3}} with profiles to degree {DEPTH}; "
            "Jordan cross profiles J2(1) vs J2(3)"
        ),
        "split_cases": split_checked,
        "deformation_cases": deform_checked,
        "jordan": jordan_report,
        "jordan_cross": cross,
        "failures": failures,
        "verified": not failures,
    }


# --- Part E: omega hosts -- the wall-killer detonates the resolution --------
#
# The only way the socle class of a drift letter can factor is through a new
# corner element omega = cb (a return composite y -> x -> y) with a
# non-graded socle relation such as u*cb*u = uv (admissible: both sides in
# rad^2).  By hand this makes the through-map xi = v - q*w0*cb well-defined
# and kills the degree-1 diagonal class.  But the new column enlarges P_y,
# the syzygy of the letter acquires the omega branch, r-ann(w0) becomes
# multi-generated, and the resolution grows exponentially while the Ext^1
# diagonal grows rather than vanishes.  Both minimal variants are closed
# here with their observed profiles.


def _build_omega_host(variant: str):
    field = _field()
    quiver = qpa.Quiver.indexed(
        2, [(1, 2, "b"), (2, 1, "c"), (2, 2, "u"), (2, 2, "v")]
    )
    path = qpa.PathAlgebra(field, quiver)
    b = path.generator("b")
    c = path.generator("c")
    u = path.generator("u")
    v = path.generator("v")
    corner = [u * u, v * v, v * u - _sc(field, u * v, Q)]
    if variant == "symmetric":
        rels = corner + [
            b * c,
            u * c * b * u - u * v,
            u * c * b * v,
            v * c * b * u,
            v * c * b * v,
            c * b * u * v,
            u * v * c * b,
        ]
    else:
        rels = corner + [
            b * c,
            u * c * b,
            v * c * b * u - u * v,
            v * c * b * v,
            c * b * u * v,
            c * b * v * c,
        ]
    return path.quotient(rels)


def _omega_drift_letter(host, lam: int):
    projs = host.indecomposable_projectives()
    p_y = projs[1]
    unit = None
    for elem in p_y.basis_elements():
        hom = elem.hom_from_projective()
        injective = hom.is_injective
        if callable(injective):
            injective = injective()
        if injective:
            unit = elem
            break
    field = host.field() if callable(host.field) else host.field
    parent = host.original_path_algebra
    if callable(parent):
        parent = parent()
    u_gen = parent.generator("u")
    v_gen = parent.generator("v")
    gen = unit.act_by_quotient_element(
        host.element(u_gen - v_gen.scale_left(field.element(lam % PRIME)))
    )
    return gen.hom_from_projective().cokernel()


def close_omega_hosts() -> dict[str, object]:
    report = {}
    ok = True
    expected = {
        "symmetric": {"dim": 27, "diag1": 5},
        "one_sided": {"dim": 22, "diag1": 2},
    }
    for variant, want in expected.items():
        host = _build_omega_host(variant)
        letter = _omega_drift_letter(host, 1)
        diag1 = int(letter.ext1(letter).dimension)
        current = letter
        syz_dims = []
        for _ in range(4):
            current = current.first_syzygy()
            syz_dims.append(int(sum(current.dimension_vector)))
        exploded = syz_dims[-1] > 4 * syz_dims[0]
        report[variant] = {
            "host_dimension": int(host.dimension()),
            "letter_dimension": int(sum(letter.dimension_vector)),
            "diagonal_ext1": diag1,
            "syzygy_total_dims": syz_dims,
            "resolution_explodes": exploded,
        }
        ok = ok and int(host.dimension()) == want["dim"] and diag1 == want["diag1"] and exploded
    return {
        "scope": (
            "two omega hosts (symmetric and one-sided wall-killer relations), "
            "drift letter lambda = 1, Ext^1 diagonal and four syzygy steps"
        ),
        "variants": report,
        "verified": ok,
    }


def main() -> int:
    law = close_adjacency_law()
    host = close_funnel_host()
    cubic = close_cubic_corner()
    payload = {
        "schema_version": 1,
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "module_side": "right",
            "path_products": "left to right",
            "field": f"GF({PRIME})",
            "q": Q,
        },
    }
    matrix = close_matrix_drift()
    omega = close_omega_hosts()
    payload["adjacency_law"] = law
    payload["funnel_host_orthogonality"] = host
    payload["cubic_corner"] = cubic
    payload["matrix_drift"] = matrix
    payload["omega_hosts"] = omega
    payload["verified"] = (
        bool(law["verified"])
        and bool(host["verified"])
        and bool(cubic["verified"])
        and bool(matrix["verified"])
        and bool(omega["verified"])
    )
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

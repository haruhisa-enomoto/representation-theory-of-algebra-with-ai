#!/usr/bin/env python3
"""P-32: exact defect annihilator and reachability on the Gorenstein id-2 anchors.

For each of the 9 certified Gorenstein id = 2 anchors of the GF(2)
Loewy-4 two-vertex strata (LL 6, LT 3), compute in mod-A:

- DA = D(A) as a right A-module, built in dual-path coordinates: the
  canonical basis of A gives paths p_i; DA has dual basis p_i* graded
  by source vertex, arrow action (p*.alpha)(x) = p*(alpha x);
- the identification End(DA) = A: a maps to a* with (a*.phi)(x) =
  phi(xa), realized as the transpose of right multiplication;
- Ext^2(DA, A) via the projective resolution of DA (pd DA = 2), as
  Hom(P2, A)/im(d2^*);
- the claim-23 defect annihilator frak_a = {a : Ext^2(DA,A).a* = 0}
  by chain-map lifting of each a* along the resolution;
- the TRUE lock space soc(_A A) ∩ l(frak_a) (claims 24(d), 37-39);
- the reachable part R = sum of images of frak_a endomorphisms plus
  traces of P_0-projectives (claim 23), and whether R = DA.

Correctness guards per anchor: DA is injective, non-projective, and
isomorphic to the direct sum of the indecomposable injectives;
dim End(DA) = dim A and a -> a* has full rank; the lifted chain maps
satisfy both commuting squares (degrees 0 and 2); the per-vertex
Ext^2 dimensions agree with the independent B = A^op syzygy-count
route of the P-30 probe; P_0 and soc match the P-30 output.

Input: data/gorenstein-symmetry-proof/fake-lock-probe-id2-gf2-loewy4.json
(the P-30 probe output, which carries class + key per anchor).
Output: data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
FIELD = qpa.Field.prime(2)
S0, S1 = FIELD.element(0), FIELD.element(1)

QUIVERS = {
    "LT": (("x", 1, 1), ("a", 1, 2), ("b", 1, 2), ("c", 2, 1)),
    "LL": (("x", 1, 1), ("y", 2, 2), ("a", 1, 2), ("b", 2, 1)),
}

IN_FILE = ROOT / "data/gorenstein-symmetry-proof/fake-lock-probe-id2-gf2-loewy4.json"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json"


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


def as_int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        text = str(x)
        return int(text.split(" ")[0])


def offsets_of(module):
    offsets = []
    total = 0
    for d in module.dimension_vector:
        offsets.append(total)
        total += d
    return offsets, total


def global_matrix(morphism):
    src, tgt = morphism.source, morphism.range
    s_off, s_tot = offsets_of(src)
    t_off, t_tot = offsets_of(tgt)
    matrix = [[0] * t_tot for _ in range(s_tot)]
    blocks = morphism.vertex_matrices
    for v, block in enumerate(blocks):
        sd = src.dimension_vector[v]
        td = tgt.dimension_vector[v]
        if sd == 0 or td == 0:
            continue
        assert len(block) == sd and len(block[0]) == td, (v, len(block), len(block[0]), sd, td)
        for i in range(sd):
            for j in range(td):
                matrix[s_off[v] + i][t_off[v] + j] = as_int(block[i][j]) & 1
    return matrix


def bitrows(morphism):
    m = global_matrix(morphism)
    cols = len(m[0]) if m else 0
    return [int("".join(str(x) for x in row), 2) if row else 0 for row in m], cols


def bit_matmul(a_rows, b_rows):
    """Rows of A@B; row convention: (A then B) as maps acting on row vectors."""
    out = []
    height = len(b_rows)
    for arow in a_rows:
        acc = 0
        r = arow
        while r:
            low = r & -r
            idx = low.bit_length() - 1
            acc ^= b_rows[height - 1 - idx]
            r ^= low
        out.append(acc)
    return out


def rows_to_bits(rows, cols):
    bits = 0
    for r in rows:
        bits = (bits << cols) | r
    return bits


def echelon_insert(table, v):
    while v:
        lead = v.bit_length() - 1
        if lead in table:
            v ^= table[lead]
        else:
            table[lead] = v
            return True
    return False


def reduce_vec(v, table):
    while v:
        lead = v.bit_length() - 1
        if lead in table:
            v ^= table[lead]
        else:
            return v
    return 0


def scal(matrix):
    return [[S1 if x % 2 else S0 for x in row] for row in matrix]


def hom_dim_to_regular(module, reg):
    homs = module.hom_basis_to(reg)
    return 0 if homs is None else len(homs)


def cover_hom_dim(module, reg):
    top_vec = module.top().dimension_vector
    reg_vec = reg.dimension_vector
    return sum(t * r for t, r in zip(top_vec, reg_vec))


def ext2_to_regular(module, reg):
    omega1 = module.first_syzygy()
    omega2 = omega1.first_syzygy()
    return (
        hom_dim_to_regular(omega2, reg)
        - cover_hom_dim(omega1, reg)
        + hom_dim_to_regular(omega1, reg)
    )


def analyse(arrows, key, row):
    A = rebuild_algebra(arrows, key)
    basis = A.canonical_basis()
    n = len(basis)
    assert n == row["dim_A"]

    def path_of(element):
        rep = element.external_representation
        rep = rep() if callable(rep) else rep
        return [(tuple(p), as_int(c)) for p, c in rep if as_int(c) % 2]

    paths = [path_of(e)[0][0] for e in basis]
    index_of = {p: i for i, p in enumerate(paths)}

    def expand(element):
        vec = [0] * n
        for p, c in path_of(element):
            vec[index_of[p]] ^= c % 2
        return vec

    idem = [basis[0], basis[1]]
    source = [
        [v for v, e in enumerate(idem) if expand(e * b)[i]][0]
        for i, b in enumerate(basis)
    ]

    def mult_matrix(b, side):
        m = [[0] * n for _ in range(n)]
        for j, q in enumerate(basis):
            col = expand(b * q if side == "left" else q * b)
            for i in range(n):
                m[i][j] = col[i]
        return m

    order = sorted(range(n), key=lambda i: (source[i], i))
    dimvec = [sum(1 for i in range(n) if source[i] == v) for v in range(2)]
    arrow_names = [name for name, _, _ in arrows]
    gen_index = {name: 3 + k for k, name in enumerate(arrow_names)}
    arrow_elements = {name: basis[index_of[(gen_index[name],)]] for name in arrow_names}
    left_mults = {name: mult_matrix(arrow_elements[name], "left") for name in arrow_names}

    actions = []
    for name, s, t in arrows:
        L = left_mults[name]
        rows = [i for i in order if source[i] == s - 1]
        cols = [j for j in order if source[j] == t - 1]
        actions.append((name, [[L[i][j] for j in cols] for i in rows]))

    DA = A.module_from_integer_matrices(dimvec, actions)
    assert DA.is_injective and not DA.is_projective
    injs = A.indecomposable_injectives()
    assert DA.isomorphic_to(qpa.MatrixModule.direct_sum(injs))

    right_mults = [mult_matrix(a, "right") for a in basis]

    def star_matrix(i):
        R = right_mults[i]
        return [[R[order[k]][order[j]] for j in range(n)] for k in range(n)]

    star_mats = [star_matrix(i) for i in range(n)]
    stars = [DA.endomorphism_from_matrix(scal(m)) for m in star_mats]
    assert len(DA.hom_basis_to(DA)) == n, "End(DA) dimension mismatch"
    star_rank = len(
        xor_basis([rows_to_bits([int("".join(map(str, r)), 2) for r in m], n) for m in star_mats])
    )
    assert star_rank == n, "a -> a* not injective"

    res = DA.projective_resolution()
    P0, P1, P2 = res.object(0), res.object(1), res.object(2)
    assert res.object(3).dimension == 0, "pd(DA) != 2"
    d0_rows, _ = bitrows(res.differential(0))
    d2_rows, _ = bitrows(res.differential(2))
    c0, c1, c2 = P0.dimension, P1.dimension, P2.dimension

    projs = A.indecomposable_projectives()
    reg = qpa.MatrixModule.direct_sum(projs)
    dim_reg = reg.dimension
    assert dim_reg == n

    hom_p2 = P2.hom_basis_to(reg) or []
    hom_p1 = P1.hom_basis_to(reg) or []
    h2_mats = [bitrows(h)[0] for h in hom_p2]
    table_im = {}
    for h in hom_p1:
        rows, _ = bitrows(h)
        echelon_insert(table_im, rows_to_bits(bit_matmul(d2_rows, rows), dim_reg))
    ext2_dim = len(h2_mats) - len(table_im)

    p0 = []
    ext2_per_vertex = []
    for v, P in enumerate(projs):
        hp2 = P2.hom_basis_to(P) or []
        t_im = {}
        for h in P1.hom_basis_to(P) or []:
            rows, _ = bitrows(h)
            echelon_insert(t_im, rows_to_bits(bit_matmul(d2_rows, rows), P.dimension))
        dv = len(hp2) - len(t_im)
        ext2_per_vertex.append(dv)
        if dv == 0:
            p0.append(v + 1)
    assert sum(ext2_per_vertex) == ext2_dim
    assert p0 == row["P0_vertices"], (p0, row["P0_vertices"])

    # independent cross-check of the per-vertex Ext^2 dims over B = A^op
    b = A.opposite
    if callable(b):
        b = b()
    projs_b = b.indecomposable_projectives()
    injs_b = b.indecomposable_injectives()
    b_reg = qpa.MatrixModule.direct_sum(projs_b)
    ext2_via_b = [ext2_to_regular(injs_b[v], b_reg) for v in range(len(projs_b))]
    assert ext2_via_b == ext2_per_vertex, (ext2_via_b, ext2_per_vertex)

    # residues of each a* on Ext^2(DA, reg)
    residues = []
    width = c2 * dim_reg
    for i in range(n):
        lift = stars[i].comparison_lifting_to_projective_resolution()
        f0_rows, _ = bitrows(lift.morphism(0))
        f2_rows, _ = bitrows(lift.morphism(2))
        src_d0, _ = bitrows(lift.source.differential(0))
        rng_d0, _ = bitrows(lift.range.differential(0))
        src_d2, _ = bitrows(lift.source.differential(2))
        rng_d2, _ = bitrows(lift.range.differential(2))
        star_rows = [int("".join(map(str, r)), 2) for r in star_mats[i]]
        # deterministic resolution: the lift's complexes match res coordinates
        assert src_d0 == d0_rows and rng_d0 == d0_rows
        assert src_d2 == d2_rows and rng_d2 == d2_rows
        # commuting squares: degree 0 against a*, degree 2 against f1
        assert bit_matmul(d0_rows, star_rows) == bit_matmul(f0_rows, d0_rows)
        f1_rows, _ = bitrows(lift.morphism(1))
        assert bit_matmul(f2_rows, d2_rows) == bit_matmul(d2_rows, f1_rows)
        long_bits = 0
        for rows in h2_mats:
            comp = bit_matmul(f2_rows, rows)  # h o f2 = precompose by a*
            long_bits = (long_bits << width) | reduce_vec(
                rows_to_bits(comp, dim_reg), table_im
            )
        residues.append(long_bits)

    aug = [(residues[i] << n) | (1 << (n - 1 - i)) for i in range(n)]
    table = {}
    kernel = []
    for v in aug:
        while True:
            lead = v.bit_length() - 1
            if lead < n:
                break
            if lead in table:
                v ^= table[lead]
            else:
                table[lead] = v
                v = 0
                break
        if v:
            kernel.append(v)
    frak_a = [[(k >> (n - 1 - j)) & 1 for j in range(n)] for k in kernel]
    dim_a = len(frak_a)
    assert dim_a >= row["dim_zeta_prime"], "claim 37 violated"

    def kernel_of(mats):
        cols_list = []
        for j in range(n):
            bits = 0
            for M in mats:
                for i in range(n):
                    bits = (bits << 1) | (M[i][j] & 1)
            cols_list.append((bits << n) | (1 << (n - 1 - j)))
        t = {}
        ker = []
        for v in cols_list:
            while True:
                lead = v.bit_length() - 1
                if lead < n:
                    break
                if lead in t:
                    v ^= t[lead]
                else:
                    t[lead] = v
                    v = 0
                    break
            if v:
                ker.append(v)
        return ker

    conditions = []
    for combo in frak_a:
        M = [[0] * n for _ in range(n)]
        for j, cj in enumerate(combo):
            if cj:
                R = right_mults[j]
                for r in range(n):
                    for cc in range(n):
                        M[r][cc] ^= R[r][cc]
        conditions.append(M)
    soc_conditions = [left_mults[name] for name in arrow_names]

    dim_l_a = len(kernel_of(conditions)) if conditions else n
    dim_soc = len(kernel_of(soc_conditions))
    dim_lock = len(kernel_of(conditions + soc_conditions)) if conditions else dim_soc
    assert dim_soc == row["dim_soc_left"]
    assert dim_l_a <= row["dim_l_zeta_prime"]
    assert dim_lock <= row["dim_weak_lock_space"] or not conditions

    incls = []
    for combo in frak_a:
        f = None
        for j, cj in enumerate(combo):
            if cj:
                f = stars[j] if f is None else f.add(stars[j])
        if f is not None and not f.is_zero:
            incls.append(f.image_inclusion())
    for v in p0:
        for g in projs[v - 1].hom_basis_to(DA) or []:
            if not g.is_zero:
                incls.append(g.image_inclusion())
    if incls:
        r_incl = qpa.ModuleHomomorphism.sum_list(incls)
        dim_r = r_incl.source.dimension
        top_r = r_incl.source.top().dimension_vector
        coker_top = (
            None if dim_r == DA.dimension else r_incl.cokernel().top().dimension_vector
        )
    else:
        dim_r = 0
        top_r = [0, 0]
        coker_top = DA.top().dimension_vector

    return {
        "class": row["class"],
        "key": row["key"],
        "dim_A": n,
        "domdim0": not row["left_proj_inj"],
        "resolution_dims": [c0, c1, c2],
        "dim_ext2_DA_A": ext2_dim,
        "ext2_per_vertex": ext2_per_vertex,
        "P0_vertices": p0,
        "dim_frak_a": dim_a,
        "dim_zeta_prime": row["dim_zeta_prime"],
        "frak_a_equals_zeta_prime": dim_a == row["dim_zeta_prime"],
        "dim_l_frak_a": dim_l_a,
        "dim_soc_left": dim_soc,
        "dim_true_lock": dim_lock,
        "dim_DA": DA.dimension,
        "dim_R": dim_r,
        "R_equals_DA": dim_r == DA.dimension,
        "top_DA": DA.top().dimension_vector,
        "top_R": top_r,
        "top_DA_over_R": coker_top,
    }


def main() -> None:
    data = json.loads(IN_FILE.read_text())
    results = []
    t0 = time.time()
    for row in data["results"]:
        t1 = time.time()
        out = analyse(QUIVERS[row["class"]], row["key"], row)
        out["seconds"] = round(time.time() - t1, 2)
        results.append(out)
        print(
            f"{out['class']} domdim0={out['domdim0']} ext2={out['dim_ext2_DA_A']} "
            f"dim_a={out['dim_frak_a']} (zeta'={out['dim_zeta_prime']}) "
            f"lock={out['dim_true_lock']} R={out['dim_R']}/{out['dim_DA']} "
            f"topDA/R={out['top_DA_over_R']}"
        )
    payload = {
        "schema": "defect-annihilator-reachability-id2-v1",
        "engine": {
            "name": "qpa rust port (python binding)",
            "port_git_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
        },
        "field": "GF(2)",
        "scope": "all 9 certified Gorenstein id=2 anchors of the GF(2) Loewy-4 two-vertex strata (LL 6, LT 3)",
        "input": str(IN_FILE.relative_to(ROOT)),
        "results": results,
        "total_seconds": round(time.time() - t0, 2),
    }
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(payload, indent=1))
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()

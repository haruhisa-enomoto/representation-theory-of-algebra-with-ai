"""Two-term dual-rotation matching between the closure lattices.

For each quotient-closed subset E of ind(mod A) (contravariant coordinate
quotient B_E of the Auslander category, projective dimension at most one),
the componentwise dual of its minimal presentation plus boundary rotation
produces, for every candidate subset F, the rotated right module

    M_rot(E, F) = Tr(B_E)  +  P_X for X in E minus F
                          +  P_X for X in Eperp minus F,

where Eperp = { X notin E : Hom(add E, X) = 0 } is the set of vanished-trace
stalks of the dual complex and P_X = Hom(X, -) is the covariant (right)
projective.  The cotorsion-normalization stand-in is support killing: pass
to M_F = M_rot / (trace of the F-components).  The acceptance test asks
whether M_F matches the right coordinate quotient B_F (componentwise
dimensions and top vectors), i.e. whether the pair is the coordinate
support-tau-tilting pair of F.

The experiment computes, for every quotient-closed E and every
submodule-closed F of the same size, whether the test passes and the total
dimension killed.  The zero-kill law under test: for each E there is
exactly one F passing with kill dimension zero, and E -> F is a
size-preserving bijection onto the submodule-closed family.

Run at repository root:

    uv run python experiments/op-invariance/two_term_dual_rotation_matching.py
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402
from subcat.auslander_category import (  # noqa: E402
    AuslanderCategory,
    FunctorModule,
    factoring_ideal_components,
    mat_mul,
    module_dim,
    projective_cover_lifts,
    radical_generators,
    rref,
    solve_in_span,
    vec_apply,
)

OUT_JSON = ROOT / "data/op-invariance/two_term_dual_rotation_matching.json"
OUT_MD = ROOT / "results/op-invariance/two_term_dual_rotation_matching.md"
COMMAND = (
    "uv run python experiments/op-invariance/two_term_dual_rotation_matching.py"
)
CONVENTIONS = (
    "GF(2); zero-based QPA indecomposable indices; contravariant = left "
    "modules over End(G)^op detect quotient closure, covariant = right "
    "modules detect submodule closure (claim 76 handedness); Tr(B_E) is "
    "presented by the dual of the minimal contravariant presentation; "
    "M_F = M_rot/(F-trace); acceptance compares componentwise dimensions "
    "and top vectors with B_F; scope is exactly the listed fixed algebras "
    "over GF(2)"
)

EXTRA_CASES: dict[str, dict] = {
    "A2_linear": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2")],
        "mono": [],
        "bi": [],
    },
    "A3_linear": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3")],
        "mono": [],
        "bi": [],
    },
}

CASE_NAMES = ["A2_linear", "A3_linear", "A3_zigzag", "lollipop_r3"]


def get_case(name: str) -> dict:
    return EXTRA_CASES.get(name) or FL1_CASES[name]


def quotient_module_data(
    pm: FunctorModule, rels: dict[int, list[int]]
) -> tuple[list[int], list[int]]:
    """(dims, top) of the quotient of pm by the relation subspaces."""
    cat = pm.cat
    dims = []
    tops = []
    rad_img: dict[int, list[int]] = {y: [] for y in range(cat.n)}
    for y in range(cat.n):
        for z, hmat in radical_generators(cat, y, pm.cov):
            act = pm.action_matrix(y, z, hmat)
            for bi in range(pm.amb_dim[y]):
                rad_img[z].append(act[bi])
    for y in range(cat.n):
        r = rref(rels[y])
        dim_y = pm.amb_dim[y] - len(r)
        rad_plus = rref(r + rad_img[y])
        top_y = dim_y - (len(rad_plus) - len(r))
        dims.append(dim_y)
        tops.append(top_y)
    return dims, tops


def quotient_kernel_projection(
    img_rows: list[int], rels: list[int]
) -> list[int]:
    """Kernel of the map (coefficient space of img_rows) -> ambient/rels."""
    from subcat.auslander_category import kernel_basis

    stacked = img_rows + rels
    tags = kernel_basis(stacked, 0)
    width = len(img_rows)
    mask = (1 << width) - 1
    return rref([t & mask for t in tags])


def pd_le_one(pm: FunctorModule, rels: dict[int, list[int]]) -> bool:
    """Does the quotient module pm/rels have projective dimension <= 1?

    Computed as: minimal cover kernel is projective by dimension count.
    """
    cat = pm.cat
    n = cat.n
    rad_img: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        for z, hmat in radical_generators(cat, y, pm.cov):
            act = pm.action_matrix(y, z, hmat)
            for bi in range(pm.amb_dim[y]):
                rad_img[z].append(act[bi])
    # top lifts among ambient unit vectors
    lifts: list[tuple[int, int]] = []
    for z in range(n):
        have = rref(rels[z] + rad_img[z])
        for bi in range(pm.amb_dim[z]):
            v = 1 << bi
            red = v
            for b in have:
                red = min(red, red ^ b)
            if red:
                have = rref(have + [red])
                lifts.append((z, v))
    if not lifts:
        return all(
            pm.amb_dim[y] - len(rref(rels[y])) == 0 for y in range(n)
        )
    cover = FunctorModule(cat, pm.cov, [z for z, _ in lifts])
    dim_m = sum(pm.amb_dim[y] - len(rref(rels[y])) for y in range(n))
    dim_p = sum(cover.amb_dim)
    # kernel of cover -> M componentwise
    ker: dict[int, list[int]] = {}
    for y in range(n):
        rows = [0] * cover.amb_dim[y]
        for ci, (z, v) in enumerate(lifts):
            off, d = cover.block[y][ci]
            basis = (
                cat.hom_basis(z, y) if pm.cov else cat.hom_basis(y, z)
            )
            for bi in range(d):
                act = pm.action_matrix(z, y, basis[bi])
                rows[off + bi] = vec_apply(v, act)
        ker[y] = quotient_kernel_projection(rows, rref(rels[y]))
    dim_k = module_dim(ker)
    if dim_k != dim_p - dim_m:
        raise AssertionError("cover kernel dimension mismatch")
    if dim_k == 0:
        return True
    ktop = top_vector_of_submodule(cover, ker)
    pdims = []
    for x in range(cat.n):
        px = FunctorModule(cat, pm.cov, [x])
        pdims.append(sum(px.amb_dim))
    expected = sum(ktop[x] * pdims[x] for x in range(cat.n))
    return expected == dim_k


def top_vector_of_submodule(
    proj: FunctorModule, comp: dict[int, list[int]]
) -> list[int]:
    from subcat.auslander_category import submodule_radical

    rad = submodule_radical(proj, comp)
    return [len(comp[y]) - len(rad[y]) for y in range(proj.cat.n)]


def faithful_over_support(
    pm: FunctorModule,
    rels: dict[int, list[int]],
    f_set,
) -> bool:
    """Is pm/rels faithful over Gamma/(ideal of F)?  Tests that every hom
    acting by zero on the module lies in the F-factoring ideal."""
    cat = pm.cat
    n = cat.n
    reduced_rels = {y: rref(rels[y]) for y in range(n)}
    for y in range(n):
        if y in f_set:
            continue
        for z in range(n):
            if z in f_set:
                continue
            basis = cat.hom_basis(y, z) if pm.cov else cat.hom_basis(z, y)
            if not basis:
                continue
            # rows: for each hom, concatenated reduced images of the
            # ambient basis of component y
            rows = []
            for hmat in basis:
                act = pm.action_matrix(y, z, hmat)
                acc = 0
                shift = 0
                for bi in range(pm.amb_dim[y]):
                    img = act[bi]
                    for b in reduced_rels[z]:
                        img = min(img, img ^ b)
                    acc |= img << shift
                    shift += pm.amb_dim[z]
                rows.append(acc)
            from subcat.auslander_category import kernel_basis

            kill_tags = kernel_basis(rows, 0)
            if not kill_tags:
                continue
            # F-factoring subspace of this hom space
            width = cat.dims[z] if pm.cov else cat.dims[y]
            fac_flat: list[int] = []
            for e in f_set:
                if pm.cov:
                    first = cat.hom_basis(y, e)
                    second = cat.hom_basis(e, z)
                else:
                    first = cat.hom_basis(z, e)
                    second = cat.hom_basis(e, y)
                for f1 in first:
                    for f2 in second:
                        fac_flat.append(
                            cat.flatten(mat_mul(f1, f2, width), width)
                        )
            fac_flat = rref(fac_flat)
            for tag in kill_tags:
                mat = None
                idx = 0
                t = tag
                acc_mat = [0] * (
                    cat.dims[y] if pm.cov else cat.dims[z]
                )
                while t:
                    if t & 1:
                        hb = basis[idx]
                        for r_i in range(len(acc_mat)):
                            acc_mat[r_i] ^= hb[r_i]
                    t >>= 1
                    idx += 1
                flat = cat.flatten(acc_mat, width)
                red = flat
                for b in fac_flat:
                    red = min(red, red ^ b)
                if red:
                    return False
    return True


def rel_blocks(pm: FunctorModule, rels: dict[int, list[int]]) -> list[list[int]]:
    """Partition pm's summand indices by relation-support connectivity."""
    n_sum = len(pm.summands)
    parent = list(range(n_sum))

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for y in range(pm.cat.n):
        for v in rels[y]:
            touched = []
            for si in range(n_sum):
                off, d = pm.block[y][si]
                if d and (v >> off) & ((1 << d) - 1):
                    touched.append(si)
            for a in touched[1:]:
                union(touched[0], a)
    groups: dict[int, list[int]] = {}
    for si in range(n_sum):
        groups.setdefault(find(si), []).append(si)
    return list(groups.values())


def syzygy_presentation(
    pm: FunctorModule, rels: dict[int, list[int]]
) -> tuple[list[int], dict[int, list[int]]]:
    """Presentation (summands, relations) of Omega^1 of the quotient
    module pm/rels.  Requires gldim <= 2 so the result has pd <= 1."""
    cat = pm.cat
    n = cat.n
    rad_img: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        for z, hmat in radical_generators(cat, y, pm.cov):
            act = pm.action_matrix(y, z, hmat)
            for bi in range(pm.amb_dim[y]):
                rad_img[z].append(act[bi])
    lifts: list[tuple[int, int]] = []
    for z in range(n):
        have = rref(rels[z] + rad_img[z])
        for bi in range(pm.amb_dim[z]):
            v = 1 << bi
            red = v
            for b in have:
                red = min(red, red ^ b)
            if red:
                have = rref(have + [red])
                lifts.append((z, v))
    cover = FunctorModule(cat, pm.cov, [z for z, _ in lifts])
    ker: dict[int, list[int]] = {}
    for y in range(n):
        rows = [0] * cover.amb_dim[y]
        for ci, (z, v) in enumerate(lifts):
            off, d = cover.block[y][ci]
            basis = cat.hom_basis(z, y) if pm.cov else cat.hom_basis(y, z)
            for bi in range(d):
                act = pm.action_matrix(z, y, basis[bi])
                rows[off + bi] = vec_apply(v, act)
        ker[y] = quotient_kernel_projection(rows, rref(rels[y]))
    # present ker (a submodule of cover) as cover2 / rels2
    lifts2 = projective_cover_lifts(cover, ker)
    summands2 = [w for w, _ in lifts2]
    cover2 = FunctorModule(cat, pm.cov, summands2)
    rels2: dict[int, list[int]] = {}
    for y in range(n):
        rows = [0] * cover2.amb_dim[y]
        for ci, (w, v) in enumerate(lifts2):
            off, d = cover2.block[y][ci]
            basis = cat.hom_basis(w, y) if pm.cov else cat.hom_basis(y, w)
            for bi in range(d):
                act = cover.action_matrix(w, y, basis[bi])
                rows[off + bi] = vec_apply(v, act)
        from subcat.auslander_category import kernel_basis

        rels2[y] = rref(kernel_basis(rows, 0))
    return summands2, rels2


def repair_tr(
    cat: AuslanderCategory,
    tr_summands: list[int],
    tr_rels: dict[int, list[int]],
) -> tuple[list[int], dict[int, list[int]], int]:
    """Replace every pd-2 relation-connectivity block of the Tr module by
    the presentation of its first syzygy.  Returns (summands, relations,
    number of repaired blocks)."""
    n = cat.n
    if not tr_summands:
        return tr_summands, tr_rels, 0
    pm = FunctorModule(cat, True, tr_summands)
    blocks = rel_blocks(pm, tr_rels)
    new_summands: list[int] = []
    new_rel_pieces: list[tuple[FunctorModule, dict[int, list[int]]]] = []
    repaired = 0
    for block in blocks:
        z_list = [tr_summands[i] for i in block]
        sub = FunctorModule(cat, True, z_list)
        sub_rels: dict[int, list[int]] = {y: [] for y in range(n)}
        for y in range(n):
            for v in tr_rels[y]:
                touched = False
                w = 0
                for pos, si in enumerate(block):
                    off, d = pm.block[y][si]
                    frag = (v >> off) & ((1 << d) - 1)
                    off2, d2 = sub.block[y][pos]
                    w |= frag << off2
                    if frag:
                        touched = True
                if touched:
                    sub_rels[y].append(w)
            sub_rels[y] = rref(sub_rels[y])
        if pd_le_one(sub, sub_rels):
            new_rel_pieces.append((sub, sub_rels))
            new_summands.extend(z_list)
        else:
            s2, r2 = syzygy_presentation(sub, sub_rels)
            repaired += 1
            piece = FunctorModule(cat, True, s2)
            new_rel_pieces.append((piece, r2))
            new_summands.extend(s2)
    # reassemble relations in the concatenated ambient
    total = FunctorModule(cat, True, new_summands)
    out_rels: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        base = 0
        for piece, prels in new_rel_pieces:
            for v in prels[y]:
                out_rels[y].append(v << base)
            base += piece.amb_dim[y]
        out_rels[y] = rref(out_rels[y])
        if base != total.amb_dim[y]:
            raise AssertionError("block reassembly offset mismatch")
    return new_summands, out_rels, repaired


def analyze_case(name: str) -> dict:
    config = get_case(name)
    status, output = run_gap_program(oracle_program(config), 600)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-2000:]))
    parsed = parse_oracle(output)
    cat = AuslanderCategory(parsed)
    n = cat.n
    lq, ls = closure_families(n, parsed["dimensions"], parsed["images"])
    fam_q = sorted({frozenset(c) for c in lq}, key=lambda c: (len(c), sorted(c)))
    fam_s = sorted({frozenset(c) for c in ls}, key=lambda c: (len(c), sorted(c)))

    # reference data for the right coordinate quotients B_F
    bf_data: dict[frozenset, tuple[list[int], list[int]]] = {}
    for f in fam_s:
        rest_f = [x for x in range(n) if x not in f]
        pb = FunctorModule(cat, True, rest_f)
        relb = factoring_ideal_components(cat, pb, f)
        bf_data[f] = quotient_module_data(pb, relb)

    records = []
    for e in fam_q:
        rest = [x for x in range(n) if x not in e]
        eperp = [
            x
            for x in rest
            if all(len(cat.hom_basis(w, x)) == 0 for w in e)
        ]
        # contravariant presentation of B_E: cover of the E-factoring ideal
        tr_summands: list[int] = []
        pres: list[list[list[int]]] = []  # per cover summand i: [m_ij]_j
        if rest and e:
            proj_c = FunctorModule(cat, False, rest)
            k1 = factoring_ideal_components(cat, proj_c, e)
            lifts = projective_cover_lifts(proj_c, k1)
            cover_dim = sum(
                sum(len(cat.hom_basis(y, z)) for y in range(n))
                for z, _ in lifts
            )
            if cover_dim != module_dim(k1):
                raise AssertionError(
                    f"{name}: E={sorted(e)} not pd<=1 on quotient side"
                )
            for z, v in lifts:
                tr_summands.append(z)
                mats = []
                offs = proj_c.block[z]
                for si, x in enumerate(rest):
                    off, d = offs[si]
                    coeffs = (v >> off) & ((1 << d) - 1)
                    mat = [0] * cat.dims[z]
                    idx = 0
                    cc = coeffs
                    while cc:
                        if cc & 1:
                            hb = cat.hom_basis(z, x)[idx]
                            for r_i in range(cat.dims[z]):
                                mat[r_i] ^= hb[r_i]
                        cc >>= 1
                        idx += 1
                    mats.append(mat)
                pres.append(mats)
        # image of the dual differential on the Tr block (F-independent)
        tr_rels: dict[int, list[int]] = {y: [] for y in range(n)}
        if tr_summands:
            pm_tr = FunctorModule(cat, True, tr_summands)
            for y in range(n):
                vecs = []
                for sj, x in enumerate(rest):
                    for g in cat.hom_basis(x, y):
                        vec = 0
                        for i, z in enumerate(tr_summands):
                            comp = mat_mul(pres[i][sj], g, cat.dims[y])
                            flat = [
                                cat.flatten(m, cat.dims[y])
                                for m in cat.hom_basis(z, y)
                            ]
                            tag = solve_in_span(
                                flat, cat.flatten(comp, cat.dims[y])
                            )
                            if tag is None:
                                raise AssertionError("dual image escaped")
                            off, _ = pm_tr.block[y][i]
                            vec |= tag << off
                        vecs.append(vec)
                tr_rels[y] = rref(vecs)
        rep_summands, rep_rels, repaired_blocks = repair_tr(
            cat, tr_summands, tr_rels
        )

        options = []
        for f in fam_s:
            if len(f) != len(e):
                continue
            z_m = (
                list(rep_summands)
                + [x for x in sorted(e) if x not in f]
                + [x for x in eperp if x not in f]
            )
            pm = FunctorModule(cat, True, z_m)
            rels: dict[int, list[int]] = {
                y: list(rep_rels[y]) for y in range(n)
            }
            # kill the F-trace
            kill: dict[int, list[int]] = {y: [] for y in range(n)}
            for w in f:
                for y in range(n):
                    for hmat in cat.hom_basis(w, y):
                        act = pm.action_matrix(w, y, hmat)
                        for bi in range(pm.amb_dim[w]):
                            kill[y].append(act[bi])
            killdim = 0
            total_rels: dict[int, list[int]] = {}
            for y in range(n):
                base = rref(rels[y])
                extended = rref(rels[y] + kill[y])
                killdim += len(extended) - len(base)
                total_rels[y] = extended
            dims, tops = quotient_module_data(pm, total_rels)
            ref_dims, ref_tops = bf_data[f]
            coordinate = dims == ref_dims and tops == ref_tops
            record = {
                "F": sorted(f),
                "killdim": killdim,
                "coordinate": coordinate,
                "stalk_reachable": all(x in e or x in eperp for x in f),
            }
            if killdim == 0:
                # faithful-endpoint acceptance on M_rot itself
                m_dims, m_tops = quotient_module_data(pm, rels)
                gen_count = sum(m_tops)
                record["top_total"] = gen_count
                record["summand_count_ok"] = gen_count == n - len(f)
                record["pd_le_one"] = pd_le_one(pm, rels)
                record["faithful"] = faithful_over_support(pm, rels, f)
                record["accepted"] = (
                    record["summand_count_ok"]
                    and record["pd_le_one"]
                    and record["faithful"]
                )
            else:
                record["accepted"] = False
            options.append(record)
        zero_kill_pass = [o["F"] for o in options if o["accepted"]]
        records.append(
            {
                "E": sorted(e),
                "size": len(e),
                "eperp": sorted(eperp),
                "repaired_blocks": repaired_blocks,
                "options": options,
                "zero_kill_pass": zero_kill_pass,
            }
        )

    # analysis of the zero-kill law
    unique = all(len(r["zero_kill_pass"]) == 1 for r in records)
    image_counts: dict[tuple, int] = {}
    for r in records:
        for f in r["zero_kill_pass"]:
            image_counts[tuple(f)] = image_counts.get(tuple(f), 0) + 1
    bijection = unique and all(v == 1 for v in image_counts.values()) and len(
        image_counts
    ) == len(records)
    return {
        "n": n,
        "num_q_closed": len(fam_q),
        "num_s_closed": len(fam_s),
        "zero_kill_unique": unique,
        "zero_kill_bijection": bijection,
        "records": records,
    }


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        results[name] = analyze_case(name)
        r = results[name]
        print(
            f"{name}: n={r['n']} #LQ={r['num_q_closed']} "
            f"zero-kill unique={r['zero_kill_unique']} "
            f"bijection={r['zero_kill_bijection']}"
        )
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/two_term_dual_rotation_matching.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Two-term dual-rotation matching",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "| case | n | #LQ | zero-kill unique | zero-kill bijection |",
        "|---|---:|---:|---|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        lines.append(
            f"| {name} | {r['n']} | {r['num_q_closed']} | "
            f"{r['zero_kill_unique']} | {r['zero_kill_bijection']} |"
        )
    lines.append("")
    for name in CASE_NAMES:
        r = results[name]
        lines.append(f"## {name}: zero-kill map")
        lines.append("")
        for rec in r["records"]:
            zk = rec["zero_kill_pass"]
            lines.append(
                f"- E={rec['E']} (size {rec['size']}, eperp={rec['eperp']}) "
                f"-> {zk if zk else 'NONE'}"
            )
        lines.append("")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

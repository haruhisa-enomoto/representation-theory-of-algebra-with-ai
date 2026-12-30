"""Legal approximation-exchange normalization for the dual-rotation law.

Third iteration of the O13 normalization (after
`two_term_dual_rotation_matching.py`): instead of the bare syzygy repair,
a bad piece T of the rotated module (nonzero support on the candidate F,
or projective dimension two) is exchanged along a minimal epi
approximation BY THE REMAINING SUMMANDS: T is replaced by the kernel of a
top-covering map from a sum of the other pieces.  This is the long
approximation-kernel pivot of the absorbed USO proposal executed on the
Auslander-algebra side, where the claim-76 acceptance tests apply:

  accepted(E, F)  iff  after at most 2n legal exchanges every piece
  vanishes on F and has pd <= 1, the total top count is n - |F|, and the
  direct sum is faithful over Gamma/(F).

Failure modes recorded per (E, F): no epi approximation available for a
bad piece ("stuck"), exchange loop not terminating within the bound
("cycle"), or final acceptance test failing.

Run at repository root:

    uv run python experiments/op-invariance/legal_exchange_normalization.py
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
    QuotientModule,
    factoring_ideal_components,
    hom_space,
    kernel_into_quotient,
    mat_mul,
    module_dim,
    module_pd_le_one,
    present_subquotient,
    projective_cover_lifts,
    radical_generators,
    rref,
    solve_in_span,
    vec_apply,
)

OUT_JSON = ROOT / "data/op-invariance/legal_exchange_normalization.json"
OUT_MD = ROOT / "results/op-invariance/legal_exchange_normalization.md"
COMMAND = (
    "uv run python experiments/op-invariance/legal_exchange_normalization.py"
)
CONVENTIONS = (
    "GF(2); zero-based QPA indecomposable indices; covariant right modules "
    "over End(G)^op (claim 76 handedness); pieces are quotient modules of "
    "sums of representables; a legal exchange replaces a bad piece by the "
    "kernel of a greedy top-covering epi approximation from the remaining "
    "summands; acceptance = F-support free + pd<=1 + top count n-|F| + "
    "faithful over Gamma/(F); scope is exactly the listed fixed algebras "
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


def piece_dims(q: QuotientModule) -> list[int]:
    return q.dims()


def piece_top(q: QuotientModule) -> list[int]:
    cat = q.pm.cat
    n = cat.n
    rad: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        for z, hmat in radical_generators(cat, y, q.pm.cov):
            act = q.pm.action_matrix(y, z, hmat)
            for bi in range(q.pm.amb_dim[y]):
                rad[z].append(act[bi])
    out = []
    for y in range(n):
        r = q.rels[y]
        plus = rref(list(r) + rad[y])
        out.append(
            (q.pm.amb_dim[y] - len(r)) - (len(plus) - len(r))
        )
    return out


def has_support(q: QuotientModule, f_set) -> bool:
    d = q.dims()
    return any(d[w] for w in f_set)


_HOM_CACHE: dict = {}


def _sig(q: QuotientModule) -> tuple:
    return (
        tuple(q.pm.summands),
        q.pm.cov,
        tuple((y, tuple(q.rels[y])) for y in sorted(q.rels)),
    )


def cached_hom_space(u: QuotientModule, t: QuotientModule):
    key = (_sig(u), _sig(t))
    if key not in _HOM_CACHE:
        _HOM_CACHE[key] = hom_space(u, t)
    return _HOM_CACHE[key]


def legal_exchange(
    bad: QuotientModule,
    rest: list[QuotientModule],
    f_proj: list[int],
) -> QuotientModule | None:
    """Exchange `bad` along a greedy top-covering epi approximation from
    add(rest) plus the projectives at the F-vertices (whose shifted stalks
    are summands of the ambient two-term object, so approximating through
    them is a legal complex-level mutation); return the kernel piece, or
    None if no epi approximation exists."""
    cat = bad.pm.cat
    n = cat.n
    # collect candidate homs from each rest piece and each F-projective
    sources = list(rest) + [
        QuotientModule(FunctorModule(cat, True, [w]), {}) for w in f_proj
    ]
    gens: list[tuple[QuotientModule, dict]] = []
    for u in sources:
        for phi in cached_hom_space(u, bad):
            gens.append((u, phi))
    if not gens:
        return None
    # greedy selection: images must span bad's ambient modulo rels
    chosen: list[tuple[QuotientModule, dict]] = []
    spanned = {y: list(bad.rels[y]) for y in range(n)}
    need = {y: bad.pm.amb_dim[y] for y in range(n)}

    def full() -> bool:
        return all(len(spanned[y]) == need[y] for y in range(n))

    for u, phi in gens:
        if full():
            break
        useful = False
        for y in range(n):
            for i in range(u.pm.amb_dim[y]):
                img = phi[y][i]
                red = img
                for b in spanned[y]:
                    red = min(red, red ^ b)
                if red:
                    useful = True
                    spanned[y] = rref(spanned[y] + [red])
        if useful:
            chosen.append((u, phi))
    if not full():
        return None

    def kernel_of(sel):
        src_summands: list[int] = []
        for u, _ in sel:
            src_summands.extend(u.pm.summands)
        spm = FunctorModule(cat, True, src_summands)
        srels: dict[int, list[int]] = {y: [] for y in range(n)}
        ssub: dict[int, list[int]] = {}
        for y in range(n):
            base = 0
            for u, _ in sel:
                for v in u.rels[y]:
                    srels[y].append(v << base)
                base += u.pm.amb_dim[y]
            rows = []
            for u, phi in sel:
                for i in range(u.pm.amb_dim[y]):
                    rows.append(phi[y][i])
            ssub[y] = kernel_into_quotient(rows, bad.rels[y])
        return spm, srels, ssub

    def still_epi(sel):
        span = {y: list(bad.rels[y]) for y in range(n)}
        for u, phi in sel:
            for y in range(n):
                for i in range(u.pm.amb_dim[y]):
                    span[y] = rref(span[y] + [phi[y][i]])
        return all(len(span[y]) == need[y] for y in range(n))

    # right-minimalize: drop any generator whose top splits into the
    # kernel (kernel not contained in the radical of the source), as long
    # as the map stays epi
    while True:
        spm, srels, ssub = kernel_of(chosen)
        rad_src: dict[int, list[int]] = {y: [] for y in range(n)}
        for y in range(n):
            for z, hmat in radical_generators(cat, y, True):
                act = spm.action_matrix(y, z, hmat)
                for bi in range(spm.amb_dim[y]):
                    rad_src[z].append(act[bi])
        offender = None
        for y in range(n):
            have = rref(list(srels[y]) + rad_src[y])
            for v in ssub[y]:
                red = v
                for b in have:
                    red = min(red, red ^ b)
                if red:
                    # locate the block of the leading surviving bit
                    pos = red.bit_length() - 1
                    base = 0
                    for gi, (u, _) in enumerate(chosen):
                        if pos < base + u.pm.amb_dim[y]:
                            offender = gi
                            break
                        base += u.pm.amb_dim[y]
                    break
            if offender is not None:
                break
        if offender is None:
            break
        trial = chosen[:offender] + chosen[offender + 1:]
        if trial and still_epi(trial):
            chosen = trial
        else:
            break
    spm, srels, ssub = kernel_of(chosen)
    summands, rels = present_subquotient(spm, srels, ssub)
    return QuotientModule(FunctorModule(cat, True, summands), rels)


def faithful_sum(
    pieces: list[QuotientModule], f_set, cat: AuslanderCategory
) -> bool:
    n = cat.n
    for y in range(n):
        if y in f_set:
            continue
        for z in range(n):
            if z in f_set:
                continue
            basis = cat.hom_basis(y, z)
            if not basis:
                continue
            rows = []
            for hmat in basis:
                acc = 0
                shift = 0
                for q in pieces:
                    act = q.pm.action_matrix(y, z, hmat)
                    for bi in range(q.pm.amb_dim[y]):
                        img = act[bi]
                        for b in q.rels[z]:
                            img = min(img, img ^ b)
                        acc |= img << shift
                        shift += q.pm.amb_dim[z]
                rows.append(acc)
            from subcat.auslander_category import kernel_basis

            kill_tags = kernel_basis(rows, 0)
            if not kill_tags:
                continue
            width = cat.dims[z]
            fac_flat: list[int] = []
            for e in f_set:
                for f1 in cat.hom_basis(y, e):
                    for f2 in cat.hom_basis(e, z):
                        fac_flat.append(
                            cat.flatten(mat_mul(f1, f2, width), width)
                        )
            fac_flat = rref(fac_flat)
            for tag in kill_tags:
                acc_mat = [0] * cat.dims[y]
                idx = 0
                t = tag
                while t:
                    if t & 1:
                        hb = basis[idx]
                        for r_i in range(cat.dims[y]):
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


def analyze_case(name: str) -> dict:
    config = get_case(name)
    status, output = run_gap_program(oracle_program(config), 600)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-2000:]))
    parsed = parse_oracle(output)
    cat = AuslanderCategory(parsed)
    _HOM_CACHE.clear()
    n = cat.n
    lq, ls = closure_families(n, parsed["dimensions"], parsed["images"])
    fam_q = sorted({frozenset(c) for c in lq}, key=lambda c: (len(c), sorted(c)))
    fam_s = sorted({frozenset(c) for c in ls}, key=lambda c: (len(c), sorted(c)))

    records = []
    for e in fam_q:
        rest_objs = [x for x in range(n) if x not in e]
        eperp = [
            x
            for x in rest_objs
            if all(len(cat.hom_basis(w, x)) == 0 for w in e)
        ]
        # contravariant presentation of B_E -> dual relations (Tr blocks)
        tr_summands: list[int] = []
        pres: list[list[list[int]]] = []
        if rest_objs and e:
            proj_c = FunctorModule(cat, False, rest_objs)
            k1 = factoring_ideal_components(cat, proj_c, e)
            lifts = projective_cover_lifts(proj_c, k1)
            for z, v in lifts:
                tr_summands.append(z)
                mats = []
                for si, x in enumerate(rest_objs):
                    off, d = proj_c.block[z][si]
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
        tr_rels: dict[int, list[int]] = {y: [] for y in range(n)}
        if tr_summands:
            pm_tr = FunctorModule(cat, True, tr_summands)
            for y in range(n):
                vecs = []
                for sj, x in enumerate(rest_objs):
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

        accepted: list[list[int]] = []
        details = []
        for f in fam_s:
            if len(f) != len(e):
                continue
            pieces: list[QuotientModule] = []
            if tr_summands:
                pieces.append(
                    QuotientModule(
                        FunctorModule(cat, True, list(tr_summands)), tr_rels
                    )
                )
            for x in sorted(e):
                if x not in f:
                    pieces.append(
                        QuotientModule(FunctorModule(cat, True, [x]), {})
                    )
            for x in eperp:
                if x not in f:
                    pieces.append(
                        QuotientModule(FunctorModule(cat, True, [x]), {})
                    )
            outcome = "ok"
            seen_states = set()
            dim_cap = 4 * sum(
                sum(FunctorModule(cat, True, [x]).amb_dim)
                for x in range(n)
            )
            for _ in range(n + 3):
                if sum(sum(q.dims()) for q in pieces) > dim_cap:
                    outcome = "blowup"
                    break
                state = tuple(sorted(_sig(q) for q in pieces))
                if state in seen_states:
                    outcome = "cycle"
                    break
                seen_states.add(state)
                bad_idx = None
                for i, q in enumerate(pieces):
                    if has_support(q, f) or not module_pd_le_one(q):
                        bad_idx = i
                        break
                if bad_idx is None:
                    break
                bad = pieces.pop(bad_idx)
                if sum(bad.dims()) == 0:
                    continue
                new_piece = legal_exchange(bad, pieces, sorted(f))
                if new_piece is None:
                    outcome = "stuck"
                    break
                if sum(new_piece.dims()):
                    pieces.append(new_piece)
            else:
                outcome = "cycle"
            record = {"F": sorted(f), "outcome": outcome}
            if outcome == "ok":
                tops = [sum(piece_top(q)) for q in pieces]
                record["top_total"] = sum(tops)
                record["summand_ok"] = sum(tops) == n - len(f)
                record["faithful"] = faithful_sum(pieces, f, cat)
                supp = set()
                topsupp = set()
                for q in pieces:
                    dd = q.dims()
                    tt = piece_top(q)
                    for y in range(n):
                        if dd[y]:
                            supp.add(y)
                        if tt[y]:
                            topsupp.add(y)
                record["hidden_top_empty"] = supp == topsupp
                record["accepted"] = (
                    record["summand_ok"]
                    and record["faithful"]
                    and record["hidden_top_empty"]
                )
            else:
                record["accepted"] = False
            details.append(record)
            if record["accepted"]:
                accepted.append(sorted(f))
        records.append(
            {
                "E": sorted(e),
                "size": len(e),
                "accepted": accepted,
                "details": details,
            }
        )
    unique = all(len(r["accepted"]) == 1 for r in records)
    image_counts: dict[tuple, int] = {}
    for r in records:
        for f in r["accepted"]:
            image_counts[tuple(f)] = image_counts.get(tuple(f), 0) + 1
    bijection = (
        unique
        and all(v == 1 for v in image_counts.values())
        and len(image_counts) == len(records)
    )
    return {
        "n": n,
        "num_q_closed": len(fam_q),
        "unique": unique,
        "bijection": bijection,
        "records": records,
    }


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        results[name] = analyze_case(name)
        r = results[name]
        stats = {
            "unique-image": sum(
                1 for rec in r["records"] if len(rec["accepted"]) == 1
            ),
            "none": sum(
                1 for rec in r["records"] if not rec["accepted"]
            ),
            "multi": sum(
                1 for rec in r["records"] if len(rec["accepted"]) > 1
            ),
        }
        print(
            f"{name}: n={r['n']} #LQ={r['num_q_closed']} "
            f"unique={r['unique']} bijection={r['bijection']} {stats}"
        )
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/legal_exchange_normalization.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Legal approximation-exchange normalization",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "| case | n | #LQ | unique | bijection |",
        "|---|---:|---:|---|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        lines.append(
            f"| {name} | {r['n']} | {r['num_q_closed']} | {r['unique']} | "
            f"{r['bijection']} |"
        )
    lines.append("")
    for name in CASE_NAMES:
        r = results[name]
        lines.append(f"## {name}: accepted map")
        lines.append("")
        for rec in r["records"]:
            lines.append(
                f"- E={rec['E']} -> "
                f"{rec['accepted'] if rec['accepted'] else 'NONE'}"
            )
        lines.append("")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

"""Auslander-coordinate second-syzygy defect atlas over GF(2).

Platform check and defect atlas for the coordinate route of
`2026-07-15-06300-chatgpt-independent_new3.md` /
`_new5.md` / `_new6.md`.  For each control algebra A, build the Auslander
category Gamma = add(G) with all hom bases over GF(2) from the QPA oracle,
and for every subset E of ind(mod A) compute the coordinate quotient
B_E = Gamma / Gamma e_E Gamma in both module-handedness conventions:

  covariant   (right) modules: components M_Y with action by
              post-composition Hom(Y,Z): M_Y -> M_Z;
  contravariant (left) modules: components M_Y with action by
              pre-composition Hom(Z,Y): M_Y -> M_Z.

For each side compute the minimal projective presentation of B_E, its
second syzygy K = Omega^2(B_E), verify that K is projective (Auslander
global dimension two, concretely certified by dimension count), and record
the defect vector m(E) = multiplicities of the indecomposable projectives
in K (= top K).  The dictionary under test:

  one side has  K = 0  exactly for the quotient-closed subsets,
  the other has K = 0  exactly for the submodule-closed subsets,

with the closure families computed independently by the trace/joint-kernel
oracles.  The script determines and records which handedness matches which
closure side, per control, to keep the recorded handedness honest.

Run at repository root:

    uv run python experiments/op-invariance/auslander_coordinate_two_kernel_probe.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/auslander_coordinate_two_kernel_probe.json"
OUT_MD = ROOT / "results/op-invariance/auslander_coordinate_two_kernel_probe.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/auslander_coordinate_two_kernel_probe.py"
)
CONVENTIONS = (
    "GF(2); zero-based QPA indecomposable indices; hom bases from the QPA "
    "oracle as source-dim x target-dim matrices; covariant modules use "
    "post-composition, contravariant use pre-composition; minimal covers "
    "via category radical (cross homs + non-invertible endomorphisms); "
    "m(E) = top multiplicities of Omega^2(B_E); closure families from the "
    "direct-sum-safe trace/joint-kernel oracles; scope is exactly the "
    "listed fixed algebras over GF(2)"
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
    "kx2_selfinj": {
        "vertices": ["1"],
        "arrows": [("x", "1", "1")],
        "mono": [["x", "x"]],
        "bi": [],
    },
}

CASE_NAMES = [
    "A2_linear",
    "kx2_selfinj",
    "A3_linear",
    "A3_zigzag",
    "lollipop_r3",
    "nak_A4_rad2",
    "res7_k2",
]


def get_case(name: str) -> dict:
    if name in EXTRA_CASES:
        return EXTRA_CASES[name]
    return FL1_CASES[name]


from subcat.auslander_category import (  # noqa: E402
    AuslanderCategory,
    FunctorModule,
    factoring_ideal_components,
    kernel_basis,
    module_dim,
    projective_cover_lifts,
    submodule_radical,
    top_vector,
    vec_apply,
)


def analyze_case(name: str) -> dict:
    config = get_case(name)
    status, output = run_gap_program(oracle_program(config), 600)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-2000:]))
    parsed = parse_oracle(output)
    cat = AuslanderCategory(parsed)
    n = cat.n
    lq, ls = closure_families(n, parsed["dimensions"], parsed["images"])
    fam_q = {frozenset(c) for c in lq}
    fam_s = {frozenset(c) for c in ls}

    defect: dict[bool, dict[int, tuple[int, ...]]] = {True: {}, False: {}}
    proj_dims: dict[bool, list[int]] = {}
    for cov in (True, False):
        # dim of full projective P_x for this variance
        pdims = []
        for x in range(n):
            proj = FunctorModule(cat, cov, [x])
            pdims.append(sum(proj.amb_dim))
        proj_dims[cov] = pdims

    for mask in range(1 << n):
        e_set = frozenset(x for x in range(n) if (mask >> x) & 1)
        rest = [x for x in range(n) if x not in e_set]
        for cov in (True, False):
            if not rest:
                defect[cov][mask] = tuple([0] * n)
                continue
            proj = FunctorModule(cat, cov, rest)
            # K1 = ideal component: maps factoring through add(E)
            k1 = factoring_ideal_components(cat, proj, e_set)
            # projective cover of K1
            tvec = top_vector(proj, k1)
            cover_summands: list[int] = []
            for z in range(n):
                cover_summands.extend([z] * tvec[z])
            if not cover_summands:
                if module_dim(k1):
                    raise AssertionError("nonzero module with zero top")
                defect[cov][mask] = tuple([0] * n)
                continue
            # choose top lifts: basis vectors of k1[z] independent mod rad
            lifts = projective_cover_lifts(proj, k1)
            if len(lifts) != len(cover_summands):
                raise AssertionError("top lift count mismatch")
            cover = FunctorModule(cat, cov, [z for z, _ in lifts])
            # cover map dimension bookkeeping: kernel dim = dim P1 - dim K1
            dim_p1 = sum(cover.amb_dim)
            dim_k1 = module_dim(k1)
            dim_k2 = dim_p1 - dim_k1
            # defect vector: solve  dim_k2 = sum m_x * dim P_x  via top of
            # the kernel; compute kernel explicitly
            m_vec = [0] * n
            if dim_k2:
                # build kernel components: vectors w in cover ambient with
                # sum_i w_i . (lift_i action) = 0, componentwise per y
                ker_comp: dict[int, list[int]] = {}
                for y in range(n):
                    rows = []
                    # map: cover ambient at y -> k1 ambient at y (inside
                    # proj ambient)
                    for ci, (z, v) in enumerate(lifts):
                        off, d = cover.block[y][ci]
                        basis = (
                            cat.hom_basis(z, y)
                            if cov
                            else cat.hom_basis(y, z)
                        )
                        for bi in range(d):
                            act = proj.action_matrix(
                                z, y, basis[bi]
                            )
                            rows.append((off + bi, vec_apply(v, act)))
                    width = cover.amb_dim[y]
                    mat_rows = [0] * width
                    for pos, img in rows:
                        mat_rows[pos] = img
                    ker_comp[y] = kernel_basis(mat_rows, proj.amb_dim[y])
                if module_dim(ker_comp) != dim_k2:
                    raise AssertionError("kernel dimension mismatch")
                ktop = top_vector(cover, ker_comp)
                m_vec = ktop
                # certify projectivity of Omega^2 by dimension count
                expected = sum(
                    m_vec[x] * proj_dims[cov][x] for x in range(n)
                )
                if expected != dim_k2:
                    raise AssertionError(
                        f"Omega^2 not projective-by-dimension: {name} "
                        f"mask={mask} cov={cov} top={m_vec} dim={dim_k2}"
                    )
            defect[cov][mask] = tuple(m_vec)

    # match handedness with closure families
    def zero_set(cov: bool) -> set[frozenset[int]]:
        return {
            frozenset(x for x in range(n) if (mask >> x) & 1)
            for mask, vec in defect[cov].items()
            if not any(vec)
        }

    zc, zn = zero_set(True), zero_set(False)
    handedness = {
        "covariant_matches": (
            "quotient" if zc == fam_q else "submodule" if zc == fam_s else "NONE"
        ),
        "contravariant_matches": (
            "quotient" if zn == fam_q else "submodule" if zn == fam_s else "NONE"
        ),
    }
    atlas = {
        str(mask): {
            "cov": list(defect[True][mask]),
            "contra": list(defect[False][mask]),
        }
        for mask in range(1 << n)
        if any(defect[True][mask]) or any(defect[False][mask])
    }
    total_defect_cov = Counter()
    total_defect_contra = Counter()
    for mask in range(1 << n):
        size = bin(mask).count("1")
        total_defect_cov[(size, sum(defect[True][mask]))] += 1
        total_defect_contra[(size, sum(defect[False][mask]))] += 1
    return {
        "n": n,
        "handedness": handedness,
        "lq_size": len(fam_q),
        "ls_size": len(fam_s),
        "defect_distribution_cov": sorted(
            (k[0], k[1], v) for k, v in total_defect_cov.items()
        ),
        "defect_distribution_contra": sorted(
            (k[0], k[1], v) for k, v in total_defect_contra.items()
        ),
        "defect_distribution_equal": (
            total_defect_cov == total_defect_contra
        ),
        "atlas": atlas,
    }


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        results[name] = analyze_case(name)
        r = results[name]
        print(
            f"{name}: n={r['n']} handedness={r['handedness']} "
            f"defect-dist-equal={r['defect_distribution_equal']}"
        )
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/auslander_coordinate_two_kernel_probe.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Auslander-coordinate second-syzygy defect atlas",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "For every subset E of ind(mod A), the coordinate quotient B_E of "
        "the Auslander category has a second syzygy on each side; its "
        "vanishing is the closure dictionary and its top multiplicities "
        "are the canonical defect vector.  The handedness column records "
        "which module variance detects which closure side on each control; "
        "the distribution column reports whether the (|E|, total defect) "
        "bivariate distributions agree between the two sides.",
        "",
        "| case | n | covariant side | contravariant side | "
        "(size, defect) distributions equal |",
        "|---|---:|---|---|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        lines.append(
            f"| {name} | {r['n']} | "
            f"{r['handedness']['covariant_matches']} | "
            f"{r['handedness']['contravariant_matches']} | "
            f"{r['defect_distribution_equal']} |"
        )
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

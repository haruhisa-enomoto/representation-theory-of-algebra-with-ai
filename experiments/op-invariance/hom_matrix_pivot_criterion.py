"""Exhaustive test of the Hom-matrix principal-pivot closure criterion.

Tests the numerical characterization proposed in
`threads/op-invariance/notes/2026-0716-113300-chatgpt-independent-new-response.md`:
with `H` the Hom-dimension matrix `h_ij = dim Hom(X_i, X_j)` of
`ind(mod A)`, a subset `E` is conjecturally

    quotient-closed   iff  det H_EE = +-1,  H_EE^-1 H_EEc >= 0,
                           and the Schur complement H/H_EE >= 0;
    submodule-closed  iff  det H_EE = +-1,  H_EcE H_EE^-1 >= 0,
                           and the same Schur complement >= 0,

entrywise.  The forward implications are Theorems 1-2 of the source note;
this experiment tests the CONVERSE by comparing, for every subset of every
control, the numerical family against the actual closure families computed
by the direct-sum-safe trace/joint-kernel oracles.  For the two large
controls only the forward inclusion is checked on the closed families.

Run at repository root:

    uv run python experiments/op-invariance/hom_matrix_pivot_criterion.py
"""
from __future__ import annotations

from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402

OUT_JSON = ROOT / "data/op-invariance/hom_matrix_pivot_criterion.json"
OUT_MD = ROOT / "results/op-invariance/hom_matrix_pivot_criterion.md"
COMMAND = (
    "uv run python experiments/op-invariance/hom_matrix_pivot_criterion.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based QPA indecomposable indices; "
    "H[i][j] = dim_GF(2) Hom(X_i, X_j) from the QPA hom bases; exact "
    "rational linear algebra; closure families from the direct-sum-safe "
    "trace/joint-kernel oracles; exhaustive over all 2^n subsets for "
    "n <= EXHAUSTIVE_MAX, forward-inclusion-only otherwise; scope is "
    "exactly the listed fixed algebras over GF(2)"
)

EXHAUSTIVE_MAX = 14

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
    "C3_nakayama_rad2": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3"), ("c", "3", "1")],
        "mono": [["a", "b"], ["b", "c"], ["c", "a"]],
        "bi": [],
    },
    "C3_nakayama_rad3": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3"), ("c", "3", "1")],
        "mono": [["a", "b", "c"], ["b", "c", "a"], ["c", "a", "b"]],
        "bi": [],
    },
}

CASE_NAMES = [
    "A2_linear",
    "A3_linear",
    "A3_zigzag",
    "kx2_selfinj",
    "C3_nakayama_rad2",
    "C3_nakayama_rad3",
    "nak_A4_rad2",
    "res7_k2",
    "lollipop_r3",
    "loop_two_exits",
    "string_cycle_beta_delta",
    "bowtie",
    "comm_square",
    "D4_hereditary",
    "crossing",
    "star_tail",
    "Auslander_kx3",
    "D5_hereditary",
]


def get_case(name: str) -> dict:
    return EXTRA_CASES.get(name) or FL1_CASES[name]


def solve_exact(a: list[list[int]], rhs: list[list[Fraction]]):
    """Solve a * x = rhs exactly; return (det_sign_unimodular, x) where
    x is None when a is singular; det checked for unimodularity."""
    k = len(a)
    m = [[Fraction(v) for v in row] + list(rrow) for row, rrow in zip(a, rhs)]
    det = Fraction(1)
    for col in range(k):
        piv = None
        for r in range(col, k):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None, None
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        det *= m[col][col]
        inv = Fraction(1) / m[col][col]
        m[col] = [v * inv for v in m[col]]
        for r in range(k):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [v - f * w for v, w in zip(m[r], m[col])]
    x = [row[k:] for row in m]
    return det, x


def numerical_families(h: list[list[int]], n: int, masks) -> tuple[set, set]:
    q_num: set[int] = set()
    s_num: set[int] = set()
    for mask in masks:
        e = [i for i in range(n) if (mask >> i) & 1]
        c = [i for i in range(n) if not (mask >> i) & 1]
        if not e:
            # empty E: conditions reduce to H >= 0, always true
            q_num.add(mask)
            s_num.add(mask)
            continue
        a = [[h[i][j] for j in e] for i in e]
        b = [[Fraction(h[i][j]) for j in c] for i in e]
        ct = [[Fraction(h[i][j]) for j in e] for i in c]
        det, u = solve_exact(a, b)
        if det is None or abs(det) != 1:
            continue
        # V^T = C A^-1  computed via  A^T y = C^T
        at = [[a[j][i] for j in range(len(e))] for i in range(len(e))]
        ctt = [[ct[r][i] for r in range(len(c))] for i in range(len(e))]
        _, vt = solve_exact(at, ctt)
        # Schur complement S = D - C A^-1 B = D - (CA^-1) B
        ca_inv = [
            [vt[i][r] for i in range(len(e))] for r in range(len(c))
        ]
        schur_ok = True
        for r, zr in enumerate(c):
            for s_i, zs in enumerate(c):
                val = Fraction(h[zr][zs]) - sum(
                    ca_inv[r][i] * b[i][s_i] for i in range(len(e))
                )
                if val < 0:
                    schur_ok = False
                    break
            if not schur_ok:
                break
        if not schur_ok:
            continue
        if all(u[i][j] >= 0 for i in range(len(e)) for j in range(len(c))):
            q_num.add(mask)
        if all(
            ca_inv[r][i] >= 0
            for r in range(len(c))
            for i in range(len(e))
        ):
            s_num.add(mask)
    return q_num, s_num


def analyze_case(name: str) -> dict:
    config = get_case(name)
    status, output = run_gap_program(oracle_program(config), 600)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-2000:]))
    parsed = parse_oracle(output)
    n = len(parsed["dimensions"])
    images = parsed["images"]
    dims = parsed["dimensions"]
    h = [[0] * n for _ in range(n)]
    for (x, y), rows in images.items():
        h[x][y] = len(rows) // dims[x]
    for x in range(n):
        if h[x][x] == 0:
            raise AssertionError("missing identity hom")
    lq, ls = closure_families(n, dims, images)
    fam_q = {sum(1 << i for i in cset) for cset in lq}
    fam_s = {sum(1 << i for i in cset) for cset in ls}
    exhaustive = n <= EXHAUSTIVE_MAX
    masks = range(1 << n) if exhaustive else sorted(fam_q | fam_s)
    q_num, s_num = numerical_families(h, n, masks)
    if exhaustive:
        record = {
            "n": n,
            "mode": "exhaustive",
            "q_match": q_num == fam_q,
            "s_match": s_num == fam_s,
            "q_num_minus_LQ": sorted(
                [i for i in range(n) if (m >> i) & 1]
                for m in (q_num - fam_q)
            ),
            "LQ_minus_q_num": sorted(
                [i for i in range(n) if (m >> i) & 1]
                for m in (fam_q - q_num)
            ),
            "s_num_minus_LS": sorted(
                [i for i in range(n) if (m >> i) & 1]
                for m in (s_num - fam_s)
            ),
            "LS_minus_s_num": sorted(
                [i for i in range(n) if (m >> i) & 1]
                for m in (fam_s - s_num)
            ),
        }
    else:
        record = {
            "n": n,
            "mode": "forward-inclusion-only",
            "q_match": fam_q <= q_num,
            "s_match": fam_s <= s_num,
            "LQ_minus_q_num": sorted(
                [i for i in range(n) if (m >> i) & 1]
                for m in (fam_q - q_num)
            ),
            "LS_minus_s_num": sorted(
                [i for i in range(n) if (m >> i) & 1]
                for m in (fam_s - s_num)
            ),
        }
    return record


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        results[name] = analyze_case(name)
        r = results[name]
        print(
            f"{name}: n={r['n']} mode={r['mode']} "
            f"Q-match={r['q_match']} S-match={r['s_match']}"
        )
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/hom_matrix_pivot_criterion.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "exhaustive_max": EXHAUSTIVE_MAX,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Hom-matrix principal-pivot closure criterion",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "| case | n | mode | Q-criterion matches | S-criterion matches |",
        "|---|---:|---|---|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        lines.append(
            f"| {name} | {r['n']} | {r['mode']} | {r['q_match']} | "
            f"{r['s_match']} |"
        )
    lines.append("")
    for name in CASE_NAMES:
        r = results[name]
        for key in (
            "q_num_minus_LQ",
            "LQ_minus_q_num",
            "s_num_minus_LS",
            "LS_minus_s_num",
        ):
            if r.get(key):
                lines.append(f"- {name} {key}: {r[key]}")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

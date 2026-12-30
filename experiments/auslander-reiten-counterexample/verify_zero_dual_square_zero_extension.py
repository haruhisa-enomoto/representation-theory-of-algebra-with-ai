"""Exact QPA check of the weight decomposition of Ext(X, B x| K) for a semisimple base.

Note: threads/auslander-reiten-counterexample/notes/
2026-12-10-103553-one-way-returning-orbits-are-the-self-orthogonal-complexes-of-infinite-grade.md

Statement checked (formula (2.1) of the note in the case B = k^n, which is its
formula (3.2)).  For
Lambda = B x| K with gl.dim B finite, F = K (x)^L_B -[1] and X in D^b(mod B),

    dim Ext^n_Lambda(X, Lambda) = dim Hom_B(X, K[n])
                                  + sum_i dim ker F_i^n + sum_i dim coker F_i^{n-1},

    F_i^n : Hom_B(F^i X, B[n]) -> Hom_B(F^{i+1} X, F B[n]).

For B = k^n, K = the arrow bimodule of a quiver Q, Lambda = kQ/J^2 and X = S_l, every
term is a path count.  With in(j) the number of arrows ending at j, p_n(j) the number
of paths of length n from l to j, p_n = sum_j p_n(j), s_n the number of those paths that
end at a sink and q_n = sum_j p_n(j) in(j):

    dim Ext^0(S_l, Lambda) = in(l) + s_0,
    dim Ext^n(S_l, Lambda) = s_n + q_n - p_{n-1} + s_{n-1}      (n >= 1).

The formula was derived before the first run.  The script compares it with the engine
for every simple module, in degrees 0..MAX_DEG, on two complete strata:

  two_vertices:   all quivers on 2 vertices with 0, 1 or 2 arrows i -> j for each
                  ordered pair (i, j), loops included: 3^4 = 81 quivers;
  three_vertices: all quivers on 3 vertices with 0 or 1 arrow i -> j for each ordered
                  pair (i, j), loops included: 2^9 = 512 quivers.

No symmetry reduction is used.  It also records, for each stratum, the largest degree
in which a simple module has its first nonzero Ext group into Lambda; the note proves
that this degree is at most the number of vertices minus one (Corollary 4(1)).

Conventions: QPA right modules encode the note's left modules and a path product is
written in traversal order, so the projective cover of S_l is spanned by the paths
that start at l.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import importlib.metadata
import itertools
import json
from pathlib import Path
import platform
import sys

import qpa

FIELD = qpa.Field.rational()
MAX_DEG = 5


def build(nv: int, mult):
    verts = [f"v{i}" for i in range(nv)]
    arrows = [
        (f"v{i}", f"v{j}", f"a{i}{j}{c}")
        for i in range(nv)
        for j in range(nv)
        for c in range(mult[i][j])
    ]
    pa = qpa.PathAlgebra(FIELD, qpa.Quiver(verts, arrows))
    gen = {n: pa.generator(n) for _, _, n in arrows}
    rels = [gen[a] * gen[b] for (_, t, a) in arrows for (s, _, b) in arrows if t == s]
    return pa.quotient(rels)


def predicted(nv: int, mult, l: int) -> list[int]:
    indeg = [sum(mult[i][j] for i in range(nv)) for j in range(nv)]
    sink = [sum(mult[j]) == 0 for j in range(nv)]
    p = [1 if j == l else 0 for j in range(nv)]
    out = []
    prev_p = prev_s = 0
    for n in range(MAX_DEG + 1):
        s = sum(p[j] for j in range(nv) if sink[j])
        q = sum(p[j] * indeg[j] for j in range(nv))
        out.append(indeg[l] + s if n == 0 else s + q - prev_p + prev_s)
        prev_p, prev_s = sum(p), s
        p = [sum(p[i] * mult[i][j] for i in range(nv)) for j in range(nv)]
    return out


def computed(alg, l: int) -> list[int]:
    reg = qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())
    simple = alg.simple_modules()[l]
    dims = [simple.hom_dimension_to(reg)]
    cur = simple
    for d in range(1, MAX_DEG + 1):
        if d > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(reg))
    return dims


def run_stratum(nv: int, max_mult: int):
    quivers = simples = 0
    mismatches = []
    worst_first = -1
    no_nonzero = []
    digest = hashlib.sha256()
    for flat in itertools.product(range(max_mult + 1), repeat=nv * nv):
        mult = [list(flat[i * nv : (i + 1) * nv]) for i in range(nv)]
        alg = build(nv, mult)
        quivers += 1
        for l in range(nv):
            simples += 1
            got = computed(alg, l)
            want = predicted(nv, mult, l)
            digest.update(json.dumps([mult, l, got]).encode())
            if got != want:
                mismatches.append({"mult": mult, "vertex": l, "computed": got, "predicted": want})
            first = next((n for n, d in enumerate(got) if d), None)
            if first is None:
                no_nonzero.append({"mult": mult, "vertex": l})
            else:
                worst_first = max(worst_first, first)
    return {
        "vertices": nv,
        "max_multiplicity": max_mult,
        "quivers": quivers,
        "simple_modules": simples,
        "degrees": [0, MAX_DEG],
        "mismatches": mismatches,
        "largest_first_nonzero_degree": worst_first,
        "simples_with_no_nonzero_ext_up_to_max_degree": no_nonzero,
        "sha256_of_computed_table": digest.hexdigest(),
    }


def main() -> None:
    # Convention anchor, computed by hand in the note: the quiver v0 -> v1.
    a2 = build(2, [[0, 1], [0, 0]])
    anchor = [computed(a2, 0), computed(a2, 1)]
    anchor_expected = [[0, 1, 0, 0, 0, 0], [2, 0, 0, 0, 0, 0]]
    results = {
        "two_vertices": run_stratum(2, 2),
        "three_vertices": run_stratum(3, 1),
    }
    ok = anchor == anchor_expected and all(
        not r["mismatches"]
        and not r["simples_with_no_nonzero_ext_up_to_max_degree"]
        and r["largest_first_nonzero_degree"] <= r["vertices"] - 1
        for r in results.values()
    )
    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "qpa_rust_version": importlib.metadata.version("qpa-rust"),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "field": "Q",
        "anchor_A2": {"computed": anchor, "expected": anchor_expected},
        "results": results,
        "all_predictions_confirmed": ok,
    }
    out_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "auslander-reiten-counterexample"
        / "zero-dual-square-zero-extension.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2) + "\n"
    out_path.write_text(text, encoding="utf-8")
    print("anchor_A2", anchor)
    for name, r in results.items():
        print(
            name,
            json.dumps({k: v for k, v in r.items() if k != "mismatches"}),
            "mismatches",
            len(r["mismatches"]),
        )
    print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest(), len(text))
    if not ok:
        raise SystemExit("prediction mismatch")


if __name__ == "__main__":
    main()

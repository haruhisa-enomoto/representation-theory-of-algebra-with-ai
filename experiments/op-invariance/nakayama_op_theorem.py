"""Control for the Nakayama case of OP (claim 135).

The theorem.  Let `A` be a Nakayama algebra, linear `kA_n/I` or cyclic
`kZ_n/I`, over an arbitrary field.  Write `c_i = length P_i` for the Kupisch
series and `d_s = length I_s` for the co-Kupisch series.  Then

    R_Q(A;q) = prod_(i in Q_0) (1 + q + ... + q^{c_i}),
    R_S(A;q) = prod_(s in Q_0) (1 + q + ... + q^{d_s}),

and the multisets `{c_i}` and `{d_s}` coincide, so OP holds.

The three steps the script exercises, in order:

1. `|ind A| = sum_i c_i`, since `ind A = {M(i,l) : 1 <= l <= c_i}` with
   `M(i,l) = P_i / rad^l P_i`.
2. **Collective generation collapses to single generation.**  Every
   indecomposable is uniserial, hence has simple top, so a surjection from a
   direct sum already restricts to a surjection from one summand.  The
   computational witness is that every *minimal* Horn premise computed by
   `subcat.qpa_horn` is a singleton -- for the quotient side and, dually
   (simple socle), for the submodule side.  This is the step that fails for a
   general algebra: peak `A_3` has `M[1,2] + M[2,3] ->> M[1,3]` with `M[1,3]` a
   quotient of neither summand.
3. The Fac-order on `ind A` is then a disjoint union of chains, one of length
   `c_i` per vertex, so its down-sets are the height tuples `0 <= h_i <= c_i`;
   dually for Sub with `d_s`.  The two multisets agree because for every `l`

       #{i : c_i >= l} = #{X in ind A : length X = l} = #{s : d_s >= l}.

Engine: the Rust QPA port via `subcat.qpa_lattice` (indecomposables by knitting
the AR quiver) and `subcat.qpa_horn` (minimal Horn premises, then the Rust
`delete-layer-par` profiler).  `R_Q` and `R_S` are therefore computed with no
reference to the formula under test.

Usage:
    bash tools/uv-run python experiments/op-invariance/nakayama_op_theorem.py
"""
from __future__ import annotations

import argparse
import itertools
import json
import time
from pathlib import Path

import qpa

from subcat.qpa_horn import fac_horn_rules, profiles, sub_horn_rules
from subcat.qpa_lattice import Closure, enumerate_ind_by_knitting

REPO = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------------- algebras

def cyclic_nakayama(kupisch, p):
    """`kZ_n / (the path of length c_i starting at i)`."""
    n = len(kupisch)
    vertices = [f"v{i}" for i in range(n)]
    arrows = [(f"v{i}", f"v{(i + 1) % n}", f"a{i}") for i in range(n)]
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(p), qpa.Quiver(vertices, arrows))
    relations = []
    for i, c in enumerate(kupisch):
        element = path_algebra.generator(f"a{i}")
        for step in range(1, c):
            element = element * path_algebra.generator(f"a{(i + step) % n}")
        relations.append(element)
    return path_algebra.quotient(relations)


def linear_nakayama(kupisch, p):
    """`kA_n / (the path of length c_i starting at i)`, linear orientation."""
    n = len(kupisch)
    vertices = [f"v{i}" for i in range(n)]
    arrows = [(f"v{i}", f"v{i + 1}", f"a{i}") for i in range(n - 1)]
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(p), qpa.Quiver(vertices, arrows))
    relations = []
    for i, c in enumerate(kupisch):
        if i + c > n - 1:                  # the path already runs off the end
            continue
        element = path_algebra.generator(f"a{i}")
        for step in range(1, c):
            element = element * path_algebra.generator(f"a{i + step}")
        relations.append(element)
    if relations:
        return path_algebra.quotient(relations)
    # No relation of length >= 2 is needed: the algebra is `kA_n` itself.
    return qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(p), qpa.Quiver(vertices, arrows), n)


def admissible_cyclic(n, max_c):
    """`c_i >= 2` (every arrow survives) and `c_(i+1) >= c_i - 1`."""
    for series in itertools.product(range(2, max_c + 1), repeat=n):
        if all(series[(i + 1) % n] >= series[i] - 1 for i in range(n)):
            yield series


def admissible_linear(n):
    """`2 <= c_i <= n - i` for `i < n-1`, `c_(n-1) = 1`, `c_(i+1) >= c_i - 1`.

    `c_i >= 2` for a vertex with an outgoing arrow is forced: a relation of
    length one would kill that arrow, which is not an admissible ideal -- the
    algebra would be the one on a smaller quiver instead.
    """
    if n == 1:
        return
    ranges = [range(2, n - i + 1) for i in range(n - 1)] + [range(1, 2)]
    for series in itertools.product(*ranges):
        if all(series[i + 1] >= series[i] - 1 for i in range(n - 1)):
            yield series


# ------------------------------------------------------------------ evaluation

def q_integer_product(exponents) -> list[int]:
    """`prod_b (1 + q + ... + q^b)`, as a coefficient list."""
    out = [1]
    for b in exponents:
        new = [0] * (len(out) + b)
        for i, x in enumerate(out):
            for j in range(b + 1):
                new[i + j] += x
        out = new
    return out


def evaluate(name, algebra, kupisch, p, max_ind):
    inds, complete = enumerate_ind_by_knitting(algebra)
    if not complete:
        return {"algebra": name, "skip": "enumeration did not close"}
    if len(inds) > max_ind:
        return {"algebra": name, "skip": f"{len(inds)} indecomposables"}

    projective_lengths = sorted(p_.dimension for p_
                                in algebra.indecomposable_projectives())
    injective_lengths = sorted(i.dimension for i
                               in algebra.indecomposable_injectives())
    closure = Closure(inds, p)
    rq, rs = profiles(closure)
    lengths = [m.dimension for m in inds]
    distribution = [sum(1 for d in lengths if d == k)
                    for k in range(1, max(lengths) + 1)]
    return {
        "algebra": name,
        "kupisch": list(kupisch),
        "vertices": len(kupisch),
        "ind": len(inds),
        "projective_lengths": projective_lengths,
        "injective_lengths": injective_lengths,
        "length_distribution": distribution,
        # step 1
        "ind_equals_sum_of_kupisch": len(inds) == sum(projective_lengths),
        # step 2 -- the collapse of collective generation
        "fac_premises_all_singletons": all(
            premise.bit_count() == 1 for premises in fac_horn_rules(closure)
            for premise in premises),
        "sub_premises_all_singletons": all(
            premise.bit_count() == 1 for premises in sub_horn_rules(closure)
            for premise in premises),
        # step 3 -- the two product formulas and the multiset identity
        "R_Q": rq,
        "R_S": rs,
        "R_Q_matches_kupisch_product": rq == q_integer_product(projective_lengths),
        "R_S_matches_cokupisch_product": rs == q_integer_product(injective_lengths),
        "multisets_agree": projective_lengths == injective_lengths,
        "kupisch_is_conjugate_of_length_distribution": projective_lengths == sorted(
            sum(1 for d in distribution if d >= i)
            for i in range(1, max(distribution) + 1)),
        "op_holds": rq == rs,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=3)
    parser.add_argument("--max-ind", type=int, default=22)
    parser.add_argument("--out",
                        default="data/op-invariance/nakayama_op_theorem.json")
    args = parser.parse_args()

    started = time.time()
    records = []
    families = ([(f"cyclic {s}", cyclic_nakayama, s)
                 for n, max_c in ((2, 6), (3, 5), (4, 4), (5, 3))
                 for s in admissible_cyclic(n, max_c)]
                + [(f"linear {s}", linear_nakayama, s)
                   for n in (2, 3, 4, 5) for s in admissible_linear(n)])
    seen = set()
    for name, build, series in families:
        if (build.__name__, series) in seen:
            continue
        seen.add((build.__name__, series))
        algebra = build(series, args.p)
        if algebra is None:
            continue
        record = evaluate(name, algebra, series, args.p, args.max_ind)
        print(json.dumps(record), flush=True)
        records.append(record)

    live = [r for r in records if "skip" not in r]
    checks = ["ind_equals_sum_of_kupisch", "fac_premises_all_singletons",
              "sub_premises_all_singletons", "R_Q_matches_kupisch_product",
              "R_S_matches_cokupisch_product", "multisets_agree",
              "kupisch_is_conjugate_of_length_distribution", "op_holds"]
    payload = {
        "script": "experiments/op-invariance/nakayama_op_theorem.py",
        "claim": "op-invariance:135",
        "engine": ("Rust QPA port via subcat.qpa_lattice (AR-quiver knitting) "
                   "and subcat.qpa_horn (minimal Horn premises + "
                   "lib/rust/op_profile delete-layer-par)"),
        "field": f"GF({args.p})",
        "algebras": len(live),
        "skipped": len(records) - len(live),
        "cyclic": sum(1 for r in live if r["algebra"].startswith("cyclic")),
        "linear": sum(1 for r in live if r["algebra"].startswith("linear")),
        "max_ind": max((r["ind"] for r in live), default=0),
        "checks": {name: all(r[name] for r in live) for name in checks},
        "failures": [r["algebra"] for r in live
                     if not all(r[name] for name in checks)],
        "seconds": round(time.time() - started, 2),
        "results": records,
    }
    out = REPO / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "results"},
                     indent=2))


if __name__ == "__main__":
    main()

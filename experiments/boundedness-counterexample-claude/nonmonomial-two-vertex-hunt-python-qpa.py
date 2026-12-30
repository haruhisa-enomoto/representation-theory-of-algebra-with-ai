#!/usr/bin/env python3
"""Hunt self-orthogonal pairs over non-monomial two-vertex algebras.

Claim 12 closed the monomial (string) two-vertex stratum: over deep string
algebras every all-degree self-orthogonal string module is projective or
injective.  This experiment deforms the same quiver non-monomially to test
whether that law is a monomial artifact.  Quiver: `a: v1 -> v1` (loop),
`c: v1 -> v2`, `d: v2 -> v1`; paths compose left to right, so `cd` and
`a^2` are parallel loops at v1 and `dc` is a loop at v2.  Relation
families mix a binomial deformation `a^2 - lambda * cd` with monomial
kills; only finite-dimensional quotients are kept.

By claim 8/11 discipline: hosts qualify when some indecomposable
projective is injective (then a certified self-orthogonal pair of
non-projective non-injective modules is a witness at rank 2+1... the
quiver has 2 vertices, so rank 2: with one proj-inj a SINGLE certified
non-proj-non-inj module plus the proj-inj... no -- rank 2, k proj-inj:
need clique of 3-k.  k=1 => pair suffices; k=0 => triple).  All modules
are enumerated by the engine (not strings), so non-string modules of the
deformed algebras are covered.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def build_algebra(prime: int, relation_words: list[str], binomials):
    """Quotient of the loop-plus-cycle path algebra.

    relation_words: monomial relations as letter words (left-to-right).
    binomials: list of (word1, word2) meaning word1 - word2.
    """
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v1", "a"), ("v1", "v2", "c"), ("v2", "v1", "d")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    gens = {n: parent.generator(n) for n in "acd"}

    def word(w):
        el = gens[w[0]]
        for ch in w[1:]:
            el = el * gens[ch]
        return el

    rels = [word(w) for w in relation_words]
    for w1, w2 in binomials:
        rels.append(word(w1) - word(w2))
    return parent.quotient(rels)


CATALOG = {
    # binomial a^2 = cd with deadening of the v2 loop and depth cut
    "comm-dc-a3": (["dc", "aaa", "aac"], [("aa", "cd")]),
    "comm-dc-deep": (["dc", "aaaa", "aaac", "daaa"], [("aa", "cd")]),
    "comm-dcd-a4": (["dcd", "aaaa", "aaac"], [("aa", "cd")]),
    # binomial with surviving v2 loop power
    "comm-dc2": (["dcdc", "aaa", "aac", "daa"], [("aa", "cd")]),
    # skew deformation: cd = ada-type (needs length-3) -- use a^3 = cd
    "cube-dc": (["dc", "aaaa", "aac", "daa"], [("aaa", "cd")]),
    "cube-dcd": (["dcd", "aaaa", "aac"], [("aaa", "cd")]),
    # da = ac-transport binomial (v2->v1 vs impossible; use dad = aXX? skip)
    # mixed: a^2 = cd and (cd)^2 = 0 automatically via a^4
    "comm-open": (["dc", "aaaa"], [("aa", "cd")]),
    "comm-open-deep": (["dc", "aaaaa"], [("aa", "cd")]),
    # binomial on the v2 side: dc = d a c (longer loop at v2)
    "v2-transport": (["aa", "dcdc"], [("dc", "dac")]),
    "v2-transport-deep": (["aaa", "dcdc"], [("dc", "dac")]),
    # double binomial
    "double": (["aaaa", "dcdc"], [("aa", "cd"), ("dc", "dac")]),
}


def run_algebra(name, spec, args):
    started = time.perf_counter()
    words, binoms = spec
    try:
        quotient = build_algebra(args.prime, words, binoms)
        dim = int(quotient.dimension())
    except Exception as exc:
        return {"algebra": name, "status": f"build failed: {exc}"}
    if dim > args.algebra_cap:
        return {"algebra": name, "status": f"dim {dim} over cap"}
    projs = quotient.indecomposable_projectives()
    proj_inj = sum(1 for p in projs if p.is_injective)
    rank = len(projs)
    if proj_inj == rank:
        return {"algebra": name, "dimension": dim,
                "status": "self-injective, TC2-protected"}
    need = rank + 1 - proj_inj
    try:
        mods = qpa.QuiverAlgebra.from_quotient_algebra(
            quotient).all_indec_modules_of_length_at_most(args.module_dim)
    except Exception as exc:
        return {"algebra": name, "dimension": dim,
                "status": f"enumeration failed: {exc}"}
    pool = []
    for m in mods:
        if m.is_projective or m.is_injective:
            continue
        if m.ext1(m).dimension:
            continue
        pool.append(m)
    certified = []
    exotic = []
    for m in pool:
        closure = self_orthogonal_closure(m, args.type_bound, args.closure_cap)
        if closure.status == "certified":
            certified.append((m, closure))
            endo = m.endomorphism_algebra()
            deg = endo.dimension - len(endo.radical_basis_matrices)
            if deg >= 2:
                exotic.append({"dv": list(m.dimension_vector), "residue": deg})
                print(f"   CERTIFIED EXOTIC residue={deg} "
                      f"dv={list(m.dimension_vector)}"
                      f"  *** CLAIM-6 TENSOR-SPLITTING WITNESS CANDIDATE ***",
                      flush=True)
    pairs = []
    for (ma, ca), (mb, cb) in itertools.combinations(certified, 2):
        if ma.isomorphic_to(mb):
            continue
        if mutually_orthogonal(ma, ca, mb, cb):
            pairs.append([list(ma.dimension_vector), list(mb.dimension_vector)])
    return {
        "algebra": name,
        "dimension": dim,
        "status": "ok",
        "rank": rank,
        "proj_inj": proj_inj,
        "clique_needed": need,
        "modules": len(mods),
        "ext1_rigid_nonprojinj": len(pool),
        "certified": [list(m.dimension_vector) for m, _ in certified],
        "certified_exotic": exotic,
        "witness_pairs": pairs,
        "seconds": round(time.perf_counter() - started, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--module-dim", type=int, default=8)
    parser.add_argument("--algebra-cap", type=int, default=40)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--only", type=str, default="")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    catalog = dict(CATALOG)
    if args.only:
        wanted = set(args.only.split(","))
        catalog = {k: v for k, v in catalog.items() if k in wanted}
    for name, spec in catalog.items():
        result = run_algebra(name, spec, args)
        results.append(result)
        if result.get("status") != "ok":
            print(f"{name}: {result['status']}", flush=True)
            continue
        flag = " *** WITNESS ***" if (
            result["witness_pairs"]
            and result["clique_needed"] <= 2) else ""
        print(f"{name}: dim {result['dimension']} proj-inj "
              f"{result['proj_inj']}/{result['rank']} "
              f"(need {result['clique_needed']}) modules {result['modules']} "
              f"rigid {result['ext1_rigid_nonprojinj']} certified "
              f"{result['certified']} pairs {result['witness_pairs']}{flag} "
              f"[{result['seconds']}s]", flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "prime": args.prime,
             "module_side": "right", "results": results},
            indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

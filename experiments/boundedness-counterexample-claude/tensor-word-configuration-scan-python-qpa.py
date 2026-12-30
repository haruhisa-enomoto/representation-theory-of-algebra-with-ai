#!/usr/bin/env python3
"""Scan hosts for tensor-word families beating rank^t (codex claim 20).

The sibling thread's claim 20 (exact tensor-word criterion) states: for
elementary (End-residue k) self-orthogonal modules M_1..M_m over a split
algebra A, and tensor words of length t over A^(tensor t), the word
M_u has no positive Ext to M_v iff some coordinate pair (u_j, v_j) is
STRONG (all-degree Ext-vanishing AND Hom-vanishing) or every coordinate
is POSITIVE (all-degree Ext-vanishing).  A pairwise-admissible family of
distinct words larger than rank^t is a boundedness counterexample.

Claim 18 only ever tested the weaker sequence criterion (claim 17).
This scanner computes the full directed positive/strong pair
classification on a measured letter pool (closure-certified, so the
Ext-vanishing claims are all-degree sound), then searches for maximum
word cliques at t = 1, 2, 3.

Letters include projectives and certified injectives: their vanishing
directions are exactly the one-way walls every stratum kept producing.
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
    orthogonal_using_closure,
    self_orthogonal_closure,
)


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return endo.dimension - len(endo.radical_basis_matrices)


# ---------------------------------------------------------------- hosts


def local_two_loop_rad_square():
    """Gamma = GF(2)<x,y>/(x^2,xy,yx,y^2), the codex claim-19 base."""
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v"], [("v", "v", "a"), ("v", "v", "b")])
    parent = qpa.PathAlgebra(field, quiver)
    a, b = parent.generator("a"), parent.generator("b")
    return parent.quotient([a * a, a * b, b * a, b * b])


def gendo_host(base_quotient, extra, cap):
    projs = base_quotient.indecomposable_projectives()
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        list(projs) + list(extra), cap)
    if converted.relations_may_be_incomplete:
        raise RuntimeError("host relations incomplete")
    return converted.algebra.quotient_algebra


def build_codex19(args):
    gamma = local_two_loop_rad_square()
    injs = [i for i in qpa.QuiverAlgebra.from_quotient_algebra(
        gamma).all_indec_modules_of_length_at_most(4) if i.is_injective]
    if not injs:
        raise RuntimeError("injective cogenerator not found")
    return gendo_host(gamma, injs[:1], args.relation_cap)


def build_trivext_k2_m0(args):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v1", "v2"],
                        [("v1", "v2", "x"), ("v1", "v2", "y")])
    parent = qpa.PathAlgebra(field, quiver)
    triv = qpa.QuiverAlgebra.from_path_algebra(parent).trivial_extension()
    q = triv.quotient_algebra
    m0 = next(m for m in triv.all_indec_modules_of_length_at_most(1)
              if not m.is_projective)
    return gendo_host(q, [m0], args.relation_cap)


def build_trivext_k3(generator_kind):
    """Gendo host over T(kK3): generator_kind 'simple' or 'point'."""
    def build(args):
        field = qpa.Field.prime(2)
        quiver = qpa.Quiver(["v1", "v2"],
                            [("v1", "v2", n) for n in ("x", "y", "z")])
        parent = qpa.PathAlgebra(field, quiver)
        triv = qpa.QuiverAlgebra.from_path_algebra(parent).trivial_extension()
        q = triv.quotient_algebra
        cap = 1 if generator_kind == "simple" else 2
        mods = triv.all_indec_modules_of_length_at_most(cap)
        if generator_kind == "simple":
            gen = next(m for m in mods if not m.is_projective)
        else:
            gen = next(m for m in mods
                       if list(m.dimension_vector) == [1, 1]
                       and not m.is_projective)
        return gendo_host(q, [gen], args.relation_cap)
    return build


def build_a2(args):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "a")])
    parent = qpa.PathAlgebra(field, quiver)
    return parent.quotient([])


def build_full_kill(p, q):
    """B(p,q): p arrows v1->v2, q arrows v2->v1, all v1->v2->v1 killed."""
    def build(args):
        field = qpa.Field.prime(2)
        names_pq = [f"a{i}" for i in range(p)]
        names_qp = [f"b{i}" for i in range(q)]
        quiver = qpa.Quiver(
            ["v1", "v2"],
            [("v1", "v2", n) for n in names_pq]
            + [("v2", "v1", n) for n in names_qp],
        )
        parent = qpa.PathAlgebra(field, quiver)
        rels = [parent.generator(a) * parent.generator(b)
                for a in names_pq for b in names_qp]
        return parent.quotient(rels)
    return build


def build_alt_tower(args):
    """Pinned alternating-tower host (note 2026-07-22-150000, section 1).

    Quiver v1 =(a,c)=> v2, b: v2 -> v1.  The two cubic relations pin
    GF(4)-tower slopes to the discrete conjugate pair; bab and bcb cap
    the tower.  Length >= 4 paths die automatically (every one contains
    bab or bcb), so the quotient is 11-dimensional.  No indecomposable
    projective is injective, so a witness needs a clique of 3; exotic
    certified letters are the real quarry here.
    """
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v2", "a"), ("v1", "v2", "c"), ("v2", "v1", "b")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a = parent.generator("a")
    c = parent.generator("c")
    b = parent.generator("b")
    rels = [a * b * a + a * b * c + c * b * c,
            a * b * a + c * b * a + c * b * c,
            b * a * b, b * c * b]
    return parent.quotient(rels)


def build_pencil_pi(kill_len, pinned):
    """Pencil hosts with a projective-injective (probe 2026-07-22).

    Same quiver as alt-tower.  Binomials `ab + cb` and `ba + bc` merge
    the two composite loops; with the length-`kill_len` kill, P2 becomes
    injective (proj-inj 1 of 2, so one certified exotic non-proj module
    finishes via the 5 > 4 tensor-square count, note 2026-07-21-233053).
    `pinned` adds the slope-pinning cubic `aba + abc + cbc`.
    """
    def build(args):
        field = qpa.Field.prime(2)
        quiver = qpa.Quiver(
            ["v1", "v2"],
            [("v1", "v2", "a"), ("v1", "v2", "c"), ("v2", "v1", "b")],
        )
        parent = qpa.PathAlgebra(field, quiver)

        def word(letters):
            el = parent.generator(letters[0])
            for ch in letters[1:]:
                el = el * parent.generator(ch)
            return el

        rels = [word("ab") + word("cb"), word("ba") + word("bc")]
        if pinned:
            rels.append(word("aba") + word("abc") + word("cbc"))
        kill = []

        def rec(prefix, vertex):
            if len(prefix) == kill_len:
                kill.append(prefix)
                return
            if vertex == "v1":
                rec(prefix + ["a"], "v2")
                rec(prefix + ["c"], "v2")
            else:
                rec(prefix + ["b"], "v1")

        for start in ("v1", "v2"):
            rec([], start)
        rels.extend(word(w) for w in kill)
        return parent.quotient(rels)
    return build


HOSTS = {
    "codex19": build_codex19,
    "trivext-K2-M0": build_trivext_k2_m0,
    "trivext-K3-simple": build_trivext_k3("simple"),
    "trivext-K3-point": build_trivext_k3("point"),
    "a2-sanity": build_a2,
    "b21": build_full_kill(2, 1),
    "b22": build_full_kill(2, 2),
    "b32": build_full_kill(3, 2),
    "b21-deep": build_full_kill(2, 1),
    "b31": build_full_kill(3, 1),
    "b41": build_full_kill(4, 1),
    "alt-tower": build_alt_tower,
    "pencil-piC-l4": build_pencil_pi(4, False),
    "pencil-piC-l6": build_pencil_pi(6, False),
    "pencil-piC-pin4": build_pencil_pi(4, True),
}

FULL_POOL_DIM = {"b21": 7, "b22": 6, "b32": 5,
                 "b21-deep": 9, "b31": 5, "b41": 5,
                 "alt-tower": 8,
                 "pencil-piC-l4": 8, "pencil-piC-l6": 6,
                 "pencil-piC-pin4": 8}


# ------------------------------------------------------------- letters


def full_letter_pool(QA, dim_cap, args):
    """Complete enumerated pool: every certified elementary indecomposable.

    Certified modules with EXOTIC residue (degree >= 2) are not valid
    claim-20 letters, but by claim 6 a single certified exotic
    non-projective non-injective module over a 2-simple host with an
    indecomposable projective-injective is already a tensor-splitting
    witness (gcd count 5 > 4).  Report them loudly instead of dropping.
    """
    mods = qpa.QuiverAlgebra.from_quotient_algebra(
        QA).all_indec_modules_of_length_at_most(dim_cap)
    certified = {}
    for index, m in enumerate(mods):
        closure = self_orthogonal_closure(m, args.type_bound, args.closure_cap)
        if closure.status != "certified":
            continue
        deg = residue_degree(m)
        if deg != 1:
            print(f"   CERTIFIED EXOTIC residue={deg} "
                  f"dv={list(m.dimension_vector)} "
                  f"proj={m.is_projective} inj={m.is_injective}"
                  f"  *** CLAIM-6 TENSOR-SPLITTING WITNESS CANDIDATE ***",
                  flush=True)
            continue
        tag = ("P" if m.is_projective else
               "I" if m.is_injective else "M")
        certified[f"{tag}{index}d{m.dimension}"] = (m, closure)
    return certified


def letter_pool(QA, args):
    zoo = {}
    for i, p in enumerate(QA.indecomposable_projectives()):
        zoo[f"P{i+1}"] = p
    simples = QA.simple_modules()
    for i, s in enumerate(simples):
        zoo[f"S{i+1}"] = s
        env = s.injective_envelope().range
        if env is not None and not env.is_zero:
            zoo[f"I{i+1}"] = env
        for sign, step in (("+", "d_tr"), ("-", "tr_d")):
            cur = s
            for j in range(1, args.tau_depth + 1):
                nxt = getattr(cur, step)()
                if nxt is None or nxt.is_zero:
                    break
                cur = nxt
                if cur.dimension <= args.module_cap:
                    zoo[f"tau{sign}{j}(S{i+1})"] = cur
    for i, p in enumerate(QA.indecomposable_projectives()):
        r = p.radical()
        if not r.is_zero and r.dimension <= args.module_cap:
            zoo[f"radP{i+1}"] = r
        c = p.socle_inclusion().cokernel()
        if c is not None and not c.is_zero and c.dimension <= args.module_cap:
            zoo[f"cosocP{i+1}"] = c

    kept, letters = [], {}
    for name, m in zoo.items():
        if m.is_zero or m.dimension > args.module_cap:
            continue
        for summand in ([m] if m.is_indecomposable else m.decompose()):
            if isomorphism_type_index(kept, summand) is not None:
                continue
            kept.append(summand)
            letters[name if m.is_indecomposable else f"{name}#{len(kept)}"] = summand
    # syzygy enrichment of certified letters happens after certification
    certified = {}
    for name, m in letters.items():
        closure = self_orthogonal_closure(m, args.type_bound, args.closure_cap)
        if closure.status != "certified":
            continue
        if residue_degree(m) != 1:
            continue
        certified[name] = (m, closure)
    extra = {}
    for name, (m, _) in list(certified.items()):
        s = m.first_syzygy()
        if s.is_zero or s.dimension > args.module_cap:
            continue
        for summand in ([s] if s.is_indecomposable else s.decompose()):
            if isomorphism_type_index(kept, summand) is not None:
                continue
            kept.append(summand)
            closure = self_orthogonal_closure(
                summand, args.type_bound, args.closure_cap)
            if closure.status == "certified" and residue_degree(summand) == 1:
                extra[f"Omega({name})#{len(extra)}"] = (summand, closure)
    certified.update(extra)
    return certified


# ------------------------------------------------------- pair classify


def classify(certified):
    names = sorted(certified)
    positive = {}
    hom_dim = {}
    for r in names:
        mr, cr = certified[r]
        for s in names:
            ms, _ = certified[s]
            positive[(r, s)] = (True if r == s else
                                orthogonal_using_closure(mr, cr, ms))
            hom_dim[(r, s)] = len(mr.hom_basis_to(ms))
    strong = {k: positive[k] and hom_dim[k] == 0 for k in positive}
    return names, positive, strong, hom_dim


def word_edge(u, v, positive, strong):
    def direction(x, y):
        if any(strong[(a, b)] for a, b in zip(x, y)):
            return True
        return all(positive[(a, b)] for a, b in zip(x, y))
    return direction(u, v) and direction(v, u)


def max_clique(nodes, adjacency, deadline):
    best = []

    order = sorted(nodes, key=lambda n: -len(adjacency[n]))

    def expand(candidates, current):
        nonlocal best
        if time.perf_counter() > deadline:
            return
        if len(current) + len(candidates) <= len(best):
            return
        if not candidates:
            if len(current) > len(best):
                best = list(current)
            return
        pivot = max(candidates, key=lambda n: len(adjacency[n] & candidates))
        for node in list(candidates - adjacency[pivot]):
            expand(candidates & adjacency[node], current + [node])
            candidates = candidates - {node}
            if len(current) + len(candidates) <= len(best):
                return

    expand(set(order), [])
    return best


def scan_host(name, args):
    started = time.perf_counter()
    try:
        QA = HOSTS[name](args)
    except Exception as exc:
        return {"host": name, "status": f"build failed: {exc}"}
    rank = len(QA.simple_modules())
    if name in FULL_POOL_DIM:
        certified = full_letter_pool(QA, FULL_POOL_DIM[name], args)
    else:
        certified = letter_pool(QA, args)
    letters, positive, strong, hom_dim = classify(certified)
    result = {
        "host": name,
        "status": "ok",
        "host_dimension": int(QA.dimension()),
        "rank": rank,
        "letters": {n: list(certified[n][0].dimension_vector)
                    for n in letters},
        "positive": sorted(f"{r}->{s}" for (r, s), v in positive.items()
                           if v and r != s),
        "strong": sorted(f"{r}->{s}" for (r, s), v in strong.items()
                         if v and r != s),
        "hom_dims": {f"{r}->{s}": d for (r, s), d in hom_dim.items()
                     if r != s and d},
        "families": {},
    }
    print(f"{name}: host-dim {result['host_dimension']} rank {rank} "
          f"letters {letters}", flush=True)
    for t in (1, 2, 3):
        n_words_bound = len(letters) ** t
        if n_words_bound > args.word_cap:
            result["families"][str(t)] = {"status": "skipped, too many words"}
            continue
        words = list(itertools.product(letters, repeat=t))
        adjacency = {w: set() for w in words}
        for u, v in itertools.combinations(words, 2):
            if word_edge(u, v, positive, strong):
                adjacency[u].add(v)
                adjacency[v].add(u)
        deadline = time.perf_counter() + args.clique_seconds
        family = max_clique(words, adjacency, deadline)
        target = rank ** t
        found = len(family) > target
        result["families"][str(t)] = {
            "words": len(words),
            "max_family": len(family),
            "target": target,
            "family": ["*".join(w) for w in family],
            "witness": found,
        }
        flag = "  *** TENSOR WITNESS ***" if found else ""
        print(f"   t={t}: {len(words)} words, max family {len(family)} "
              f"(target > {target}){flag}", flush=True)
        if found:
            break
    result["seconds"] = round(time.perf_counter() - started, 2)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hosts", type=str, default="a2-sanity,codex19")
    parser.add_argument("--module-cap", type=int, default=40)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--tau-depth", type=int, default=3)
    parser.add_argument("--relation-cap", type=int, default=12)
    parser.add_argument("--word-cap", type=int, default=2000)
    parser.add_argument("--clique-seconds", type=float, default=120.0)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    for name in args.hosts.split(","):
        if name not in HOSTS:
            print(f"unknown host {name}", flush=True)
            continue
        result = scan_host(name, args)
        results.append(result)
        if result.get("status") != "ok":
            print(f"{name}: {result['status']}", flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "prime": 2,
             "module_side": "right", "results": results},
            indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Middle-size polynomial H_A(q) of pretorsion theories and its value at q = -1.

H_A(q) = sum over pretorsion theories (T,F) of q^{#ind(T cap F)}.

Enumeration uses the tau classification of pretorsion partners
(pretorsion-partner claims 58--59): pretorsion theories with first half T
correspond to classes Z of indecomposables of T with Z = T cap Sub Z and
T cap Sub(tau M_T) contained in Z, where M_T is the sum of the split
projectives of T.  All module computations (AR knitting, traces, rejects,
tau, isomorphism tests) are done by the Python QPA engine (`import qpa`)
through `subcat.qpa_lattice`; this file only assembles closed sets.

The script also decides membership in the reduction class: repeatedly
delete a vertex whose simple module is projective or injective in the
current subcategory, or delete an indecomposable that is projective and
injective in it (quotient by its socle).  An algebra is `reducible` when this
reaches the zero category.  The procedure is applied greedily; it is only
used as a label, and the recorded conjecture concerns the label.

Modes:
  --named        a fixed list of example algebras
  --rad2-stratum all connected radical-square-zero algebras on <= 3 vertices
                 given by simple digraphs with loops allowed, whose separated
                 graph is a disjoint union of ADE Dynkin trees, up to digraph
                 isomorphism.

Coefficients: GF(2).  Right modules; paths composed left to right (QPA).
"""

from __future__ import annotations

import argparse
import itertools
import json
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

import networkx as nx
import qpa

from subcat.qpa_lattice import Closure, enumerate_ind_by_knitting
from subcat.qpa_pipeline_lib import REPO_ROOT

OUT_JSON = REPO_ROOT / "data/pretorsion-partner/pretorsion_middle_parity.json"
OUT_MD = REPO_ROOT / "results/pretorsion-partner/pretorsion_middle_parity.md"


def algebra(vertices, arrows, relations=None, trunc=None, p=2):
    field = qpa.Field.prime(p)
    quiver = qpa.Quiver(vertices, arrows)
    if trunc is not None:
        return qpa.QuotientAlgebra.truncated(field, quiver, trunc)
    path_algebra = qpa.PathAlgebra(field, quiver)
    rels = []
    for relation in relations:
        total = None
        for term in relation:
            mono = path_algebra.generator(term[0])
            for name in term[1:]:
                mono = mono * path_algebra.generator(name)
            total = mono if total is None else total + mono
        rels.append(total)
    return path_algebra.quotient(rels)


class PTData:
    def __init__(self, alg, cap=400, p=2):
        inds, complete = enumerate_ind_by_knitting(alg, cap=cap)
        if not complete:
            raise RuntimeError("AR knitting cap hit")
        self.inds = inds
        self.n = len(inds)
        self.cl = Closure(inds, p)
        cl, n = self.cl, self.n
        self.LQ = self._closed(
            lambda S: frozenset(x for x in range(n) if x in S or (S and cl.in_fac(sorted(S), x))))

        def index_of(module):
            for i, X in enumerate(inds):
                if X.isomorphic_to(module):
                    return i
            raise RuntimeError("tau summand missing from ind A")

        self.tau = []
        for X in inds:
            Y = X.d_tr(1)
            self.tau.append([] if Y.is_zero else [index_of(s) for s in Y.decompose()])

    def _closed(self, clo, start=frozenset(), ground=None):
        ground = range(self.n) if ground is None else ground
        first = clo(start)
        seen = {first}
        stack = [first]
        while stack:
            C = stack.pop()
            for x in ground:
                if x not in C:
                    D = clo(C | {x})
                    if D not in seen:
                        seen.add(D)
                        stack.append(D)
        return seen

    def pairs(self):
        cl, LQ = self.cl, self.LQ
        for T in LQ:
            members = sorted(T)
            split_proj = [x for x in members if (T - {x}) in LQ]
            tau_m = sorted({i for x in split_proj for i in self.tau[x]})
            base = frozenset(y for y in members if tau_m and cl.in_sub(tau_m, y))

            def clo(S, members=members):
                return frozenset(y for y in members if y in S or (S and cl.in_sub(sorted(S), y)))

            for Z in self._closed(clo, base, members):
                yield T, Z

    def H(self):
        counts = Counter(len(Z) for _, Z in self.pairs())
        return [counts[i] for i in range(self.n + 1)]

    def reducible(self):
        inds, n, cl = self.inds, self.n, self.cl
        hom = [[len(inds[i].hom_basis_to(inds[j]) or []) for j in range(n)] for i in range(n)]
        dims = [list(m.dimension_vector) for m in inds]
        nv = len(dims[0])
        simple = {v: next(i for i in range(n) if dims[i] == [int(k == v) for k in range(nv)])
                  for v in range(nv)}
        current, verts, steps = set(range(n)), set(range(nv)), []
        while current:
            moved = False
            for v in sorted(verts):
                s = simple[v]
                others = [x for x in current if x != s]
                inj = all(hom[s][x] == 0 for x in others)
                proj = all(hom[x][s] == 0 for x in others)
                if inj or proj:
                    current = {x for x in current if dims[x][v] == 0}
                    verts.discard(v)
                    steps.append(("P" if proj else "I", v))
                    moved = True
                    break
            if moved:
                continue
            for x in sorted(current):
                rest = sorted(current - {x})
                if rest and (cl.in_fac(rest, x) or cl.in_sub(rest, x)):
                    continue
                current = set(rest)
                steps.append(("PI", x))
                moved = True
                break
            if not moved:
                return False, steps
        return True, steps


def double_a(n):
    arrows = []
    for i in range(1, n):
        arrows += [(str(i), str(i + 1), f"a{i}"), (str(i + 1), str(i), f"b{i}")]
    return [str(i) for i in range(1, n + 1)], arrows


NAMED = {
    "A3_linear": lambda: algebra(["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b")], trunc=3),
    "cyclic_nakayama_332": lambda: algebra(
        ["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b"), ("3", "1", "c")],
        relations=[[["c", "a"]], [["a", "b", "c"]]]),
    "rad2_double_A3": lambda: algebra(*double_a(3), trunc=2),
    "rad2_double_A4": lambda: algebra(*double_a(4), trunc=2),
    "preprojective_A3": lambda: algebra(
        *double_a(3), relations=[[["a1", "b1"]], [["b2", "a2"]], [["b1", "a1"], ["a2", "b2"]]]),
    "rad2_loop_2cycle": lambda: algebra(
        ["1", "2"], [("1", "2", "a"), ("2", "1", "b"), ("1", "1", "x")], trunc=2),
}


def is_dynkin_tree(G):
    if not nx.is_tree(G):
        return False
    deg = dict(G.degree())
    if G.number_of_nodes() <= 1:
        return True
    branch = [v for v in G if deg[v] >= 3]
    if not branch:
        return True
    if len(branch) > 1 or deg[branch[0]] > 3:
        return False
    c = branch[0]
    arms = []
    for nb in G[c]:
        length, prev, cur = 1, c, nb
        while True:
            nxt = [w for w in G[cur] if w != prev]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            length += 1
        arms.append(length)
    p, q, r = sorted(arms)
    return p == 1 and (q == 1 or (q == 2 and r <= 4))


def dynkin_positive_roots(G):
    """Number of positive roots of a Dynkin tree = number of indecomposables of that type."""
    n = G.number_of_nodes()
    deg = dict(G.degree())
    if n <= 1 or max(deg.values()) <= 2:
        return n * (n + 1) // 2
    c = next(v for v in G if deg[v] == 3)
    arms = []
    for nb in G[c]:
        length, prev, cur = 1, c, nb
        while True:
            nxt = [w for w in G[cur] if w != prev]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            length += 1
        arms.append(length)
    if sorted(arms)[1] == 1:
        return n * (n - 1)
    return {6: 36, 7: 63, 8: 120}[n]


def rad2_stratum(max_vertices=3, max_ind=18, skipped=None):
    seen = set()
    for n in range(1, max_vertices + 1):
        pairs = [(i, j) for i in range(n) for j in range(n)]
        for k in range(len(pairs) + 1):
            for arrows in itertools.combinations(pairs, k):
                G = nx.Graph()
                G.add_nodes_from(range(n))
                G.add_edges_from(arrows)
                if not nx.is_connected(G):
                    continue
                S = nx.Graph()
                S.add_nodes_from([("s", i) for i in range(n)] + [("t", i) for i in range(n)])
                S.add_edges_from((("s", i), ("t", j)) for i, j in arrows)
                if not all(is_dynkin_tree(S.subgraph(c)) for c in nx.connected_components(S)):
                    continue
                key = (n, min(tuple(sorted((perm[i], perm[j]) for i, j in arrows))
                              for perm in itertools.permutations(range(n))))
                if key in seen:
                    continue
                seen.add(key)
                comps = [S.subgraph(c) for c in nx.connected_components(S)]
                # rad^2 = 0: ind A = ind of separated quiver, with S_i and S_i' identified
                n_ind = sum(dynkin_positive_roots(c) for c in comps) - n
                name = f"rad2_n{n}_" + "_".join(f"{i+1}{j+1}" for i, j in arrows)
                if n_ind > max_ind:
                    if skipped is not None:
                        skipped.append(dict(case=name, ind=n_ind))
                    continue
                yield name, (lambda n=n, arrows=arrows: algebra(
                    [str(i + 1) for i in range(n)],
                    [(str(i + 1), str(j + 1), f"a{i+1}{j+1}") for i, j in arrows], trunc=2))


def run(cases):
    rows = []
    for name, build in cases:
        t0 = time.time()
        D = PTData(build())
        h = D.H()
        red, steps = D.reducible()
        row = dict(case=name, ind=D.n, LQ=len(D.LQ), PT=sum(h), tors=h[0], H=h,
                   H_at_minus_one=sum((-1) ** i * c for i, c in enumerate(h)),
                   reducible=red, reduction_steps=steps, seconds=round(time.time() - t0, 2))
        print(json.dumps(row), flush=True)
        rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--named", action="store_true")
    ap.add_argument("--rad2-stratum", action="store_true")
    ap.add_argument("--max-ind", type=int, default=18)
    ap.add_argument("--output", type=Path, default=OUT_JSON)
    args = ap.parse_args()
    cases = []
    skipped = []
    if args.named:
        cases += list(NAMED.items())
    if args.rad2_stratum:
        cases += list(rad2_stratum(max_ind=args.max_ind, skipped=skipped))
    rows = run(cases)
    payload = dict(schema="pretorsion_middle_parity_v1",
                   generated_at=datetime.now().astimezone().isoformat(timespec="seconds"),
                   field="GF(2)", engine=f"python qpa {getattr(qpa, '__version__', 'unknown')}",
                   method="tau classification of partners (pretorsion-partner:58-59)",
                   rad2_stratum_max_ind=args.max_ind if args.rad2_stratum else None,
                   skipped_over_max_ind=skipped, cases=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    summary = Counter((r["reducible"], r["H_at_minus_one"]) for r in rows)
    print("SUMMARY (reducible, H(-1)) ->", dict(summary), "total", len(rows),
          "skipped", len(skipped))


if __name__ == "__main__":
    main()

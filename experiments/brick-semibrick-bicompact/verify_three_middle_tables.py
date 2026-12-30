"""Replay the monomial part of the three-middle-level theorem in every characteristic."""

from __future__ import annotations
import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from collections import defaultdict, Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from importlib.metadata import version
import qpa


def bitrank(rows):
    piv = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i not in piv:
                piv[i] = x
                break
            x ^= piv[i]
    return len(piv)


def test(s, t, v, mask):
    ns = len(s)
    nt = len(t)
    no = ns + nt
    n = no + 3
    pairs = [(a, ns + b) for a in range(ns) for b in range(nt) if s[a] & t[b]]
    cells = {(a, b): int(w) - 1 for (a, b), w in zip(pairs, v) if w != "0"}
    edges = set(cells)
    rels = []
    for m in range(3):
        af = [a for a in range(ns) if s[a] >> m & 1]
        bf = [ns + b for b in range(nt) if t[b] >> m & 1]
        if mask >> m & 1:
            edges.update((no + m, a) for a in af)
            for b in range(ns, no):
                paths = [(no + m, a, b) for a in af if (a, b) in cells]
                r = [p for p in paths if cells[p[1:]] == m]
                if len(paths) - bool(r) > 1:
                    return "infinite", False
                if r:
                    rels.append(r)
        else:
            edges.update((b, no + m) for b in bf)
            for a in range(ns):
                paths = [(a, b, no + m) for b in bf if (a, b) in cells]
                r = [p for p in paths if cells[p[:2]] == m]
                if len(paths) - bool(r) > 1:
                    return "infinite", False
                if r:
                    rels.append(r)
    eid = {e: i for i, e in enumerate(sorted(edges))}

    def maskpath(p):
        return sum(1 << eid[e] for e in zip(p, p[1:]))

    rs = [maskpath(p) ^ maskpath(q) for r in rels if len(r) == 2 for p, q in [r]]
    # Each old outer arrow belongs to at most one generated relation, on the side of its unique original middle factor. A single rescaling per relation removes all binomial signs.
    for m in range(3):
        if not mask >> m & 1:
            continue
        for o in range(3):
            if mask >> o & 1:
                continue
            pp = [
                (no + m, a, b, no + o)
                for a, b in cells
                if (no + m, a) in edges and (b, no + o) in edges
            ]
            if len(pp) < 2:
                continue
            # Exact dimension over the rationals via rows supported on each fixed outgoing or incoming edge. All minors are characteristic independent: multiply all row equations at the right relation by -1 to obtain an oriented incidence matrix with possible ground.
            eq = []
            for rel in rels:
                ix = [h for h, p in enumerate(pp) if p[:3] in rel or p[1:] in rel]
                if ix:
                    eq.append(sum(1 << h for h in ix))
            if len(pp) - bitrank(eq) > 1:
                return "infinite", False
    src = [i for i in range(n) if all(b != i for a, b in edges)]
    snk = [i for i in range(n) if all(a != i for a, b in edges)]
    fw = any(
        (
            mask >> m & 1
            and any(
                all(cells.get((a, ns + b)) != m for a in range(ns))
                for b in range(nt)
                if t[b] >> m & 1
            )
        )
        or (
            not mask >> m & 1
            and any(
                all(cells.get((a, ns + b)) != m for b in range(nt))
                for a in range(ns)
                if s[a] >> m & 1
            )
        )
        for m in range(3)
    )

    def acyc(delset):
        es = [(e, idx) for e, idx in eid.items() if not delset.intersection(e)]
        ebit = sum(1 << idx for e, idx in es)
        rank = bitrank([(1 << a) ^ (1 << b) for (a, b), idx in es])
        return len(es) - rank == bitrank([r for r in rs if r & ebit == r])

    if any(acyc({x}) for x in src + snk):
        return "finite", fw
    if any(
        all(set(w).intersection(rel[0][::2]) for rel in rels)
        for ls in (src, snk)
        for k in (1, 2)
        for w in combinations(ls, k)
    ):
        return "finite", fw
    return "open", fw


def make(s, t, v, mask):
    ns = len(s)
    nt = len(t)
    no = ns + nt
    n = no + 3
    pairs = [(a, ns + b) for a in range(ns) for b in range(nt) if s[a] & t[b]]
    cells = {(a, b): int(w) - 1 for (a, b), w in zip(pairs, v) if w != "0"}
    edges = set(cells)
    rels = []
    for m in range(3):
        aa = [a for a in range(ns) if s[a] >> m & 1]
        bb = [ns + b for b in range(nt) if t[b] >> m & 1]
        if mask >> m & 1:
            edges.update((no + m, a) for a in aa)
            for b in bb:
                p = [(no + m, a, b) for a in aa if cells.get((a, b)) == m]
                if p:
                    rels.append(p)
        else:
            edges.update((b, no + m) for b in bb)
            for a in aa:
                p = [(a, b, no + m) for b in bb if cells.get((a, b)) == m]
                if p:
                    rels.append(p)
    paths = defaultdict(list)
    for a, b in edges:
        paths[a, b].append((a, b))
        for c, d in edges:
            if b != c:
                continue
            paths[a, d].append((a, b, d))
            for f, g in edges:
                if f == d:
                    paths[a, g].append((a, b, d, g))
    table = {}
    for (a, b), pp in paths.items():
        graph = [[] for _ in pp]
        kill = set()
        for rel in rels:
            if len(rel) > 2:
                return None
            for ix, p in enumerate(pp):
                for t0 in range(len(p) - 2):
                    q = p[t0 : t0 + 3]
                    if q not in rel:
                        continue
                    if len(rel) == 1:
                        kill.add(ix)
                    else:
                        other = rel[1] if q == rel[0] else rel[0]
                        jx = pp.index(p[:t0] + other + p[t0 + 3 :])
                        graph[ix].append(jx)
        comps = []
        rest = set(range(len(pp)))
        while rest:
            h = rest.pop()
            cc = {h}
            todo = [h]
            while todo:
                x = todo.pop()
                for y in graph[x]:
                    if y not in cc:
                        cc.add(y)
                        todo.append(y)
                        rest.remove(y)
            if not cc & kill:
                comps.append(cc)
        if len(comps) > 1:
            return None
        if comps:
            table[a, b] = tuple(pp[x] for x in comps[0])
    return table


class Solver:
    def __init__(self, t):
        self.pt = list(t)
        self.idx = {r: i for i, r in enumerate(self.pt)}
        self.p = list(t.values())
        self.n = 1 + max(max(a, b) for a, b in self.pt)
        self.edges = [i for i, ps in enumerate(self.p) if len(ps[0]) == 2]
        self.all = (1 << len(self.pt)) - 1
        self.ideal = []
        for i, (u, v) in enumerate(self.pt):
            j = 0
            for h, ps in enumerate(self.p):
                if any(u in p and v in p and p.index(u) < p.index(v) for p in ps):
                    j |= 1 << h
            self.ideal.append(j)
        self.psmask = []
        for P in self.p:
            self.psmask.append(
                [sum(1 << self.idx[a, b] for a, b in zip(p, p[1:])) for p in P]
            )
        self.memo = {}

    def solve(self, live):
        if live in self.memo:
            return self.memo[live]
        es = [i for i in self.edges if live >> i & 1]
        lines = [i for i in range(len(self.pt)) if live >> i & 1]
        tr = [0] * self.n
        sr = [0] * self.n
        im = [0] * self.n
        om = [0] * self.n
        for i in es:
            a, b = self.pt[i]
            im[b] |= 1 << i
            om[a] |= 1 << i
        so = [i for i in lines if self.ideal[i] & live == 1 << i]
        for i in so:
            a, b = self.pt[i]
            sr[a] |= 1 << i
            tr[b] |= 1 << i
        for v in [None] + [x for x in range(self.n) if not im[x] or not om[x]]:
            ee = [i for i in es if v not in self.pt[i]]
            bm = sum(1 << i for i in ee)
            rk = bitrank([(1 << self.pt[i][0]) ^ (1 << self.pt[i][1]) for i in ee])
            rs = []
            for i in lines:
                if v in self.pt[i]:
                    continue
                P = [p for p in self.psmask[i] if p & bm == p]
                if len(P) > 1:
                    rs.extend(q ^ P[0] for q in P[1:])
            if len(ee) - rk == bitrank(rs):
                self.memo[live] = True
                return True
        for v in range(self.n):
            if not im[v] or not om[v]:
                continue
            if not any(any(v in p[1:-1] for p in self.p[i]) for i in lines):
                dx = 0
                dy = 0
                for e in es:
                    if im[v] >> e & 1:
                        dx |= self.ideal[e]
                    if om[v] >> e & 1:
                        dy |= self.ideal[e]
                if self.solve(live & ~dx) and self.solve(live & ~dy):
                    self.memo[live] = True
                    return True
        for v in range(self.n):
            if not tr[v] or not sr[v]:
                continue
            for i in so:
                if not tr[v] >> i & 1:
                    continue
                for j in so:
                    if (
                        sr[v] >> j & 1
                        and self.solve(live & ~(1 << i))
                        and self.solve(live & ~(1 << j))
                    ):
                        self.memo[live] = True
                        return True
        self.memo[live] = False
        return False


def definite(A):
    a = [list(map(Fraction, row)) for row in A]
    for p in range(len(a)):
        if a[p][p] <= 0:
            return False
        for i in range(p + 1, len(a)):
            x = a[i][p] / a[p][p]
            for j in range(i, len(a)):
                a[i][j] -= x * a[p][j]
                a[j][i] = a[i][j]
    return True


def solution(A):
    n = len(A)
    a = [list(map(Fraction, row)) + [Fraction(1)] for row in A]
    for i in range(n):
        p = next((j for j in range(i, n) if a[j][i]), None)
        if p is None:
            return None
        a[i], a[p] = a[p], a[i]
        u = a[i][i]
        a[i] = [t / u for t in a[i]]
        for j in range(n):
            if i != j:
                u = a[j][i]
                a[j] = [z - u * t for z, t in zip(a[j], a[i])]
    return [row[-1] for row in a]


def prove(A, fits):
    n = len(A)

    @cache
    def cop(ids):
        if not ids:
            return True
        for j, i in combinations(ids, 2):
            if 2 * A[j][i] >= A[j][j] + A[i][i]:
                return cop(tuple(t for t in ids if t != j)) and cop(
                    tuple(t for t in ids if t != i)
                )
        C = [[A[i][j] for j in ids] for i in ids]
        lower = [
            [v if i == j else min(v, 0) for j, v in enumerate(row)]
            for i, row in enumerate(C)
        ]
        if definite(lower) or definite(C):
            return True
        sol = solution(C)
        if sol is None or all(z < 0 for z in sol):
            return False
        return all(cop(ids[:i] + ids[i + 1 :]) for i in range(len(ids)))

    def cliques(chosen, cand, ignore):
        if not cand and not ignore:
            return cop(tuple(sorted(chosen)))
        # Bron–Kerbosch with pivoting
        p = max(cand | ignore, key=lambda i: len(fits[i] & cand))
        for v in sorted(cand - fits[p]):
            if not cliques(chosen | {v}, cand & fits[v], ignore & fits[v]):
                return False
            cand.remove(v)
            ignore.add(v)
        return True

    return cliques(set(), set(range(n)), set()) if n else True


def kernel_support(ss, tt, edges):
    # rank is the same in every characteristic for a 0/1 submatrix of a forest: every minor has at most one nonzero term.
    ker = []
    for z in product((0, 1), repeat=len(ss)):
        if not any(z):
            continue
        U = {s for s, q in zip(ss, z) if q}
        if all(sum((s, t) in edges for s in U) % 2 == 0 for t in tt):
            ker.append(U)
    assert len(ker) <= 1
    return (ker or [set()])[0]


def exact_form(sa, ta, v, opt):
    s = list(map(int, sa))
    t = list(map(int, ta))
    ns = len(s)
    nn = len(s) + len(t)
    pp = [(a, ns + b) for a in range(ns) for b in range(len(t)) if s[a] & t[b]]
    ed = {(a, b): int(x) - 1 for (a, b), x in zip(pp, v) if x != "0"}
    adj = [set() for _ in range(nn)]
    for a, b in ed:
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(x) <= 2 for x in adj)
    roots = []
    for u in range(nn):
        stack = [(u, -1, {u})]
        while stack:
            a, p, R = stack.pop()
            if a >= u:
                roots.append(R)
            for b in adj[a] - {p}:
                assert b not in R
                stack.append((b, a, R | {b}))

    def hom(X, Y):
        W = X & Y
        return bool(W) and all(
            not ((b in W and a in X - Y) or (a in W and b in Y - X)) for a, b in ed
        )

    active = []
    for X in roots:
        sp = []
        for m in range(3):
            ss = [i for i in range(ns) if i in X and s[i] >> m & 1]
            tt = [ns + j for j in range(len(t)) if ns + j in X and t[j] >> m & 1]
            edges = {(a, b) for (a, b), k in ed.items() if k == m}
            sp.append(
                kernel_support(ss, tt, edges)
                if opt >> m & 1
                else kernel_support(tt, ss, {(b, a) for a, b in edges})
            )
        if any(sp):
            active.append((X, sp))
    n = len(active)
    A = [[0] * n for _ in range(n)]
    fits = [set() for _ in range(n)]
    for i, (X, U) in enumerate(active):
        for j, (Y, V) in enumerate(active):
            H = hom(X, Y)
            H2 = hom(Y, X)
            common = [m for m in range(3) if U[m] and V[m]]
            A[i][j] = 2 * (int(H) + int(H2)) - len(common)
            if i >= j:
                continue
            f = any(U[m] & Y if opt >> m & 1 else V[m] & X for m in common)
            g = any(V[m] & X if opt >> m & 1 else U[m] & Y for m in common)
            if (not H or f) and (not H2 or g):
                fits[i].add(j)
                fits[j].add(i)
    return prove(A, fits)


def rational_witness(record):
    """Check the graph witness over Q in QPA; integral incidence formulas in the proof give its field independence."""
    kind, first, last, values, *bits = record.split()
    left_vertices, left_edges, right_vertices, right_edges = map(int, bits)
    s, t = list(map(int, first)), list(map(int, last))
    ns, nt = len(s), len(t)
    offset = ns + nt
    count = offset + 3
    edges = [
        (i, offset + m) for i, mask in enumerate(s) for m in range(3) if mask >> m & 1
    ]
    edges += [
        (offset + m, ns + j)
        for j, mask in enumerate(t)
        for m in range(3)
        if mask >> m & 1
    ]
    names = {edge: f"a{idx}" for idx, edge in enumerate(edges)}
    quiver = qpa.Quiver(
        [str(i) for i in range(count)],
        [(str(a), str(b), names[a, b]) for a, b in edges],
    )
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    pairs = [(a, ns + b) for a in range(ns) for b in range(nt) if s[a] & t[b]]
    cells = {pair: int(c) - 1 for pair, c in zip(pairs, values, strict=True)}
    relations = []
    for a, b in edges:
        for c, d in edges:
            if b == c and cells[a, d] != b - offset:
                relations.append(
                    paths.generator(names[a, b]) * paths.generator(names[c, d])
                )
    algebra = paths.quotient(relations)

    def module(vectors, arrows):
        dimensions = [(vectors >> i) & 1 for i in range(count)]
        matrices = [(names[e], [[1]]) for i, e in enumerate(edges) if arrows >> i & 1]
        return algebra.module_from_integer_matrices(dimensions, matrices)

    x, y = module(left_vertices, left_edges), module(right_vertices, right_edges)
    if kind == "ip":
        assert x.is_injective and y.is_projective and x.hom_dimension_to(y) > 0, (
            record
        )
    elif kind == "equal":
        assert left_vertices == right_vertices and x.hom_dimension_to(y) == 0, record
    elif kind == "ext":
        assert (
            x.hom_dimension_to(x),
            y.hom_dimension_to(y),
            x.hom_dimension_to(y),
            y.hom_dimension_to(x),
        ) == (1, 1, 0, 0), record
        assert x.ext1_dimension(y) >= 2, record
    else:
        raise ValueError(record)


def run(output):
    compiler_source = Path(__file__).with_name("three_middle_table_search.cpp")
    counts = {}
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "three_middle_search"
        subprocess.run(
            ["c++", "-std=c++17", "-O2", str(compiler_source), "-o", str(binary)],
            check=True,
        )

        def stage(mode, items, expected):
            result = subprocess.run(
                [str(binary), mode],
                input="".join(s + "\n" for s in items),
                capture_output=True,
                text=True,
                check=True,
            )
            records = result.stdout.splitlines()
            *witnesses, summary = result.stderr.splitlines()
            countlist = list(map(int, summary.split()[1:]))
            assert summary.startswith("counts ") and countlist == expected, (
                mode,
                countlist,
            )
            counts[mode] = countlist
            for witness in witnesses:
                rational_witness(witness)
            if witnesses:
                counts[mode + "_qpa_checks"] = dict(
                    sorted(Counter(w.split()[0] for w in witnesses).items())
                )
            return records

        rows = stage("generate", [], [1245888, 389678, 20626])
        rows = stage("reduce", rows, [4252, 3238, 3190])
        rows = stage("roots", rows, [1682])
        unresolved = []
        chart_counts = Counter()
        for line in rows:
            sa, ta, v = line.split()
            s, t = list(map(int, sa)), list(map(int, ta))
            statuses = [test(s, t, v, o) for o in range(8)]
            if any(kind == "infinite" for kind, _ in statuses):
                chart_counts["infinite"] += 1
                continue
            open_modes = []
            for o, (kind, incompatible_with_faithfulness) in enumerate(statuses):
                if kind != "open" or incompatible_with_faithfulness:
                    continue
                table = make(s, t, v, o)
                assert table is not None
                solver = Solver(table)
                if not solver.solve(solver.all):
                    open_modes.append(o)
            if open_modes:
                chart_counts["unresolved"] += 1
                unresolved.append(line + " " + ",".join(map(str, open_modes)))
            elif all(kind != "open" or excluded for kind, excluded in statuses):
                chart_counts["direct"] += 1
            else:
                chart_counts["nodes_and_socle"] += 1
        assert chart_counts == Counter(
            direct=292, nodes_and_socle=1294, unresolved=96
        ), chart_counts
        counts["projective_and_injective_middle_charts"] = dict(
            sorted(chart_counts.items())
        )
        remaining = stage("extensions", unresolved, [16])
        for line in remaining:
            sa, ta, v, flags = line.split()
            for o in map(int, flags.split(",")):
                assert exact_form(sa, ta, v, o), line
        counts["positive_chart_forms"] = remaining
    result = {
        "qpa_rust": version("qpa-rust"),
        "rational_witness_field": "Q",
        "counts": counts,
    }
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if output is not None:
        output.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, help="write a JSON copy of the exact replay summary"
    )
    run(parser.parse_args().output)

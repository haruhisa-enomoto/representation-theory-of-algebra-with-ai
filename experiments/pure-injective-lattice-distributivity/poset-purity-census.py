#!/usr/bin/env python3
"""Exact purity census for incidence algebras of bounded connected posets.

Strata. Connected posets with an unbounded component are impure at I^0 by
the degree-zero theorem (poset-purity-machinery note), so the computational
census covers exactly the bounded posets: a bounded poset on n elements is
an arbitrary poset on n-2 elements plus a new bottom and top (n >= 2), and
the single point for n = 1.

For each bounded poset P and A = KP over GF(2), right modules:
  - Auslander regularity (definition: every summand of I^i has pd <= i),
    diagonality, perfection of injectives and simples;
  - purity: for AR algebras, per-degree purity is equivalent to all
    summands of I^i having grade i (Auslander condition bounds pd by i,
    Bjork's criterion gives the converse); for non-AR algebras an impurity
    witness is hunted: exit-graph certificate (Lemma 3/Theorem 4 of the
    machinery note), then summand grades, then staged submodule search;
  - lattice/distributivity flags, and the trichotomy prediction check.

Subcommands:
  validate --nmax N   compare Lemma 3 exit-graph predictions of
                      dim Hom(J[a,x],A) and dim Ext^1(J[a,x],A) against
                      QPA for every interval of every bounded poset
  census --nmax N     run the census for bounded posets with <= N elements
  terminal-intervals  test the local terminal-grade and global higher-grade
                      interval properties on all simple-perfect cases
"""

from __future__ import annotations

import argparse
import importlib.metadata
import itertools
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path


# ---------------------------------------------------------------- posets

def popcount(x):
    return bin(x).count("1")


def down_masks(up):
    k = len(up)
    down = [0] * k
    for i in range(k):
        for j in range(k):
            if up[j] >> i & 1:
                down[i] |= 1 << j
    return tuple(down)


def canonical(up):
    """Canonical relation encoding of a poset given by up-set bitmasks."""
    k = len(up)
    if k == 0:
        return ()
    down = down_masks(up)
    inv = [(popcount(up[i]), popcount(down[i])) for i in range(k)]
    for _ in range(3):
        inv = [
            (
                inv[i],
                tuple(sorted(inv[j] for j in range(k) if up[i] >> j & 1)),
                tuple(sorted(inv[j] for j in range(k) if down[i] >> j & 1)),
            )
            for i in range(k)
        ]
    order = sorted(range(k), key=lambda i: (inv[i], i))
    groups = []
    for i in order:
        if groups and inv[groups[-1][-1]] == inv[i]:
            groups[-1].append(i)
        else:
            groups.append([i])
    best = None
    for perms in itertools.product(*(itertools.permutations(g) for g in groups)):
        perm = [x for p in perms for x in p]
        pos = {v: idx for idx, v in enumerate(perm)}
        enc = tuple(
            tuple(1 if up[perm[i]] >> perm[j] & 1 else 0 for j in range(k))
            for i in range(k)
        )
        del pos
        if best is None or enc < best:
            best = enc
    return best


def all_posets(kmax):
    """All posets up to iso with 0..kmax elements, as up-mask tuples."""
    levels = {0: [()]}
    for k in range(1, kmax + 1):
        seen = {}
        for up in levels[k - 1]:
            n = len(up)
            ideals = []
            for s in range(1 << n):
                ok = True
                for i in range(n):
                    if s >> i & 1:
                        di = 0
                        for j in range(n):
                            if up[j] >> i & 1:
                                di |= 1 << j
                        if di & ~s:
                            ok = False
                            break
                ideals.append(s) if ok else None
            for s in ideals:
                new = [up[i] | (1 << n if s >> i & 1 else 0) for i in range(n)]
                new.append(1 << n)
                new = tuple(new)
                key = canonical(new)
                if key not in seen:
                    seen[key] = new
        levels[k] = list(seen.values())
    return levels


def bounded_posets(nmax):
    """Bounded posets with 1..nmax elements: vertex 0 bottom, n-1 top."""
    out = {1: [(1,)]}
    if nmax >= 2:
        inner = all_posets(nmax - 2)
        for n in range(2, nmax + 1):
            posets = []
            for up in inner[n - 2]:
                k = len(up)
                full = (1 << (k + 2)) - 1
                new = [full]
                for i in range(k):
                    new.append((up[i] << 1) | (1 << (k + 1)) | (1 << (i + 1)))
                new.append(1 << (k + 1))
                posets.append(tuple(new))
            out[n] = posets
    return out


def leq_matrix(up):
    n = len(up)
    return [[bool(up[i] >> j & 1) for j in range(n)] for i in range(n)]


def covers_of(leq):
    n = len(leq)
    cov = []
    for i in range(n):
        for j in range(n):
            if i != j and leq[i][j]:
                if not any(
                    k != i and k != j and leq[i][k] and leq[k][j] for k in range(n)
                ):
                    cov.append((i, j))
    return cov


def op_poset(up):
    down = down_masks(up)
    return tuple(down)


def is_lattice(leq):
    n = len(leq)
    for i in range(n):
        for j in range(i + 1, n):
            ubs = [k for k in range(n) if leq[i][k] and leq[j][k]]
            if not ubs or sum(all(leq[u][v] for v in ubs) for u in ubs) != 1:
                return False
            lbs = [k for k in range(n) if leq[k][i] and leq[k][j]]
            if not lbs or sum(all(leq[v][u] for v in lbs) for u in lbs) != 1:
                return False
    return True


def lattice_ops(leq):
    n = len(leq)
    join = [[None] * n for _ in range(n)]
    meet = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            ubs = [k for k in range(n) if leq[i][k] and leq[j][k]]
            join[i][j] = next(u for u in ubs if all(leq[u][v] for v in ubs))
            lbs = [k for k in range(n) if leq[k][i] and leq[k][j]]
            meet[i][j] = next(u for u in lbs if all(leq[v][u] for v in lbs))
    return meet, join


def is_distributive(leq):
    if not is_lattice(leq):
        return False
    n = len(leq)
    meet, join = lattice_ops(leq)
    for x in range(n):
        for y in range(n):
            for z in range(n):
                if meet[x][join[y][z]] != join[meet[x][y]][meet[x][z]]:
                    return False
    return True


def cover_monotone(leq):
    n = len(leq)
    ncov = [0] * n
    cov = covers_of(leq)
    for a, b in cov:
        ncov[a] += 1
    return all(ncov[a] >= ncov[b] for a, b in cov)


# ------------------------------------------- exit-graph criterion (Lemma 3)

def exit_graph_dims(leq, a, x):
    """Predicted (dim Hom(J[a,x],A), dim Ext^1(J[a,x],A)) from Lemma 3."""
    n = len(leq)
    outside = [y for y in range(n) if leq[a][y] and not leq[y][x]]
    C = [
        c
        for c in outside
        if not any(d != c and leq[d][c] for d in outside)
    ]
    hom = 0
    if not C:
        hom = sum(1 for z in range(n) if leq[z][a])
        return hom, 0
    common_ub = {
        (c, d): any(leq[c][u] and leq[d][u] for u in range(n))
        for c in C
        for d in C
    }

    def components(vertices):
        vs = list(vertices)
        comps = []
        left = set(vs)
        while left:
            stack = [left.pop()]
            comp = {stack[0]}
            while stack:
                c = stack.pop()
                for d in list(left):
                    if common_ub[(c, d)]:
                        left.discard(d)
                        comp.add(d)
                        stack.append(d)
            comps.append(comp)
        return comps

    ext = 0
    for z in range(n):
        if leq[z][a]:
            ext += max(0, len(components(C)) - 1)
        else:
            cz = [c for c in C if leq[z][c]]
            if not cz:
                continue
            rest = [d for d in C if not leq[z][d]]
            for comp in components(cz):
                if not any(common_ub[(c, d)] for c in comp for d in rest):
                    ext += 1
    return hom, ext


def interval_grade_ge2(leq, a, x):
    hom, ext = exit_graph_dims(leq, a, x)
    return hom == 0 and ext == 0


def theorem4_certificate(leq):
    """Search (b, x, a) with x maximal outside U(b) and grade J[a,x] >= 2."""
    n = len(leq)
    for b in range(n):
        ideal = [y for y in range(n) if not leq[b][y]]
        maxima = [
            x
            for x in ideal
            if not any(y != x and leq[x][y] for y in ideal)
        ]
        for x in maxima:
            for a in range(n):
                if leq[a][x] and interval_grade_ge2(leq, a, x):
                    return (b, x, a)
    return None


# ---------------------------------------------------------------- QPA side

def all_paths(covers, src, dst):
    out = {}
    for idx, (a, b) in enumerate(covers):
        out.setdefault(a, []).append((idx, b))
    results = []

    def dfs(v, acc):
        if v == dst:
            results.append(list(acc))
            return
        for idx, w in out.get(v, []):
            acc.append(idx)
            dfs(w, acc)
            acc.pop()

    dfs(src, [])
    return results


def build_algebra(leq, p=2):
    import qpa

    n = len(leq)
    cov = covers_of(leq)
    vertices = [f"v{i}" for i in range(n)]
    arrows = [(f"v{a}", f"v{b}", f"e{i}") for i, (a, b) in enumerate(cov)]
    parent = qpa.PathAlgebra(qpa.Field.prime(p), qpa.Quiver(vertices, arrows))

    def word(indices):
        value = parent.generator(f"e{indices[0]}")
        for i in indices[1:]:
            value = value * parent.generator(f"e{i}")
        return value

    relations = []
    for src in range(n):
        for dst in range(n):
            paths = all_paths(cov, src, dst)
            for left, right in itertools.combinations(paths, 2):
                relations.append(word(left) - word(right))
    if not arrows:
        return parent.quotient([])
    return parent.quotient(relations)


def grade(module, regular, bound):
    hom = module.hom_basis_to(regular)
    if hom is None:
        raise RuntimeError("no Hom basis")
    if hom:
        return 0
    for degree in range(1, bound + 1):
        syzygy = module.nth_syzygy(degree - 1)
        if syzygy.ext1(regular).dimension:
            return degree
    return None


def summands_with_multiplicity(term):
    dec = term.decompose_with_multiplicities()
    if dec is None:
        return [(term, 1)]
    return list(zip(dec.basic_summands, dec.multiplicities, strict=True))


def analyze_bounded(up, caps=(10, 12)):
    import qpa

    leq = leq_matrix(up)
    n = len(leq)
    algebra = build_algebra(leq)
    injectives = algebra.indecomposable_injectives()
    projectives = algebra.indecomposable_projectives()
    regular = qpa.MatrixModule.direct_sum(projectives)
    simples = algebra.simple_modules()
    pd_s = [s.projective_dimension(n) for s in simples]
    gd = max(pd_s)
    gr_s = [grade(s, regular, gd) for s in simples]
    pd_i = [i_.projective_dimension(n) for i_ in injectives]
    gr_i = [grade(i_, regular, gd) for i_ in injectives]

    row = {
        "n": n,
        "gldim": gd,
        "simples_perfect": all(a == b for a, b in zip(pd_s, gr_s, strict=True)),
        "inj_perfect": all(a == b for a, b in zip(pd_i, gr_i, strict=True)),
    }

    coresolution = regular.injective_resolution()
    terms = []
    for degree in range(gd + 1):
        term = coresolution.object(-degree - 1)
        if term.is_zero:
            break
        terms.append(term)

    summand_pd_ok = True   # AR: pd <= degree
    diagonal = True        # pd == degree
    summand_grades = []
    for degree, term in enumerate(terms):
        for summand, mult in summands_with_multiplicity(term):
            spd = summand.projective_dimension(n)
            sgr = grade(summand, regular, gd)
            summand_grades.append((degree, spd, sgr, summand.dimension, mult))
            if spd > degree:
                summand_pd_ok = False
            if spd != degree:
                diagonal = False
    row["auslander_regular"] = summand_pd_ok
    row["diagonal"] = diagonal and summand_pd_ok

    cert = theorem4_certificate(leq)
    row["exit_certificate"] = cert

    if summand_pd_ok:
        bad = [(d, spd, sgr) for d, spd, sgr, _, _ in summand_grades if sgr != d]
        row["pure"] = not bad
        row["first_impure"] = min(b[0] for b in bad) if bad else None
        row["witness"] = "summand-grade" if bad else None
        # cross-check GKKM: AR => (pure <=> diagonal and injectives perfect)
        assert row["pure"] == (row["diagonal"] and row["inj_perfect"]), row
    else:
        witness = None
        bad = [(d, spd, sgr) for d, spd, sgr, _, _ in summand_grades if sgr != d]
        if bad:
            witness = ("summand-grade", min(b[0] for b in bad))
        if witness is None and cert is not None:
            witness = ("exit-certificate", 1)
        if witness is None:
            cap_summand, cap_full = caps
            for degree, term in enumerate(terms):
                found = False
                pieces = [s for s, _ in summands_with_multiplicity(term)]
                for piece in pieces:
                    if piece.dimension > cap_summand:
                        continue
                    for inc in piece.all_submodules().flattened:
                        sub = inc.source
                        if sub.is_zero:
                            continue
                        if grade(sub, regular, gd) != degree:
                            witness = ("summand-submodule", degree)
                            found = True
                            break
                    if found:
                        break
                if not found and term.dimension <= cap_full:
                    for inc in term.all_submodules().flattened:
                        sub = inc.source
                        if sub.is_zero:
                            continue
                        if grade(sub, regular, gd) != degree:
                            witness = ("term-submodule", degree)
                            found = True
                            break
                if found:
                    break
        if witness is not None:
            row["pure"] = False
            row["witness"], row["first_impure"] = witness
        else:
            row["pure"] = None  # unresolved candidate
            row["witness"] = None
            row["first_impure"] = None

    # exit certificate must never contradict purity
    if cert is not None:
        assert row["pure"] is False, ("certificate vs purity", row)
    return row


def interval_submodule(submodules, leq, a, x):
    """Return the thin interval J[a,x] inside I(x)."""
    target = tuple(
        1 if leq[a][vertex] and leq[vertex][x] else 0
        for vertex in range(len(leq))
    )
    matches = [
        inclusion.source
        for inclusion in submodules
        if tuple(inclusion.source.dimension_vector) == target
    ]
    if len(matches) != 1:
        raise RuntimeError(
            f"expected one interval submodule for (a,x)=({a},{x}), "
            f"found {len(matches)}"
        )
    return matches[0]


def analyze_terminal_grade_intervals(up):
    """Test terminal-grade interval witnesses under simple perfection."""
    import qpa

    leq = leq_matrix(up)
    n = len(leq)
    algebra = build_algebra(leq)
    projectives = algebra.indecomposable_projectives()
    regular = qpa.MatrixModule.direct_sum(projectives)
    if regular is None:
        raise RuntimeError("the regular module direct sum was not constructed")
    simples = algebra.simple_modules()
    simple_projective_dimensions = [
        simple.projective_dimension(n) for simple in simples
    ]
    if any(value is None for value in simple_projective_dimensions):
        raise RuntimeError("a bounded-poset simple exceeded the resolution bound")
    global_dimension = max(simple_projective_dimensions, default=0)
    simple_grades = [grade(simple, regular, global_dimension) for simple in simples]
    simple_perfect = simple_projective_dimensions == simple_grades
    row = {
        "n": n,
        "canon": str(canonical(up)),
        "covers": covers_of(leq),
        "simple_projective_dimensions": simple_projective_dimensions,
        "simple_grades": simple_grades,
        "simple_perfect": simple_perfect,
        "injectives": [],
    }
    if not simple_perfect:
        return row

    injectives = algebra.indecomposable_injectives()
    for x, injective in enumerate(injectives):
        submodules = injective.all_submodules().flattened
        projective_dimension = injective.projective_dimension(n)
        if projective_dimension is None:
            raise RuntimeError("an injective exceeded the resolution bound")
        interval_grades = []
        for a in range(n):
            if not leq[a][x]:
                continue
            interval = interval_submodule(submodules, leq, a, x)
            interval_grades.append(
                {
                    "a": a,
                    "grade": grade(interval, regular, global_dimension),
                }
            )
        witnesses = [
            record["a"]
            for record in interval_grades
            if record["grade"] == projective_dimension
        ]
        local_submodule_audit = None
        if not witnesses:
            nonzero_submodules = [
                inclusion.source
                for inclusion in submodules
                if not inclusion.source.is_zero
            ]
            submodule_grades = [
                grade(module, regular, global_dimension)
                for module in nonzero_submodules
            ]
            local_submodule_audit = {
                "nonzero_submodules_checked": len(nonzero_submodules),
                "grade_histogram": {
                    str(value): submodule_grades.count(value)
                    for value in sorted(set(submodule_grades))
                },
                "terminal_grade_submodules": sum(
                    value == projective_dimension for value in submodule_grades
                ),
            }
        row["injectives"].append(
            {
                "x": x,
                "projective_dimension": projective_dimension,
                "interval_grades": interval_grades,
                "terminal_grade_interval_witnesses": witnesses,
                "local_submodule_audit": local_submodule_audit,
            }
        )
    return row


# ----------------------------------------------------------------- drivers

def job(args):
    up, flags = args
    row = analyze_bounded(up)
    row.update(flags)
    return row


def run_census(nmax, jobs):
    posets = bounded_posets(nmax)
    tasks = []
    for n in range(1, nmax + 1):
        for up in posets.get(n, []):
            leq = leq_matrix(up)
            lat = is_lattice(leq)
            flags = {
                "canon": str(canonical(up)),
                "op_canon": str(canonical(op_poset(up))),
                "lattice": lat,
                "distributive": is_distributive(leq) if lat else False,
                "cover_monotone": cover_monotone(leq),
            }
            tasks.append((up, flags))
    print(f"bounded posets with <= {nmax} elements: {len(tasks)}")
    start = time.time()
    rows = []
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            for i, row in enumerate(pool.map(job, tasks, chunksize=4)):
                rows.append(row)
                if (i + 1) % 50 == 0:
                    print(f"  {i + 1}/{len(tasks)} ({time.time() - start:.0f}s)")
    else:
        for i, task in enumerate(tasks):
            rows.append(job(task))
            if (i + 1) % 20 == 0:
                print(f"  {i + 1}/{len(tasks)} ({time.time() - start:.0f}s)")
    return rows


def run_terminal_grade_intervals(nmax, out):
    posets = bounded_posets(nmax)
    rows = []
    for n in range(1, nmax + 1):
        for index, up in enumerate(posets.get(n, [])):
            row = analyze_terminal_grade_intervals(up)
            row["index_within_size"] = index
            rows.append(row)
        print(f"terminal-grade intervals: completed n={n}", flush=True)

    simple_perfect_rows = [row for row in rows if row["simple_perfect"]]
    injective_records = [
        record
        for row in simple_perfect_rows
        for record in row["injectives"]
    ]
    terminal_grade_failures = [
        {
            "n": row["n"],
            "index_within_size": row["index_within_size"],
            "x": record["x"],
            "projective_dimension": record["projective_dimension"],
        }
        for row in simple_perfect_rows
        for record in row["injectives"]
        if not record["terminal_grade_interval_witnesses"]
    ]
    non_auslander_regular_rows = [
        row
        for row in simple_perfect_rows
        if any(
            record["projective_dimension"]
            != row["simple_projective_dimensions"][record["x"]]
            for record in row["injectives"]
        )
    ]
    global_higher_grade_interval_failures = [
        {
            "n": row["n"],
            "index_within_size": row["index_within_size"],
        }
        for row in non_auslander_regular_rows
        if not any(
            interval["grade"]
            > row["simple_projective_dimensions"][record["x"]]
            for record in row["injectives"]
            for interval in record["interval_grades"]
        )
    ]
    interval_count = sum(
        len(record["interval_grades"]) for record in injective_records
    )
    document = {
        "schema_version": 3,
        "scope": {
            "coefficient_field": "GF(2)",
            "module_side": "right",
            "presentation": (
                "Hasse quiver with all parallel-path commutativity relations"
            ),
            "maximum_poset_size": nmax,
            "bounded_posets": len(rows),
        },
        "engine": {
            "name": "qpa-rust Python binding",
            "package": "qpa-rust",
            "version": importlib.metadata.version("qpa-rust"),
        },
        "summary": {
            "simple_perfect_posets": len(simple_perfect_rows),
            "injectives_over_simple_perfect_posets": len(injective_records),
            "intervals_checked": interval_count,
            "local_terminal_grade_interval_failures": len(
                terminal_grade_failures
            ),
            "non_auslander_regular_simple_perfect_posets": len(
                non_auslander_regular_rows
            ),
            "non_auslander_regular_without_higher_grade_interval": len(
                global_higher_grade_interval_failures
            ),
        },
        "terminal_grade_failures": terminal_grade_failures,
        "global_higher_grade_interval_failures": (
            global_higher_grade_interval_failures
        ),
        "rows": rows,
    }
    path = Path(out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(document, indent=1, default=str) + "\n")
    print(json.dumps(document["summary"], sort_keys=True))
    print(f"wrote {path}")
    return document


def validate(nmax):
    """Check Lemma 3 dims against QPA for every interval, bounded posets."""
    import qpa

    posets = bounded_posets(nmax)
    checked = 0
    for n in range(1, nmax + 1):
        for up in posets.get(n, []):
            leq = leq_matrix(up)
            algebra = build_algebra(leq)
            injectives = algebra.indecomposable_injectives()
            projectives = algebra.indecomposable_projectives()
            regular = qpa.MatrixModule.direct_sum(projectives)
            for x in range(n):
                ix = injectives[x]
                subs = ix.all_submodules().flattened
                for a in range(n):
                    if not leq[a][x]:
                        continue
                    target = [
                        1 if (leq[a][y] and leq[y][x]) else 0 for y in range(n)
                    ]
                    js = [
                        inc.source
                        for inc in subs
                        if list(inc.source.dimension_vector) == target
                    ]
                    assert len(js) == 1, (up, a, x)
                    j = js[0]
                    hom = len(j.hom_basis_to(regular))
                    syz = j.nth_syzygy(0)
                    ext = syz.ext1(regular).dimension
                    pred = exit_graph_dims(leq, a, x)
                    assert (hom, ext) == pred, (up, a, x, hom, ext, pred)
                    checked += 1
    print(f"Lemma 3 validated on {checked} intervals (bounded posets, n<={nmax})")


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate")
    v.add_argument("--nmax", type=int, default=6)
    c = sub.add_parser("census")
    c.add_argument("--nmax", type=int, default=7)
    c.add_argument("--jobs", type=int, default=1)
    c.add_argument("--out", type=str, default=None)
    t = sub.add_parser("terminal-intervals")
    t.add_argument("--nmax", type=int, default=8)
    t.add_argument("--out", type=str, required=True)
    args = parser.parse_args()

    if args.cmd == "validate":
        validate(args.nmax)
        return 0
    if args.cmd == "terminal-intervals":
        document = run_terminal_grade_intervals(args.nmax, args.out)
        return int(bool(document["global_higher_grade_interval_failures"]))

    rows = run_census(args.nmax, args.jobs)
    unresolved = [r for r in rows if r["pure"] is None]
    pure = [r for r in rows if r["pure"]]
    print(f"total analyzed: {len(rows)}")
    print(f"pure: {len(pure)}  impure: {len(rows) - len(pure) - len(unresolved)}"
          f"  unresolved: {len(unresolved)}")
    print(f"pure and not AR (counterexample candidates): "
          f"{sum(1 for r in pure if not r['auslander_regular'])}")
    non_ar = [r for r in rows if not r["auslander_regular"]]
    print(f"non-AR: {len(non_ar)}, of which impure: "
          f"{sum(1 for r in non_ar if r['pure'] is False)}")
    for r in unresolved:
        print("UNRESOLVED:", r["canon"])
    if args.out:
        path = Path(args.out)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(rows, indent=1, default=str))
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

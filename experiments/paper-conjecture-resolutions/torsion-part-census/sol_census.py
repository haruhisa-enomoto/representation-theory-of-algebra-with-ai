"""Exact census of torsion parts Sol(M) = {U <= M : Hom(U, M/U) = 0} over finite fields.

Disposable probe.  For each module it records the poset Sol(M) under inclusion and
tests: lattice, semidistributivity, maximal-chain count vs length!, levelwise counts
vs binomials, |Sol| vs 2^length, the foundation weight (W), and the count of
brick chain filtrations (from the earlier factorial probe).
"""
from __future__ import annotations
import argparse, importlib.util, json, sys, time
from itertools import combinations
from math import comb, factorial
import qpa

spec = importlib.util.spec_from_file_location(
    "probe", __file__.replace("sol_census.py", "ringel_factorial_probe.py"))
probe = importlib.util.module_from_spec(spec); sys.modules["probe"] = probe; spec.loader.exec_module(probe)


def to_int(x) -> int:
    s = str(x)
    return int(s.split()[0]) if "mod" in s else int(s)


def rref_rank(rows: list[list[int]], p: int) -> int:
    rows = [r[:] for r in rows]
    rank = 0
    ncols = len(rows[0]) if rows else 0
    for c in range(ncols):
        piv = next((i for i in range(rank, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][c], -1, p)
        rows[rank] = [(v * inv) % p for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def image_rows(inc, p: int) -> list[list[list[int]]]:
    """Per-vertex row lists spanning the image of the inclusion in M."""
    out = []
    for mat in inc.vertex_matrices:
        rows = [[to_int(v) for v in row] for row in mat]
        out.append(rows)
    return out


def contained(a, b, p: int) -> bool:
    """rowspace(a_v) <= rowspace(b_v) at every vertex."""
    for ra, rb in zip(a, b):
        if not ra or not ra[0]:
            continue
        if not rb or not rb[0]:
            return False
        if rref_rank(ra + rb, p) != rref_rank(rb, p):
            return False
    return True


def analyse(module, counter: probe.Counter, p: int) -> dict:
    m = module.dimension
    incs = module.all_submodules().flattened
    sol = []  # (dimension, rows, inclusion)
    for inc in incs:
        U = inc.source
        if U.is_zero or U.dimension == m:
            sol.append((U.dimension, image_rows(inc, p), inc)); continue
        Q = inc.cokernel()
        if U.hom_basis_to(Q) == []:
            sol.append((U.dimension, image_rows(inc, p), inc))
    n = len(sol)
    le = [[contained(sol[i][1], sol[j][1], p) if sol[i][0] <= sol[j][0] else False
           for j in range(n)] for i in range(n)]
    for i in range(n):
        le[i][i] = True
    # lattice check
    is_lattice = True
    join = {}
    meet = {}
    for i, j in combinations(range(n), 2):
        ub = [k for k in range(n) if le[i][k] and le[j][k]]
        lub = [k for k in ub if all(le[k][l] for l in ub)]
        lb = [k for k in range(n) if le[k][i] and le[k][j]]
        glb = [k for k in lb if all(le[l][k] for l in lb)]
        if len(lub) != 1 or len(glb) != 1:
            is_lattice = False
        join[(i, j)] = lub[0] if len(lub) == 1 else None
        meet[(i, j)] = glb[0] if len(glb) == 1 else None
    def J(a, b):
        return a if a == b else join[(min(a, b), max(a, b))]
    def Mt(a, b):
        return a if a == b else meet[(min(a, b), max(a, b))]
    sd_join = sd_meet = None
    if is_lattice:
        sd_join = sd_meet = True
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    if J(x, y) == J(x, z) and J(x, y) != J(x, Mt(y, z)):
                        sd_join = False
                    if Mt(x, y) == Mt(x, z) and Mt(x, y) != Mt(x, J(y, z)):
                        sd_meet = False
    # covers and maximal chains
    covers = [[le[i][j] and i != j and not any(le[i][k] and le[k][j] and k not in (i, j) for k in range(n))
               for j in range(n)] for i in range(n)]
    bottom = next(i for i in range(n) if sol[i][0] == 0)
    top = next(i for i in range(n) if sol[i][0] == m)
    order = sorted(range(n), key=lambda i: sol[i][0])
    paths = {bottom: 1}
    for i in order:
        if i == bottom: continue
        paths[i] = sum(paths.get(k, 0) for k in range(n) if covers[k][i])
    chains = paths.get(top, 0)
    levels = {}
    for d, _, _ in sol:
        levels[d] = levels.get(d, 0) + 1
    level_violation = [d for d, c in levels.items() if c > comb(m, d)]
    # homogeneous torsion parts (foundation bricks) and weight (W)
    found = []
    for d, _, inc in sol:
        if d == 0: continue
        mid = counter.intern(inc.source)
        if counter.homogeneous_type(mid) is not None:
            found.append(d)
    weight = sum(factorial(m - d) for d in found)
    bcf = counter.count(module)["count"]
    return {
        "length": m, "dimension_vector": list(module.dimension_vector),
        "sol": n, "two_pow": 2 ** m, "lattice": is_lattice,
        "sd_join": sd_join, "sd_meet": sd_meet,
        "max_chains": chains, "factorial": factorial(m),
        "levels": levels, "level_violation": level_violation,
        "foundation": len(found), "foundation_lengths": sorted(found),
        "weight": weight, "bcf": bcf,
    }


def families(p: int):
    F = qpa.Field.prime(p)
    def line(k):
        names = [str(i) for i in range(1, k + 1)]
        arrows = [(str(i), str(i + 1), f"a{i}") for i in range(1, k)]
        return qpa.QuiverAlgebra.from_path_algebra(qpa.PathAlgebra(F, qpa.Quiver(names, arrows)))
    yield "A3", line(3)
    yield "A4", line(4)
    yield "D4out", qpa.QuiverAlgebra.from_path_algebra(qpa.PathAlgebra(F, qpa.Quiver(
        ["0", "1", "2", "3"], [("0", "1", "a"), ("0", "2", "b"), ("0", "3", "c")])))
    yield "Kron2", qpa.QuiverAlgebra.from_path_algebra(qpa.PathAlgebra(F, qpa.Quiver(
        ["0", "1"], [("0", "1", "a0"), ("0", "1", "a1")])))
    # 1 <-> 2 with ab = 0 (a: 1->2, b: 2->1), so P_1 = 1/2/1
    PA = qpa.PathAlgebra(F, qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b")]))
    yield "cyc2_ab0", qpa.QuiverAlgebra.from_quotient_algebra(PA.quotient([PA.generator("a") * PA.generator("b")]))
    # cyclic Nakayama (4,4,4)
    verts = ["v0", "v1", "v2"]
    PN = qpa.PathAlgebra(F, qpa.Quiver(verts, [(verts[i], verts[(i + 1) % 3], f"a{i}") for i in range(3)]))
    rels = [probe.relation_path(PN, 3, s, 4) for s in range(3)]
    yield "Nak444", qpa.QuiverAlgebra.from_quotient_algebra(PN.quotient(rels))
    # A3 with rad^2 = 0
    PL = qpa.PathAlgebra(F, qpa.Quiver(["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b")]))
    yield "A3rad2", qpa.QuiverAlgebra.from_quotient_algebra(PL.quotient([PL.generator("a") * PL.generator("b")]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prime", type=int, default=2)
    ap.add_argument("--length", type=int, default=4)
    ap.add_argument("--only", type=str, default=None)
    args = ap.parse_args()
    for name, alg in families(args.prime):
        if args.only and name != args.only: continue
        t0 = time.time()
        mods = alg.all_modules_of_length_at_most(args.length)
        stats = {"family": name, "prime": args.prime, "length_bound": args.length, "modules": 0,
                 "non_lattice": [], "non_sd": [], "chains_over_factorial": [], "level_violations": [],
                 "sol_over_two_pow": [], "weight_over_factorial": [], "max_sol_by_length": {},
                 "max_chains_by_length": {}, "max_foundation_by_length": {}}
        for idx, M in enumerate(mods):
            if M.is_zero: continue
            r = analyse(M, probe.Counter(prime=args.prime), args.prime)
            stats["modules"] += 1
            m = r["length"]
            tag = {"idx": idx, "dv": r["dimension_vector"], "sol": r["sol"], "chains": r["max_chains"], "bcf": r["bcf"]}
            if not r["lattice"]: stats["non_lattice"].append(tag)
            elif not (r["sd_join"] and r["sd_meet"]): stats["non_sd"].append({**tag, "sdj": r["sd_join"], "sdm": r["sd_meet"]})
            if r["max_chains"] > r["factorial"]: stats["chains_over_factorial"].append(tag)
            if r["level_violation"]: stats["level_violations"].append({**tag, "levels": r["levels"]})
            if r["sol"] > r["two_pow"]: stats["sol_over_two_pow"].append(tag)
            if r["weight"] > r["factorial"]: stats["weight_over_factorial"].append({**tag, "weight": r["weight"]})
            for key, val in (("max_sol_by_length", r["sol"]), ("max_chains_by_length", r["max_chains"]), ("max_foundation_by_length", r["foundation"])):
                if val > stats[key].get(m, (0, None))[0]:
                    stats[key][m] = (val, r["dimension_vector"])
        stats["seconds"] = round(time.time() - t0, 1)
        print(json.dumps(stats), flush=True)


if __name__ == "__main__":
    main()

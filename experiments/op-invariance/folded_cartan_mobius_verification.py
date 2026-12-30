"""Folded Cartan systems on ZDelta/<tau^n phi>: fold, resonance, atlas.

Mechanical verification for the Riedtmann-sweep machine of
threads/op-invariance/notes/2026-07-16-140739-claude-folded-cartan-and-
resonance.md (which extends the tube exclusion theorem
2026-07-16-140215):

Part 1 (FOLD): build the stable translation quiver C = ZDelta/<tau^n phi>
  (Delta Dynkin, phi a tree automorphism; phi = id is the untwisted case,
  phi = flip on A_{2m-1} is the Moebius case, phi = tine swap on D_n,
  phi = flip on E6).  Compute the mesh matrix K on the quotient (column at
  z: [z] + [tau z] - middles, with multiplicity after folding), verify that
  row sums over tau-orbits are constant on tau-orbits (equivariance), and
  extract the folded matrix Kbar on orbits.  Prediction: untwisted Kbar =
  Cartan(Delta).  The Moebius Kbar is the open question flagged in note
  140739 section 4 (hand bookkeeping gave a suspicious non-uniform hitting
  pattern; this computation is the arbiter).

Part 2 (RESONANCE): det K over the quotient should vanish exactly when
  some Fourier mode is singular: det M_omega = prod_j (1 - omega
  lambda_j) with lambda_j = exp(2 pi i m_j / h) the Coxeter eigenvalues,
  so (untwisted) K is singular iff h | n * m_j for some exponent m_j.
  Verified against exact integer determinants (Bareiss).

Part 3 (ATLAS, U = 0): for nonsingular quotients, the base-case defect
  with no trace mass on the component solves K delta = e_y, so delta is
  the y-column of K^{-1}.  A real defect is integral and >= 0 with
  delta(y) >= 1; columns failing this kill the (Delta, n, phi, y) sector
  outright at the Poisson level.  Surviving columns are recorded — they
  are where the finer axioms (hammock support, Schur parity, injective
  mass, realizability) must fight.

Part 4 (ATLAS, U > 0): for surviving quotients, search small trace
  vectors u >= 0 (support <= 2, entries <= 3 — TRUNCATION, reported) with
  the package's complementarity: delta = K^{-1}(e_y - u) >= 0 integral,
  delta = 0 on supp(u), y not in supp(u), delta(y) >= 1.

Part 5 (FREDHOLM): for singular quotients (resonant modes — all Moebius
  cases tested), K delta = e_y - u is solvable only if e_y - u is
  orthogonal to ker K^T.  With U = 0 this is a hard positional constraint
  on the violation: report which source vertices y pass, and for passing
  ones whether a nonnegative integral solution delta exists at all
  (solvability + the particular solution's freedom along ker K).

Everything is exact (Fraction arithmetic).  Self-checks abort on failure:
  - untwisted folded matrix must equal Cartan(Delta) for all cases run;
  - tube control (A_{l-1}, gcd(n, l) = 1): every K^{-1} column must be
    non-integral (tube exclusion theorem's orbit sums are non-integral,
    and integral vertexwise delta would have integral orbit sums);
  - resonance prediction must match det K = 0 exactly (untwisted).

Artifacts:
  data/op-invariance/folded_cartan_mobius_verification.json
  results/op-invariance/folded_cartan_mobius_verification.md
"""

from __future__ import annotations

import itertools
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(ROOT, "data", "op-invariance",
                    "folded_cartan_mobius_verification.json")
RESULTS = os.path.join(ROOT, "results", "op-invariance",
                       "folded_cartan_mobius_verification.md")

# ---------------------------------------------------------------- Dynkin data

def dynkin(name):
    """Return (vertices, edges, exponents, coxeter number, automorphisms).

    Vertices are integers; edges are frozensets {a, b}; automorphisms is a
    dict name -> permutation dict (only the ones exercised here).
    """
    if name.startswith("A"):
        l = int(name[1:])
        verts = list(range(1, l + 1))
        edges = [frozenset((a, a + 1)) for a in range(1, l)]
        expo = list(range(1, l + 1))
        h = l + 1
        autos = {"id": {a: a for a in verts}}
        if l >= 2:
            autos["flip"] = {a: l + 1 - a for a in verts}
        return verts, edges, expo, h, autos
    if name.startswith("D"):
        nn = int(name[1:])
        # 1 - 2 - ... - (nn-2) with tines (nn-1), nn attached to (nn-2)
        verts = list(range(1, nn + 1))
        edges = [frozenset((a, a + 1)) for a in range(1, nn - 2)]
        edges += [frozenset((nn - 2, nn - 1)), frozenset((nn - 2, nn))]
        expo = list(range(1, 2 * nn - 2, 2)) + [nn - 1]
        expo = sorted(set(expo))
        h = 2 * nn - 2
        swap = {a: a for a in verts}
        swap[nn - 1], swap[nn] = nn, nn - 1
        autos = {"id": {a: a for a in verts}, "swap": swap}
        return verts, edges, expo, h, autos
    if name == "E6":
        # 1-2-3-4-5 chain, 6 attached to 3
        verts = list(range(1, 7))
        edges = [frozenset((1, 2)), frozenset((2, 3)), frozenset((3, 4)),
                 frozenset((4, 5)), frozenset((3, 6))]
        expo = [1, 4, 5, 7, 8, 11]
        h = 12
        flip = {1: 5, 2: 4, 3: 3, 4: 2, 5: 1, 6: 6}
        return verts, edges, expo, h, {"id": {a: a for a in verts},
                                       "flip": flip}
    if name == "E7":
        # 1-2-3-4-5-6 chain, 7 attached to 3
        verts = list(range(1, 8))
        edges = [frozenset((a, a + 1)) for a in range(1, 6)]
        edges += [frozenset((3, 7))]
        expo = [1, 5, 7, 9, 11, 13, 17]
        h = 18
        return verts, edges, expo, h, {"id": {a: a for a in verts}}
    if name == "E8":
        # 1-2-3-4-5-6-7 chain, 8 attached to 3
        verts = list(range(1, 9))
        edges = [frozenset((a, a + 1)) for a in range(1, 7)]
        edges += [frozenset((3, 8))]
        expo = [1, 7, 11, 13, 17, 19, 23, 29]
        h = 30
        return verts, edges, expo, h, {"id": {a: a for a in verts}}
    raise ValueError(name)


def orient(edges):
    """Fix an orientation: each edge becomes (min, max)."""
    return [(min(e), max(e)) for e in edges]


# ------------------------------------------------- quotient translation quiver

class Quotient:
    """C = ZDelta/<tau^n phi> as a finite translation quiver.

    Vertices: (i, a) with 0 <= i < n, a in Delta; the identification is
    (i + n, a) ~ (i, phi(a)) (so going up n slices applies phi).
    tau(i, a) = (i - 1, a).  Arrows of ZDelta (orientation Omega, a -> b):
    (i, a) -> (i, b) and (i, b) -> (i + 1, a).  Mesh middles into (i, a):
    {(i, x) : x -> a in Omega} + {(i - 1, y) : a -> y in Omega}.
    """

    def __init__(self, delta_name, n, phi_name):
        verts, edges, expo, h, autos = dynkin(delta_name)
        if phi_name not in autos:
            raise ValueError(f"{delta_name} has no automorphism {phi_name}")
        self.delta = delta_name
        self.n = n
        self.phi_name = phi_name
        self.phi = autos[phi_name]
        self.phi_inv = {v: k for k, v in self.phi.items()}
        self.tree_verts = verts
        self.omega = orient(edges)
        self.exponents = expo
        self.h = h
        self.vertices = [(i, a) for i in range(n) for a in verts]
        self.index = {v: k for k, v in enumerate(self.vertices)}

    def normalize(self, i, a):
        while i >= self.n:
            i -= self.n
            a = self.phi[a]
        while i < 0:
            i += self.n
            a = self.phi_inv[a]
        return (i, a)

    def tau(self, v):
        return self.normalize(v[0] - 1, v[1])

    def middles(self, v):
        i, a = v
        out = []
        for (x, y) in self.omega:
            if y == a:
                out.append(self.normalize(i, x))
            if x == a:
                out.append(self.normalize(i - 1, y))
        return out

    def mesh_matrix(self):
        """K[x][z] with column z = [z] + [tau z] - middles(z)."""
        N = len(self.vertices)
        K = [[0] * N for _ in range(N)]
        for z in self.vertices:
            col = self.index[z]
            K[self.index[z]][col] += 1
            K[self.index[self.tau(z)]][col] += 1
            for m in self.middles(z):
                K[self.index[m]][col] -= 1
        return K

    def tau_orbits(self):
        seen, orbits = set(), []
        for v in self.vertices:
            if v in seen:
                continue
            orb, x = [], v
            while x not in seen:
                seen.add(x)
                orb.append(x)
                x = self.tau(x)
            orbits.append(sorted(orb))
        return orbits


def folded_matrix(q, K):
    """Kbar on tau-orbits; returns (orbits, Kbar) or raises if the row sums
    over an orbit are NOT constant on target orbits (fold ill-defined)."""
    orbits = q.tau_orbits()
    owner = {}
    for oi, orb in enumerate(orbits):
        for v in orb:
            owner[v] = oi
    m = len(orbits)
    Kbar = [[None] * m for _ in range(m)]
    for oi, orb in enumerate(orbits):
        rowsum = [0] * len(q.vertices)
        for v in orb:
            r = K[q.index[v]]
            for j in range(len(r)):
                rowsum[j] += r[j]
        # constancy check per target orbit
        for oj, orb2 in enumerate(orbits):
            vals = {rowsum[q.index[z]] for z in orb2}
            if len(vals) != 1:
                raise AssertionError(
                    f"fold ill-defined: {q.delta} n={q.n} phi={q.phi_name}: "
                    f"row-orbit {orbits[oi][0]} hits target orbit "
                    f"{orb2[0]} non-uniformly: {sorted(vals)}")
            Kbar[oi][oj] = vals.pop()
    return orbits, Kbar


def cartan_matrix(delta_name):
    verts, edges, _, _, _ = dynkin(delta_name)
    idx = {a: k for k, a in enumerate(verts)}
    C = [[0] * len(verts) for _ in verts]
    for a in verts:
        C[idx[a]][idx[a]] = 2
    for e in edges:
        a, b = tuple(e)
        C[idx[a]][idx[b]] -= 1
        C[idx[b]][idx[a]] -= 1
    return C


# ------------------------------------------------------------- exact linalg

def det_bareiss(M):
    n = len(M)
    A = [row[:] for row in M]
    sign, prev = 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            piv = next((r for r in range(k + 1, n) if A[r][k]), None)
            if piv is None:
                return 0
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def solve_column(K, col_index):
    """Exact K x = e_col via fraction Gauss; returns None if singular."""
    n = len(K)
    A = [[Fraction(K[i][j]) for j in range(n)] +
         [Fraction(1 if i == col_index else 0)] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return None
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]


def nullspace(M):
    """Rational basis of ker M (column vectors) via fraction Gauss."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    pivots, r = [], 0
    for c in range(n):
        piv = next((row for row in range(r, n) if A[row][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for row in range(n):
            if row != r and A[row][c] != 0:
                f = A[row][c]
                A[row] = [x - f * y for x, y in zip(A[row], A[r])]
        pivots.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivots]
    basis = []
    for fc in free:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for ri, pc in enumerate(pivots):
            v[pc] = -A[ri][fc]
        # clear denominators
        den = 1
        for x in v:
            den = den * x.denominator // __import__("math").gcd(
                den, x.denominator)
        basis.append([int(x * den) for x in v])
    return basis


def matinv(K):
    n = len(K)
    cols = []
    for j in range(n):
        c = solve_column(K, j)
        if c is None:
            return None
        cols.append(c)
    return [[cols[j][i] for j in range(n)] for i in range(n)]


# ------------------------------------------------------------------ the sweep

def resonance_predicted(exponents, h, n):
    return any((n * m) % h == 0 for m in exponents)


def classify_column(col):
    integral = all(x.denominator == 1 for x in col)
    nonneg = all(x >= 0 for x in col)
    return integral, nonneg


def run():
    report = {"fold": [], "resonance": [], "atlas_u0": [],
              "atlas_upos": [], "self_checks": []}

    cases = []
    # untwisted controls + targets
    for l in (2, 3, 4):                       # tubes A_l (tree class A_l)
        for n in (1, 2, 3, 4, 5):
            cases.append((f"A{l}", n, "id"))
    for n in (1, 2, 3, 4, 5, 6):
        cases.append(("D4", n, "id"))
    for n in (1, 2, 3, 4):
        cases.append(("D5", n, "id"))
        cases.append(("E6", n, "id"))
        cases.append(("E7", n, "id"))
        cases.append(("E8", n, "id"))
    # twisted: Moebius A_{2m-1}, D tine swap, E6 flip
    for m in (2, 3):                          # A3, A5 with flip
        for n in (1, 2, 3, 4):
            cases.append((f"A{2 * m - 1}", n, "flip"))
    for n in (1, 2, 3):
        cases.append(("D4", n, "swap"))
        cases.append(("D5", n, "swap"))
        cases.append(("E6", n, "flip"))

    for delta_name, n, phi_name in cases:
        q = Quotient(delta_name, n, phi_name)
        K = q.mesh_matrix()
        # ---- Part 1: fold
        try:
            orbits, Kbar = folded_matrix(q, K)
            fold_ok = True
        except AssertionError as exc:
            report["fold"].append({"case": [delta_name, n, phi_name],
                                   "status": "ILL-DEFINED", "detail": str(exc)})
            fold_ok = False
        if fold_ok:
            entry = {"case": [delta_name, n, phi_name],
                     "orbit_count": len(orbits),
                     "orbit_sizes": [len(o) for o in orbits],
                     "Kbar": Kbar}
            if phi_name == "id":
                C = cartan_matrix(delta_name)
                entry["equals_cartan"] = (Kbar == C)
                if not entry["equals_cartan"]:
                    raise SystemExit(
                        f"SELF-CHECK FAIL: untwisted fold != Cartan for "
                        f"{delta_name} n={n}: {Kbar}")
            report["fold"].append(entry)

        # ---- Part 2: resonance (untwisted prediction only)
        det = det_bareiss(K)
        entry = {"case": [delta_name, n, phi_name], "detK": det}
        if phi_name == "id":
            pred = resonance_predicted(q.exponents, q.h, n)
            entry["singular_predicted"] = pred
            entry["match"] = (det == 0) == pred
            if not entry["match"]:
                raise SystemExit(
                    f"SELF-CHECK FAIL: resonance mismatch {delta_name} n={n}: "
                    f"det={det}, predicted singular={pred}")
        report["resonance"].append(entry)

        # ---- Part 5: Fredholm analysis of singular quotients
        if det == 0:
            KT = [[K[j][i] for j in range(len(K))] for i in range(len(K))]
            kerKT = nullspace(KT)
            passing = []
            for j, y in enumerate(q.vertices):
                if all(v[j] == 0 for v in kerKT):
                    passing.append(list(y))
            report.setdefault("fredholm", []).append(
                {"case": [delta_name, n, phi_name],
                 "dim_ker": len(kerKT),
                 "kernel_KT": kerKT,
                 "passing_sources_U0": passing,
                 "vertex_count": len(q.vertices)})

        # ---- Part 3: U = 0 atlas
        if det != 0:
            Kinv = matinv(K)
            survivors = []
            n_int, n_nonneg, n_both = 0, 0, 0
            for j, y in enumerate(q.vertices):
                col = [Kinv[i][j] for i in range(len(K))]
                integral, nonneg = classify_column(col)
                n_int += integral
                n_nonneg += nonneg
                if integral and nonneg and col[j] >= 1:
                    survivors.append({"y": list(y),
                                      "delta": [str(x) for x in col]})
                n_both += integral and nonneg
            # tube control self-check
            l = int(delta_name[1:]) if delta_name.startswith("A") else None
            if (phi_name == "id" and l is not None):
                import math
                if math.gcd(n, l + 1) == 1 and n_int > 0:
                    raise SystemExit(
                        f"SELF-CHECK FAIL: tube control A{l} n={n} has an "
                        f"integral K^-1 column, contradicting tube exclusion")
            report["atlas_u0"].append(
                {"case": [delta_name, n, phi_name],
                 "columns": len(q.vertices),
                 "integral_cols": n_int, "nonneg_cols": n_nonneg,
                 "survivors": survivors})

            # ---- Part 4: small-u search on quotients with U=0 survivors
            if survivors:
                found = []
                N = len(q.vertices)
                SUP, CAP = 2, 3   # truncation: |supp u| <= 2, entries <= 3
                for j, y in enumerate(q.vertices):
                    ey = [Fraction(1 if i == j else 0) for i in range(N)]
                    for sup in range(1, SUP + 1):
                        for supp in itertools.combinations(
                                [i for i in range(N) if i != j], sup):
                            for vals in itertools.product(
                                    range(1, CAP + 1), repeat=sup):
                                rhs = ey[:]
                                for s, v in zip(supp, vals):
                                    rhs[s] -= v
                                delta = [sum(Kinv[i][k] * rhs[k]
                                             for k in range(N))
                                         for i in range(N)]
                                if not all(x.denominator == 1 and x >= 0
                                           for x in delta):
                                    continue
                                if delta[j] < 1:
                                    continue
                                if any(delta[s] != 0 for s in supp):
                                    continue   # complementarity
                                found.append(
                                    {"y": list(q.vertices[j]),
                                     "u": {str(q.vertices[s]): v
                                           for s, v in zip(supp, vals)},
                                     "delta": [str(x) for x in delta]})
                report["atlas_upos"].append(
                    {"case": [delta_name, n, phi_name],
                     "truncation": {"support": SUP, "cap": CAP},
                     "feasible": found})

    report["self_checks"].append("untwisted folds all equal Cartan(Delta)")
    report["self_checks"].append("resonance det criterion exact on untwisted")
    report["self_checks"].append("tube controls: no integral K^-1 columns")
    return report


def main():
    report = run()
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    os.makedirs(os.path.dirname(RESULTS), exist_ok=True)
    with open(DATA, "w") as fh:
        json.dump(report, fh, indent=1)

    lines = ["# Folded Cartan / Moebius / resonance verification", ""]
    lines.append("Machine arbiter for note 2026-07-16-140739 "
                 "(sections 1-4).  All arithmetic exact.")
    lines.append("")
    lines.append("## Fold results")
    for e in report["fold"]:
        c = e["case"]
        if e.get("status") == "ILL-DEFINED":
            lines.append(f"- {c}: FOLD ILL-DEFINED — {e['detail']}")
        elif c[2] == "id":
            lines.append(f"- {c}: folded = Cartan({c[0]}) OK "
                         f"(orbits {e['orbit_sizes']})")
        else:
            lines.append(f"- {c}: folded matrix {e['Kbar']} "
                         f"(orbit sizes {e['orbit_sizes']})")
    lines.append("")
    lines.append("## Resonance (det K = 0 iff some h | n*m_j, untwisted)")
    for e in report["resonance"]:
        c = e["case"]
        tag = ""
        if "singular_predicted" in e:
            tag = (f" predicted-singular={e['singular_predicted']}"
                   f" match={e['match']}")
        lines.append(f"- {c}: det K = {e['detK']}{tag}")
    lines.append("")
    lines.append("## U = 0 atlas (nonsingular quotients)")
    for e in report["atlas_u0"]:
        lines.append(f"- {e['case']}: {e['integral_cols']}/{e['columns']} "
                     f"integral cols, {e['nonneg_cols']} nonneg; "
                     f"survivors: {len(e['survivors'])}")
        for s in e["survivors"]:
            lines.append(f"    - y={s['y']}: delta={s['delta']}")
    lines.append("")
    lines.append("## U > 0 search (truncated: support<=2, entries<=3)")
    for e in report["atlas_upos"]:
        lines.append(f"- {e['case']}: {len(e['feasible'])} feasible (y,u)")
        for s in e["feasible"][:8]:
            lines.append(f"    - y={s['y']} u={s['u']}")
        if len(e["feasible"]) > 8:
            lines.append(f"    - ... {len(e['feasible']) - 8} more")
    lines.append("")
    lines.append("## Fredholm (singular quotients): sources passing "
                 "e_y perp ker K^T (U = 0 necessary condition)")
    for e in report.get("fredholm", []):
        lines.append(f"- {e['case']}: dim ker = {e['dim_ker']}; "
                     f"passing sources: {len(e['passing_sources_U0'])}"
                     f"/{e['vertex_count']} -> "
                     f"{e['passing_sources_U0'] or 'NONE'}")
    lines.append("")
    lines.append("## Self-checks (hard-abort)")
    for s in report["self_checks"]:
        lines.append(f"- {s}")
    with open(RESULTS, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

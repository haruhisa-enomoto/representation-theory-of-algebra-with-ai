"""End-to-end diagnostic of the compressed cosize-three/four proof on real
Auslander--Reiten quivers.

For a corpus of representation-finite algebras over GF(2) (all with
field-independent AR-quiver combinatorics), this script independently
implements every layer of the drafted computer-assisted proof and checks it
against the module-theoretic oracle in ``subcat.qpa_lattice``:

  C1  AR sanity: squarefree middles, no loops, mesh incidence, no arrow
      tau X -> X, no transitive triangle, two-cycle lemma, injectives are
      the complement of the image of tau.
  C2  factor-ladder criterion == module-theoretic quotient closure, and
      reverse ladders == submodule closure, for every omitted set of size
      at most four.
  C3  rooted j-sets == corooted j-sets for j <= 4.
  C4  four-support classification on real rooted three- and four-sets
      (hook / double hook / F / T, unique labels).
  C5  K identities: K3 = q0 = number of wall triples; K4 = W4-B4+F4+T4.
  C6  marked-blocker classification on real wall triples.
  C7  admissible-triple bookkeeping: disjointness, fourth-vertex count
      |P| + e(h) or e(h) against direct enumeration.
  C8  wall decomposition W4 = |P| q0 + sum e(H,C).
  C9  orbit-pair identities: raw balance U_q = U_s; e+T = U - Rfix for
      C != H; Rfix balance; diagonal U(H,H) = c+r and e-B = U-2 (L >= 5)
      with the L <= 4 table; cyclic hook orbits balance with B = T = 0.
  C10 assembly: (W4-B4+T4) and F4 balance; K3, K4 balance; and the final
      cosize <= 4 equality of closed-set counts from the oracle.

All checks are exact assertions; the script prints and stores one summary
row per algebra.  Scope: the listed corpus only; this is a diagnostic of
the universal proof's bookkeeping, not a proof.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations, permutations
from pathlib import Path

import qpa
from subcat.qpa_lattice import Closure, enumerate_ind_by_knitting

REPO = Path(__file__).resolve().parents[2]
P_FIELD = 2


# ------------------------------------------------------------------ corpus

def build(vertices, arrows, relations):
    names = [f"a{i}" for i in range(len(arrows))]
    quiver = qpa.Quiver(
        [f"v{v}" for v in vertices],
        [(f"v{s}", f"v{t}", names[i]) for i, (s, t) in enumerate(arrows)],
    )
    pa = qpa.PathAlgebra(qpa.Field.prime(P_FIELD), quiver)
    elems = []
    for rel in relations:
        terms = [pa.element(quiver.path([names[i] for i in path])) for path in rel]
        e = terms[0]
        for extra in terms[1:]:
            e = e - extra
        elems.append(e)
    return pa.ideal(elems).quotient()


CORPUS = {
    # name: (vertices, arrows, relations as lists of arrow-index paths)
    "her_A4": ([1, 2, 3, 4], [(1, 2), (2, 3), (3, 4)], []),
    "her_A5": ([1, 2, 3, 4, 5], [(1, 2), (2, 3), (3, 4), (4, 5)], []),
    "her_D4": ([0, 1, 2, 3], [(1, 0), (2, 0), (3, 0)], []),
    "peak_A3": ([1, 2, 3], [(1, 2), (3, 2)], []),
    "serial_x3": ([1], [(1, 1)], [[[0, 0, 0]]]),
    "serial_x4": ([1], [(1, 1)], [[[0, 0, 0, 0]]]),
    "serial_x5": ([1], [(1, 1)], [[[0, 0, 0, 0, 0]]]),
    "preproj_A2": ([1, 2], [(1, 2), (2, 1)], [[[0, 1]], [[1, 0]]]),
    "nak_c3_l2": ([1, 2, 3], [(1, 2), (2, 3), (3, 1)],
                  [[[0, 1]], [[1, 2]], [[2, 0]]]),
    "nak_c2_l3": ([1, 2], [(1, 2), (2, 1)], [[[0, 1, 0]], [[1, 0, 1]]]),
    "lollipop": ([1, 2], [(1, 2), (2, 2)], [[[1, 1]]]),
    "comm_square": ([1, 2, 3, 4], [(1, 2), (2, 4), (1, 3), (3, 4)],
                    [[[0, 1], [2, 3]]]),
    "cycle3_tail": ([1, 2, 3, 4], [(1, 2), (2, 3), (3, 1), (3, 4)],
                    [[[0, 1]], [[1, 2]], [[2, 0]]]),
    "lollipop_x3": ([1, 2], [(1, 2), (2, 2)], [[[1, 1, 1]]]),
    "loop_source_tail": ([1, 2], [(1, 1), (1, 2)], [[[0, 0]]]),
}


# ------------------------------------------------------- AR quiver extraction

def ar_quiver(algebra, cap=60):
    inds, complete = enumerate_ind_by_knitting(algebra, cap=cap)
    assert complete, "knitting did not complete"
    n = len(inds)

    def find(module):
        if module.is_zero:
            return None
        for i, existing in enumerate(inds):
            if existing.isomorphic_to(module):
                return i
        raise AssertionError("module not matched in ind list")

    proj = set()
    for seed in algebra.indecomposable_projectives():
        for summand in seed.decompose():
            proj.add(find(summand))
    inj = set()
    for seed in algebra.indecomposable_injectives():
        for summand in seed.decompose():
            inj.add(find(summand))

    arrows = set()
    tau = {}
    for yi, Y in enumerate(inds):
        if yi in proj:
            middle = Y.radical()
        else:
            sequence = Y.almost_split_sequence()
            assert sequence is not None
            middle = sequence[0].range
            tau[yi] = find(Y.d_tr(1))
        if middle.is_zero:
            continue
        counts = Counter(find(s) for s in middle.decompose())
        assert all(v == 1 for v in counts.values()), "middle not squarefree"
        for xi in counts:
            arrows.add((xi, yi))
    return inds, n, arrows, tau, proj, inj


# --------------------------------------------------- side-generic combinatorics

class Side:
    """All combinatorial data of one side (q: as given, s: reversed)."""

    def __init__(self, n, arrows, tau, proj):
        self.n = n
        self.arrows = frozenset(arrows)
        self.tau = dict(tau)
        self.proj = frozenset(proj)
        self.inn = defaultdict(set)
        self.out = defaultdict(set)
        for (a, b) in arrows:
            self.inn[b].add(a)
            self.out[a].add(b)

    # -- basic sanity (C1)
    def sanity(self):
        assert not any(a == b for (a, b) in self.arrows), "loop"
        for w, v in self.tau.items():
            assert w not in self.proj
            assert self.inn[w] == self.out[v], "mesh failure"
            assert (v, w) not in self.arrows, "arrow tau X -> X"
        values = list(self.tau.values())
        assert len(set(values)) == len(values)
        for (a, b) in self.arrows:
            for c in self.out[b]:
                assert (a, c) not in self.arrows, "transitive triangle"
        for (a, b) in self.arrows:
            if (b, a) in self.arrows and a < b:
                assert self.tau.get(a) == a or self.tau.get(b) == b, \
                    "two-cycle without fixed member"
                for v in (a, b):
                    if v in self.proj:
                        assert v not in values, \
                            "projective two-cycle member in image of tau"

    # -- factor ladders
    def ladder_dies(self, D, x):
        """True iff the ladder of x in D reaches zero with no summand in
        proj cap D at any nonzero term."""
        Dset = frozenset(D)
        inn = {v: [u for u in self.inn[v] if u in Dset] for v in Dset}
        older = None
        current = {v: (1 if v == x else 0) for v in Dset}
        if x in self.proj:
            return False
        guard = 0
        while any(current.values()):
            guard += 1
            assert guard < 10_000, "ladder failed to terminate"
            following = {v: 0 for v in Dset}
            for v, c in current.items():
                for u in inn[v]:
                    following[u] += c
            if older is not None:
                for v, c in older.items():
                    tv = self.tau.get(v)
                    if c and tv is not None and tv in Dset and inn[v]:
                        following[tv] -= c
                following = {v: max(0, c) for v, c in following.items()}
            older, current = current, following
            if any(current[v] for v in Dset & self.proj):
                return False
        return True

    def rooted(self, D):
        Dset = set(D)
        reach = Dset & self.proj
        grew = True
        while grew:
            grew = False
            for w in Dset - reach:
                if self.inn[w] & reach:
                    reach.add(w)
                    grew = True
        return reach == Dset

    def killed(self, D):
        return any(self.ladder_dies(D, x) for x in D)

    def complement_closed(self, D):
        """Factor-ladder criterion for the complement of D."""
        return self.rooted(D) and not self.killed(D)

    # -- configuration recognizers on subsets
    def hooks(self, D):
        Dset = frozenset(D)
        found = []
        for b in Dset:
            a = self.tau.get(b)
            if a is None or a not in Dset or a == b:
                continue
            preds_b = self.inn[b] & Dset
            if len(preds_b) != 1:
                continue
            (u,) = preds_b
            if u == a or u in self.proj:
                continue
            if self.inn[u] & Dset == {a}:
                found.append((a, u, b))
        return found

    def double_hooks(self, D):
        hk = self.hooks(D)
        found = []
        for (P, u1, u2) in hk:
            if P not in self.proj:
                continue
            for (a, b, u3) in hk:
                if (a, b) == (u1, u2) and len({P, u1, u2, u3}) == 4:
                    found.append((P, u1, u2, u3))
        return found

    def f_labels(self, D):
        Dset = frozenset(D)
        found = []
        for P, a, c, z in permutations(Dset):
            if P not in self.proj or {a, c, z} & self.proj:
                continue
            need = ((P, a), (a, c), (c, a), (c, z), (z, c))
            if not all(arc in self.arrows for arc in need):
                continue
            if (P, z) in self.arrows:
                continue
            if self.tau.get(z) != a or self.tau.get(c) != c:
                continue
            if self.tau.get(a) in Dset and self.tau.get(a) != z:
                continue
            if self.inn[z] & Dset != {c} or self.inn[c] & Dset != {a, z}:
                continue
            found.append((P, a, c, z))
        return found

    def t_labels(self, D):
        Dset = frozenset(D)
        found = []
        for P, A1, A2, x in permutations(Dset):
            if P not in self.proj or {A1, A2, x} & self.proj:
                continue
            if (A1, P) not in self.arrows:
                continue
            if self.tau.get(A1) != P or self.tau.get(A2) != A1:
                continue
            if self.tau.get(x) in Dset:
                continue
            if self.inn[A1] & Dset != {A2}:
                continue
            if self.inn[A2] & Dset != {P, x}:
                continue
            if self.inn[x] & Dset != {A1}:
                continue
            found.append((P, A1, A2, x))
        return found

    # -- admissible triples and their m-terms
    def admissible_triples(self):
        found = []
        for b, a in self.tau.items():
            if a == b:
                continue
            for u in self.inn[b]:
                if u in (a, b) or u in self.proj:
                    continue
                if (a, u) not in self.arrows:
                    continue
                # induced predecessor sets {a} at u and {u} at b
                if (b, u) in self.arrows or (a, b) in self.arrows:
                    continue
                found.append((a, u, b))
        return found

    # -- sigma orbits with occurrence indexing
    def sigma(self, arc):
        c, d = arc
        if d in self.proj:
            return None
        return (self.tau[d], c)

    def sigma_inv(self, arc):
        c, d = arc
        tv = [w for w, v in self.tau.items() if v == c]
        if not tv:
            return None
        return (d, tv[0])

    def orbits(self):
        """Return (chains, cycles).  A chain is a list of arrows
        [beta_0, ..., beta_{L-1}] with beta_{e+1} = sigma(beta_e); a cycle is
        the analogous cyclic list."""
        seen = set()
        chains, cycles = [], []
        for arc in sorted(self.arrows):
            if arc in seen:
                continue
            # walk backwards to the start or detect a cycle
            start = arc
            visited = {arc}
            is_cycle = False
            while True:
                prev = self.sigma_inv(start)
                if prev is None:
                    break
                if prev in visited:
                    is_cycle = True
                    break
                visited.add(prev)
                start = prev
            orbit = [start]
            while True:
                nxt = self.sigma(orbit[-1])
                if nxt is None or (is_cycle and nxt == orbit[0]):
                    break
                assert nxt not in seen
                orbit.append(nxt)
            seen.update(orbit)
            (cycles if is_cycle else chains).append(orbit)
        return chains, cycles


def chain_vertices(chain):
    """Occurrence list y_0..y_L for a chain [beta_0..beta_{L-1}],
    beta_e = (y_{e+1} -> y_e)."""
    ys = [chain[0][1]]
    for arc in chain:
        ys.append(arc[0])
    return ys


def u_value(side, H_ys, L, C_data, diagonal_ok=True):
    """The displayed U_q value for hook chain occurrences H_ys against C.

    C_data is ("chain", xs) with occurrence list x_0..x_M, or
    ("cycle", xs) with one period of target occurrences."""
    kind, xs = C_data
    if kind == "chain":
        M = len(xs) - 1
        z = lambda f, e: 1 if 0 <= f <= M and 0 <= e <= L and xs[f] == H_ys[e] else 0
    else:
        period = len(xs)
        z = lambda f, e: 1 if 0 <= e <= L and xs[f % period] == H_ys[e] else 0
    if kind == "cycle":
        if L >= 5:
            return sum(z(f, L - 3) + z(f, L - 2) for f in range(len(xs)))
        if L == 3:
            return sum(z(f, 0) + z(f, 1) for f in range(len(xs)))
        if L == 4:
            return sum(z(f, 1) + z(f, 2) for f in range(len(xs)))
        return 0
    M = len(xs) - 1
    if L >= 5:
        first = sum(z(M - 2, e) for e in range(2, L - 3))
        second = sum(z(f, L - 3) + z(f, L - 2) for f in range(2, M - 1))
        return first + second
    if L == 3:
        return (-z(M - 2, 0) - z(M - 2, 1)
                + sum(z(f, 0) + z(f, 1) for f in range(1, M)))
    if L == 4:
        return (-z(M - 2, 1)
                + sum(z(f, 1) + z(f, 2) for f in range(1, M)))
    return 0


# ------------------------------------------------------------ per-side report

def side_report(side, name):
    side.sanity()
    n = side.n
    report = {}

    # rooted counts and killed counts (C3-C5 ingredients)
    rooted_counts = [0] * 5
    killed_counts = {3: 0, 4: 0}
    closed_counts = [0] * 5
    W4 = B4 = F4 = T4 = 0
    t_configs = []
    double_configs = []
    for j in range(0, 5):
        for D in combinations(range(n), j):
            if not side.rooted(D):
                continue
            rooted_counts[j] += 1
            killed = side.killed(D)
            if not killed:
                closed_counts[j] += 1
            hk = side.hooks(D)
            if j == 3:
                if killed:
                    killed_counts[3] += 1
                    assert len(hk) == 1 and hk[0][0] in side.proj, (name, D)
                else:
                    assert not [h for h in hk if h[0] in side.proj], (name, D)
            if j == 4:
                fs = side.f_labels(D)
                ts = side.t_labels(D)
                doubles = side.double_hooks(D)
                W4 += len(hk)
                assert len(hk) <= 2, (name, D)
                if len(hk) == 2:
                    assert len(doubles) == 1, (name, D)
                if doubles:
                    B4 += 1
                    double_configs.append(doubles[0])
                    assert len(doubles) == 1
                if fs:
                    F4 += 1
                    assert len(fs) == 1 and not ts and not hk
                if ts:
                    T4 += 1
                    assert len(ts) == 1 and not fs and not hk
                    t_configs.append(ts[0])
                if killed:
                    killed_counts[4] += 1
                    assert bool(hk) or bool(fs) or bool(ts), (name, D)
                else:
                    assert not (hk or fs or ts), (name, D)
    # C5
    assert killed_counts[4] == W4 - B4 + F4 + T4, (name, killed_counts, W4, B4, F4, T4)

    # admissible triples and m-terms (C6, C7)
    triples = side.admissible_triples()
    q0 = sum(1 for (a, u, b) in triples if a in side.proj)
    assert q0 == killed_counts[3], (name, q0, killed_counts)

    chains, cycles = side.orbits()
    orbit_of = {}
    for idx, chain in enumerate(chains):
        for arc in chain:
            orbit_of[arc] = ("chain", idx)
    for idx, cycle in enumerate(cycles):
        for arc in cycle:
            orbit_of[arc] = ("cycle", idx)

    e_pair = Counter()
    m_pair = {j: Counter() for j in (1, 2, 3, 4)}
    prelim_pair = Counter()
    rfix_pair = Counter()
    t_pair = Counter()
    b_chain = Counter()
    coverage = Counter()
    proj_count = len(side.proj)

    for h in triples:
        a, u, b = h
        A = set(side.inn[u])
        B = set(side.inn[b])
        assert side.out[a] == side.inn[b], (name, h)
        assert not (A & B), (name, h)
        assert not (side.out[u] & side.out[b]), (name, h)
        H = orbit_of[(a, u)]
        signed = 0
        if a in side.proj:
            for z in A & side.proj:
                C = orbit_of[(z, u)]
                e_pair[H, C] -= 1
                m_pair[1][H, C] += 1
                signed -= 1
                coverage["m1_diag" if C == H else "m1_offdiag"] += 1
            for z in B & side.proj:
                C = orbit_of[(z, b)]
                e_pair[H, C] -= 1
                m_pair[2][H, C] += 1
                signed -= 1
                coverage["m2_diag" if C == H else "m2_offdiag"] += 1
            # preliminary m3 terms and blockers (C6)
            for source in (u, b):
                for z in side.out[source]:
                    if z in side.proj or z in (a, u, b):
                        continue
                    arc = (source, z)
                    C = orbit_of[arc]
                    prelim_pair[H, C] += 1
                    blockers = [v for v in (u, b) if (z, v) in side.arrows]
                    if not blockers:
                        e_pair[H, C] += 1
                        m_pair[3][H, C] += 1
                        signed += 1
                        coverage["exit_survives"] += 1
                        continue
                    assert len(blockers) == 1, (name, h, z)
                    blocker = blockers[0]
                    if source == u:
                        assert blocker == u, (name, h, z)
                        assert side.tau.get(u) == u or side.tau.get(z) == z
                        rfix_pair[H, C] += 1
                        coverage["exit_fixed_return"] += 1
                    else:
                        assert blocker == u, (name, h, z)
                        if side.tau.get(z) == u:
                            coverage["exit_diagonal_return"] += 1
                        else:
                            assert side.tau.get(u) == b, (name, h, z)
                            assert side.t_labels((a, u, b, z)), (name, h, z)
                            coverage["exit_T"] += 1
        else:
            for z in (side.inn[a] & side.proj) - A - B:
                C = orbit_of[(z, a)]
                e_pair[H, C] += 1
                m_pair[4][H, C] += 1
                signed += 1
                coverage["m4_diag" if C == H else "m4_offdiag"] += 1
        # C7: fourth-vertex count against direct enumeration
        direct = 0
        for z in range(n):
            if z in (a, u, b):
                continue
            D = (a, u, b, z)
            if side.rooted(D) and h in side.hooks(D):
                direct += 1
        expected = proj_count + signed if a in side.proj else signed
        assert direct == expected, (name, h, direct, expected)

    # every T configuration determines a unique (H, C) (C9 ingredient)
    for (P, A1, A2, x) in t_configs:
        H = orbit_of[(P, A2)]
        C = orbit_of[(A1, x)]
        t_pair[H, C] += 1
    # double hooks attach to their wall chain
    for (P, u1, u2, u3) in double_configs:
        H = orbit_of[(P, u1)]
        assert H == orbit_of[(u1, u2)], (name, P, u1, u2, u3)
        assert H[0] == "chain"
        b_chain[H] += 1

    # C8: wall decomposition
    assert W4 == proj_count * q0 + sum(e_pair.values()), (
        name, W4, proj_count, q0, sum(e_pair.values()))

    coverage.update({f"chain_L{len(chain)}": 1 for chain in chains})
    report.update(
        rooted=rooted_counts,
        killed3=killed_counts[3],
        killed4=killed_counts[4],
        closed=closed_counts,
        W4=W4, B4=B4, F4=F4, T4=T4, q0=q0,
        n_chains=len(chains), n_cycles=len(cycles),
        coverage=dict(coverage),
    )
    machinery = dict(
        chains=chains, cycles=cycles, orbit_of=orbit_of,
        e_pair=e_pair, m_pair=m_pair, prelim_pair=prelim_pair,
        rfix_pair=rfix_pair, t_pair=t_pair, b_chain=b_chain,
    )
    return report, machinery


def orbit_key(kind_idx, machinery, reverse):
    """Canonical cross-side key: the underlying unoriented arrow set."""
    kind, idx = kind_idx
    orbit = (machinery["chains"][idx] if kind == "chain"
             else machinery["cycles"][idx])
    arcs = frozenset((b, a) for (a, b) in orbit) if reverse else frozenset(orbit)
    return (kind, arcs)


def pair_table(machinery, counter_name, reverse):
    table = {}
    for (H, C), value in machinery[counter_name].items():
        key = (orbit_key(H, machinery, reverse), orbit_key(C, machinery, reverse))
        table[key] = table.get(key, 0) + value
    return table


def orbit_identities(side, machinery, name):
    """C9 checks within one side; returns U values keyed for cross-side use."""
    chains = machinery["chains"]
    cycles = machinery["cycles"]
    e_pair = machinery["e_pair"]
    prelim_pair = machinery["prelim_pair"]
    rfix_pair = machinery["rfix_pair"]
    t_pair = machinery["t_pair"]
    b_chain = machinery["b_chain"]
    m_pair = machinery["m_pair"]

    u_table = {}
    for hi, chain in enumerate(chains):
        H = ("chain", hi)
        L = len(chain)
        ys = chain_vertices(chain)
        if L < 3:
            # no wall triple; only m4 terms could attach, U tables trivial
            pass
        for ci, other in enumerate(chains):
            C = ("chain", ci)
            xs = chain_vertices(other)
            u = u_value(side, ys, L, ("chain", xs))
            u_table[H, C] = u
            if C != H:
                lhs = e_pair.get((H, C), 0) + t_pair.get((H, C), 0)
                rhs = u - rfix_pair.get((H, C), 0)
                assert lhs == rhs, (name, "3.1", hi, ci, lhs, rhs)
        for ci, cyc in enumerate(cycles):
            C = ("cycle", ci)
            xs = [arc[1] for arc in cyc]
            u = u_value(side, ys, L, ("cycle", xs))
            u_table[H, C] = u
            lhs = e_pair.get((H, C), 0) + t_pair.get((H, C), 0)
            rhs = u - rfix_pair.get((H, C), 0)
            assert lhs == rhs, (name, "3.1-cyclic-C", hi, ci, lhs, rhs)
        # diagonal identities
        Hpair = (H, H)
        u = u_table.get(Hpair, 0)
        e_hh = e_pair.get(Hpair, 0)
        b_h = b_chain.get(H, 0)
        if L >= 5:
            c_x = m_pair[4].get(Hpair, 0)
            r_x = prelim_pair.get(Hpair, 0)
            assert u == c_x + r_x, (name, "4.1", hi, u, c_x, r_x)
            assert m_pair[1].get(Hpair, 0) == 1, (name, "m1", hi)
            assert m_pair[2].get(Hpair, 0) == 0, (name, "m2", hi)
            assert e_hh - b_h == u - 2, (name, "4.2", hi, e_hh, b_h, u)
        elif L == 3:
            assert e_hh - b_h == -1, (name, "4.2-L3", hi, e_hh, b_h)
        elif L == 4:
            assert e_hh - b_h == 0, (name, "4.2-L4", hi, e_hh, b_h)
        else:
            assert e_hh == b_h == 0, (name, "4.2-small", hi)
    # cyclic hook orbits: no B, no T contributions
    for hi, cyc in enumerate(cycles):
        H = ("cycle", hi)
        assert b_chain.get(H, 0) == 0
        assert not any(pair[0] == H for pair in t_pair), (name, "cyclic-T", hi)
    return u_table


def cross_side_checks(q_side, q_mach, s_side, s_mach, u_q, u_s, name):
    def full_table(machinery, u_table, reverse):
        out = {}
        for pair, value in u_table.items():
            H, C = pair
            key = (orbit_key(H, machinery, reverse),
                   orbit_key(C, machinery, reverse))
            out[key] = out.get(key, 0) + value
        return out

    uq = full_table(q_mach, u_q, reverse=False)
    us = full_table(s_mach, u_s, reverse=True)
    for key in set(uq) | set(us):
        assert uq.get(key, 0) == us.get(key, 0), (name, "raw balance", key)
    rq = pair_table(q_mach, "rfix_pair", reverse=False)
    rs = pair_table(s_mach, "rfix_pair", reverse=True)
    for key in set(rq) | set(rs):
        assert rq.get(key, 0) == rs.get(key, 0), (name, "Rfix balance", key)
    # cyclic hook orbits: per-pair e balance
    eq = pair_table(q_mach, "e_pair", reverse=False)
    es = pair_table(s_mach, "e_pair", reverse=True)
    for key in set(eq) | set(es):
        if key[0][0] == "cycle":
            assert eq.get(key, 0) == es.get(key, 0), (name, "cyclic e", key)


def run_case(name):
    vertices, arrows, relations = CORPUS[name]
    algebra = build(vertices, arrows, relations)
    inds, n, arcs, tau, proj, inj = ar_quiver(algebra)
    assert inj == set(range(n)) - set(tau.values()), name

    q_side = Side(n, arcs, tau, proj)
    s_arcs = {(b, a) for (a, b) in arcs}
    s_tau = {v: w for w, v in tau.items()}
    s_side = Side(n, s_arcs, s_tau, inj)

    q_report, q_mach = side_report(q_side, name + ":q")
    s_report, s_mach = side_report(s_side, name + ":s")

    u_q = orbit_identities(q_side, q_mach, name + ":q")
    u_s = orbit_identities(s_side, s_mach, name + ":s")
    cross_side_checks(q_side, q_mach, s_side, s_mach, u_q, u_s, name)

    # C3, C10
    assert q_report["rooted"] == s_report["rooted"], name
    assert q_report["killed3"] == s_report["killed3"], name
    assert q_report["killed4"] == s_report["killed4"], name
    assert (q_report["W4"] - q_report["B4"] + q_report["T4"]
            == s_report["W4"] - s_report["B4"] + s_report["T4"]), name
    assert q_report["F4"] == s_report["F4"], name

    # C2 and final closed-count equality from the module-theoretic oracle
    closure = Closure(inds, P_FIELD)
    oracle_q = [0] * 5
    oracle_s = [0] * 5
    for j in range(0, 5):
        if j > n:
            continue
        for D in combinations(range(n), j):
            K = frozenset(range(n)) - frozenset(D)
            oq = closure.is_quotient_closed(K)
            os_ = closure.is_sub_closed(K)
            assert oq == q_side.complement_closed(D), (name, "oracleQ", D)
            assert os_ == s_side.complement_closed(D), (name, "oracleS", D)
            oracle_q[j] += oq
            oracle_s[j] += os_
    assert oracle_q == [q_report["closed"][j] for j in range(5)], name
    assert oracle_s == [s_report["closed"][j] for j in range(5)], name
    assert oracle_q == oracle_s, (name, oracle_q, oracle_s)

    row = {
        "algebra": name,
        "n": n,
        "rooted": q_report["rooted"],
        "closed_cosize": oracle_q,
        "killed3": q_report["killed3"],
        "killed4": q_report["killed4"],
        "W4": q_report["W4"], "B4": q_report["B4"],
        "F4": q_report["F4"], "T4": q_report["T4"],
        "chains": q_report["n_chains"], "cycles": q_report["n_cycles"],
        "coverage_q": q_report["coverage"],
        "coverage_s": s_report["coverage"],
    }
    print(row)
    return row


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="comma-separated case names")
    parser.add_argument("--skip-artifact", action="store_true")
    args = parser.parse_args()
    names = args.only.split(",") if args.only else list(CORPUS)
    rows = [run_case(name) for name in names]
    if args.skip_artifact:
        print(f"all {len(rows)} selected algebras passed every assertion")
        return
    payload = {
        "date": datetime.now().astimezone().isoformat(),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/cosize_proof_ar_diagnostic.py"
        ),
        "field": f"GF({P_FIELD})",
        "checks": "C1-C10 as documented in the module docstring; all exact assertions",
        "cases": rows,
    }
    data_path = REPO / "data/op-invariance/cosize_proof_ar_diagnostic_v1.json"
    data_path.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {data_path}")
    print(f"all {len(rows)} corpus algebras passed every assertion")


if __name__ == "__main__":
    main()

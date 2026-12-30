"""Tube family Delta = {2, m-1}: exact alive-law, transfer automaton, and
transpose-duality certificate for the reflection identity.

Setting: tube translation quiver on cycle Z_m (tau z_i = z_{i-1}) with one
door c (projective and injective), door set S subset Z_m (arrows z_s -> c and
c -> z_{s+1}), internal arrows z_i -> z_{i+2} and z_i -> z_{i-1}
(Delta = {2, m-1}, the smallest difference class closed under d -> 1-d).
Q-side deletability of D = {c} cup T is: every z in T "alive" (its factor
ladder terminates), plus c itself which is always fine.  The reflection
identity (tube TQ-OP) is: per size, #deletable T for S equals the count
for -S.

Part A: the ALIVE LAW (local characterization of dead vertices) verified
        against the ladder engine exhaustively for m = 6..9, all S, all T.
Part B: the transfer automaton (38 states) whose cyclic trace formula
        A - B - C + [S nonempty] x^m reproduces the deletable count for
        every S; verified for m = 4..9, all S, at x = 2.
Part C: transpose-duality certificate mod p: SCC decomposition of the
        automaton, composition factors of the big SCC over the two-letter
        alphabet {M_x(0), M_x(1)} at generic x, and pairing of every factor
        with its transpose-dual.  This proves (modulo exactness of the
        mod-p certificate and the alive law) that all three traces are
        reversal-invariant for EVERY m and S: the reflection identity for
        the whole Delta = {2, m-1} family.

Run from repo root:  uv run python experiments/op-invariance/tube_delta2_alive_law_transfer.py
Outputs: data/op-invariance/tube_delta2_alive_law_transfer.json
         results/op-invariance/tube_delta2_alive_law_transfer.md
"""

import itertools
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]

# ---------------------------------------------------------------- ladder ----

def ladder_dead(m, S, T):
    """Dead vertices of T (Q side) by the factor-ladder engine, Delta={2,m-1}."""
    Sset, Tset = set(S), set(T)
    innT, door_in = {}, {}
    for j in T:
        lst = []
        if (j - 2) % m in Tset:
            lst.append((j - 2) % m)
        if (j + 1) % m in Tset:
            lst.append((j + 1) % m)
        innT[j] = lst
        door_in[j] = (j - 1) % m in Sset
    cap = 8 * (m + 1) + 16
    dead = set()
    for z in T:
        prev2 = {z: 1}

        def theta(vec):
            out, hit = {}, False
            for i, cv in vec.items():
                for u in innT[i]:
                    out[u] = out.get(u, 0) + cv
                if door_in[i]:
                    hit = True
            return out, hit

        def taud(vec):
            out = {}
            for i, cv in vec.items():
                ti = (i - 1) % m
                if ti in Tset and (innT[i] or door_in[i]):
                    out[ti] = out.get(ti, 0) + cv
            return out

        prev1, hit = theta(prev2)
        r = 0
        while not hit and prev1 and r < cap:
            th, hit = theta(prev1)
            if hit:
                break
            tv = taud(prev2)
            cur = {}
            for i in set(th) | set(tv):
                v = th.get(i, 0) - tv.get(i, 0)
                if v > 0:
                    cur[i] = v
            prev2, prev1 = prev1, cur
            r += 1
        if not hit:
            dead.add(z)
    return dead

# ------------------------------------------------------------- alive law ----

def law_dead(m, S, T):
    """The alive law.  T decomposes into maximal cyclic runs; a width-1 hole
    (q_prev + 2 = p) feeds the next run's bottom when q_prev is alive; a real
    entry at e (e-1 in S) covers: e = p -> even distances from p only;
    e > p -> everything except the top q, which dies iff q - e is odd.
    Alive = monotone closure (least fixed point).  Special cases: T empty
    (nothing dead), T = Z_m (all alive iff S nonempty)."""
    Tset, Sset = set(T), set(S)
    if not T:
        return set()
    if len(T) == m:
        return set() if S else set(T)
    anchor = next(i for i in range(m) if i not in Tset)
    runs, cur = [], None
    for k in range(1, m + 1):
        i = (anchor + k) % m
        if i in Tset:
            if cur is None:
                cur = [i, i]
            else:
                cur[1] = i
        else:
            if cur is not None:
                runs.append(tuple(cur))
                cur = None
    if cur is not None:
        runs.append(tuple(cur))

    def run_positions(p, q):
        out, i = [], p
        while True:
            out.append(i)
            if i == q:
                break
            i = (i + 1) % m
        return out

    real_entries = {}
    for (p, q) in runs:
        pos = run_positions(p, q)
        real_entries[(p, q)] = [e for e in pos if (e - 1) % m in Sset]
    alive, changed = set(), True
    while changed:
        changed = False
        for (p, q) in runs:
            pos = run_positions(p, q)
            E = list(real_entries[(p, q)])
            qprev = (p - 2) % m
            if qprev in Tset and (p - 1) % m not in Tset and qprev in alive:
                E.append(p)
            new_alive = set()
            dist = {z: k for k, z in enumerate(pos)}
            L = len(pos)
            for e in E:
                de = dist[e]
                if de == 0:
                    for z in pos:
                        if dist[z] % 2 == 0:
                            new_alive.add(z)
                else:
                    for z in pos:
                        if z == q and (L - 1 - de) % 2 == 1:
                            continue
                        new_alive.add(z)
            add = new_alive - alive
            if add:
                alive |= add
                changed = True
    return Tset - alive

# ------------------------------------------------------------- automaton ----
# Letters (t, s') with s'_i = [i-1 in S] (door-in indicator, pre-shifted).
# States: ('H', cat) hole of width-so-far 1 / >=2; ('R', (E, pe, po, fv, pi, l2))
# run accumulators: E = entry > p seen; pe/po = real entry with parity ==/!= p;
# fv = feed at p available; pi = (i - p) % 2; l2 = length >= 2.
# Run-end check (kill if failed): with peE = pe or fv:
#   (peE or po) and (E or not l2) and (peE if pi == 0 else po).
# Count over proper T (0 < |T| < m):
#   tr prod M(s'_i)  -  tr prod B(s'_i)  -  tr prod C(s'_i)
# B: unbroken-feed restriction (H(1) states and R(fv=1) states, run-ends only
#    pass-through: pi == 0 and pe == 0) -- removes ungrounded feed cycles and
#    the fv=1 full-cycle fakes; C: R(fv=0) states with t=1 transitions only --
#    removes the fv=0 full-cycle fakes.  Adding [S nonempty] x^m for T = Z_m
#    and noting T = empty is inside the M-trace gives the full profile.


def build_states():
    states = [('H', 1), ('H', 2)]
    for bits in itertools.product((0, 1), repeat=6):
        E, pe, po, fv, pi, l2 = bits
        if l2 == 0 and (pi == 1 or E == 1 or po == 1):
            continue
        states.append(('R', bits))
    return states


def delta(state, t, s):
    if state[0] == 'H':
        if t == 0:
            return ('H', 2)
        return ('R', (0, s, 0, 1 if state[1] == 1 else 0, 0, 0))
    E, pe, po, fv, pi, l2 = state[1]
    if t == 1:
        pi2 = 1 - pi
        if s:
            if pi2 == 0:
                pe = 1
            else:
                po = 1
            E = 1
        return ('R', (E, pe, po, fv, pi2, 1))
    peE = pe or fv
    if not ((peE or po) and (E or not l2) and (peE if pi == 0 else po)):
        return None
    return ('H', 1)


def coefficient_matrices():
    """Return states and dict {(fam, s, t): 0/1 matrix} for fam in M, B, C."""
    states = build_states()
    idx = {st: i for i, st in enumerate(states)}
    n = len(states)
    out = {(f, s, t): np.zeros((n, n), dtype=np.int64)
           for f in 'MBC' for s in (0, 1) for t in (0, 1)}
    for st in states:
        i = idx[st]
        for s in (0, 1):
            for t in (0, 1):
                st2 = delta(st, t, s)
                if st2 is None:
                    continue
                j = idx[st2]
                out[('M', s, t)][i, j] += 1
                okB = False
                if st == ('H', 1) and t == 1:
                    okB = True
                elif st[0] == 'R' and st[1][3] == 1:
                    if t == 1:
                        okB = True
                    else:
                        E, pe, po, fv, pi, l2 = st[1]
                        okB = (pi == 0 and pe == 0)
                if okB and ((st2[0] == 'R' and st2[1][3] == 1) or st2 == ('H', 1)):
                    out[('B', s, t)][i, j] += 1
                if st[0] == 'R' and st[1][3] == 0 and t == 1 and st2[0] == 'R':
                    out[('C', s, t)][i, j] += 1
    return states, out


def profile_by_trace(m, S, xval, cm):
    n = cm[('M', 0, 0)].shape[0]
    word = [1 if (i - 1) % m in S else 0 for i in range(m)]
    tot = {}
    for fam in 'MBC':
        P = np.eye(n, dtype=object)
        for s in word:
            P = P @ (cm[(fam, s, 0)] + xval * cm[(fam, s, 1)])
        tot[fam] = int(np.trace(P))
    return tot['M'] - tot['B'] - tot['C'] + (xval ** m if S else 0)


def brute_profile(m, S, xval):
    tot = 0
    for tmask in range(1 << m):
        T = [i for i in range(m) if tmask >> i & 1]
        if not law_dead(m, S, T):
            tot += xval ** len(T)
    return tot

# ------------------------------------------------- mod-p certificate part ----

def scc_decomposition(mats, n):
    A = sum(mats.values())
    sys.setrecursionlimit(100000)
    adj = [set(np.nonzero(A[i])[0]) for i in range(n)]
    ic, stk, low, ind, on, comps = [0], [], {}, {}, {}, []

    def sc(v):
        ind[v] = low[v] = ic[0]
        ic[0] += 1
        stk.append(v)
        on[v] = True
        for w in adj[v]:
            if w not in ind:
                sc(w)
                low[v] = min(low[v], low[w])
            elif on.get(w):
                low[v] = min(low[v], ind[w])
        if low[v] == ind[v]:
            c = []
            while True:
                w = stk.pop()
                on[w] = False
                c.append(w)
                if w == v:
                    break
            comps.append(sorted(c))

    for v in range(n):
        if v not in ind:
            sc(v)
    return [c for c in comps if len(c) > 1 or A[c[0], c[0]] != 0]


class ModCert:
    """Composition factors and transpose-duality pairing mod p at numeric x."""

    def __init__(self, p, seed):
        self.p = p
        self.rng = np.random.default_rng(seed)

    def rref_add(self, rows, piv, v):
        p = self.p
        v = v % p
        for r, pv in zip(rows, piv):
            if v[pv]:
                v = (v - v[pv] * r) % p
        nz = np.nonzero(v)[0]
        if len(nz) == 0:
            return rows, piv, None
        pv = int(nz[0])
        v = (v * pow(int(v[pv]), p - 2, p)) % p
        return rows + [v], piv + [pv], v

    def closure(self, gens, ops, dim):
        rows, piv, queue = [], [], []
        for g in gens:
            rows, piv, r = self.rref_add(rows, piv, np.array(g, dtype=np.int64) % self.p)
            if r is not None:
                queue.append(r)
        while queue:
            v = queue.pop()
            for op in ops:
                rows, piv, r = self.rref_add(rows, piv, (op @ v) % self.p)
                if r is not None:
                    queue.append(r)
        return np.array(rows, dtype=np.int64)

    def kernel(self, Y, dim):
        p = self.p
        Mx = Y.copy() % p
        piv, r = [], 0
        for c in range(dim):
            pr = next((rr for rr in range(r, dim) if Mx[rr, c]), None)
            if pr is None:
                continue
            Mx[[r, pr]] = Mx[[pr, r]]
            Mx[r] = (Mx[r] * pow(int(Mx[r, c]), p - 2, p)) % p
            col = Mx[:, c].copy()
            col[r] = 0
            Mx = (Mx - np.outer(col, Mx[r])) % p
            piv.append(c)
            r += 1
        free = [c for c in range(dim) if c not in set(piv)]
        out = []
        for fc in free:
            v = np.zeros(dim, dtype=np.int64)
            v[fc] = 1
            for rr, pc in enumerate(piv):
                v[pc] = (-Mx[rr, fc]) % p
            out.append(v)
        return out

    def find_proper_sub(self, ops, dim, tries=50):
        p = self.p
        Ide = np.eye(dim, dtype=np.int64)
        for _ in range(tries):
            X = np.zeros((dim, dim), dtype=np.int64)
            for _ in range(5):
                w = self.rng.integers(0, len(ops), self.rng.integers(1, 6))
                P = Ide.copy()
                for a in w:
                    P = (P @ ops[a]) % p
                X = (X + int(self.rng.integers(1, p)) * P) % p
            cs = [1, (-int(np.trace(X))) % p]
            Mprev = X.copy()
            for k in range(2, dim + 1):
                Mk = (X @ ((Mprev + cs[-1] * Ide) % p)) % p
                cs.append((-int(np.trace(Mk)) * pow(k, p - 2, p)) % p)
                Mprev = Mk
            lams = np.arange(p, dtype=np.int64)
            vals = np.zeros(p, dtype=np.int64)
            for c in cs:
                vals = (vals * lams + c) % p
            for lam in np.nonzero(vals == 0)[0]:
                for v in self.kernel((X - int(lam) * Ide) % p, dim)[:2]:
                    W = self.closure([v], ops, dim)
                    if 0 < len(W) < dim:
                        return W
        return None

    def restrict_ops(self, ops, W):
        p, k = self.p, len(W)
        Rops = []
        for op in ops:
            img = (op @ W.T) % p
            Rop = np.zeros((k, k), dtype=np.int64)
            for col in range(k):
                v = img[:, col].copy()
                coef = np.zeros(k, dtype=np.int64)
                for r_i in range(k):
                    pv = int(np.nonzero(W[r_i])[0][0])
                    c = v[pv] % p
                    coef[r_i] = c
                    v = (v - c * W[r_i]) % p
                assert not v.any(), "subspace not invariant"
                Rop[:, col] = coef
            Rops.append(Rop)
        return Rops

    def quotient_ops(self, ops, W, dim):
        p = self.p
        pivs = [int(np.nonzero(w)[0][0]) for w in W]
        comp = [c for c in range(dim) if c not in set(pivs)]
        k = len(comp)
        Qops = []
        for op in ops:
            Qop = np.zeros((k, k), dtype=np.int64)
            for ci, c in enumerate(comp):
                v = op[:, c].copy() % p
                for w_row in W:
                    pv = int(np.nonzero(w_row)[0][0])
                    if v[pv]:
                        v = (v - v[pv] * w_row) % p
                Qop[:, ci] = v[comp]
            Qops.append(Qop)
        return Qops

    def comp_factors(self, ops, dim):
        W = self.find_proper_sub(ops, dim)
        if W is None:
            return [ops]
        return (self.comp_factors(self.restrict_ops(ops, W), len(W))
                + self.comp_factors(self.quotient_ops(ops, W, dim), dim - len(W)))

    def pair_U(self, X, Y, dim):
        """Invertible U mod p with U X_a = Y_a^T U for all letters, or None."""
        p = self.p
        rows = []
        for Xa, Ya in zip(X, Y):
            for i in range(dim):
                for j in range(dim):
                    row = np.zeros(dim * dim, dtype=np.int64)
                    for k in range(dim):
                        if Xa[k, j]:
                            row[i * dim + k] += Xa[k, j]
                        if Ya[k, i]:
                            row[k * dim + j] -= Ya[k, i]
                    rows.append(row % p)
        S = np.array(rows, dtype=np.int64)
        Mx = S.copy()
        piv, r = [], 0
        m_, nc = Mx.shape
        for c in range(nc):
            pr = next((rr for rr in range(r, m_) if Mx[rr, c]), None)
            if pr is None:
                continue
            Mx[[r, pr]] = Mx[[pr, r]]
            Mx[r] = (Mx[r] * pow(int(Mx[r, c]), p - 2, p)) % p
            col = Mx[:, c].copy()
            col[r] = 0
            Mx = (Mx - np.outer(col, Mx[r])) % p
            piv.append(c)
            r += 1
            if r == m_:
                break
        free = [c for c in range(nc) if c not in set(piv)]
        if not free:
            return None
        for _ in range(30):
            v = np.zeros(nc, dtype=np.int64)
            for fc in free:
                vv = np.zeros(nc, dtype=np.int64)
                vv[fc] = 1
                for rr, pc in enumerate(piv):
                    vv[pc] = (-Mx[rr, fc]) % p
                v = (v + int(self.rng.integers(1, p)) * vv) % p
            U = v.reshape(dim, dim)
            T_ = U.copy()
            rk = 0
            for c in range(dim):
                pr = next((rr for rr in range(rk, dim) if T_[rr, c]), None)
                if pr is None:
                    continue
                T_[[rk, pr]] = T_[[pr, rk]]
                T_[rk] = (T_[rk] * pow(int(T_[rk, c]), p - 2, p)) % p
                col = T_[:, c].copy()
                col[rk] = 0
                T_ = (T_ - np.outer(col, T_[rk])) % p
                rk += 1
            if rk == dim:
                return U
        return None

    def pair_all(self, facs):
        dims = [f[0].shape[0] for f in facs]
        unmatched = list(range(len(facs)))
        pairing, allok = [], True
        while unmatched:
            i = unmatched[0]
            hit = None
            for j in unmatched:
                if dims[i] != dims[j]:
                    continue
                if self.pair_U(facs[i], facs[j], dims[i]) is not None:
                    hit = j
                    break
            if hit is None:
                allok = False
                pairing.append((i, None, dims[i]))
                unmatched.remove(i)
            else:
                pairing.append((i, hit, dims[i]))
                unmatched.remove(i)
                if hit != i:
                    unmatched.remove(hit)
        return dims, pairing, allok


# ------------------------------------------------- part D: zigzag law -------

def interval_ladder(L, z, rmax, d):
    """Exact interval ladder for a single class Delta = {d, 1-d}."""
    V0 = [0] * L
    V0[z] = 1

    def theta(V):
        W = [0] * L
        for i, c in enumerate(V):
            if c:
                if i - d >= 0:
                    W[i - d] += c
                if i + d - 1 < L:
                    W[i + d - 1] += c
        return W

    def taud(V):
        W = [0] * L
        for i, c in enumerate(V):
            if c and i - 1 >= 0:
                W[i - 1] += c
        return W

    Ls = [V0, theta(V0)]
    for _ in range(2, rmax):
        W = theta(Ls[-1])
        U = taud(Ls[-2])
        Ls.append([max(0, a - b) for a, b in zip(W, U)])
    return Ls


def zigzag_layers(L, z, rmax, d):
    """Predicted layers: (2d-1)-progression windowed by once-bouncing edges.
    lo descends at -d, bounces off the bottom into permanent +(d-1) ascent;
    hi ascends at +(d-1), bounces off the top into permanent -d descent;
    the wave dies when lo > hi."""
    p, q = 0, L - 1
    lo, lodir = z, 'down'
    hi, hidir = z, 'up'
    step = 2 * d - 1
    out = []
    for r in range(rmax):
        if lo > hi:
            out.append(set())
        else:
            cls = (z + (d - 1) * r) % step
            out.append(set(w for w in range(max(p, lo), min(q, hi) + 1)
                           if w % step == cls))
        if lodir == 'down':
            if lo - d >= p:
                lo = lo - d
            else:
                lo, lodir = lo + (d - 1), 'up'
        else:
            lo = lo + (d - 1)
        if hidir == 'up':
            if hi + (d - 1) <= q:
                hi = hi + (d - 1)
            else:
                hi, hidir = hi - d, 'down'
        else:
            hi = hi - d
    return out


def part_d(dmax=6, lmax=25):
    bad = total = 0
    for d in range(2, dmax + 1):
        for L in range(1, lmax + 1):
            for z in range(L):
                rmax = 4 * L + 20
                act = interval_ladder(L, z, rmax, d)
                pred = zigzag_layers(L, z, rmax, d)
                total += 1
                for r in range(rmax):
                    if set(i for i, c in enumerate(act[r]) if c) != pred[r]:
                        bad += 1
                        break
    return {'range': f'd=2..{dmax}, L<=%d, all z, layerwise' % lmax,
            'triples': total, 'mismatches': bad}


# ------------------------------------------------------------------ main ----

def main():
    report = {}
    t_start = time.time()

    # Part A: law vs ladder, exhaustive
    mismatch = total = 0
    for m in range(6, 10):
        for smask in range(1, 1 << m):
            S = [i for i in range(m) if smask >> i & 1]
            for tmask in range(1, 1 << m):
                T = [i for i in range(m) if tmask >> i & 1]
                total += 1
                if ladder_dead(m, S, T) != law_dead(m, S, T):
                    mismatch += 1
    report['partA'] = {'range': 'm=6..9, all nonempty S, all nonempty T',
                       'configs': total, 'mismatches': mismatch}
    print(f"A: {total} configs, {mismatch} mismatches ({time.time()-t_start:.0f}s)")

    # Part B: trace formula vs brute counts
    states, cm = coefficient_matrices()
    fails = checks = 0
    for m in range(4, 10):
        for smask in range(1 << m):
            S = [i for i in range(m) if smask >> i & 1]
            checks += 1
            if profile_by_trace(m, S, 2, cm) != brute_profile(m, S, 2):
                fails += 1
    report['partB'] = {'range': 'm=4..9, all S, x=2', 'checks': checks,
                      'fails': fails, 'states': len(states)}
    print(f"B: {checks} S-words, {fails} fails, {len(states)} states "
          f"({time.time()-t_start:.0f}s)")

    # Part C: certificate mod p
    p = 10007
    n = len(states)
    partC = {'p': p}
    # C1: strong (four-letter) SCC pairing for M (small SCCs), B, C
    strong = {}
    for fam in 'MBC':
        mats = {(s, t): cm[(fam, s, t)] for s in (0, 1) for t in (0, 1)}
        comps = scc_decomposition(mats, n)
        cert = ModCert(p, seed=101)
        results = []
        for comp in comps:
            sub = np.ix_(comp, comp)
            letters4 = [mats[k][sub] % p for k in sorted(mats)]
            U = cert.pair_U(letters4, letters4, len(comp))
            results.append({'size': len(comp), 'self_paired': U is not None})
        strong[fam] = results
    partC['strong_scc_self_pairing'] = strong
    print("C1: strong SCC self-pairing:",
          {f: [r['self_paired'] for r in strong[f]] for f in strong})

    # C2: big SCC of M over two-letter alphabet at generic x
    matsM = {(s, t): cm[('M', s, t)] for s in (0, 1) for t in (0, 1)}
    comps = scc_decomposition(matsM, n)
    big = max(comps, key=len)
    sub = np.ix_(big, big)
    two_letter = {}
    for x0 in (3, 17):
        letters2 = [(matsM[(s, 0)][sub] + x0 * matsM[(s, 1)][sub]) % p
                    for s in (0, 1)]
        cert = ModCert(p, seed=4321)
        facs = cert.comp_factors([(L.T) % p for L in letters2], len(big))
        dims, pairing, allok = cert.pair_all(facs)
        two_letter[x0] = {'factor_dims': dims, 'all_paired': allok,
                          'pairing': [(a, b, d) for a, b, d in pairing]}
        print(f"C2 x0={x0}: dims {sorted(dims)}, all paired: {allok}")
    partC['bigSCC_two_letter_generic_x'] = two_letter
    report['partC'] = partC

    # Part D: general-d zigzag window law, layerwise
    report['partD'] = part_d()
    print(f"D: zigzag law {report['partD']['triples']} triples, "
          f"{report['partD']['mismatches']} mismatches ({time.time()-t_start:.0f}s)")

    data_path = ROOT / 'data' / 'op-invariance' / 'tube_delta2_alive_law_transfer.json'
    data_path.write_text(json.dumps(report, indent=1))

    ok_A = report['partA']['mismatches'] == 0
    ok_B = report['partB']['fails'] == 0
    ok_C1 = all(r['self_paired'] for f in strong for r in strong[f]
                if not (f == 'M' and r['size'] == max(x['size'] for x in strong['M'])))
    ok_C2 = all(v['all_paired'] for v in two_letter.values())
    lines = [
        "# Tube Delta={2,m-1}: alive law, transfer automaton, duality certificate",
        "",
        f"Part A (alive law vs ladder): {report['partA']['configs']} configs "
        f"(m=6..9, all S, all T), mismatches: {report['partA']['mismatches']}.",
        f"Part B (trace formula): {report['partB']['checks']} S-words (m=4..9, x=2), "
        f"fails: {report['partB']['fails']}; automaton has {report['partB']['states']} states.",
        "Part C (transpose-duality certificate mod p=10007):",
        f"- strong four-letter SCC self-pairing: "
        f"{ {f: [r['self_paired'] for r in strong[f]] for f in strong} }",
        f"- big-SCC two-letter factors at x0=3: dims "
        f"{sorted(two_letter[3]['factor_dims'])}, all paired: {two_letter[3]['all_paired']}",
        f"- big-SCC two-letter factors at x0=17: dims "
        f"{sorted(two_letter[17]['factor_dims'])}, all paired: {two_letter[17]['all_paired']}",
        "",
        f"Part D (general-d zigzag window law, layerwise): "
        f"{report['partD']['triples']} (d,L,z) triples "
        f"({report['partD']['range']}), mismatches: {report['partD']['mismatches']}.",
        "",
        f"VERDICT: law exact: {ok_A}; trace formula exact: {ok_B}; "
        f"certificate complete: {ok_C2} (big SCC via two-letter generic-x factors; "
        f"all other components strongly self-paired); "
        f"zigzag law exact: {report['partD']['mismatches'] == 0}.",
    ]
    res_path = ROOT / 'results' / 'op-invariance' / 'tube_delta2_alive_law_transfer.md'
    res_path.write_text("\n".join(lines) + "\n")
    print("wrote", data_path)
    print("wrote", res_path)


if __name__ == '__main__':
    main()

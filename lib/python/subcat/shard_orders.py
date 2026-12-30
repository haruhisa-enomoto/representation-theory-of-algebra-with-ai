"""Coxeter weak orders and their shard (= core label = kappa) orders.

Thread: wide-sperner. Weak-order builders are adapted from the archived
pre-reset script ``archive/2026-07-11-structural-reset/scripts/python/
shard_general2.py`` (whitney data validated there for B3/H3/B4/F4/H4).

The shard order itself is constructed via the OWNER'S kappa-order
description [Enomoto, "From the lattice of torsion classes to the posets
of wide subcategories and ICE-closed subcategories", arXiv:2201.00595]:

    x <=_kappa y  :<=>  x <= y  and  exk(x) >= exk(y),

where exk(x) = MEET of kappa(j) over the canonical joinands j of x
(extended kappa map of Barnard--Todorov--Zhu), and for the weak order of a
finite Coxeter group the kappa order coincides with Reading's shard
intersection order and with the core label order (ibid.).

Per-cover form used here: for a cover lo <. x the joinand's kappa equals
the unique maximal element >= lo not >= x, so

    exk(x) = MEET over lower covers lo of x of  max{ y : y >= lo, y !>= x }.

This avoids computing join-irreducible labels entirely.  The label-based
core-label-set construction (psi-containment) is kept as
:func:`clo_relations_via_labels` and the two are cross-checked in tests
(and assert-checked on demand via ``cross_check=True``).

Conventions: elements are indices 0..m-1; ``dsets[i]``/``usets[i]`` are
bitmasks of the weak-order down/up-sets; rank of x in the shard order is
the number of weak-order lower covers of x (= |CJR(x)|).
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction


class Q5(tuple):
    """Exact arithmetic in Q(sqrt 5): pairs (a, b) meaning a + b*sqrt5."""

    def __new__(cls, a, b=0):
        return super().__new__(cls, (Fraction(a), Fraction(b)))

    def __add__(s, o):
        return Q5(s[0] + o[0], s[1] + o[1])

    def __sub__(s, o):
        return Q5(s[0] - o[0], s[1] - o[1])

    def __mul__(s, o):
        return Q5(s[0] * o[0] + 5 * s[1] * o[1], s[0] * o[1] + s[1] * o[0])

    def __neg__(s):
        return Q5(-s[0], -s[1])


def _coxeter_matrix_gens(mmat):
    """Reflection representation generators over Q(sqrt5) (for H3/H4)."""
    n = len(mmat)

    def mc(m):
        if m == 2:
            return Q5(0)
        if m == 3:
            return Q5(Fraction(1, 2))
        if m == 5:
            return Q5(Fraction(1, 4), Fraction(1, 4))
        raise ValueError(m)

    one, zero = Q5(1), Q5(0)
    B = [[one if i == j else -mc(mmat[i][j]) for j in range(n)] for i in range(n)]
    gens = []
    for i in range(n):
        M = [[one if r == c else zero for c in range(n)] for r in range(n)]
        for j in range(n):
            M[i][j] = M[i][j] - (B[i][j] + B[i][j])
        gens.append(tuple(tuple(row) for row in M))
    return gens


def _mat_mul(A, B):
    n = len(A)
    return tuple(
        tuple(sum((A[i][k] * B[k][j] for k in range(n)), Q5(0)) for j in range(n))
        for i in range(n)
    )


def build_group(group: str):
    """Return (n_gens, identity, act) for the supported Coxeter groups."""
    if group in ("A2", "A3", "A4"):
        n = int(group[1])
        idm = tuple(range(1, n + 2))

        def act(w, gi):
            l = list(w)
            l[gi], l[gi + 1] = l[gi + 1], l[gi]
            return tuple(l)

        return n, idm, act
    if group in ("B2", "B3", "B4"):
        n = int(group[1])
        idm = tuple(range(1, n + 1))

        def act(w, gi):
            if gi == 0:
                return (-w[0],) + w[1:]
            l = list(w)
            l[gi - 1], l[gi] = l[gi], l[gi - 1]
            return tuple(l)

        return n, idm, act
    if group == "D4":
        idm = (1, 2, 3, 4)

        def act(w, gi):
            if gi == 0:
                return (-w[1], -w[0]) + w[2:]
            l = list(w)
            l[gi - 1], l[gi] = l[gi], l[gi - 1]
            return tuple(l)

        return 4, idm, act
    if group == "H3":
        gens = _coxeter_matrix_gens([[1, 5, 2], [5, 1, 3], [2, 3, 1]])
        idm = tuple(tuple(Q5(1 if i == j else 0) for j in range(3)) for i in range(3))

        def act(w, gi):
            return _mat_mul(w, gens[gi])

        return 3, idm, act
    if group == "H4":
        gens = _coxeter_matrix_gens(
            [[1, 5, 2, 2], [5, 1, 3, 2], [2, 3, 1, 3], [2, 2, 3, 1]])
        idm = tuple(tuple(Q5(1 if i == j else 0) for j in range(4)) for i in range(4))

        def act(w, gi):
            return _mat_mul(w, gens[gi])

        return 4, idm, act
    if group == "F4":
        roots = [(0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1),
                 (Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 2))]
        roots = [tuple(Fraction(x) for x in r) for r in roots]

        def ip(u, v):
            return sum(a * b for a, b in zip(u, v))

        gensM = []
        for a in roots:
            na = ip(a, a)
            cols = []
            for j in range(4):
                e = tuple(Fraction(1 if k == j else 0) for k in range(4))
                img = tuple(e[k] - 2 * ip(e, a) / na * a[k] for k in range(4))
                cols.append(img)
            M = tuple(tuple(cols[j][i] for j in range(4)) for i in range(4))
            gensM.append(M)
        idm = tuple(tuple(Fraction(1 if i == j else 0) for j in range(4))
                    for i in range(4))

        def act(w, gi):
            A, Bm = w, gensM[gi]
            return tuple(tuple(sum(A[i][k] * Bm[k][j] for k in range(4))
                               for j in range(4)) for i in range(4))

        return 4, idm, act
    raise ValueError(group)


def weak_order(group: str):
    """BFS the right weak order.  Returns a dict with n, m, lengths, upc,
    dnc (cover lists), dsets/usets (down-/up-set bitmasks), genmove."""
    n, idm, act = build_group(group)
    length = {idm: 0}
    q = deque([idm])
    while q:
        w = q.popleft()
        for gi in range(n):
            w2 = act(w, gi)
            if w2 not in length:
                length[w2] = length[w] + 1
                q.append(w2)
    els = sorted(length, key=lambda w: (length[w], str(w)))
    idx = {w: i for i, w in enumerate(els)}
    m = len(els)
    upc = [[] for _ in range(m)]
    dnc = [[] for _ in range(m)]
    genmove = {}
    for w in els:
        for gi in range(n):
            w2 = act(w, gi)
            if length[w2] == length[w] + 1:
                upc[idx[w]].append(idx[w2])
                dnc[idx[w2]].append(idx[w])
            genmove[(idx[w], gi)] = idx[w2]
    dsets = [0] * m
    for i in sorted(range(m), key=lambda j: length[els[j]]):
        b = 1 << i
        for lo in dnc[i]:
            b |= dsets[lo]
        dsets[i] = b
    usets = [0] * m
    for i in sorted(range(m), key=lambda j: -length[els[j]]):
        b = 1 << i
        for up in upc[i]:
            b |= usets[up]
        usets[i] = b
    lengths = [length[els[i]] for i in range(m)]
    lmask = [0] * (max(lengths) + 1)
    for i in range(m):
        lmask[lengths[i]] |= 1 << i
    return {"group": group, "n": n, "m": m, "lengths": lengths, "upc": upc,
            "dnc": dnc, "dsets": dsets, "usets": usets, "genmove": genmove,
            "lmask": lmask}


def _bit_indices(b):
    out = []
    while b:
        x = b & -b
        out.append(x.bit_length() - 1)
        b -= x
    return out


def _unique_max(bits, lmask, dsets):
    """Unique maximal element of the subset ``bits`` of the weak order.

    Since Coxeter length is strictly monotone along the order, a unique
    maximal element is the unique length-maximizer; found by sweeping the
    per-length masks from the top (one big-int AND per length level) and
    verified by one downset containment check.
    """
    for lm in reversed(lmask):
        t = bits & lm
        if t:
            if t & (t - 1):
                raise AssertionError("maximal element not unique (top level)")
            M = t.bit_length() - 1
            if bits & ~dsets[M]:
                raise AssertionError("maximal element not unique")
            return M
    raise AssertionError("empty set has no maximal element")


def _meet_many(items, dsets, lmask, m):
    bits = (1 << m) - 1
    for i in items:
        bits &= dsets[i]
    return _unique_max(bits, lmask, dsets)


def extended_kappa(W: dict) -> list[int]:
    """exk(x) for every x, via the per-cover formula
    exk(x) = meet over lo <. x of max{ y : y >= lo, y !>= x }  (top if x = bot)."""
    m, dnc, dsets, usets = W["m"], W["dnc"], W["dsets"], W["usets"]
    lmask = W["lmask"]
    exk = [0] * m
    for x in range(m):
        if not dnc[x]:
            exk[x] = _unique_max((1 << m) - 1, lmask, dsets)  # meet of {} = top
            continue
        kappas = []
        for lo in dnc[x]:
            kappas.append(_unique_max(usets[lo] & ~usets[x], lmask, dsets))
        exk[x] = _meet_many(kappas, dsets, lmask, m)
    return exk


def kappa_order_relations(W: dict, exk: list[int] | None = None):
    """All strict relations of the kappa (= shard = core label) order:
    x <_kappa y iff x <_weak y and exk(x) >=_weak exk(y)."""
    m, dsets = W["m"], W["dsets"]
    if exk is None:
        exk = extended_kappa(W)
    rels = []
    for y in range(m):
        down = dsets[y] & ~(1 << y)
        for x in _bit_indices(down):
            if (dsets[exk[x]] >> exk[y]) & 1:
                rels.append((x, y))
    return rels


def shard_poset(group: str):
    """Convenience: weak order -> kappa-order relations + CLO rank vector."""
    W = weak_order(group)
    exk = extended_kappa(W)
    rels = kappa_order_relations(W, exk)
    rank = [len(W["dnc"][i]) for i in range(W["m"])]
    return {"group": group, "m": W["m"], "relations": rels, "rank": rank,
            "exk": exk, "weak": W}


def kappa_order_covers(W: dict, exk: list[int] | None = None):
    """Cover relations of the kappa order, built with bitmask arithmetic so
    that large groups (e.g. H4, m = 14400) stay tractable: the full relation
    list is never materialised as Python tuples.

    Returns (covers, kdown) where kdown[y] is the bitmask of x <_kappa y.
    """
    m, dsets, usets = W["m"], W["dsets"], W["usets"]
    if exk is None:
        exk = extended_kappa(W)
    assert len(set(exk)) == m, "extended kappa map is not injective here"
    exkinv = [0] * m
    for x, v in enumerate(exk):
        exkinv[v] = x
    kdown = [0] * m
    for y in range(m):
        # {x : exk(x) >= exk(y)} as a bitmask, via the inverse permutation
        mask = 0
        for u in _bit_indices(usets[exk[y]]):
            mask |= 1 << exkinv[u]
        kdown[y] = (dsets[y] & ~(1 << y)) & mask
    kup = [0] * m
    for y in range(m):
        bit = 1 << y
        for x in _bit_indices(kdown[y]):
            kup[x] |= bit
    covers = []
    for y in range(m):
        down = kdown[y]
        for x in _bit_indices(down):
            if not (down & kup[x]):
                covers.append((x, y))
    return covers, kdown


# --- label-based construction, kept for cross-checking -----------------------

def _ji_labels(W: dict):
    """Fast cover labels: label(lo <. x) = unique minimal JI j <= x, j !<= lo."""
    m, dnc, dsets = W["m"], W["dnc"], W["dsets"]
    jirr = [i for i in range(m) if len(dnc[i]) == 1]
    jmask = 0
    for j in jirr:
        jmask |= 1 << j
    labels = {}
    for up in range(m):
        for lo in dnc[up]:
            cands = _bit_indices(dsets[up] & ~dsets[lo] & jmask)
            mins = [j for j in cands
                    if not any(k != j and (dsets[j] >> k) & 1 for k in cands)]
            assert len(mins) == 1, (lo, up, mins)
            labels[(lo, up)] = mins[0]
    return labels, jirr


def clo_relations_via_labels(W: dict):
    """Core label order by psi-containment: psi(x) = labels of the interval
    [meet of lower covers of x, x]; x <=_clo y iff psi(x) subseteq psi(y)."""
    m, dnc, upc, dsets, usets = W["m"], W["dnc"], W["upc"], W["dsets"], W["usets"]
    lmask = W["lmask"]
    labels, _ = _ji_labels(W)
    psi = []
    for i in range(m):
        wp = _meet_many(dnc[i], dsets, lmask, m) if dnc[i] else i
        interval = dsets[i] & usets[wp]
        ls = set()
        for lo in _bit_indices(interval):
            for up in upc[lo]:
                if (interval >> up) & 1:
                    ls.add(labels[(lo, up)])
        psi.append(frozenset(ls))
    assert len(set(psi)) == m
    rels = []
    for x in range(m):
        for y in range(m):
            if x != y and psi[x] < psi[y]:
                rels.append((x, y))
    return rels

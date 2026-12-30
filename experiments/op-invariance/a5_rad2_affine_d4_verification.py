"""Engine verification: Nakayama A5 rad^2 = 0 realizes the minimal
infinite-type orbit graph, with the affine D~4 word and interval data.

Companion to orbit_graph_infinite_minimal.py, which proved by complete
knitting enumeration that no candidate AR quiver with at most 8 vertices
has a non-Dynkin orbit graph, and that exactly one such quiver exists at
9 vertices.  This script verifies on the QPA engine that the unique
candidate is realized by an actual algebra, and computes the
Coxeter-theoretic data used by the paper example:

  A = kQ/rad^2, Q: 1 -> 2 -> 3 -> 4 -> 5, k = GF(2), right modules
  (engine: qpa.QuotientAlgebra.truncated(field, quiver, 2)).

Checks, all exact:
  1. dim A = 9; the five projectives and five injectives have the
     expected dimension vectors.
  2. Knitting by tau = DTr from the injectives collects exactly 9
     pairwise nonisomorphic indecomposables, each verified
     indecomposable, containing all projectives and injectives.
  3. AR-closure: for every nonprojective X the almost split sequence
     middle decomposes into modules of the list; for every projective
     its radical decomposes into modules of the list.  With A connected
     and representation-finite this closes the census (Auslander:
     the AR quiver of a connected representation-finite algebra is
     connected).
  4. The assembled translation quiver (arrows = middle/radical
     summands, tau = DTr) equals the unique 9-vertex candidate of the
     enumeration: the alternating chain with tau-orbit sizes
     (5,1,1,1,1) and orbit graph the 4-star = affine D~4.
  5. Directedness: the 9x9 Hom-dimension matrix is triangular in the
     chain order (nonzero maps only forward), so A is
     representation-directed and the chain order is a Hom-order.
  6. The word omega_A (orbit labels along the Hom-order) is reduced of
     length 9 in W(D~4) (exact integer reflection representation; the
     root sequence is positive and pairwise distinct), and its lower
     Bruhat interval, enumerated by the subword property with exact
     matrix deduplication, has exactly 162 elements with graded
     histogram sum_(u <= w) q^(9 - ell(u)) = (1+q)(1+q+q^2)^4.
  7. L_Q(A): indecomposable quotients are read off the engine
     (all submodules of each module; quotient identified by dimension
     vector, the nine dimension vectors being pairwise distinct).
     Reduction lemma (serial algebras): an indecomposable quotient N of
     a finite direct sum (+) M_i is a quotient of one M_i, because some
     component image of the epimorphism is not contained in the maximal
     submodule of the uniserial N.  Hence quotient-closed = closed
     under indecomposable quotients, and all 512 subsets are tested.
     R_Q(A;q) must equal the Bruhat histogram of check 6.

Scope: the engine computation is over GF(2).  The subcategory counts
for this algebra are field-independent (uniserial combinatorics; the
paper's Nakayama theorem holds over any field), and the enumeration
result it certifies concerns trivially valued AR quivers, i.e.
algebras over algebraically closed fields as in the paper convention.

Run from repo root:
    bash tools/uv-run python experiments/op-invariance/a5_rad2_affine_d4_verification.py
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from itertools import combinations
from pathlib import Path

import qpa

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = REPO_ROOT / "data/op-invariance/a5_rad2_affine_d4_verification.json"

checks = {}


def require(name, condition, detail=""):
    checks[name] = bool(condition)
    status = "ok" if condition else "FAIL"
    print(f"[{status}] {name}" + (f": {detail}" if detail else ""))
    if not condition:
        print("VERIFICATION FAILED")
        sys.exit(1)


# ------------------------------------------------------------------ 1
F = qpa.Field.prime(2)
Q = qpa.Quiver(
    ["v1", "v2", "v3", "v4", "v5"],
    [("v1", "v2", "a1"), ("v2", "v3", "a2"),
     ("v3", "v4", "a3"), ("v4", "v5", "a4")],
)
A = qpa.QuotientAlgebra.truncated(F, Q, 2)
require("dim A = 9", str(A.dimension()) == "9", f"dim = {A.dimension()}")

projs = A.indecomposable_projectives()
injs = A.indecomposable_injectives()
pdims = [tuple(p.dimension_vector) for p in projs]
idims = [tuple(i.dimension_vector) for i in injs]
require("projective dimension vectors",
        pdims == [(1, 1, 0, 0, 0), (0, 1, 1, 0, 0), (0, 0, 1, 1, 0),
                  (0, 0, 0, 1, 1), (0, 0, 0, 0, 1)], str(pdims))
require("injective dimension vectors",
        idims == [(1, 0, 0, 0, 0), (1, 1, 0, 0, 0), (0, 1, 1, 0, 0),
                  (0, 0, 1, 1, 0), (0, 0, 0, 1, 1)], str(idims))

# ------------------------------------------------------------------ 2
# knit tau-orbits downward from the injectives
modules = []          # (dimvec, module)


def find(dimvec):
    for i, (dv, _) in enumerate(modules):
        if dv == dimvec:
            return i
    return None


def register(m):
    dv = tuple(m.dimension_vector)
    i = find(dv)
    if i is not None:
        require(f"iso classes determined by dimvec {dv}",
                m.isomorphic_to(modules[i][1]))
        return i
    indec = m.is_indecomposable
    require(f"indecomposable {dv}", indec() if callable(indec) else indec)
    modules.append((dv, m))
    return len(modules) - 1


tau_pairs = []        # (later index, earlier index): tau(later) = earlier
for I in injs:
    chain = [register(I)]
    cur = I
    while True:
        nxt = cur.d_tr()
        if nxt is None or sum(nxt.dimension_vector) == 0:
            break
        chain.append(register(nxt))
        cur = nxt
    for a, b in zip(chain, chain[1:]):
        tau_pairs.append((a, b))   # tau(chain[k]) = chain[k+1]

require("nine indecomposables knitted", len(modules) == 9,
        f"{len(modules)} modules: {[dv for dv, _ in modules]}")
proj_ids = {find(tuple(p.dimension_vector)) for p in projs}
inj_ids = {find(tuple(i.dimension_vector)) for i in injs}
require("all projectives and injectives in the list",
        None not in proj_ids and None not in inj_ids)

# ------------------------------------------------------------------ 3
# arrows: middles of almost split sequences + radicals of projectives
tau_map = {a: b for a, b in tau_pairs}   # tau(a) = b
arrows = set()
for idx, (dv, m) in enumerate(modules):
    if idx in proj_ids:
        rad = m.radical()
        if sum(rad.dimension_vector) > 0:
            for s in rad.decompose():
                j = find(tuple(s.dimension_vector))
                require(f"radical summand of {dv} known", j is not None,
                        str(tuple(s.dimension_vector)))
                arrows.add((j, idx))
    else:
        ass = m.almost_split_sequence()   # (tau X -> E, E -> X)
        require(f"ASS exists for nonprojective {dv}", ass is not None)
        middle = ass[1].source
        require(f"ASS of {dv} ends at it",
                tuple(ass[1].range.dimension_vector) == dv
                and tuple(ass[0].source.dimension_vector)
                == modules[tau_map[idx]][0])
        for s in middle.decompose():
            j = find(tuple(s.dimension_vector))
            require(f"ASS middle summand of {dv} known", j is not None,
                    str(tuple(s.dimension_vector)))
            arrows.add((j, idx))

require("tau defined exactly off the projectives",
        set(tau_map) == set(range(9)) - proj_ids)

# ------------------------------------------------------------------ 4
# chain order and comparison with the unique enumeration candidate
indeg = {v: 0 for v in range(9)}
for u, v in arrows:
    indeg[v] += 1
order = []
avail = sorted(v for v in range(9) if indeg[v] == 0)
arr_out = {v: [] for v in range(9)}
for u, v in arrows:
    arr_out[u].append(v)
while avail:
    v = avail.pop(0)
    order.append(v)
    for w in arr_out[v]:
        indeg[w] -= 1
        if indeg[w] == 0:
            avail.append(w)
require("AR quiver acyclic with linear order", len(order) == 9)
pos = {v: i for i, v in enumerate(order)}
norm_arrows = sorted((pos[u], pos[v]) for u, v in arrows)
norm_tau = {pos[x]: pos[y] for x, y in tau_map.items()}
require("AR quiver equals the unique N=9 search candidate",
        norm_arrows == [(i, i + 1) for i in range(8)]
        and norm_tau == {2: 0, 4: 2, 6: 4, 8: 6},
        f"arrows={norm_arrows} tau={norm_tau}")

# orbits and orbit graph
orbit_of = {}
for v in range(9):
    r = v
    while r in tau_map:
        r = tau_map[r]
    orbit_of[v] = r
orbit_reps = sorted(set(orbit_of.values()))
orbit_index = {r: i for i, r in enumerate(orbit_reps)}
orbit_sizes = sorted(
    [sum(1 for v in range(9) if orbit_of[v] == r) for r in orbit_reps],
    reverse=True)
require("orbit sizes (5,1,1,1,1)", orbit_sizes == [5, 1, 1, 1, 1])
oadj = {i: set() for i in range(5)}
for u, v in arrows:
    a, b = orbit_index[orbit_of[u]], orbit_index[orbit_of[v]]
    if a != b:
        oadj[a].add(b)
        oadj[b].add(a)
degs = sorted(len(s) for s in oadj.values())
require("orbit graph is the 4-star (affine D~4)", degs == [1, 1, 1, 1, 4])

# ------------------------------------------------------------------ 5
homdim = [[len(modules[x][1].hom_basis_to(modules[y][1]))
           for y in range(9)] for x in range(9)]
directed = all(
    homdim[order[i]][order[j]] == 0
    for i in range(9) for j in range(9) if j < i)
require("Hom-matrix triangular in chain order (directedness)", directed)

# ------------------------------------------------------------------ 6
# word in W(D~4): orbit labels along the chain order
center = next(i for i in range(5)
              if len(oadj[i]) == 4)
labels = [orbit_index[orbit_of[v]] for v in order]
require("word alternates through the center orbit",
        all(labels[i] == center for i in range(0, 9, 2))
        and len(set(labels[1::2])) == 4)

# Cartan matrix of the 4-star; simple reflections on Z^5
CART = [[2 if i == j else (-1 if (i == center or j == center) and i != j
                           else 0) for j in range(5)] for i in range(5)]


def reflect(vec, s):
    # simple reflection in the root basis (symmetric Cartan matrix):
    # s_i(alpha_j) = alpha_j - C[j][i] alpha_i, so only coordinate i moves
    pairing = sum(CART[j][s] * vec[j] for j in range(5))
    return tuple(vec[j] if j != s else vec[s] - pairing
                 for j in range(5))


def apply_word(word, vec):
    for s in reversed(word):
        vec = reflect(vec, s)
    return vec


# root sequence of the word: beta_k = s_{i1}...s_{i(k-1)} alpha_{ik}
roots = []
for k in range(9):
    alpha = tuple(1 if j == labels[k] else 0 for j in range(5))
    roots.append(apply_word(labels[:k], alpha))
require("omega_A reduced (positive pairwise distinct roots)",
        len(set(roots)) == 9 and all(all(c >= 0 for c in r) for r in roots),
        str(roots))

# lower Bruhat interval by the subword property, dedup by matrix


def word_matrix(word):
    mat = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    for s in word:
        mat = [list(reflect(tuple(row), s)) for row in mat]
    return tuple(tuple(r) for r in mat)


elements = {}
for r in range(10):
    for sub in combinations(range(9), r):
        w = [labels[i] for i in sub]
        m = word_matrix(w)
        if m not in elements or elements[m] > r:
            elements[m] = min(elements.get(m, r), r)
hist = {}
for m, ell in elements.items():
    hist[ell] = hist.get(ell, 0) + 1
interval_size = sum(hist.values())
require("Bruhat interval size 162", interval_size == 162,
        f"size = {interval_size}, histogram by length = {sorted(hist.items())}")
# graded polynomial sum q^(9 - ell(u))
bruhat_poly = [0] * 10
for ell, cnt in hist.items():
    bruhat_poly[9 - ell] += cnt

# ------------------------------------------------------------------ 7
# quotient lists from the engine
quotients = {}
for idx, (dv, m) in enumerate(modules):
    qs = set()
    for incl in m.all_submodules().flattened:   # inclusions U -> m
        qdv = tuple(a - b
                    for a, b in zip(dv, tuple(incl.source.dimension_vector)))
        if sum(qdv) == 0:
            continue
        j = find(qdv)
        require(f"quotient dimvec of {dv} identified", j is not None,
                str(qdv))
        qs.add(j)
    quotients[idx] = qs
poly = [0] * 10
for mask in range(512):
    members = {i for i in range(9) if mask >> i & 1}
    if all(quotients[i] <= members for i in members):
        poly[len(members)] += 1
require("R_Q(A;q) = (1+q)(1+q+q^2)^4 and = Bruhat histogram",
        poly == bruhat_poly
        and poly == [1, 5, 14, 26, 35, 35, 26, 14, 5, 1]
        and sum(poly) == 162,
        f"R_Q coefficients = {poly}")

# ------------------------------------------------------------------
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
OUT_JSON.write_text(json.dumps({
    "generated": datetime.now().astimezone().isoformat(timespec="seconds"),
    "engine": f"qpa python binding, port commit {qpa.PORT_GIT_COMMIT}",
    "field": "GF(2)",
    "algebra": "k[1->2->3->4->5]/rad^2 (right modules)",
    "checks": checks,
    "dimension_vectors_in_chain_order":
        [list(modules[v][0]) for v in order],
    "arrows": [[i, i + 1] for i in range(8)],
    "tau": {"2": 0, "4": 2, "6": 4, "8": 6},
    "orbit_sizes": orbit_sizes,
    "orbit_graph_degrees": degs,
    "word_labels_chain_order": labels,
    "bruhat_interval_size": interval_size,
    "graded_polynomial": poly,
}, indent=1))
print(f"all {len(checks)} checks passed; certificate: {OUT_JSON}")

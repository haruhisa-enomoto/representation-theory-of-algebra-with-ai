"""Is the claim-124 sorting bijection canonical? (covering strand, stratum S3)

Why this is the S3 discriminator.  Claim 131 reduces graded OP to

    sum_{C~ in L_Q(R)^G} q^{|C~/G|}  =  sum_{C~ in L_S(R)^G} q^{|C~/G|}       (EQ)

for a locally representation-directed `R` carrying a free `G`-action.  The
cheapest way to get (EQ) is a bijection `L_Q(R) -> L_S(R)` that commutes with
`Aut(R)`: it then restricts to the `G`-stable parts for every admissible `G` at
once.  Claim 124 supplies a size-preserving bijection for finite
representation-directed algebras, but it is *constructed from a chosen
Hom-compatible linear order*: the deleted set of a quotient-closed `C` is read
as a subword of the AR mesh word `R`, giving `u in W(Delta)`, and the image is
the complement of the colexicographically-last reduced subword of `R` for `u`.
A construction that depends on a chosen linear order is not equivariant.

So the question this script answers is exact:

    does the resulting map  L_Q(A) -> L_S(A)  depend on which Hom-compatible
    linear order was used?

If it does not, the bijection is canonical, hence automatically
`Aut`-equivariant, and S3 reduces to transporting it to the infinite cover.  If
it does, the equivariant route needs a different bijection and the finding is a
durable redirection.

Method, per algebra:

  1. `ind A` and `dim Hom(X_i,X_j)` from QPA; check representation-directedness
     (the strict Hom digraph is acyclic and every `X_i` is a brick).
  2. AR quiver from QPA: `almost_split_sequence` gives `tau X` and the middle
     term for nonprojectives, `radical` gives the arrows into a projective.
  3. `Delta` = the graph on `tau`-orbits induced by AR arrows; require it simple.
  4. `W(Delta)` simply-laced, acting on `Z^Delta_0` by the standard reflection
     representation (faithful, integral, so all tests are exact).
  5. For every Hom-compatible linear order (all of them, up to a stated cap):
     build the mesh word, check it is reduced, and for each `C in L_Q(A)` read
     the deleted set as a subword, get `u`, and map `C` to the complement of
     `right_R(u)`.
  6. Compare the resulting maps across orders.

Usage:
    bash tools/uv-run python experiments/op-invariance/sorting_bijection_canonicity.py
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import qpa

from subcat.qpa_lattice import (
    Closure, enumerate_ind, hom_matrix, profile, twist_module)

REPO = Path(__file__).resolve().parents[2]
ORDER_CAP = 400
ENUMERATION_CAP = 200000


# ------------------------------------------------------ simply-laced Coxeter

class Coxeter:
    """`W(Delta)` for a simple graph `Delta`, in its reflection representation.

    Edges have Coxeter exponent 3, non-edges 2.  `s_i(e_j) = e_j - a_ij e_i`
    with `a_ii = 2`, `a_ij = -1` on edges and `0` otherwise.  The representation
    is faithful and integral, so every test below is exact, and `W` may be
    infinite without any difficulty.

    An element is carried as the pair `(matrix, inverse matrix)`; columns are the
    images of the basis roots, so a root is positive iff its column is entrywise
    nonnegative.
    """

    def __init__(self, rank: int, edges: set[frozenset[int]]):
        self.rank = rank
        self.edges = edges
        self.gens = []
        for i in range(rank):
            # column j of S_i is e_j - a_ij e_i
            mat = [[1 if r == c else 0 for c in range(rank)] for r in range(rank)]
            for j in range(rank):
                a = 2 if i == j else (-1 if frozenset((i, j)) in edges else 0)
                mat[i][j] -= a
            self.gens.append(tuple(tuple(row) for row in mat))
        self.identity = tuple(tuple(1 if r == c else 0 for c in range(rank))
                              for r in range(rank))

    def mul(self, x, y):
        n = self.rank
        return tuple(tuple(sum(x[r][k] * y[k][c] for k in range(n))
                           for c in range(n)) for r in range(n))

    @staticmethod
    def _column_nonneg(mat, j) -> bool:
        return all(row[j] >= 0 for row in mat)

    def e(self):
        return (self.identity, self.identity)

    def right_ascends(self, w, i: int) -> bool:
        """`ell(w s_i) > ell(w)`, i.e. `w(alpha_i)` is a positive root."""
        return self._column_nonneg(w[0], i)

    def left_ascends(self, w, i: int) -> bool:
        """`ell(s_i w) > ell(w)`, i.e. `w^{-1}(alpha_i)` is a positive root."""
        return self._column_nonneg(w[1], i)

    def right_mul(self, w, i: int):
        s = self.gens[i]
        return (self.mul(w[0], s), self.mul(s, w[1]))

    def left_mul(self, w, i: int):
        s = self.gens[i]
        return (self.mul(s, w[0]), self.mul(w[1], s))

    def is_identity(self, w) -> bool:
        return w[0] == self.identity

    # -- word operations ---------------------------------------------------

    def subword_product(self, word, positions):
        """Product of `word` over `positions` (increasing); None if not reduced."""
        w = self.e()
        for pos in sorted(positions):
            i = word[pos]
            if not self.right_ascends(w, i):
                return None
            w = self.right_mul(w, i)
        return w

    def left_support(self, word, u):
        """Positions of the leftmost reduced subword of `word` equal to `u`."""
        v, out = u, []
        for pos, letter in enumerate(word):
            if not self.left_ascends(v, letter):        # letter is a left descent
                out.append(pos)
                v = self.left_mul(v, letter)
        return frozenset(out) if self.is_identity(v) else None

    def right_support(self, word, u):
        """Positions of the rightmost reduced subword of `word` equal to `u`."""
        v, out = u, []
        for pos in range(len(word) - 1, -1, -1):
            letter = word[pos]
            if not self.right_ascends(v, letter):       # letter is a right descent
                out.append(pos)
                v = self.right_mul(v, letter)
        return frozenset(out) if self.is_identity(v) else None


# ---------------------------------------------------- algebra -> mesh data

class MeshData:
    """`ind A`, the Hom order, the AR quiver, the tau-orbit graph."""

    def __init__(self, name: str, algebra, bound: int, p: int):
        self.name, self.algebra, self.p = name, algebra, p
        self.inds, self.stabilized = enumerate_ind(algebra, bound)
        self.n = len(self.inds)
        self.H = hom_matrix(self.inds)

        self.bricks = all(self.H[i][i] == 1 for i in range(self.n))
        self.above = [frozenset(j for j in range(self.n)
                                if j != i and self.H[i][j]) for i in range(self.n)]
        self.directed = self._acyclic()

        self.tau = [None] * self.n
        self.arrows: set[tuple[int, int]] = set()
        self._build_ar_quiver()
        self._build_orbit_graph()

    def _index(self, module) -> int | None:
        for k, x in enumerate(self.inds):
            if x.isomorphic_to(module):
                return k
        return None

    def _acyclic(self) -> bool:
        colour = [0] * self.n

        def visit(v):
            colour[v] = 1
            for w in self.above[v]:
                if colour[w] == 1:
                    return False
                if colour[w] == 0 and not visit(w):
                    return False
            colour[v] = 2
            return True

        return all(colour[v] or visit(v) for v in range(self.n))

    def _build_ar_quiver(self):
        for i, X in enumerate(self.inds):
            seq = X.almost_split_sequence()
            if seq is None:                     # X is projective
                radical = X.radical()
                middles = [] if radical.is_zero else radical.decompose()
            else:
                self.tau[i] = self._index(seq[0].source)
                middle = seq[0].range
                middles = [] if middle.is_zero else middle.decompose()
            for m in middles:
                j = self._index(m)
                if j is not None:
                    self.arrows.add((j, i))

    def _build_orbit_graph(self):
        # tau-orbits: X ~ tau X
        parent = list(range(self.n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, t in enumerate(self.tau):
            if t is not None:
                a, b = find(i), find(t)
                if a != b:
                    parent[a] = b
        roots = sorted({find(i) for i in range(self.n)})
        self.orbit_of = {i: roots.index(find(i)) for i in range(self.n)}
        self.rank = len(roots)

        self.edges: set[frozenset[int]] = set()
        self.has_loop = False
        for src, dst in self.arrows:
            a, b = self.orbit_of[src], self.orbit_of[dst]
            if a == b:
                self.has_loop = True
            else:
                self.edges.add(frozenset((a, b)))
        self.simple_orbit_graph = not self.has_loop

    def incomparable_pair_classification(self) -> dict:
        """Corroborates the orthogonality lemma used to prove canonicity.

        Two Hom-compatible orders are connected by adjacent transpositions of
        Hom-incomparable modules.  For such a swap of `X` (letter `a`) and `Y`
        (letter `b`) there are three cases: `a == b`; `a != b` non-adjacent in
        `Delta` (so `s_a`, `s_b` commute); `a != b` adjacent in `Delta` (braid).
        The lemma says only the commuting case occurs.
        """
        reach = [set(self.above[i]) for i in range(self.n)]
        for _ in range(self.n):
            changed = False
            for i in range(self.n):
                new = set(reach[i]).union(*(reach[j] for j in reach[i])) \
                    if reach[i] else set()
                if new != reach[i]:
                    reach[i], changed = new, True
            if not changed:
                break
        counts = {"same_orbit": 0, "commuting": 0, "braid": 0}
        for i in range(self.n):
            for j in range(i + 1, self.n):
                if j in reach[i] or i in reach[j]:
                    continue
                a, b = self.orbit_of[i], self.orbit_of[j]
                if a == b:
                    counts["same_orbit"] += 1
                elif frozenset((a, b)) in self.edges:
                    counts["braid"] += 1
                else:
                    counts["commuting"] += 1
        return counts

    def permutation_from_automorphism(self, spec, sigma_v, sigma_a):
        """The permutation of `ind A` induced by a quiver automorphism."""
        perm = []
        for module in self.inds:
            twisted = twist_module(self.algebra, module, spec.arrows,
                                   spec.vertices, spec.vidx, spec.aidx,
                                   sigma_v, sigma_a, self.p)
            j = self._index(twisted)
            if j is None:
                return None
            perm.append(j)
        return perm if sorted(perm) == list(range(self.n)) else None

    # -- Hom-compatible linear orders --------------------------------------

    def linear_extensions(self, cap: int):
        """All linear extensions of the strict Hom order, smallest first.

        `X_i` may precede `X_j` only if there is no nonzero map `X_j -> X_i`,
        so a valid order is a topological order of the strict Hom digraph.
        """
        indeg = [0] * self.n
        for i in range(self.n):
            for j in self.above[i]:
                indeg[j] += 1
        out, order = [], []
        truncated = False

        def rec():
            nonlocal truncated
            if len(out) >= cap:
                truncated = True
                return
            if len(order) == self.n:
                out.append(tuple(order))
                return
            for v in range(self.n):
                if indeg[v] == 0 and v not in placed:
                    placed.add(v)
                    order.append(v)
                    for w in self.above[v]:
                        indeg[w] -= 1
                    rec()
                    for w in self.above[v]:
                        indeg[w] += 1
                    order.pop()
                    placed.discard(v)
                    if truncated:
                        return

        placed: set[int] = set()
        rec()
        return out, truncated


# ------------------------------------------------------------------- one run

def bijection_for_order(mesh, cox, lq, order):
    """`C |-> complement of right_R(u)` for one Hom-compatible order.

    Returns `(mapping, diagnostics)`; `mapping` is None if the order does not
    produce a reduced full word or some deleted set is not left-sorted.
    """
    word = [mesh.orbit_of[order[pos]] for pos in range(mesh.n)]
    pos_of = {order[pos]: pos for pos in range(mesh.n)}
    diagnostics = {"full_word_reduced": cox.subword_product(word, range(mesh.n))
                   is not None,
                   "left_sorted": True, "right_support_exists": True}
    if not diagnostics["full_word_reduced"]:
        return None, diagnostics

    mapping = {}
    for C in lq:
        deleted = frozenset(pos_of[i] for i in range(mesh.n) if i not in C)
        u = cox.subword_product(word, deleted)
        if u is None or cox.left_support(word, u) != deleted:
            diagnostics["left_sorted"] = False
            return None, diagnostics
        right = cox.right_support(word, u)
        if right is None:
            diagnostics["right_support_exists"] = False
            return None, diagnostics
        mapping[C] = frozenset(order[pos] for pos in range(mesh.n)
                               if pos not in right)
    return mapping, diagnostics


def run_algebra(spec, p: int, cap: int) -> dict:
    started = time.time()
    name, algebra, bound = spec.name, spec.algebra, spec.bound
    mesh = MeshData(name, algebra, bound, p)
    record = {
        "algebra": name,
        "field": f"GF({p})",
        "ind": mesh.n,
        "enumeration_stabilized": mesh.stabilized,
        "bricks": mesh.bricks,
        "representation_directed": mesh.directed,
        "orbit_graph_rank": mesh.rank,
        "orbit_graph_edges": sorted(sorted(e) for e in mesh.edges),
        "simple_orbit_graph": mesh.simple_orbit_graph,
    }
    if mesh.directed and mesh.bricks and mesh.simple_orbit_graph:
        record["incomparable_pairs"] = mesh.incomparable_pair_classification()
    if not (mesh.directed and mesh.bricks and mesh.simple_orbit_graph
            and mesh.stabilized):
        record["skipped"] = ("not a representation-directed algebra with a simple "
                             "orbit graph and a stabilized enumeration")
        record["seconds"] = round(time.time() - started, 2)
        return record

    closure = Closure(mesh.inds, p)
    lq, ls = closure.families()
    ls_set = set(ls)
    record["L_Q"] = len(lq)
    record["L_S"] = len(ls)
    record["R_Q"] = profile(lq)
    record["R_S"] = profile(ls)
    record["op_holds"] = profile(lq) == profile(ls)

    cox = Coxeter(mesh.rank, mesh.edges)
    enumerated, truncated = mesh.linear_extensions(ENUMERATION_CAP)
    record["linear_extensions_enumerated"] = len(enumerated)
    record["linear_extensions_enumeration_truncated"] = truncated
    if len(enumerated) <= cap:
        orders = enumerated
    else:
        # stride, not a prefix: consecutive linear extensions share long prefixes,
        # so a prefix sample would barely vary the word.
        stride = len(enumerated) / cap
        orders = [enumerated[int(k * stride)] for k in range(cap)]
    record["orders_tested"] = len(orders)
    record["all_orders_tested"] = len(orders) == len(enumerated) and not truncated

    distinct, diags, failed = {}, [], 0
    for order in orders:
        mapping, diagnostics = bijection_for_order(mesh, cox, lq, order)
        diags.append(diagnostics)
        if mapping is None:
            failed += 1
            continue
        key = tuple(sorted((tuple(sorted(k)), tuple(sorted(v)))
                           for k, v in mapping.items()))
        distinct.setdefault(key, mapping)

    record["orders_failing_the_construction"] = failed
    record["full_word_reduced_in_every_order"] = all(d["full_word_reduced"]
                                                     for d in diags)
    record["deleted_sets_left_sorted_in_every_order"] = all(d["left_sorted"]
                                                            for d in diags)
    record["distinct_bijections"] = len(distinct)
    record["bijection_is_canonical"] = len(distinct) == 1 and failed == 0

    if distinct:
        mapping = next(iter(distinct.values()))
        record["image_family_equals_L_S"] = set(mapping.values()) == ls_set
        record["size_preserving"] = all(len(k) == len(v)
                                        for k, v in mapping.items())
        record["fixed_points"] = sum(1 for k, v in mapping.items() if k == v)
        record["inclusion_preserving"] = all(
            not (a < b) or mapping[a] < mapping[b]
            for a in mapping for b in mapping)
        if len(distinct) > 1:
            first, second = list(distinct.values())[:2]
            record["disagreement"] = [
                {"C": sorted(k), "image_1": sorted(first[k]),
                 "image_2": sorted(second[k])}
                for k in first if first[k] != second[k]][:3]

        # -- automorphism equivariance, the property (EQ) actually needs
        if spec.automorphisms and len(distinct) == 1:
            checks = []
            for label, sigma_v, sigma_a in spec.automorphisms:
                perm = mesh.permutation_from_automorphism(spec, sigma_v, sigma_a)
                if perm is None:
                    checks.append({"automorphism": label,
                                   "permutes_ind": False})
                    continue
                pushed = {frozenset(perm[i] for i in C) for C in mapping}
                ok = (pushed == set(mapping)) and all(
                    mapping[frozenset(perm[i] for i in C)]
                    == frozenset(perm[i] for i in mapping[C])
                    for C in mapping)
                checks.append({"automorphism": label, "permutes_ind": True,
                               "nontrivial": any(perm[i] != i
                                                 for i in range(mesh.n)),
                               "beta_equivariant": ok})
            record["automorphism_checks"] = checks
            record["equivariant"] = all(c.get("beta_equivariant", False)
                                        for c in checks)
    record["seconds"] = round(time.time() - started, 2)
    return record


# ------------------------------------------------------------- the algebras

class Spec:
    """A truncated quiver algebra together with quiver automorphisms to test."""

    def __init__(self, name, vertices, arrows, loewy, bound, p, automorphisms=()):
        self.name, self.vertices, self.arrows = name, list(vertices), list(arrows)
        self.bound = bound
        self.vidx = {v: i for i, v in enumerate(self.vertices)}
        self.aidx = {a[2]: i for i, a in enumerate(self.arrows)}
        self.automorphisms = list(automorphisms)
        quiver = qpa.Quiver(self.vertices, self.arrows)
        self.algebra = qpa.QuotientAlgebra.truncated(qpa.Field.prime(p), quiver,
                                                     loewy)


def specs(p):
    lin3v, lin3a = ["v1", "v2", "v3"], [("v1", "v2", "a"), ("v2", "v3", "b")]
    lin4v = ["v1", "v2", "v3", "v4"]
    lin4a = [("v1", "v2", "a"), ("v2", "v3", "b"), ("v3", "v4", "c")]
    lin5v = ["v1", "v2", "v3", "v4", "v5"]
    lin5a = [("v1", "v2", "a"), ("v2", "v3", "b"), ("v3", "v4", "c"),
             ("v4", "v5", "d")]
    peak3v, peak3a = ["v1", "v2", "v3"], [("v1", "v2", "a"), ("v3", "v2", "b")]
    valley3a = [("v2", "v1", "a"), ("v2", "v3", "b")]
    zig4v, zig4a = lin4v, [("v1", "v2", "a"), ("v3", "v2", "b"), ("v3", "v4", "c")]
    zag4a = [("v2", "v1", "a"), ("v2", "v3", "b"), ("v4", "v3", "c")]
    d4v = ["c", "x", "y", "z"]
    d4in = [("x", "c", "ax"), ("y", "c", "ay"), ("z", "c", "az")]
    d4out = [("c", "x", "ax"), ("c", "y", "ay"), ("c", "z", "az")]
    d4mix = [("x", "c", "ax"), ("y", "c", "ay"), ("c", "z", "az")]

    # the S3 symmetry of D4, and the reflection of a symmetric A3
    def d4_auts(names):
        swap_v = {"c": "c", "x": "y", "y": "x", "z": "z"}
        swap_a = {"ax": "ay", "ay": "ax", "az": "az"}
        cycle_v = {"c": "c", "x": "y", "y": "z", "z": "x"}
        cycle_a = {"ax": "ay", "ay": "az", "az": "ax"}
        return [("swap x<->y", swap_v, swap_a), ("3-cycle x->y->z", cycle_v, cycle_a)]

    peak_aut = [("swap v1<->v3", {"v1": "v3", "v2": "v2", "v3": "v1"},
                 {"a": "b", "b": "a"})]

    return [
        Spec("A3 linear, hereditary", lin3v, lin3a, 3, 3, p),
        Spec("A3 linear, rad^2 = 0", lin3v, lin3a, 2, 3, p),
        Spec("A3 peak, hereditary", peak3v, peak3a, 2, 3, p, peak_aut),
        Spec("A3 valley, hereditary", peak3v, valley3a, 2, 3, p, peak_aut),
        Spec("A4 linear, rad^2 = 0", lin4v, lin4a, 2, 4, p),
        Spec("A4 linear, rad^3 = 0", lin4v, lin4a, 3, 4, p),
        Spec("A4 linear, hereditary", lin4v, lin4a, 4, 4, p),
        Spec("A4 zigzag, hereditary", zig4v, zig4a, 2, 4, p),
        Spec("A4 zagzig, hereditary", zig4v, zag4a, 2, 4, p),
        Spec("A5 linear, rad^2 = 0", lin5v, lin5a, 2, 5, p),
        Spec("A5 linear, rad^3 = 0", lin5v, lin5a, 3, 5, p),
        Spec("D4 subspace, hereditary", d4v, d4in, 2, 5, p, d4_auts(d4v)),
        Spec("D4 factorspace, hereditary", d4v, d4out, 2, 5, p, d4_auts(d4v)),
        Spec("D4 mixed, hereditary", d4v, d4mix, 2, 5, p),
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=3)
    parser.add_argument("--cap", type=int, default=ORDER_CAP)
    parser.add_argument("--out",
                        default="data/op-invariance/sorting_bijection_canonicity.json")
    args = parser.parse_args()

    results = []
    for spec in specs(args.p):
        record = run_algebra(spec, args.p, args.cap)
        print(json.dumps(record), flush=True)
        results.append(record)

    live = [r for r in results if "skipped" not in r]
    canonical = [r for r in live if r.get("bijection_is_canonical")]
    payload = {
        "script": "experiments/op-invariance/sorting_bijection_canonicity.py",
        "engine": "Rust QPA port via import qpa; subcat.qpa_lattice",
        "question": "does the claim-124 sorting bijection depend on the chosen Hom-compatible linear order?",
        "field": f"GF({args.p})",
        "orders_tested_per_algebra_cap": args.cap,
        "linear_extension_enumeration_cap": ENUMERATION_CAP,
        "algebras_run": len(results),
        "algebras_in_scope": len(live),
        "canonical": len(canonical),
        "orthogonality_lemma_corroborated": all(
            r.get("incomparable_pairs", {}).get("same_orbit", 0) == 0
            and r.get("incomparable_pairs", {}).get("braid", 0) == 0
            for r in live),
        "noncanonical": len(live) - len(canonical),
        "results": results,
    }
    out = REPO / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"canonical in {len(canonical)}/{len(live)} in-scope algebras")


if __name__ == "__main__":
    main()

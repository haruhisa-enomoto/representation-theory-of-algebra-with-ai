# Which roots of the covering tree can change sign?

Date: 2026-12-16T18:54:41+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Recognition of the Coxeter group

Take the [tree T of the universal mesh cover](2026-12-16-185144-the-covering-tree-and-the-cycles-forgotten-by-height.md#1-the-graph-one-actually-needs).
Let H be the deck group over the graph Γ of letters at integer
height. Let W be the Coxeter group used for those letters, in
one connected component. Use the analogous real root system on
T. Call a set of positive real roots **biclosed** if both it
and its complement in the positive real roots contain every
positive combination of two of their members which is a real
root.

**Theorem.** There is an isomorphism of partially ordered sets

    W in weak order
       ≅
    H-invariant biclosed sets of positive real roots of T
    consisting of finitely many H-orbits, ordered by inclusion.

Length is the number of orbits. The action of a letter is
simultaneous reflection at all its lifts. A real root of T can
change sign under such operations exactly when the sum of its
coordinates over fibres has **positive squared norm downstairs**.
In that case this sum is a real root, of norm one. All lifts
of a fixed real root downstairs form a single orbit of mutually
orthogonal roots upstairs. All other positive real roots project
to vectors which stay positive under the entire W-action.

Thus it is possible to recover the group, including its length,
from root signs on the covering tree and the equivalence relation
given by deck transformations. This works for infinite fibres,
infinite rank and indefinite forms. There is no strict
subadditivity assumption. The theorem concerns the reflection
mechanism. For a closure criterion with no finite realization,
[boundary detection](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#1-the-two-different-tests) is
also needed.

Here is some context for the argument.

* For spherical blocks the construction of Coxeter subgroups by
  admissible partitions is due to Mühlherr. See
  [Castella](https://arxiv.org/abs/0804.0704v1)
  (lines 148–199)
  and [Elias–Heng](https://arxiv.org/abs/2402.00974v2)
  (lines 144–197).
  For infinite fibres the simultaneous reflections here need not
  be elements of the ordinary Coxeter group upstairs.
* For the real-root argument compare
  [Hubery](https://arxiv.org/abs/math/0203195v2)
  (lines 136–168, 345–364)
  on folding by a finite admissible automorphism. The proof here
  takes fibre sums on finite-support vectors and allows infinitely
  many sheets. It gives a norm test also without a root lattice.
* We use the descent idea of the classical finite biclosed set
  theorem, see [Dyer](https://arxiv.org/abs/1108.5557v1)
  (lines 783–812,
  with earlier credits). We descend by one whole orbit. In the
  cycle example the result is related to the description of
  finite affine type A inversion sets by periodic orders, as in
  [Barkley](https://arxiv.org/abs/2502.05875v1)
  (lines 1149–1163).
  No classification of infinite biclosed sets is used.

## 2. Simultaneous reflection

The proof works for any regular covering of loopless graphs
T → Γ with H acting transitively on each fibre, not necessarily
the universal one. Use positive weights on Γ pulled back along
the covering. Assume finitely many edges between any two given
vertices. Give each edge weight 1, √2, √3 or any real b ≥ 2.
Use **sums** for multiple edges. Write b_{ij} for the resulting
entry, zero at nonneighbors. The real space downstairs has
basis α_i with

    (α_i,α_i) = 1,       2(α_i,α_j) = −b_{ij}    for i ≠ j.

Use hats for the analogous space upstairs. These are direct
sums, also at infinite valency. Write s_i for reflection at
α_i. The Coxeter orders are 2,3,4,6,∞ for total weight
0,1,√2,√3,≥2, respectively. We use the
[sign and faithfulness facts](../../op-invariance/notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md#2-conventions-and-elementary-coxeter-facts)
for this realization. Real roots are the translates of the
simple roots. Their signs are coordinate signs.

The graph in §1 meets these requirements. In particular any
two incident chains alternate where they interact. Every edge
between them passes through the same consecutive positions in
that alternation by rotation, so the number of such edges is
bounded by the number of arrows there.

Let p send each simple root to the simple root at its image.
Let F_i be the set of simple roots over i. They are mutually
orthogonal. Let S_i be the simultaneous reflection at F_i.
It acts on any finite list of vectors by an ordinary finite
product of these commuting reflections. Indeed only finitely
many positions over i can interact with a given finite support,
and reflecting at one of them cannot activate another in F_i.
In particular S_i is a well-defined linear isometry permuting
the real roots. It changes the signs of precisely the roots
in ±F_i, by the simple-reflection sign rule.

We have

    p S_i = s_i p.                                                     (1)

On a basis vector over j ≠ i this is exactly the equality of
the total incident weights to the i-fibre with b_{ij}, by
local bijectivity. Over i it is immediate. For finite Coxeter
order at i,j there is either no edge or a single edge downstairs,
since two weights already sum to at least two. Thus the two
fibres split into independent singletons or disjoint matched
pairs with the same Coxeter order. The relation holds on the
whole space. On each vector only finitely many of those blocks
can act, and the finite dihedral relations hold including on
vectors outside the blocks.

Consequently we have an action w ↦ S_w of W commuting with H.
It is faithful by (1). Its elements are literal isometries of
the direct sum and need only locally agree with elements of
the Coxeter group upstairs.

## 3. Exactly which signs are visible

If pβ is a real root for a real root β upstairs, carry pβ to
a simple root by some w. Then S_w β is positive and supported
on its fibre. A real root so supported is simple. Otherwise
reflecting at one of its positive coordinates would give mixed
signs by orthogonality. Thus the full preimage among real roots
of a root w α_i is

    S_w F_i.                                                          (2)

It is one H-orbit, mutually orthogonal and nonempty. The
reflection at w α_i acts by simultaneous reflection at this
orbit, by conjugation. For an infinite orbit this prescription
is locally finite on vectors by the same conjugation.

Now take β positive. If some S_w β is negative, the first sign
change in a word for S_w occurs at a root in F_i by §2. Its
projection is simple, so pβ is real. Otherwise v = pβ stays
positive under W. Its squared norm must be nonpositive.
Indeed suppose (v,v) = a > 0 and let M be its initial coordinate
sum. As long as the current positive vector has coordinate sum
at most M, some simple pairing is at least a/M, by expanding
its squared norm. Reflecting there decreases the sum by at
least 2a/M. Indefinite repetition contradicts positivity.
This proves the norm test without needing a minimum coordinate
on the root system.

One can also recognize the visible roots upstairs by a test
involving just their translates. For the universal cover,

    (pβ,pβ) = Σ_{h∈H} (β,hβ).                                         (3)

The sum is finite on a given support. For two basis vectors
the diagonal contribution counts the unique translate identifying
them when they are in the same fibre. All edge contributions
sum the lifts of the edges below at the first vertex. This
proves (3) by bilinearity. The nonidentity terms vanish separately
for a visible root by (2) and freeness on the fibres. For any
other root their sum is at most −1. Thus visibility is equivalent
to orthogonality to every nonidentity translate.

## 4. All invariant changes of finitely many orbits

Use N(w) = {α positive real : wα negative}, so weak order here
is **suffix** order. Let N̂(w) use S_w upstairs. By §3,

    N̂(w) = p⁻¹ N(w)     inside the positive real roots.               (4)

It is biclosed by linearity, and has ℓ(w) orbits by (2) and
the usual inversion count. Recall briefly that a simple
reflection changes the sign of just its own positive simple
root. Applying this at the last factor gives the count by
induction on a reduced expression. Also

    |N(v) △ N(w)| = ℓ(v w⁻¹),

by looking at positive representatives of the pairs ±wα.
Thus containment gives exactly suffix order.

For the converse let B be a nonempty H-invariant biclosed
set with finitely many orbits. Minimize the coordinate sum
on B, possible since it is constant on orbits. A minimizing
root β has a positive inner product with some simple root
γ in its support since its norm is one. If β is nonsimple,
s_γ β is positive with smaller sum and

    β = s_γ β + 2(β,γ) γ.

The complement is closed, so γ would have to be in B as
well. A nonsimple positive root has coordinate sum strictly
greater than one by its norm and the nonpositive off-diagonal
entries. This is a contradiction. Thus B contains a simple
root and hence its whole orbit F_i.

Replace B by

    B′ = S_i(B ∖ F_i).

This is invariant, positive, and has one fewer orbit. It is
closed because S_i preserves positivity off F_i and the
combination of positive roots outside F_i cannot be a simple
root of F_i. The same works for the complement except when
one of the summands is in F_i. Two different members of F_i
have no positive combination which is a real root. With
γ in F_i, δ outside B′ and F_i, and c,d > 0, suppose

    ε = c γ + d δ

is a real root in B′. Then d S_i δ = S_i ε + c γ. The two
roots on the right belong to B, forcing S_i δ into B by
closure, a contradiction. Thus B′ is biclosed.

Induction gives B′ = N̂(v). Since B′ misses F_i we recover
B = N̂(v s_i). This proves surjectivity and the theorem by
(4). The proof shows directly how to read a word, taking off
any available simple orbit. An arbitrary finite number of
orbits in the set suffices, even when every orbit is infinite.

Here is also a group formulation. Take all linear isometries
of the covering root space permuting the real roots, commuting
with H and reversing the signs of just finitely many H-orbits
of positive roots. They form a group by composition, since
opposite roots are interchanged together. It is

    W ⋊ Aut_H(T),

where Aut_H(T) means the permutations of the simple roots
preserving the form and commuting with H. Indeed the inversion
set of such an isometry g is biclosed. Having found its w by
the theorem, g S_w⁻¹ preserves both positive systems, hence
permutes their simple roots by the extreme rays of the positive
cone and the unit norms. These permutations normalize the
simultaneous reflections since they permute their fibres.
The intersection is trivial by (4) and faithfulness.

## 5. A square and the root that never moves through zero

For the [six-object example](2026-12-16-184605-the-homotopy-class-of-a-match.md#1-a-path-that-is-zero)
the graph downstairs is the four-cycle. The tree upstairs
is the doubly infinite line. Its positive roots are the
indicators of nonempty finite intervals. Indeed the simple
reflections add or drop an endpoint, or reverse the sign
of a singleton, or fix the interval. Every interval can
be constructed by successively adjoining endpoints.

Translation by four generates H. An interval of length 4k
projects to k(1,1,1,1), fixed by all reflections. Its squared
norm is zero. Every other interval projects to a multiple of
that vector plus a proper nonempty interval on the cycle, of
squared norm one. Thus losing the distinction between the two
four-step walks has a counterpart on the root side. There is
a real root upstairs along a whole period. Its projection
cannot be an inversion in the periodic problem.

More generally the comparison of signs used in
[the local sorting proof](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#4-the-two-sign-tests-give-the-two-sorted-words)
can be performed directly on the covering tree. At each
position apply the entire fibre of commuting reflections if
selected. At a tested occurrence one can start at **any**
lift of its simple root. By (1) and the root sign rule its
sign at every step is the downstairs sign. Even allowing all words of simultaneous reflections, the
real roots in §3 with nonpositive squared norm after
projection can never occur as images of the starting roots.
Conversely all other real roots occur for some word by (2).

## Canonical implications

Weak order in the equidistribution proof is the order on
invariant biclosed sets with finitely many orbits on the tree.
Its reflections are the simultaneous reflections in the
orthogonal root orbits. The remaining real roots of the tree
cannot contribute a descent.

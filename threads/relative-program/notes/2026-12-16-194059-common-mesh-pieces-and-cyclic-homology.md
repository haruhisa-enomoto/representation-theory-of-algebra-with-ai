# The common pieces of the two meshes and their cyclic homology

Date: 2026-12-16T19:40:59+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A categorical invariant of the two bijections

Use any [split graded mesh with homogeneous higher terms](2026-12-16-193812-restriction-and-translation-for-deformed-graded-meshes.md)
over a field k. The path spaces are locally finite in positive
degree. They may have infinite total dimension. For a set D
of vertices let M_D be the ordinary path category on D, killing
the other vertices. At a matched pair D,E of omission sets,
use either the [ordinary matching](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md) or
[periodic sorting](2026-12-16-193002-the-matching-in-a-long-window.md).

**Theorem.** The perfect derived categories of M_D and M_E
have finite semiorthogonal decompositions with the same
pieces up to order. Each piece is the perfect category of the
ordinary mesh on one set of stationary omissions of the recursion.
The pieces for the two sides are identified by the matched
labels with their prescribed changes of grading. In particular:

* The two categories have the same value under any additive
  invariant of dg categories.
* Their Hochschild mixed complexes are quasi-isomorphic, also
  separately on each free homotopy class of closed walks when
  using the walk grading. This identifies Hochschild and cyclic
  homology with the Connes operations. One can use any field.
* For sorting there is a canonical comparison on all positive
  weights. Both quotient maps to the mesh on the common
  stationary set U induce quasi-isomorphisms of the mixed
  complexes there. For the ordinary matching one must in general
  keep **more** than this first set U.

These conclusions concern the mesh category with its indicated
relations. Additional relations from injectives to projectives
in a categorical realization are not imposed. See
[the common factors of actual ideal quotients](2026-12-16-125149-common-factors-of-the-two-ideal-quotients.md),
including a failure of derived equivalence even for a module
category. The present result also works for the two different
problems on meshes which admit no finite Hom realization.

For the background on additivity see
[Keller, *Invariance and localization for cyclic homology of DG algebras*](https://doi.org/10.1016/S0022-4049(96)00085-0),
§§2.5 and 2.9, and
[Bernardara and Tabuada, *Additive invariants of finite dimensional algebras of finite global dimension*](https://arxiv.org/abs/1304.6345v1),
lines 284–298.
We use additivity on semiorthogonal decompositions as the
defining property, together with Morita invariance. The
finite-dimensional pieces here are split. We give the
chain comparison because additivity after forgetting the
grading would lose the individual conjugacy classes.

## 2. The first ideal

Let A = M_D. Write D = U ⊔ F where U are the stationary
omissions at the first step of the chosen problem. Put

    B = A restricted to F,       W = A/[F] = M_U,       J = [F].

The [simultaneous corner theorem](2026-12-16-193812-restriction-and-translation-for-deformed-graded-meshes.md#2-keeping-the-higher-terms)
identifies B with the ordinary deformed mesh on F in the
Schur complement of U. It suffices to take H⁰ there, since
killing identities commutes with H⁰ for these nonpositive
models. If F or U is empty the corresponding statements
below have the literal empty interpretation.

**Claim.** For every x in D, the restrictions A(−,x)|_F and
A(x,−)|_F are sums of graded representable B-modules on
their respective sides. The first sum is finite in the left
problem, the second in the right problem. Composition gives
an isomorphism

    A(x,−)|_F ⊗_B A(−,y)|_F  ≅  J(x,y).                              (1)

To see this, in the order U,F write

    G = K_UU⁻¹,    L = −K_FU G,    R = −G K_UF,
    H = K_FF − K_FU G K_UF,       G′ = H⁻¹.

All of G,L,R,G′ are nonnegative by the two signs on U and
the inverse on D. The Hilbert matrix of A is exactly

    [ G + R G′ L    R G′ ] ,                                         (2)
    [ G′ L           G′  ]

and those of B,W are G′,G. Use the [triangular computation
with higher terms](2026-12-16-193812-restriction-and-translation-for-deformed-graded-meshes.md#2-keeping-the-higher-terms).

For x in U, take the generators of the right B-module
A(−,x)|_F modulo precomposition by positive B-maps. At
f in F these are paths f → x modulo all paths visiting
F again and the projected relations. To justify this
description, every path visiting F again factors after a
positive B-path, and such composites span exactly the
discarded space modulo the relations. In each internal
degree keep the start f at height zero and thereafter only
U-occurrences. Relations on the surviving paths are exactly
the projected relations, since any discarded path visits a
forbidden occurrence. The triangular inverse for that
one-endpoint problem has row L and interior G. Hence the
same inverse computation gives L as the generator dimensions.

Choose homogeneous lifts. They generate by induction on
internal degree. The proposed sum of right representables
has matrix G′ L, which is the actual one by (2), so the
surjection is injective. This argument also works with all
walk classes retained. For x in F use the representable
itself. The left B-modules are treated dually, with R. On
a left input all f in F start pairs in the Schur complement.
By [the support argument](2026-12-16-193357-polynomial-equivalence-and-closed-walks-under-sorting.md#2-elimination-on-just-one-side)
L on those rows has finite support. Dually on a right input
R has finite support. This proves the finiteness assertions.

Finally multiplication in (1) is onto, and the source has
matrix

    [ R ] G′ [ L  1 ].
    [ 1 ]

This is exactly the difference between (2) and G extended
by zeros. Thus multiplication is injective as well.
In particular J is projective on both sides. Indeed fixing
either variable of (1) gives a sum of A-representables.
The sums on one side can be infinite.

## 3. The decompositions

Use right modules first, for the left input. By §2 each
inflated W-representable has a finite two-term projective
resolution

    0 → J(−,x) → A(−,x) → W(−,x) → 0.

There are no maps from the first term into any inflated
module since it is a sum of representables at F. Inflation
therefore embeds per W fully faithfully in per A. Induction
from B embeds per B fully faithfully by sending each
representable to the corresponding one of A. Its image is
left orthogonal to the inflated image of per W, and the
two generate by the displayed resolution. These are actual
semiorthogonal decompositions. The projections on a perfect
complex are given by the triangle from restriction to F
followed by induction and the inflated derived quotient.
It suffices to check this on representables by (1). All
these functors have the usual bimodule models on complexes.

For the right input use left modules and reverse the result
by perfect duality, including on the pieces. In particular
the order may change. Equivalently the full subcategory on
the F-representables is admissible on the other side.

At the next step F lies among the paired rows in the left
Schur complement, and the corresponding right set among the
paired columns. By [translation with higher terms](2026-12-16-193812-restriction-and-translation-for-deformed-graded-meshes.md#5-lifting-the-ordinary-isomorphism)
their ambient principal categories identify. The identification
relabels the objects and carries the ideals of discarded
vertices along. Thus we have just the next matched pair
of ordinary categories in one deformed mesh. Iteration
proves the assertion about the common pieces. The walk
shift of each label in a piece is the composite given by
the matching since the elementary shifts compose. If we
started with the sign problem we are using the ordinary
recursion after the first step, by its construction.

## 4. A splitting on mixed complexes

For a k-linear category C write CC(C) for its Hochschild
chains with the Hochschild differential and the Connes
operator, using composable cycles of morphisms. We show
directly that

    CC(A)  →  CC(B) ⊕ CC(W)                                          (3)

is a quasi-isomorphism for suitable maps of mixed complexes,
preserving every conjugacy class of closed walks. The second
component is the quotient. It sends a cycle visiting F to
zero. The full inclusion gives CC(B) → CC(A).

First these two natural maps, in order B,A,W, give a long
exact Hochschild sequence. For details, use the exact sequence
of bimodules J → A → W with the first map injective. The
Hochschild complex of A with coefficients J has the homology
of B, by resolving J using

    A(−,F) ⊗_B Bar(B) ⊗_B A(F,−)

in traversal convention. This is a projective bimodule
resolution by (1) and the freeness in §2. Here Bar is the
ordinary two-sided bar resolution over the vertex algebra,
with one tensor for each composable string. After taking
coinvariants, the two outer representables compose to a
morphism of B, giving the Hochschild complex of B. The map
of resolutions to Bar(A) includes the interior B-morphisms.
It gives exactly the full-inclusion map on Hochschild chains.

For the other term, W ⊗^L_A W = W by the short resolution
above allowing arbitrary direct sums, since tensoring J
with W gives zero. Applying W on both sides of Bar(A)
therefore gives a projective W-bimodule resolution of W.
Its quotient map to Bar(W) is a comparison of resolutions.
Thus the Hochschild homology of A with coefficients W
identifies with that of W, and the map from ordinary
Hochschild homology is induced by the quotient. This proves
the claimed sequence.

To split the first map on chains take the left input first.
Send x in A to the finite sum of representables for
A(−,x)|_F in §2, and send each map to its matrix on those
modules. For f in F take the original representable without
a change of basis. Send a cycle of matrices to the sum of
all cycles of their entries with matching indices, including
the closing index. This is a retraction to CC(B). Indeed it
preserves all face maps by matrix multiplication, degeneracies
by identity matrices and the cyclic permutation by relabelling.
An empty sum contributes zero. For the right input use the
finite left modules A(x,−)|_F, then dualize **over B** to
get the covariant functor to finite sums of right representables.
Again it is the usual embedding on F. Use the same trace.
Consequently (3) is a mixed-complex map and is a quasi-isomorphism
on underlying Hochschild chains by the long exact sequence.

To check the grading, each summand of the chosen right
representables carries the class h : f → x of its generator.
In the dual version use the inverse of the class of the
left generator. An entry of the matrix of a map g : x → y
has class

    h g (h′)⁻¹

where h′ is the class used at y. At the closing index the
result is a conjugate of the original product. The quotient
already preserves classes. Therefore (3) is a quasi-isomorphism
on each conjugacy class separately, as is the change under
translation (1) of [the translation theorem](2026-12-16-193812-restriction-and-translation-for-deformed-graded-meshes.md).
This proves the assertions for both matchings, using the same
choices of the new mesh at each common step.

## 5. Where the positive weights live

In the sorting problem B at the first step is finite
dimensional by [the full sign hull criterion](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md#4-the-determinant-and-the-full-hull).
It is split basic with finite global dimension at most two.
Indeed its dg mesh has no negative cohomology by the sign
inverse computation. The resolution by last generators of
each simple, transported to H⁰, has length at most two.
There are only finitely many generators here, since F is
contained in the paired rows or paired columns of the Schur
complement. The positive ideal is nilpotent, so the vertex
simples exhaust the simples.

Use Keller's proposition in §2.5 of the cited paper, pp. 234–235
(local text, lines 915–1043,
also [the prior repository verification](../../cartan-determinant-counterexample/notes/2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md#literature-input)).
For such a split algebra the inclusion of its vertex algebra
induces an isomorphism in the mixed derived category. Thus
all positive internal degrees of CC(B) are acyclic. The
second projection alone in (3) is a quasi-isomorphism in
these degrees. For the two sides this gives the canonical
zigzag through W. The degree-zero part simply records the
vertices. It can be identified by the matching.

In contrast, in [the three-vertex example](2026-12-16-193357-polynomial-equivalence-and-closed-walks-under-sorting.md#5-a-jordan-block-that-ordinary-matching-separates)
the first common W for ordinary matching is the polynomial
algebra at t. The other piece is a second polynomial algebra.
On either side the loop at the other vertex supplies an extra
positive class already in the cocenter. For instance it is
detected by projecting to that vertex.

## 6. Returning to the logarithm

Here is the relationship with the [cyclic trace identity](2026-12-16-193357-polynomial-equivalence-and-closed-walks-under-sorting.md#4-closed-walks-for-both-problems).
In characteristic zero take the alternating sum of dimensions
of ordinary cyclic homology separately in each positive
internal degree and each free homotopy class. In the completed
space on these classes it is

    χ_cyc(M_D) = − Σ_{h≥1} φ(h)/h · ψ_h λ(K_DD).                    (4)

Here φ is Euler's totient, ψ_h sends a closed walk class to
its h-th power, and λ is the classwise trace of the formal
logarithm. Thus (2) in the logarithm note is the Euler
characteristic of the comparison in this note, followed by
a triangular inversion.

For the scalar formula see [Igusa, Theorem 3.5](https://doi.org/10.1016/0022-4049(92)90158-C)
as stated by [Bergh and Madsen](https://arxiv.org/abs/0803.3550v1),
lines 318–339.
We adapt the [cyclic word proof](../../cartan-determinant-counterexample/notes/2026-12-03-101212-graded-cartan-roots-and-hochschild-growth.md)
of Codex /root/descent (proved/agent) to locally finite
positive weights and the conjugacy grading.

Use the normalized vertex-relative chains. In each positive
weight filter the ordinary cyclic complex by the number l
of positive entries. The part with fixed l consists of cyclic
words in l positive factors, with or without a leading identity.
The maps which keep l are the alternating 1−T and norm maps
for rotation T with sign (−1)^{l−1}. They are exact except
for the coinvariants in homological degree l−1, by averaging.
This finite filtration proves finiteness of the Euler sum and
reduces the calculation to signed counts of these coinvariants.
All maps preserve the loop class.

Put N = K_DD⁻¹ − 1, the matrix of dimensions of positive
morphisms by class. Count fixed basis tensors under rotation
by j places. With d = gcd(j,l) and h = l/d they repeat a
closed word of d entries h times. They give ψ_h Tr(N^d)
before signs. The sign including the Euler sign is (−1)^{d−1},
and there are φ(h) such rotations at this d. Dividing by l
and summing over d gives φ(h)/h times ψ_h applied to the
trace of log(1+N), proving (4). Each sum is finite per weight.
The h = 1 term recovers λ recursively. This last argument
explains the extra information in the comparison of mixed
complexes, which does not require characteristic zero.

## Canonical implications

Both equidistributions preserve all additive invariants of
the omitted mesh categories. Their cyclic chains agree in
the mixed derived category class by class. For sorting, all
positive weights come from the common stationary quotient.

# Bounded degrees in the finite lift and one number of simple modules

Date: 2026-12-25T00:56:43+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

In the [ordinary families](2026-12-25-005452-ordinary-counterexamples-in-arbitrarily-many-independent-parameters.md) a single number
of simple modules works simultaneously for all parameter counts
r and all the allowed fields. This includes every stratum if we
use the stratified construction. The bound concerns the number
of simples. The dimensions of the algebras must grow, already
because of the number of arrows in the eight-vertex quotient.

The issue is to bound the degrees in the compact lift independently
of the number of arrows and the lengths of the matrices used in
fractions. We give a general bound for lifting a cone. The useful
feature of the two localizations is that each is specified by
two-term projective tests in one variable.

## 1. Lifting a cone without accumulating degrees along a denominator

Work over a field. Let B be ordinary finite dimensional. On left
and right B-modules take localizations at sets of maps between
finite projectives. Use cochains, with each test a cone in degrees
−1,0. On bimodules the localizations L,M act in different variables.
Allow extra coefficients in a finite graded algebra H concentrated
in nonpositive degrees with zero differential. In the application
H will be the enveloping algebra of the shifted three-vertex
auxiliary. Write j for the pair of localizations with identification
on the common restriction, as in the
[single-copy argument](2026-12-25-002010-inverting-the-parameter-at-one-vertex-suffices-for-a-single-copy.md#why-this-shortens-the-lift).
Here use the local replacements inside the original derived
category when writing localization units.

Use cells which are shifts of pairs of vertex projectives with a
vertex projective of H. A cell with generator in degree d is a
shift [−d] of this projective. A finite cell object has a finite
filtration with those cells as graded summands and triangular
differential. Work with split basic B,H and degree-zero vertex
idempotents, and allow sums of cell types.

**Lemma.** Suppose X,Y have finite cell models with generator
degrees in [a,b]. For every map jX→jY its cone is j of a finite
cell object with generator degrees in

    [ a−2−(b−a), b+1 ].                                                (1)

In particular the bound does not involve the dimensions of B,H
or the number of tests.

**Proof.** Write Γ_L,Γ_M for the fibres of the respective units.
The right adjoint applied to jY is the pullback of LY and MY
over LMY. Indeed the two localizations commute and the three
mapping terms give the adjunction. The fibre of the map to that
pullback is the iterated fibre. Thus the given map is represented by

    X → cone(Γ_L Γ_M Y → Y).                                           (2)

We describe a projective model of the first term inside this cone.

For one variable and one vertex projective P in degree zero,
construct the local replacement by successively killing all maps
from all shifts of the two-term tests. At a stage take the cone
of the evaluation from their direct sum, using actual chain
representatives of a basis of each space of maps. The increasing
union is local by compactness of each test and is the localization
since its cone from P is built out of the tests. Every stage has
terms only in degrees ≤0. Indeed a shift of a test mapping
nontrivially to the stage has lower degree at most zero, and
the added cone shifts its two terms one step to the left.
The fibre is the quotient of this union by P, shifted by [−1].
It has cells given by shifted tests in pairs of consecutive
degrees [c,c+1] with c≤0. Within each such block use the test
differential. Between blocks the differential goes to earlier
stages. If one block maps to another by a differential entry,
the lower endpoint of the recipient is at least that of the
source, by degree. Use the formal two positions even for a
zero term.

For a single bimodule cell the iterated fibre is the exterior
product of these two fibre models, shifted by the generator
degree i and with H coefficient unchanged. This follows by
applying the evaluation construction on one variable and
tensoring with the other, or by the universal property of
localization at the tests times the other projectives.
The blocks now occupy intervals [c,c+2], with c≤i, and the
differential still does not decrease lower endpoints. Each
entry changes only one factor.

For Y, group the original generators by degree i. Its
differential goes to strictly higher generator degrees because H
is nonpositive. Apply the iterated fibre to this finite filtration
and assemble the preceding models by cones in descending order
of i. This is legitimate on actual complexes: the models are
homotopically projective by their cell filtrations, so the
connecting maps have chain representatives. The resulting
model has upper generator degree ≤b+2. Between different groups
the lower endpoint of a recipient can drop by at most one.
Indeed a source generator of degree ≥c can only map by the
differential to a generator in degree ≥c+1, and its block has
width two. A chain of dependencies crosses groups at most b−a
times. Finally, every finite collection of blocks is contained
in a finite collection closed under the differential. Within
a group this follows by descending stage indices in the two
factors and finite support of images of generators. Between
groups it follows by the finite filtration.

Choose a chain model for the map to Y and a chain representative
in (2). Only finitely many blocks in the shifted fibre occur in
the images of the generators of X. Before shift their upper
endpoints are at least a+1, so their lower endpoints are at least
a−1. Closing under the differential therefore gives a finite
subcomplex U of the unshifted fibre with generator degrees in

    [ a−1−(b−a), b+2 ].

Its filtration uses whole exterior products of tests. Thus jU=0.
The map (2) factors through cone(U→Y), whose pair is still jY
by the natural map from Y. Taking the cone of this finite
representative gives (1), since both U and X now enter with
shift [1]. This proves the lemma.

## 2. A fixed auxiliary and an ordinary graph

Let B now be directed with a bound g on projective dimensions
over Bᵉ. Let P be an ordinary, possibly infinite, B-bimodule
with jP compact. Let J be a finite cell H-module with zero
class in the projective lattice, presented with a fixed list
of cells. Then

    jK ≃ jP ⊠ J

for a finite cell K with generator degrees bounded solely in
terms of g and that list. We explain why no uncontrolled
number of cone steps enters this assertion.

Every element of P lies in a finite-dimensional subbimodule.
Since j preserves filtered colimits, the identity on jP factors
through jA for such a subbimodule A by compactness. Use a projective
resolution of A with generators in [−g,0]. For any finite cell
H-module V the object R=jP ⊠ V is therefore a retract of
j(A ⊠ V). The cone of the complementary projector has value
R ⊕ R[1]. Apply (1) to realize this sum with a bound depending
only on g and the degrees in V.

Here is the rest of the finite cone argument of the
[compact lifting lemma](2026-12-16-155337-three-tensor-factors-let-an-adjoint-return-a-ray-and-kill-its-origin.md#1-a-lifting-lemma-with-prescribed-vanishing),
with the degree bookkeeping. For each vertex type in J pair
even and odd shifts, possible by the zero class. For R=jP
tensored with that vertex, R[i] ⊕ R[j] for i<j of opposite
parity can be made from adjacent pairs. Increase j by two
using the cone of

    R[j] ⊕ R[j+1] → R[i] ⊕ R[j]

equal to the identity on the matching summands and zero elsewhere.
Thus we have a bounded lift of the sum of all graded pieces
tensored with jP. Suppose a step of the filtration after tensor
is U→V→T→U[1], and we have lifted U ⊕ T ⊕ D with D the unused
pieces. Lift the cone of

    U ⊕ T ⊕ D → U[1] ⊕ U

given by the connecting map on T and the identity onto U.
The target lifts by the projector construction since U is jP
tensored with the previous filtration term. The cone shifted
by [−1] gives V ⊕ D. Thus only a bounded list of direct sums,
shifts and applications of (1) is required. This proves the
assertion, including for any fixed finite menu of cell lists.

## 3. Application and the final count

Use B(w) in [the reflection family](2026-12-25-004940-reflection-with-independent-weights-and-a-fixed-parameter-orbit.md).
The enveloping algebra has projective dimension bound g=6 by
the directed bar resolution: a radical step increases the sum
of the two layer indices (reverse the second indexing) by at
least one, and the range has length six. On the output, invert
the links and u. On the right input invert the links and t on
the Q vertex only. These are all cones of maps of projectives,
since t and 1+s t are single-layer expressions. The backwards
graph P is ordinary. Compactness of its pair is exactly the
[intermediate localization argument](2026-12-25-002010-inverting-the-parameter-at-one-vertex-suffices-for-a-single-copy.md).
In particular the input localization used in this proof keeps
the vanishing on the seed.

Shift the three vertex projectives of W once and for all to
make nonidentity maps strictly negative, for instance by
putting each successive vertex two degrees farther in the
required direction. Use H the resulting enveloping algebra.
The transported J has a fixed finite cell list: use the finite
relative bar model for the diagonal and the shifted products
of tests of [the auxiliary construction](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#2-three-extra-vertices).
The lattice coefficients depend only on the graded dimensions
of W and on the test cells. Shifting the vertices preserves
zero class. Hence §2 gives a bound independent of m and k on
the degrees of a finite model for K over C=B⊗W.

We spell out why this controls the number of simples in the
[ordinary family proof](2026-12-25-005452-ordinary-counterexamples-in-arbitrarily-many-independent-parameters.md#3-forming-one-ordinary-family).

* The degrees of C lie in a fixed interval. The right adjoint
  bimodule is obtained by left C-dual of K. On each vertex pair
  this is a tensor of a right projective and the vector-space
  dual of a right projective, up to shifts. Thus its underlying
  degrees are uniformly bounded. A uniform shift makes it
  strictly negative. The square-zero algebra, its inflated seed
  and the induced tensor test now have cohomology in fixed
  intervals. For the test use its finite projective cells before
  induction. The additional graded dual numbers have degrees
  −1 and 0.
* In the two spans all component intervals are obtained by
  taking unions, negating degrees for duals, adding intervals
  for exterior products and shifting. The tensors on the
  selected modules that might run indefinitely have already
  been evaluated by the line identity. This is the component
  list in §3 of the ordinary family proof. Thus the shifts
  there can be fixed successively, making each new entry
  strictly negative. The span algebra Γ and exceptional
  module C_exc over it have cohomology in a fixed interval
  [−b,b] with b≥1, and Γ is connective.
* We can arrange the **same** amplitude d for Δ in every
  family. Put d=2b+1. The exceptional module has a lowest
  nonzero cohomology degree l, constant after shrinking on
  the chosen integral base, since its cohomology is made
  free there and it is exceptional in every fibre. Use
  C_exc[d+l] for the last triangular entry. Its bottom
  degree is −d and its top is at most −1. By §4 of the
  ordinary family proof,
  ordinary reduction then uses exactly d new labels.

Finally H⁰ of the input to the two arms has n=24 labels.
Each of the two outer blocks has n(n+1) and the central block
has (2n+1)n. Their sum is 4n²+3n. The exceptional module adds
one label by the triangular extension, and the very last
source adds one more. We obtain the common number

    N = 4n²+3n+2+d = 2378+d.

Here d is uniform by the preceding bounds. We do not optimize
it or assert that the resulting algebras are small. The proof
controls degrees without bounding the ranks of finite cells
or specifying the entries of the projector.

The Loewy length is uniformly bounded as well. The radical
of B(w) has fourth power zero. On H⁰Δ all the new triangular
entries vanish, leaving products of tensor products of at most
two such algebras or their opposites, and scalar factors. Thus
the seventh radical power vanishes there by split basicness.
At each ordinary reduction step the quotient by a vertex e
with eAe=k is the preceding H⁰. If its l-th radical power
vanishes, (rad A)^l⊆AeA. Hence (rad A)^{2l+1}=0 because
e(rad A)e=0. The last source also has scalar corner. So one
may use 8·2^{d+1}−1 as a common bound on Loewy length.

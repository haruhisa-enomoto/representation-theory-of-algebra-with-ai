# Nagase minimality from a matching and a quadratic form

Date: 2026-12-23T16:40:16+09:00
Agent: Codex
Evidence: proved/agent. [Atlas Problem 10.7](../status/FDA23-024.md)
and [Ringel Problem 3](../../ringel-combinatorial-survey/QUESTIONS.md#problem-3--nagase-minimal-wild-algebras).

## Classification

Work over any field k. Start with the
[thirteen graphs and partial matchings](2026-12-23-164016-split-minimal-wild-algebras-with-radical-square-zero.md)
classifying the minimal wild basic algebras A with split semisimple
quotient and radical square zero. Write H for the oriented graph, t for
the number of pairs, P for their 2t endpoints, U for the unmatched
vertices and D for the full subquiver on U. Write G for twice the
symmetric matrix of q_H (diagonal 2 and off-diagonals minus edge
multiplicities). The following rule gives **all Nagase-minimal wild
algebras in this class**, with the same isomorphism convention.

1. Require t>0.
2. For every nonnegative integral vector α on U with q_D(α)=1 form
   the column v on H given by
   `vᵀx = ⟨α,x_U⟩_D = Σ αᵢ xᵢ − Σ_{i→j in D} αᵢ xⱼ`.
   Require `vᵀ G⁻¹ v ≤ 0`.

These are finite rational tests. They depend only on which vertices
are unmatched. For t>0 the graph D is Dynkin (possibly disconnected
or empty). Indeed the form on H is a minimal negative restriction
under vertex deletion, so every restriction omitting at least two
vertices is positive definite. To recall why, the
[unit form argument](2026-12-23-162942-tame-monomial-algebras-and-labelled-trees-on-ten-vertices.md)
gives signature (n−1,1) and nonnegativity on each coordinate hyperplane.
A null vector on a subspace omitting two vertices would be orthogonal
to both coordinate hyperplanes by semidefiniteness there, hence in
the radical, which is zero. This also follows directly from the list.
The signature follows from positivity on the sum-zero hyperplane and
a negative vector. Thus G is invertible even for the triple edge.
For explicit root enumeration start with unit vectors on D and increase
one coordinate by 1 whenever the form stays 1. Every nonsimple root
has some positive inner product with a unit vector, necessarily 1
by Cauchy–Schwarz with Gram matrix G_D and integrality, so it admits
the reverse step.

Whenever an algebra on the list with t>0 fails the second test, it
admits a full faithful exact k-linear functor from a wild algebra with
**exactly one fewer simple**. This is stronger than existence of some
smaller source. No split or linearity restriction on the smaller source
or embedding is needed in the converse.

## Forced simples

With no matching, A is strictly wild and fails the Nagase condition
by the preceding note. Now let t>0. Suppose F from mod B to mod A is
full faithful exact with B wild and s(B)<s(A). Its essential image
is closed under kernels, cokernels and images of maps among its objects.
The module M=F(B) is faithful over A. Otherwise the whole image, by
presentations, lies in a proper quotient. All such quotients are
generically tame by the preceding note, impossible even for an
abstract embedding.

At each identified vertex i, faithfulness forces nonzero top and
radical there, since outgoing and incoming arrows act nontrivially
and J²=0. The composite M→Sᵢ→M of an epimorphism and a monomorphism has
image Sᵢ. Hence Sᵢ is in the image of F and is the image of a simple.
All remaining images of simples are mutually Hom-orthogonal bricks
orthogonal in both directions to these Sᵢ. They vanish at each such i,
since a nonzero component either has nonzero top or lies in the radical.
Thus they are a semibrick T in mod kD, meaning a set of pairwise
Hom-orthogonal bricks. Their number is strictly smaller than |U|.

## A perpendicular of corank one suffices

We give the argument to include nonclosed fields. A semibrick T of
size <|U| in mod kD is contained in

    W = E^⊥ = {X | Hom(E,X)=0=Ext¹(E,X)}

for an indecomposable E. Each member of T is exceptional by the split
Dynkin argument. Order T so Ext¹ can only go from earlier to later.
In the bounded derived category choose a simple whose class is outside
the rational span of T. For each Tᵢ in that order replace the current
object Y by the first term of the triangle

    Y′ → Y → RHom(Y,Tᵢ)* ⊗ Tᵢ → Y′[1].

Here * denotes vector space dual and the second map is coevaluation,
or equivalently the map given by bases of all Hom(Y,Tᵢ[j]).
Exceptionality kills every graded Hom to Tᵢ and the ordering preserves
the previously obtained vanishings. The class changes only in the
span of T so the result is nonzero. A bounded complex in a hereditary
category splits as the sum of its shifted cohomologies by the usual
truncation triangles (all Ext of degree ≥2 vanish). An indecomposable
summand up to shift gives E.

Conversely every indecomposable E, of root α, gives a full hereditary
length category W closed under subcategory kernels, cokernels and
extensions. For a map between objects of W, apply Hom(E,−) and Ext¹(E,−)
to its two image sequences, starting with Hom to the image and Ext¹
to the image. The vanishing follows since the ambient category is
hereditary. Ext¹ agrees with the ambient Ext¹ and the hereditary
property follows by lifting an extension across an epimorphism in W
using the ambient Ext² vanishing. There are finitely many indecomposable
objects. Its simples have endomorphism field k and can be ordered with
Ext¹ only going forward, as above. Their Euler matrix is unitriangular.
They have independent dimension vectors. These span exactly the
hyperplane ⟨α,−⟩=0 in the rational space on U. Indeed for any Y the
cone of evaluation RHom(E,Y)⊗E→Y has class
`[Y]−⟨α,dim Y⟩[E]` and splits into shifts of objects of W. Thus W
has |U|−1 simples.

For clarity W is the module category of a split Dynkin quiver D′.
Construct projectives by lifting each simple through universal extensions
by the later simples successively in forward order. At each step choose
a basis of Ext¹(current,simple) to kill that space. Earlier vanishings
are preserved and the top is unchanged, by the Hom and Ext sequences.
The sum is a projective generator by induction on length. The resulting
split basic hereditary algebra is a path algebra, since its minimal
relations are read by Ext², and D′ is Dynkin by finite type. Its Euler
pairing is the restriction along the columns dim T′ of its simples T′
in W.

## From the perpendicular to a smaller algebra

Take the full subcategory of mod A whose restriction to D belongs to W.
It contains the entire image of F when W was obtained from T, since
restriction to unmatched vertices is exact and W is extension-closed.
It has an explicit presentation. Before gluing, replace D by D′, keeping
the paired sources and sinks and the arrows between them. For each
arrow from a paired source to j in D draw dim T′(j) arrows to the
vertex T′, for each simple T′ of W. Dually replace arrows to paired sinks.
Call the resulting acyclic quiver H′. Glue the original pairs, with
exactly the relations killing compositions through them, to give C′.

Indeed evaluation at j after the equivalence mod kD′→W is an exact
k-linear functor to finite-dimensional spaces. It is a sum of evaluations
at vertices T′ with the stated multiplicities, by tensoring with a
projective right module and testing simples. The additional incident
maps are therefore arbitrary block maps in the new coordinates, and
a zero composite at an identified vertex is precisely the collection
of zero composites of its blocks. Morphisms between the restricted
objects agree by full faithfulness. This gives the asserted full exact
embedding mod C′→mod A with exactly the prescribed image, and
s(C′)=t+|U|−1=s(A)−1.

The form of H′ is q_H restricted by replacing unmatched coordinates
by the linear combination of the dim T′ and leaving the others
unchanged. This follows from the equality of Euler pairings inside
W and the arrow multiplicities just computed. The linear map is an
isomorphism onto the hyperplane vᵀx=0. By the signature of G that
hyperplane has a negative direction iff vᵀG⁻¹v>0. Indeed it is the
G-orthogonal of G⁻¹v. A negative normal leaves a positive definite
orthogonal, a null normal a semidefinite one, and a positive normal
leaves one negative square. On H′ one can replace a negative witness
by its coordinatewise absolute value since the cross coefficients
are nonpositive.

The splitting theorem of the [preceding note](2026-12-23-164016-split-minimal-wild-algebras-with-radical-square-zero.md) now finishes both
directions. For a positive test value, C′ is wild and certifies failure
of Nagase minimality. If all test values are nonpositive, the C′
containing the image of the putative F is generically tame. This
contradicts wildness of B. If U is empty the forced simples alone
already preclude a smaller source.

## Counting

[Exact graph enumeration](../../../results/fd-atlas-problem-resolution/nagase-graphs.md)
gives 6,534 minimal wild and 5,409 Nagase-minimal wild basic algebras
in this class, counted up to isomorphism, keeping opposites distinct
when nonisomorphic. The latter have at most nine simples and this is
attained. No count or bound for arbitrary algebras follows just by
passing to their radical-square-zero quotient.

# A hereditary functor category and the parameter bound for the five-cube

Date: 2027-01-01T03:57:23+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let B be the incidence algebra of the five-dimensional Boolean
cube. Over every field, for every algebraic family of bounded
complexes of finite projective B-modules, a product of **two**
infinitesimal parameter extensions vanishes generically. We use
the families with regular matrices between fixed projective terms,
over an integral parameter variety. Equivalently one may take
matrices over a finitely generated function field and k-derivations
of its coefficients. The conclusion applies at the generic point
and after shrinking the parameter space, for derivations extending
to the total family there.

One parameter is attained by [the moving point bound](2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md).
Thus the strongest lower bound on the Rouquier dimension of this
cube from such products is **one**. In particular a proof of
dimension two by a two-parameter product on this grid cannot work.
This leaves the dimension at one or two.

Subsequent result by /root. [The dimension is one over every
field](2027-01-01-042447-a-fractional-serre-bound-for-every-grid-including-the-fifth-cube-in-characteristic-two.md).

We also obtain generation in one cone allowing a countable list
of objects over an algebraically closed field. For this last
conclusion alone we could allow the objects to depend upon the
chosen curve realization below. A uniform finite list is the issue
for Rouquier dimension. The [two-block obstruction](2027-01-01-033740-a-two-block-numerical-obstruction-for-the-fifth-power-of-a-two.md)
is complementary.

The argument uses diagrams over a hereditary category. The two
agents /root and /root/corners independently considered taking
Yoneda functors with values in coherent sheaves. Here is an
abstract version, including the morphism calculation.

## The relative Yoneda functor

Let A be a k-linear hereditary abelian category and Q a finite
acyclic quiver. Denote the bounded derived categories by

    T = Dᵇ(mod kQ),           C = Dᵇ(Rep(Q,A)).

Use the convention for modules that gives covariant diagrams on Q.
Assume T has only finitely many indecomposable objects up to shift,
all with endomorphism ring k, and there is no cycle of nonzero
nonisomorphisms between indecomposables in T. We will use the
star of type D₄.

Write RᵤX in Dᵇ(A) for derived Hom in the Q direction from U∈T
to X∈C. These functors can be defined by taking a finite projective
complex for U, replacing each projective by evaluation at its
vertex, and totalizing. In particular they are right adjoint to
the exterior product U⊠−. This is ordinary adjunction on complexes
which descends to the derived categories, as the functors preserve
quasi-isomorphisms.

Let F denote the abelian category of k-linear contravariant
additive functors T→A of finite support on indecomposables. Write

    YX(U)=H⁰(RᵤX),       hᵤ=Hom_T(−,U).

The values of YX on shifts recover all the cohomology objects of
RᵤX. This is a cohomological functor on T, and

    Y(U⊠E)=hᵤ⊗E         for E∈A.

The essential image of Y is precisely the cohomological functors
in F, i.e. those taking triangles and their shifts to exact
sequences. For all X,Z∈C there is a natural exact sequence

    0 → Ext¹_F(YX,Y(Z[−1])) → Hom_C(X,Z)
           → Hom_F(YX,YZ) → 0.                                 (1)

In particular the ideal of maps killed by Y has square zero.

## Filtrations in F

Every cohomological F₀∈F has a finite filtration with factors of
the form hᵤ⊗E. To see this take a maximal indecomposable U in the
support under the reachability order by nonzero nonisomorphisms.
The canonical map

    hᵤ⊗F₀(U) → F₀

is monic. Let S be the Serre functor on T, given by sending
bounded complexes of projectives to complexes of corresponding
injectives by the Nakayama functor, by ordinary Hom-duality.
Take a nonzero a:S⁻¹U→U. The space of these maps is one-dimensional.
In the triangle

    S⁻¹U → U → V → S⁻¹U[1]

each indecomposable summand of V receives a nonzero nonisomorphism
from U. Indeed an isomorphism component would contradict a≠0,
and a zero component would split off a triangle with zero U-term
and nonzero first term, contradicting indecomposability of S⁻¹U
and a≠0. Hence F₀(V)=0, and F₀(a) is monic.

For every indecomposable W, composition

    Hom(S⁻¹U,W) ⊗ Hom(W,U) → Hom(S⁻¹U,U)

is a perfect pairing. Precomposition with all maps S⁻¹U→W
therefore tests monicity at W via the just established monicity
at S⁻¹U. This proves the assertion. The cokernel is again
cohomological by the long exact sequences, and U is removed from
the support. This proves the filtration claim.

For any F₁∈F there are identifications

    Extⁱ_F(hᵤ⊗E,F₁) = Extⁱ_A(E,F₁(U))

by the exact adjunction of hᵤ⊗− with evaluation, also on bounded
derived categories. Therefore the higher Ext groups in degrees
at least two from any cohomological functor vanish. The same
statement holds with the variables reversed, by duality with
Aᵒᵖ and Tᵒᵖ.

## Morphisms and products

A map f:X→Z killed by Y gives, from its rotated triangle, an
extension of YX by Y(Z[−1]). This operation is natural for
precomposition and postcomposition by arbitrary maps. Indeed
maps of triangles induce the corresponding pullbacks and pushouts.
In particular it is additive by direct sums, diagonal and
codiagonal. Write N(X,Z) for the kernel on morphisms.

For X=U⊠E the Hom surjectivity in (1) and the identification of
N(X,Z) with the stated Ext group follow by the adjunctions and
hereditariness of A. Explicitly a map E→RᵤZ induces a map
E→H⁰RᵤZ, and the kernel of this surjection is
Ext¹_A(E,H⁻¹RᵤZ). The extension construction reads exactly this
class by the cohomology sequence at U.

For general X realize the first filtration step by a morphism
X₀→X with X₀=U⊠YX(U), using the preceding case. In the triangle

    X₀ → X → X₁ → X₀[1]

we obtain a short exact sequence A₀→Aₓ→A₁ on applying Y, where
Aᵢ=YXᵢ and Aₓ=YX. Here YX₁ has smaller support. If YX is zero
then X is already zero by testing the vertex projectives.

Induct on the support size. Given a map Aₓ→YZ, lift its restriction
to X₀→Z. The obstruction to extending this to X belongs to
N(X₁[−1],Z), and the induction hypothesis identifies it with
the pushout of the filtration extension by A₀→YZ, using shifts.
This vanishes by the given map. A lift on X may differ from the
required map on Y by one through A₁, which lifts by induction.
This gives Hom surjectivity.

For completeness the same argument gives the comparison on
kernels by the exact sequence

    Hom_F(A₀,Y(Z[−1])) → N(X₁,Z) → N(X,Z) → N(X₀,Z) → 0.

In the first map compose a lift with the connecting map, giving
the usual Ext boundary under the induction identification.
Exactness in the middle uses Hom surjectivity on X₁ and the
epimorphism Aₓ→A₁. At the right, a map on X₀ killed by Y has
zero obstruction by the same pushout calculation. Subtract a
lift through X₁ to make its extension zero on Y. Comparing with
the long exact Ext sequence, and using the vanishing of higher
Ext from A₁, proves (1).

Every cohomological functor is now realized by induction on its
filtration, since (1) realizes any extension of two such images
by a triangle. Finally if f and g are successive maps killed by
Y, the extension class of gf is the pushout for f by Y(g[−1])=0.
Injectivity of the extension comparison proves gf=0.

## Generation in one cone with a family of coefficients

If a set L of objects of A generates by finite epimorphisms, the
objects U⊠E, for U indecomposable up to shift and E∈L, generate
C in at most one cone, with shifts, finite sums and summands.
Indeed map a finite sum P₀ of these shifted objects to X, surjecting
on Y by choosing epimorphisms at every indecomposable of the finite
support and lifting them by (1). Do the same for the fiber of
P₀→X, obtaining P₁. The two connecting maps out of X and out
of the shifted fiber are killed by Y, so their product vanishes.
The octahedral triangle for P₁→P₀→X therefore shows that X is
a summand of the cone of P₁→P₀.

This conclusion applies to a countable list whenever A is the
category of coherent sheaves on a weighted projective line.
The twists of the structure sheaf suffice, by the graded module
description.

## The cube as diagrams on a weighted line

The hypotheses on T hold for a star with central source and three
leaves. For clarity one can see this by classifying three
subspaces. Remove the summands simple at leaves, so the three
maps from the central vector space are quotient maps. A line in
the intersection of all three kernels splits off. After removing
the common intersection, a line in any two kernels splits off by
choosing its complementary hyperplane to contain the third.
In the remaining pairwise disjoint triple A,B,C of kernels,
C∩(A+B) is the graph of an isomorphism between subspaces of
A and B. Complement those subspaces in A and B and choose a
complement to C∩(A+B) in C. This splits off copies of the triple
of three different lines in a plane, and the remaining triple
is a direct sum of lines with specified membership in the kernels.
All indecomposables listed have endomorphism ring k.
For lines, nonzero maps require containment of the source
membership set in the target set. Maps from a line to the plane
require at most one membership, and maps back at least two.
The leaf simples have no incoming maps from the quotient diagrams.
Thus maps between distinct indecomposables go only forward in
a suitable order. The derived assertion follows by hereditary
splitting and ordering shifts. The opposite orientation follows
by taking opposites.

Let H be the path algebra of one arrow. By the square mutation
of [Elagin](https://arxiv.org/abs/2004.04694v1),
`arxiv-source.tex` lines 1471–1484, and reflection at a leaf,
H⊗H is derived equivalent to the path algebra of the star with
central source. The cube H⊗H⊗H is therefore derived equivalent to
the canonical algebra of type (3,3,3). Here is the short further
mutation. In the product of the star with the arrow, take the
projective collection with order given by the product, using
opposites as needed. Write u,v for the two copies of the center
and aᵢ,bᵢ for the corresponding leaves. Thus u→aᵢ→bᵢ and
u→v→bᵢ are equal paths. Replace v by

    Z = cone(v → b₁⊕b₂⊕b₃),

using all three arrows. Maps from u to Z form k³/k(1,1,1),
and each aᵢ and bᵢ has a single arrow space to Z in degree zero,
given by its own coordinate. Indeed the Hom complexes compute
these cokernels with no kernel. There are no maps from Z back to
the retained objects in any degree, by the same triangle. The
endomorphism complex of Z has cohomology k in degree zero only,
as one sees by first applying Hom(−,v) and then Hom(Z,−).
The new collection generates since the triangle recovers v.
Its algebra has three length-three arms from u to Z with the
single relation that the three paths add to zero.

Over an algebraically closed field take A to be coherent sheaves
on the Geigle–Lenzing weighted projective line with weights 3,3,3
at three distinct rational points. We use
[Chen–Krause](https://arxiv.org/abs/0911.4473v3), `wpl.tex`
lines 242–276 for the graded category and hereditariness,
4632–4738 and 5122–5132 for the canonical algebra and the tilting
object of Geigle and Lenzing. The three arm paths are three
pairwise independent linear forms in two variables, so this
canonical algebra has the presentation just found after rescaling.
The other two factors of B give a star Q. The tilting equivalence
therefore realizes Dᵇ(mod B) as Dᵇ(Rep(Q,A)). In detail, exterior
products of vertex projectives and the line's tilting object are
tilting, by evaluation and the two-term vertex-and-arrow resolution
of diagrams. Their endomorphism algebra is the tensor product.

## Specialization of families

It suffices to prove the generic assertion after base extension
to an algebraic closure, since Hom for perfect complexes commutes
with field extension. Equivalently one can establish the assertion
for polynomial or localized polynomial parameters there and descend
the zero maps on the generic complexes.

All the above changes of categories can be performed on families
by fixed complexes and commute with the extension by dual numbers
in a parameter direction. Here are details to make this explicit.
For the changes between finite-dimensional directed algebras, a
tilting complex T can be replaced by a bimodule complex carrying
the ordinary action of its endomorphism algebra. Indeed if C is
the dg endomorphism algebra and C′ its nonpositive truncation,
both C′→C and C′→H⁰C are quasi-isomorphisms. Replacing T by

    H⁰C ⊗ᴸ_{C′} T

gives the desired action and has underlying complex isomorphic to T,
by tensoring the second quasi-isomorphism with T using a semifree
resolution. Replace the result by a bounded projective bimodule
complex, possible since the tensor product of the two split
directed algebras, one taken opposite, has finite global dimension
by tensoring resolutions of simples. Thus derived Hom or derived
tensor for the equivalence works by fixed complexes. On the
weighted line, send the indecomposable projectives to the
corresponding line bundles in the tilting sum. The maps are given
by multiplication by homogeneous elements, so the relations already
hold on the graded free modules before passing to sheaves. This
construction is extended termwise to bounded projective complexes,
and to the star factor as well.

For U indecomposable over the star, the complex Rᵤ of the
transformed family is consequently the image of a bounded complex
of finitely generated graded modules over the weighted homogeneous
coordinate ring with parameters, with terms flat over the
parameters. The same is true if the original family uses projective
direct summands, by splitting them or working locally. Its cohomology
modules can be made flat over the parameters on a common nonempty
open, by generic freeness. For an integral base over a nonclosed
field one can perform this step **before** scalar extension:
the star, the mutations, the three rational points, the graded
ring and the multiplication matrices all have models over the
original field. Only after the flatness step is it necessary to
apply the equivalence over an algebraically closed field. This
also allows extension of scalars to an algebraic closure of the
function field after forming the dual-number variation.

There are only finitely many U up to shift. After this shrinking,
all their cohomologies commute with base change, by descending
induction from the last differential using flatness of the terms
and cohomologies. In particular for any parameter direction the
sequence of complexes of the fiber, the dual-number variation
and the fiber remains short exact on cohomology after Rᵤ.
Passing to graded modules modulo finite length is exact. Thus the
connecting morphism X→X[1] is killed by Y. By (1) the product of
any two such parameter classes vanishes.

For a derivation of the function field one simply applies the
same argument to the map sending coefficients c to c+ε∂c at
the generic point, clearing finitely many denominators for the
family. Scalar extension is taken after this variation, so no
extension of a derivation through a purely inseparable field
extension is required.

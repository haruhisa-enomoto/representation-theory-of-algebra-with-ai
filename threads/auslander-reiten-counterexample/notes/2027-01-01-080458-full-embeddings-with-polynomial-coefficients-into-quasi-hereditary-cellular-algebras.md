# Full embeddings with polynomial coefficients into quasi-hereditary cellular algebras

Date: 2027-01-01T08:04:58+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let D be a finite directed dg algebra over any field k.
Thus D has finitely many ordered vertex idempotents,
diagonal copies of k, finite total dimension and all other
arrows strictly forward. Use finite total cohomology for
the subscript fd on a derived category. All embeddings
below have dg enhancements.

**Theorem.** In each of the two cases

    R=k[z],                 |z|=0,
    R=k[z,w],               |z|=|w|=2,

there is an ordinary split basic quasi-hereditary cellular
algebra Λ with a fully faithful embedding

    D_fd(D⊗R)  →  Dᵇ(Λ-mod).

All objects of the source have class zero after embedding.
A family with cohomology supported in a common finite interval
has images represented by finite projective complexes
supported in a common finite interval too. Λ has a cellular
heredity chain with transposition fixing the vertex
idempotents, as in the
[embedding criterion](2027-01-01-075951-a-cellular-embedding-criterion-for-categories-with-a-full-exceptional-collection.md).

In particular one may start with any finite-dimensional
directed ordinary algebra, with **no** symmetry assumption
on its Euler form, and allow modules with a commuting
operator. For the first case this gives the bounded derived
category of those finite-dimensional modules, interpreted
as the finite-cohomology subcategory of the derived category
of all modules. The second case preserves the absence of
positive derived maps on a family after tensoring over k
with the residue module of R. We will use it to transfer
an infinite presilting family.

The point is to arrange zero Euler characteristics **between
all different vertices** of a finite directed presentation.
We can change the Euler characteristics independently after
the first three layers. On the initial four vertices a
short complex has zero evaluation on the localized category
and its coefficients on projectives sum to one.

## 1. A finite directed presentation

Put T=End_R(R⊕R[1]) with matrix units chosen so that
a=e₁₂ has degree 1 and b=e₂₁ degree −1. We use the
[finite homogeneous resolution argument](2026-12-05-063438-finite-windows-with-local-generators-of-class-zero.md)
and the
[localization of a finite directed window](2026-12-08-080643-finite-cubical-models-arrow-base-change-and-the-auxiliary-window-for-arc.md#the-localization-of-the-finite-directed-window).
The construction is recalled here to specify the first
three weights, which matter in this application.

First use separate internal and homological gradings.
Start with the letters a,b and the variable or variables
of R. Impose the relations

    aa=bb=0,        ab+ba=1,

and centrality of the variables, by adjoining one letter
in resolution degree one with the appropriate differential
for each relation. For the second case, the cited
[explicit presentation](2026-12-08-082158-a-nineteen-cell-one-vertex-presentation-of-the-auxiliary-polynomial-chart.md)
completes this list by finitely many more letters.
For the first case the criterion in the first citation
applies starting with exactly our presentation. Indeed
under graded Morita equivalence the diagonal goes to
the diagonal of k[z], with free resolution given by
z on the left minus z on the right. Since z has degree
zero the diagonal has zero class in graded K₀ and is
perfect.

Totalize by taking internal degree minus resolution
degree as in the cited argument, with the product twisted
by (−1)^{internal degree of first factor times resolution
degree of second factor}. This gives a quasi-free dg algebra
with triangular differential and a quasi-isomorphism to T.
Give a,b,z weight 1, the relation letter A for aa weight 2
and the relation letter for bb weight 3. Assign all other
letters weight at least four, increasing as necessary so
that terms of the differential never have larger weight
than the letter. This is possible in the given cell order,
also with w in weight at least four.

Homogenize using a central closed link t of degree zero
and weight one. Take vertices 0,…,m where m is the
maximum of four and the chosen weights. From i to j≥i
take the weight j−i part of the homogenized dg algebra.
Denote the resulting directed dg algebra by C. Localization
at the links recovers the quasi-free algebra above, hence T.
In particular sending all links to identities and using the
map to T on the other letters gives a fully faithful
restriction on derived categories. This is the linked
window calculation. In that calculation one first resolves
the sliding of each letter along each adjacent link by one
homotopy per square. Inverting the links identifies the
layers, cancelling all duplicate letters against those
homotopies. The map to T uses the given cell augmentation.

The same fully faithful restriction holds with any extra
tensor coefficient D. For example the multiplication
isomorphism for derived base change along the localization
is preserved by tensoring over k with D, using the diagonal
of D on the additional factor. One can use a dg category
with repeated copies of the single object of T throughout
so no identification of different idempotents in a unital
algebra map is needed.

## 2. Euler characteristics in the first three steps

Write F(s) for the weight polynomial of the free letters,
counting each even cohomological degree with +1 and each
odd one with −1. This excludes the central link. We have

    F(s)=−s−s²−s³+O(s⁴).

Indeed the first weight counts two odd letters and one
even, and the next two letters are both odd. By the word
basis the Euler series for the morphism complexes at
successive distances is

    1 / ((1−s)(1−F(s))) = 1+O(s⁴).                                (1)

Taking Euler characteristics commutes with passing to
cohomology here. Thus every off-diagonal pair within
distance three has Euler characteristic zero.

Let Eᵢ=eᵢ C denote the right projective testing layer i
of a left module. Call a right complex invisible on T
if its derived tensor with every restricted left T-module
vanishes. The cone of any link Eᵢ→Eᵢ₊₁ is invisible.
The following **three** projective terms are particularly
useful. Take a free filtered right dg module on generators

    c₀ at 0 in degree 0,      c₁ at 1 in degree 0,
    c₃ at 3 in degree 1,

with differential

    dc₃=0,       dc₁=c₃ ba,       dc₀=c₁ a + c₃(t³−bA).

The letters in these formulas are taken at the appropriate
layers in composition order. Since dA=aa and b is odd,
d(t³−bA)=baa. The sign from c₃ now gives d²=0.

This complex is invisible. In the two-dimensional matrix
factor write l,h for the lower and higher degree basis
vectors. Then a sends l to h, ba projects onto l,
t is the identity and A acts by zero. Besides zero values
the differential is

    c₀ l ↦ c₁ h + c₃ l,        c₀ h ↦ c₃ h,       c₁ l ↦ c₃ l.

Its image is its kernel, over every field. This evaluation
is tensored with the remaining R-complex, by the elementary
matrix equivalence. The calculation also works with extra
actions by forgetting them to check acyclicity.

The class on projectives is [E₀]+[E₁]−[E₃], with sum of
coefficients **one**. Together with the consecutive
differences provided by the link cones, it spans over
ℤ the entire lattice on E₀,…,Eᵣ for every 3≤r≤m.
Each integral combination is realized by a finite sum
of shifts of invisible complexes. If one uses only
generators with indices at most r, its components are
supported in the same prefix, since the algebra is
directed.

## 3. Correcting all other entries

Order the vertices of H=D⊗C first by D vertex and then
by layer. For a vertex v=(j,l) take the following prefix
of earlier vertices.

* Use all earlier D blocks.
* If l≥4, include also the layers 0 through l−1 of block j.

For every right projective with index in this prefix
its class is represented by an invisible right H-complex,
now testing restriction from D⊗T. Use the right D
projective at the indicated block tensored with the
complexes of §2. They are supported in the prefix. The
vectors of Euler characteristics of the components of
the projectives on this prefix form an integral basis,
by triangularity with diagonal ones. Hence there is a
finite right complex C_v built by these sums and shifts
with

    χ(C_v e_i) = −χ(e_v H e_i)

for every index i in the prefix. This equality also
holds on all earlier indices omitted from the prefix,
since both sides are zero there by (1). Here χ of a
complex alone denotes its Euler characteristic.

Let S_v be the simple left dg module concentrated at v.
Form the dg square-zero extension

    H′ = H ⋉ I,         I = ⨁_v S_v ⊗ₖ C_v.

It remains finite directed, and every vertex pair
off the diagonal has Euler characteristic zero. For
every restricted module M from D⊗T we have I⊗ᴸ_H M=0.
Thus induction from H to H′ followed by restriction
gives back M by the unit map. The induction is fully
faithful on the full subcategory of such objects by
adjunction. These statements are at the level of
derived mapping complexes.

## 4. Passage to an ordinary algebra

The perfect category of H′ has the vertex projectives
in reverse order as a full exceptional collection.
All finite-cohomology objects are perfect. Indeed the
finite normalized relative bar resolution over the
diagonal field factors terminates, since all radical
factors strictly change vertex. The Euler form is
symmetric by §3. Apply the
[cellular embedding criterion](2027-01-01-075951-a-cellular-embedding-criterion-for-categories-with-a-full-exceptional-collection.md)
to this category. Composing with §3 and the matrix
equivalence gives the asserted embedding.

At each vertex the underlying cohomology Euler
characteristic of M is zero, because the matrix factor
takes two adjacent shifts of the same complex. This
is unchanged on induction by the unit isomorphism.
The projective component vectors for H′ again form
a unitriangular matrix. They detect classes since the
projectives generate the group by the bar resolution.
Thus the class is zero already in per H′.

To check the uniform interval assertion, restriction and
the matrix equivalence preserve a common bound up to the
single shift. Induction preserves the cohomology bound
on restriction as above. In the same finite bar resolution
the terms are sums of fixed vertex projectives tensored
with a bounded number of fixed finite arrow complexes
and with one vertex complex of the object. Each such
vector-space tensor is a sum of shifts in a common
finite interval in the derived category of k. The
length of the bar resolution and the projective
representatives of the images of the finitely many
vertices are fixed. Taking its successive cones using
maps of bounded projective complexes therefore gives
the required uniform interval.

## 5. Two consequences

With D=k and R=k[z], the residue modules k[z]/(z−λ)
give objects of class zero with one scalar self-map
and one first self-extension, mutually orthogonal in
every degree for different λ. They have exactly these
derived maps by the length-one free resolution. All
the objects live over the same quasi-hereditary cellular
algebra. One can use arbitrary finite modules, including
all closed points, without assuming k algebraically closed.

For R=k[z,w] with variables of degree two, let k₀
be the residue module at the origin. Then

    RHom_{D⊗R}(X⊠k₀,Y⊠k₀)
        ≃ RHom_D(X,Y) ⊗ₖ Λₖ(ε₁,ε₂),             |εᵢ|=−1.

Indeed use the Koszul resolution with the two odd
generators in degree one and differentials z,w.
Contraction by each dual coordinate in the exterior
part gives cocycles in the endomorphism complex of
this resolution, anticommuting and squaring to zero.
After composing with the augmentation they give the
basis of the Hom to k₀. This proves the formula including
the products and in characteristic two. Thus pairwise
vanishing of positive maps is preserved, as are
orthogonality in all degrees and the scalar degree-zero
condition in the absence of positive maps. The analogous
one-variable construction has just one exterior
generator, in degree one.

# Infinite families equal to both higher perpendiculars over every field

Date: 2027-01-01T03:05:42+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Result

Let n≥2 and k be any field. There is a finite-dimensional symmetric
k-algebra Γ admitting **continuum many distinct** additive
summand-closed subcategories C of finite right modules satisfying

    C = {X | Extⁱ_Γ(C,X)=0 for all 0<i<n}
      = {X | Extⁱ_Γ(X,C)=0 for all 0<i<n}.                       (1)

Each C has infinitely many indecomposable classes. In fact these
are all the possible cardinalities in the following sense. There
are exactly continuum many subcategories satisfying (1) in this
example, and every one has countably infinitely many indecomposable
classes. No functorial finiteness is imposed. If the transcendence
degree of k over the field of definition below is at least n,
none of them has even one of the two approximation properties.

For at least three elements in k take Λ the tensor product of n
canonical algebras of type (2,2,2,2) at four distinct rational
marks on each projective line, and Γ=Λ⋉DΛ, of dimension 2·16ⁿ.
Over the two-element field view the algebra for the four-element
field as a k-algebra. In that case symmetry follows by composing
the symmetrizing trace with the field trace. One can always take
the marks over a subfield F of finite type over the prime field,
using F=k when k is finite.

This extends the [two-dimensional construction](2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md),
referred to as the two-dimensional note below. In particular
taking the sum over indecomposables gives the corresponding higher
versions of Problem 13.48 by the same finite-generation argument
for Ext. The extra count also holds when n=2.

## Reductions

In the stable category T of a symmetric algebra use suspension
[1]=Ω⁻¹ and W=[−n−1]. Stable duality gives

    D Hom(X,Y) ≅ Hom(Y,X[−1]),
    D Hom(X,Y[i]) ≅ Hom(Y,WX[n−i]).                             (2)

Positive degrees agree with ordinary Ext. Say that a family is
n-rigid when the groups in (1) between its members vanish. Let P
be the additive and summand closure of a finite n-rigid family
with WP=P. Include all projectives when working in modules.
Write Z_P for either perpendicular in (1) with C replaced by P.
They agree by (2). As in the [reduction argument](2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md#reducing-by-finitely-many-rigid-objects)
let U_P=Z_P/[P], quotienting by the maps through P.

Here are the details for the new range of degrees. The category
Z_P is extension closed and Frobenius with projective-injectives
P. Indeed a left P-approximation of X∈Z_P gives an exact sequence

    0 → X → P_X → X′ → 0.                                       (3)

The map is monic since P contains the injectives. We have
Ext¹(X′,P)=0 by the approximation property and n-rigidity,
and Extⁱ(X′,P)=Extⁱ⁻¹(X,P)=0 for 2≤i<n by dimension shifting.
Thus X′∈Z_P. Right approximations work dually. The suspension
Σ_P in U_P is represented by X′. For X,Y∈Z_P and 1≤i<n,

    Hom_{U_P}(X,Σ_Pⁱ Y) ≅ Extⁱ_Γ(X,Y).                           (4)

For i=1 this is the comparison for the inherited exact structure.
For i≥2 successively replace the second variable by the cokernel
in (3) and lower i by one, since Extʲ(X,P)=0 for 1≤j<n.

Consequently W acts on U_P commuting with Σ_P on isomorphism
classes, and (2) for 1≤i<n holds there with Σ_P in place of [1].
Indeed W preserves the subcategories in question and transports
approximation triangles to approximation triangles. Indecomposables
outside P retain their labels, by the local endomorphism ring
criterion. Enlarging P by a finite W-stable n-rigid family Q
in U_P gives another such subcategory P+Q in T. Its reduction
can be computed by reducing U_P by Q. In fact (4) identifies the
perpendicular, the two ideals successively give [P+Q], and the
triangle of (3) for P+Q descends to a left approximation triangle
for Q in U_P. Its last object models the next suspension, since
redundant summands in an approximation add only summands of Q.
Thus applying a common power of Σ_P before reducing by the
correspondingly shifted Q preserves the Hom groups and intertwines
the further suspensions and W on isomorphism classes.

## Detection

Assume an ordered collection of nonzero objects R_m indexed by
integers in T has the following properties.

* Each add R_m is W-stable. They are jointly n-rigid,
  Hom(R_l,R_m)=0 if l>m, and together generate T as a thick
  subcategory.
* Every finite sum of distinct blocks has endomorphism ring of
  finite global dimension.
* For a given finite set of blocks there exists m below all the
  indices such that each block P₀ of the set admits triangles

      K_{r+1} → Rʳ → K_r → K_{r+1}[1]      for 0≤r<n,             (5)

  with K₀=P₀, K_n=Rⁿ and all Rʳ in add R_m.

Let P be the additive closure of finitely many reserved blocks.
For every nonzero X in U_P there is an unused l and an integer b
such that

    Hom_{U_P}(Σ_P^b R_l,X) ≠ 0.                                (6)

For P empty this follows from thick generation. Otherwise suppose
(6) fails. Represent Σ_P^j X for all integers j by X_j with no P
summands. For each unused l, every shift of R_l in U_P has zero
Hom to X_j. The same holds with X_j replaced by W X_j since the
blocks are W-stable. By (2) in degree one in U_P, all maps
from X_j to all shifts of R_l also vanish. Indeed write any such
Hom as first Ext to the preceding shift and dualize to degree n−1.

For the particular m of (5), Hom(P,R_m)=0 in T. Thus in T we have

    Hom(X_j,R_m[s])=0   for 0≤s<n,
    Hom(R_m,X_j[−t])=0  for 1≤t≤n.                             (7)

Here degree zero in the first row uses that maps through P vanish,
the positive degrees follow by (4), and the second row follows by
stable duality.

Write the triangles of (3) as

    X_j → P_j → X_{j+1} → X_j[1].

Use minimal stable approximations, so no extra P summand occurs
in the cone. Indeed the connecting morphism would be zero on such
a summand by Ext¹(P,X_j)=0, giving a redundant split summand in
the middle. By (7) every map R⁰→X_j that vanishes in P_j is zero.
The same is true with P₀ in place of R⁰. Such a map would factor
through K₁[1] by (5), and Hom(K₁[1],X_j)=0 by descending induction
on r from Hom(K_n[n],X_j)=0, using (5) and (7) for Rʳ[r].

Let P_* be the sum of the reserved blocks. Applying Hom(P_*,−)
to those triangles gives short exact sequences

    0 → Hom(P_*,X_j) → Hom(P_*,P_j) → Hom(P_*,X_{j+1}) → 0

since Ext¹(P_*,X_j)=0. Each left term is a syzygy of arbitrarily
high order over End(P_*) and is therefore projective. The spliced
complex is split exact with radical differentials, as the maps
P_j→P_{j+1} factor through X_{j+1} with no P summands. Hence all
P_j vanish in T. We recover X_j≅X₀[j] with Hom(P_*,X_j)=0.
For unused l the maps R_l→X_j vanish even in T since they factor
through P. Thick generation forces X₀=0, proving (6).


## The ordered blocks

We use the [order on a marked projective line](2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md#an-elementary-model-for-the-ordered-family)
from the two-dimensional note. We recall the data needed. There
are locally projective columns L_I(a) for I⊂{1,2,3,4}, with
graded Hom from L_I(a) to L_J(b) given by cohomology of a line
bundle of degree b−a−|I∖J|. Put

    T_a=L_∅(a) ⊕ (⊕ᵢ L_{ {i} }(a)) ⊕ L_∅(a+1).

It has no higher self-extensions and has the indicated canonical
endomorphism algebra. Its thick closure contains all columns,
and each L_I(b) with b≥a+1 is represented by a two-term complex
in degrees −1,0 over add T_a. The line's Serre functor on
columns is w[1], where

    wL_I(a) ≅ L_{Iᶜ}(a−2+|I|).

These statements follow from the displayed column calculations
and presentations there in all characteristics.

Take the n-fold external product order with the respective
markings. Künneth on the sheaves of maps computes graded Hom
between external columns by tensoring the n graded Hom spaces.
It follows just as for two factors that the thick subcategory
generated by the external columns is Dᵇ(mod Λ). Indeed the external
product of the T₀ generates, has endomorphism algebra Λ with no
higher extensions, and Λ has finite global dimension by the
directed order on its vertices. The external product of the
composition pairings shows that V=ν[−n], with ν the derived Serre
functor, acts on external columns by applying w in all factors.
Thus V² fixes these objects up to isomorphism.

Set H_m to be the n-fold external product with T_{8m} in each
position and put E_m=H_m⊕V H_m. Each H_m has no positive
self-extensions, and

    Hom(H_m,V H_m[i]) ≅ D Hom(H_m,H_m[n−i])=0   for 0≤i<n.

The reverse groups vanish since V² fixes H_m. For l>m the degrees
in each position of E_l exceed the corresponding degrees in E_m
by at least five. Hence all maps from E_m to shifts of E_l are
in degree zero and all maps in the reverse direction are in
degree n, by the column formula and Künneth. These blocks have
the required vanishings and their finite endomorphism algebras
are directed with residue field k. In particular they have finite
global dimension. A higher block admits (5) over a lower block
by tensoring n two-term complexes with a=8m. Explicitly their
total complex has terms Rⁿ,…,R⁰, and the successive quotients
by its rightmost term, shifted to end in degree zero, give K_r.

Use the [Happel functor and forget the grading](2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md#passage-to-the-stable-category)
as in the two-dimensional note, writing Π for this exact functor
from Dᵇ(mod Λ) to stable mod Γ. For external columns X,Y,

    Hom(ΠX,ΠY[i]) = ⊕_{j∈ℤ} Hom(X,VʲY[(n+1)j+i]).

For 0≤i<n only j=0 contributes. Moreover ΠV≅Π[−n−1]. Thus
R_m=ΠE_m have all the required vanishings, finite endomorphism
algebra properties and W-stability, and satisfy (5). They
generate T since H₀ generates Dᵇ(mod Λ) and the inflated simple
Λ-modules give all the simples of Γ.

## Branching and descent

We give the choices yielding continuum many different (1).
Use F as above, with a countable algebraically closed extension
L of infinite transcendence degree over F. Work first over L.
Enumerate the indecomposable modules by countability. At each
stage keep a finite n-rigid W-stable family P including the
projectives. In U_P keep the remaining available blocks. The
invariant is that they have disjoint indecomposable labels
between blocks, are nonzero, jointly n-rigid and individually
W-stable in additive closure, and (6) holds after every further
finite reservation, including the empty one. This holds initially
by detection and the strict ordering. As in the [successive
reservation argument](2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md#successively-reserving-blocks),
the invariant survives applying a common suspension power in U_P
and also reserving a block and passing to its reduction, by the
compatibility proved above.

At each step first make a binary choice. For a fixed available
block B either reserve B or apply Σ_P to all the blocks and
reserve Σ_P B. These two choices can never coexist in a later
n-rigid family. Indeed

    Ext¹_{U_P}(Σ_P B,B) ≅ End_{U_P}(Σ_P B) ≠ 0,

and (4) retains this in the module category. Then process the
next indecomposable X on the list. If X is in the new Z_P and
outside P, take l,b in (6), apply Σ_P^{b+1} to all available
blocks and reserve the resulting block at l. Its first Ext to
X is nonzero by (6) and (4). There is also nonvanishing in
degree n−1 in the opposite direction by (2) and W-stability.
If X is already in P or outside Z_P, no step is needed for it.
The increasing union along each binary sequence satisfies (1)
by n-rigidity and the exclusion of all omitted indecomposables.
The binary stages ensure infinitude.

As in [the scalar extension argument](2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md#passing-to-arbitrary-fields),
all blocks are available with F-models throughout. The initial
ones are given by the same external complexes over F followed by
the graded construction, and each suspension or inverse suspension
in a reduction is given by (3) or its dual using bases of Hom over
F. These approximations remain approximations after extension to
L. Choosing nonminimal ones adds only reserved summands. Thus for
each branch the union is add{D_i⊗_F L} with D_i over F. For the
given k take add{D_i⊗_F k}. The first Ext separating two branches
over L stays nonzero over k by base change, and n-rigidity is also
preserved. For (1), any finite module in either perpendicular is
defined over a finitely generated extension K of F inside k.
Embed K in L over F. Over L the module is in the additive closure
of a finite sum D of the extended D_i. This membership descends
to K, since the identity lying in the linear span of compositions
through D is a linear condition. Extending back to k proves (1).

## Upper count and approximation restrictions

Over an arbitrary field there are at most countably many rigid
module isomorphism classes. Indeed after extending to the
algebraic closure there are finitely many in each dimension by
the open orbit argument on the finitely many irreducible
components of the module variety. Extension to the algebraic
closure reflects isomorphisms, since any such isomorphism exists
over a finite extension and restriction gives an isomorphism
of equal multiples, allowing cancellation. Thus the total number
of possibilities for (1) is at most continuum.

We have Odim(Γ)≥n in the polynomial lattice sense. Use the
[one-parameter families on the canonical factors](2027-01-01-023236-rigid-generation-and-the-number-of-independent-parameters.md#application-to-the-infinite-examples)
and take their n-fold tensor product. On each factor the evaluated
paths give the pair of maps 1,t, so the first-order deformation is
nonsplit. Their exterior product is nonzero by Künneth, giving
the lattice test at geometric points, hence over k by the
[diagonal criterion](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md).
Inflation to Γ preserves this by the algebra section. For the
two-element field one may extend the restricted algebra back to
the four-element field, where one factor of the resulting product
is the given example, and use separable invariance.

Consequently repdim(Γ)≥n+2 by
[auslander-questions:63](../../auslander-questions/notes/2026-10-05-234129-corners-preserve-oppermann-lower-bounds.md)
with the identity corner. A finite family satisfying (1) would
be n-cluster tilting and yield repdim(Γ)≤n+1 by the
[finite type implication](2027-01-01-024515-higher-rigidity-and-finite-type-in-bounded-extension-layers.md#consequences-for-cluster-tilting).
Thus each family has countably infinitely many indecomposables.

Finally if trdeg_F k≥n, the [rigid generation theorem](2027-01-01-023236-rigid-generation-and-the-number-of-independent-parameters.md)
excludes resolutions of all modules in n terms by rigid modules.
Contravariant finiteness of (1) would give exactly such resolutions
by successive approximations as there. For covariant finiteness
one may dualize, using the same Odim lower bound for the opposite
algebra. Indeed the canonical factors are isomorphic to their
opposites by reversing the arms and switching the end vertices,
and the opposite trivial extension is the trivial extension of
the opposite algebra. This proves the claimed exclusions.

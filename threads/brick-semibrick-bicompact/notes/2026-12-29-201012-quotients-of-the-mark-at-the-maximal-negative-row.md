# Quotients of the mark on the maximal negative row

Date: 2026-12-29T20:10:12+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Work over the [minimum model with its maximal negative row](2026-12-29-184821-a-minimum-model-maximal-at-its-only-negative-row.md)
and write B for the resulting algebra. Use the strict cut t,f,
the extremal separator θ, and F. Adjoin one of the
[rank-one operators](2026-12-29-175143-the-effect-of-one-rank-one-operator-on-the-negative-row.md)
to get C=B+kz. Thus z=e_i z e_j with i,j positive,
J=rad B, zJ=0, Jz⊆J, z²=λz. Use the
[fixed heart at C and its two composition factors](2026-12-29-184821-relative-projectives-and-the-action-on-the-top-of-a-label.md),
including both cases of λ. More explicitly restriction to B
gives a fixed torsion pair u,v over C, and
H=v[1]∗u is a finite module category. For

    E=(C/J)e_j,             D=kz ⊂ E,           Q=E/D,

view D⊂E as a mark in H. On restriction to B there is a
specified splitting E=D⊕S_j with D=S_i, using the class of e_j.
Denote by

    ξ : S_i → (B e_j)[1]

the ordinary extension B e_j ↪ C e_j ↠ S_i. If P⊂D in H,
then P is ordinary in u. Write b_P:P→S_i for the underlying
B-map. For P≠0 it is an ordinary epimorphism since S_i is
simple. The following is a criterion for which **quotients**
(D/P ⊂ E/P) preserve variation of nearby presiltings.
The quotients here are in H.

## The criterion

There is a largest subobject P₀⊂D in H satisfying

    (B e_j ↪ F)[1] ξ b_P = 0.                                    (1)

It is proper. For each P use the algebra Λ_P of the
[marked configuration construction](2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md),
so its objects are triples

    (K,V,π:K→(E/P)⊗ₖV),         K∈H,

with the usual intertwining maps. This is a finite module category.
For each real g sufficiently near θ in direction give it the weight

    μ_P(g)[K,V,π] = g[Res K] − g[Res(D/P)] dim V,                  (2)

where Res is restriction to B with the alternating class in ordinary
cohomology. Its mark Z_P=(D/P,k,inclusion) is stable. Then

* For every integral such g, μ_P(g) is covered. A presentation
  with open orbit is given below. It is obtained from the original
  presilting by passing to the fixed heart followed by projection
  to the quotient of the mark.
* If P⊄P₀ then on some whole neighborhood the **only** stable
  object at every μ_P(g) is Z_P. The presentations there all
  belong to a common cone and have linear multiplicities on a
  fixed finite list of indecomposable types.
* If P⊆P₀ then every neighborhood has integral directions with
  stable objects other than Z_P and of unbounded dimensions as
  g tends to θ. The presentations cannot all belong to a common
  cone on any neighborhood.

Thus after removing P₀, projection by **each** nonzero subobject
of the remaining mark makes all the nearby presentations compatible.
The result includes λ≠0, when i=j and E is split over C.

## The projected presentations

For a covered integral g in a fixed small cone let M_g be the
presilting cokernel over B. Set T_g=C⊗_B M_g. By the
[extension dichotomy](2026-12-29-173736-which-finite-algebras-receive-the-whole-tail-of-labels.md)
and the one-operator calculation, T_g is a projective generator
of H with fixed indecomposable types and multiplicities linear
in g. Indeed the induced presilting resolves T_g and its
two tests give u. Thus for every K∈H,

    hom_H(T_g,K) = g[Res K].

All coefficients on the H-simples are strictly positive in the
whole cone. Put L_g=Hom_H(T_g,D), and let W_g be the complement
in Hom_H(T_g,E) given by the specified B-splitting and adjunction.
This complement identifies with Hom_B(M_g,S_j).

The tangent map End_H T_g→Homₖ(W_g,L_g) given by composition
and projection along W_g is onto. Indeed the ordinary quotient in

    0 → M_g → T_g → S_i⊗ₖ W_g* → 0

is computed by the top at j. The map to it, after restriction to
M_g of an endomorphism, gives precisely this tangent map.
To see the identification use the C-map T_g→E⊗W_g* corresponding
to the top quotient of M_g at j in the chosen splitting. Modulo
the specified S_j-component it induces the isomorphism of the
ordinary quotients by the description of z. Surjectivity follows
by adjunction and Ext¹_B(M_g,M_g)=0.

Now project W_g into Hom_H(T_g,E/P) and likewise L_g. They remain
complementary, by projectivity and the inclusion P⊂D. The tangent
map is still onto. Put d=hom_H(T_g,D/P). Choose d linear forms
on Hom_H(T_g,E/P) with common kernel the projected W_g. These
define the presentation of (2) over Λ_P from d copies of the
scalar projective to the old projective of T_g. The surjectivity
just proved gives the open orbit by the complement chart of the
marked configuration construction. Explicitly the projected
tangent gives all restrictions of the varied forms to W_g.
Changes of basis of the d copies give every remaining direction,
since the tuple of forms is onto k^d. This proves coverage and
the asserted description, including d=0. On a triple this
presentation evaluates as the map

    Hom_H(T_g,K) → (Hom_H(T_g,E/P)/W_g) ⊗ V                      (3)

induced by π, where W_g denotes the projected space.

## Lifting configurations

Suppose a stable triple at (2) is different from Z_P. Stability
of Z_P itself follows from strict positivity on H-simples, since
every nonzero proper subobject has scalar part k and strictly
smaller old part. For the other stable triple V≠0, and π is
monic, since any nonzero kernel would give a subobject of
positive weight. Identify K with its image. The two Hom
vanishings against Z_P give

    (D/P)⊗w ⊄ K    for w≠0,
    (1⊗a)K ⊄ D/P   for 0≠a∈V*.

Take the full preimage K̃⊂E⊗V in H. These two tests hold for
K̃ with D in place of D/P. Also (K̃,V) is stable at μ_0(g).
Indeed for a coefficient subspace V'⊂V the largest old part
is K̃∩(E⊗V'). It projects onto K∩((E/P)⊗V') with kernel
P⊗V', so the two weights for the corresponding subobjects agree.
This follows also by splitting V' off V over k. A smaller old
part strictly decreases the weight.

By ordinary cohomology K̃ lies in u and the ordinary kernel of
K̃→E⊗V lies in v. Its ordinary projection to Q⊗V is epic by the
second Hom test. For λ=0 the top of E over C is Q, so the map to
E⊗V is epic as well. If λ≠0, write E=D⊕Q over C, with D,Q
nonisomorphic C-simples of the same restricted class. The ordinary
image has form D⊗V' + Q⊗V for some V'⊆V. If V'≠V, projection to
V/V' gives a quotient configuration whose old part embeds in
Q⊗(V/V') in H. Indeed the H-map to D⊗(V/V') is zero since
it is zero on ordinary modules. The weight of this quotient is
nonpositive, so by stability the configuration itself is
(Q,k,inclusion), using equality of the restricted classes and
strict positivity on H. In particular this exception occurs
only when P=0.

Outside the exception the ordinary surjection defines a B-module

    X = preimage of the specified S_j⊗V in K̃.

Then [X]=[Res K̃]−[S_i] dim V and X≠0 by surjectivity. For integral
g as above, semistability of the lifted triple is equivalent to
g-semistability of X. In fact the unprojected test (3) identifies
with

    Hom_B(M_g,K̃) → Hom_B(M_g,S_i⊗V)

by adjunction. Its kernel is Hom_B(M_g,X), and the two weights
are equal. Thus invertibility gives the assertion by the two
presilting tests, and conversely.

Moreover for every x∈e_j X the class

    (B e_j → X, e_j↦x)[1] ξ b_P                                  (4)

is zero. Indeed the C-map C e_j→K̃ taking e_j to x gives the
extension comparison with 0→X→K̃→S_i⊗V→0 over B. On the right
it is the map D→D⊗V given by the vector of x at the indicated
S_j-quotient. Each such copy of b_P lifts to K̃ by the inclusion
P⊗V⊂K̃. This proves (4).

## The largest subobject

First observe that (1) is equivalent to vanishing of (4) on
every sufficiently long **negative** label X, for all x. This
is the [regular module dichotomy](2026-12-13-054512-testing-maps-by-the-regular-module-and-generating-all-late-modules-after-tilting.md)
applied to the map ξ b_P of the original finite tilted heart.
Indeed all maps B e_j→F are right translates of the inclusion.
If (1) fails, some (4) is nonzero for **every** sufficiently
long label of either sign.

For a sufficiently long label X use the
[enlargement with the simple socle removed](2026-12-29-184821-relative-projectives-and-the-action-on-the-top-of-a-label.md)

    K' = (C⊗_B X)/S,        S=the S_i-part of its B-socle.

Write V₀=e_j(X/JX). Under the C-map C⊗X→E⊗V₀, given by the
specified splitting on X, projection along S_j to D identifies S
with a subspace D⊗V₁⊂D⊗V₀. Indeed this projection is the ordinary
quotient by X, which has zero S_i-socle. The image in E⊗V₀
is contained in E⊗V₁. To see the latter also when i=j, a vector
e_j⊗u+z⊗w of the image has w∈V₁. Applying z and using C-stability
of S gives u+λw∈V₁, as desired.

Consequently with V=V₀/V₁ there is an ordinary surjection

    K' → E⊗V

and its ordinary preimage of S_j⊗V is precisely X. This follows
on the ordinary quotient by X. Here V≠0 by the nonvanishing of
the defect in the enlargement result. The kernel is a proper
submodule of X, hence in f by the label tests. It therefore
belongs to v. The source is in u by the enlargement result.
Thus this map is monic in H. Also K' has zero S_i-socle over B.
Indeed J(C⊗X)⊂X by Jz⊂J, so any vector lifting such a socle
vector is killed by J since S∩X=0. Choose the lift at i.

We have the equivalence

    (4) vanishes for all x∈e_j X    ⇔    P⊗V⊂K' in H.              (5)

The implication to the left follows by the extension comparison
already used. Conversely the vectors of x in V are arbitrary by
ordinary surjectivity. Splitting for each x gives a B-map P→K'
whose D-component in E⊗V, using the specified splitting, is
b_P⊗w with w the prescribed vector in V. Every such B-map is
C-linear since its action defect factors through (C/B)⊗_B P
and K' has zero S_i-socle. Its projection to E⊗V must then
equal the original inclusion at w. Indeed if the remaining
component is e_j⊗c(p) at p∈P, applying z gives the D-coordinate
λb_P(p)⊗w+z⊗c(p). The D-coordinate computed at zp is just
λb_P(p)⊗w since P→D is C-linear. This proves c=0, independently
of λ. The maps obtained for a basis of V give (5).

Finite sums of subobjects satisfying (1) still satisfy it,
by (5) on the negative tail and the regular test. Thus a largest
such P₀ exists by finite length. The full mark D fails (1)
by the row maximality argument for ξ in the enlargement result.
Equivalently this follows from (5) and V≠0, since K' has no
S_i-socle. In particular P₀ is proper.

## When the projection makes all presentations compatible

If P⊄P₀, fix a sufficiently long positive label T with (4)
nonzero for some x in T by the regular test. Then for all integral
directions near θ every nonzero g-semistable module X maps onto
T, provided T was chosen sufficiently long. Indeed take a stable
quotient of X. Such bricks belong to the testing class of the
minimum model by the fixed perpendicular test near θ. There are
only finitely many bricks in it Hom-orthogonal to T. None stays
semistable arbitrarily near θ, since at θ the strict pair rules
out nonzero semistable modules. Maps from T vanish by the fixed
positive quotient signs. Every nonzero map to T is epic by the
strict negative signs on its proper submodules, uniform near θ.

A stable triple different from Z_P would now give X as above,
since P is nonzero and the split exception is excluded.
Vanishing of (4) descends along an ordinary epimorphism X→T
by lifting each x at vertex j. This contradiction proves the
stable list for integral directions. It gives the same list for
all real g near θ. Indeed for any individual stable triple its
finitely many strict subobject inequalities are open on the
rational linear subspace of g given by its equality, so any
extra stable would occur at an integral direction as well.

The strict and weak torsion classes are constant on a small
convex cone of such directions. For clarity, a module positive on
all quotients at one end and failing that at the other end of a
segment first has a zero quotient with all quotient values
nonnegative. This is a semistable quotient, hence filtered by
Z_P. Its value would have been zero along the entire segment.
For the weak test, if some quotient first becomes negative, use
finiteness of the quotient vectors to take such a quotient at
the boundary, again semistable with zero throughout, impossible.
The two-term presilting correspondence therefore puts all the
covered presentations in a single cone (the strict and weak
classes determine the face). The multiplicities are linear by
the chamber basis. Equivalently all pairwise Hom spaces in
degree one vanish, and a common silting completion gives the
linear formula.

## When the projection preserves variation

Choose integral weights approaching θ with stable negative labels
X of unbounded length. One can take the
[negative-side extreme rays](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md)
and a shortest active negative label at each. Its proper nonzero
submodules have strictly negative value. Indeed they are in f,
so any of value zero would supply a shorter active label by
filtration. Use an extremal separator θ throughout for this
choice of rays.

If P⊆P₀ then (5) gives P⊗V⊂K' for all sufficiently long such X.
The triple with old part K'/(P⊗V) is μ_P(g)-semistable by the
unprojected test (3) for X and equality of the subspace weights
after lifting. It receives no maps from Z_P since K' has no
S_i-socle. When P=0 and λ≠0 it receives no maps from the split
exception either, for the same reason. Thus at least one of
its stable factors belongs to neither fixed type. Each such
factor lifts as above and yields a nonzero g-semistable B-module.
The latter have minimum dimension tending to infinity by strict
separation at θ and the finite set of submodule classes in
bounded lengths. This also forces unbounded dimensions of the
factors, because the lifting and preimage construction uses
fixed finite objects and a fixed finite heart. In particular a
single fan cone cannot contain the projected presentations near
θ, since all its finitely many faces have fixed finite stable
lists.

This establishes both alternatives. It does not show that the
remaining mark D/P₀ is simple in H, or that variation before the
last projection is impossible.

## Simultaneous projections

In fact the neighborhood giving compatibility can be taken at
once for **all** P⊄P₀. To see this, for two fixed nearby integral
g,h the compatibility test in one direction is surjectivity of

    Hom_H(T_g,T_h) → Homₖ(W_h, Hom_H(T_g,D/P)).                    (6)

The map is precomposition followed by projection to the indicated
component. This is the degree-one Hom test of the two presentations:
varying the scalar projective maps accounts for all terms zero
on W_h, as in the single-presentation tangent calculation.
Use also the opposite direction.

Parameterize P by the finite union of submodule Grassmannians of D
in H and take the indicated open subset. Test (6) is open there,
since the target dimensions are fixed at each dimension vector by
projectivity and the maps are projections of a fixed map of
vector spaces. For each P first choose finitely many integral g
with positive cone containing θ in its interior and compatible
after projection. They remain so on an open neighborhood of P.
By additivity of μ_P and uniqueness of a presilting of given
class, all the induced presentations with directions in that cone
are compatible too. Here one may clear rational denominators
before applying uniqueness. A finite subcover exists by
Noetherianity. Intersect the finitely many direction neighborhoods.

For example take a nonzero functional on the cokernel of (6) for
P=P₀ and represent it by a matrix

    Z:Hom_H(T_g,D/P₀) → W_h.

It is nonzero on Hom_H(T_g,N) for every nonzero subobject N of
D/P₀, by applying (6) to the preimage of N. Equivalently its
kernel contains no nonzero submodule for End_H(T_g)ᵒᵖ. This
applies simultaneously to all functionals for both directions
on a common cone.

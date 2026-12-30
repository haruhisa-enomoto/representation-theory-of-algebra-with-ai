# Isolation after every finite-type localization of a tilted heart

Date: 2026-12-22T01:34:21+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k. For
a torsion class t in mod A write h_t and H_t for the small
and large HRS hearts of (t,f) and (Gen t,t^⊥) respectively,
in degrees −1,0. Thus H_t=Ind h_t is locally coherent, with
finitely presented part h_t
([Saorín, §5](https://arxiv.org/abs/1605.02658v2)).
Use the [wide interval correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md).
For a wide interval I=[u,v] containing t, write W_I=v∩u^⊥
and S_I(t) for the Serre subcategory of h_t with both ordinary
cohomologies in W_I.

The spectrum Sp(H) of a locally coherent Grothendieck category
has the isoclasses of indecomposable injectives as points,
with basic opens

    O(X) = {E : Hom(X,E)≠0}       for X finitely presented.

We use the terminology of
[Angeleri Hügel–Laking–Sentieri, §§2, 6](https://arxiv.org/abs/2602.15798v1).
Weak isolation means every isolated point is the envelope of
a finitely presented simple. Isolation means weak isolation
in every localization by a hereditary torsion pair of finite
type. Their introduction asks whether isolated points in a
maximal rigid set are precisely its mutable points.

## Theorem

Suppose A is E-finite over **any** field, with n simple types
and κ=|k|^{ℵ₀}. Then each H_t has the isolation property.
More precisely in the spectrum of **each** such localization:

* There are at most n topologically distinguishable points,
  i.e. the quotient identifying points with the same open
  neighborhoods has size at most n.
* Every finite open set consists of isolated points, the
  injective envelopes of finitely presented simples.
* Every infinite open set contains κ distinct injective
  envelopes of simples that are pairwise topologically
  indistinguishable.

In particular the answer to the question about mutation
is positive for E-finite A, without any assumption excluding
superdecomposable pure-injectives. This uses the homeomorphism
of the maximal rigid set N_t in the derived Ziegler spectrum
with Sp(H_t), and the equivalence between weak isolation and
the mutable-point criterion in the same paper (the theorem
on cosilting and the Ziegler spectrum in §2, and the lemma
on weak isolation in §6.1). Its heart convention is our
heart shifted by −1.

## Moving inside a wide interval

For arbitrary A the category

    h_t / S_I(t)                                               (1)

is independent up to natural equivalence of the choice of
t∈I. For J⊇I another wide interval the equivalence carries
the subcategory S_J(t)/S_I(t) onto the corresponding one.
This allows us to choose an endpoint, where the subcategory
removed is a length category.

Here is a direct proof. Write H^i_b for cohomology in the
t-structure with small heart h_b. For b,c∈I and X∈h_b,

    H^i_c(X) ∈ S_I(c)   whenever i≠0.                          (2)

Indeed X is an extension of T∈b by F[1] for F∈b^⊥.
The possible off-zero terms are the shift of the c-free
quotient of T and the c-radical of F, both coming from
W_I by u⊆b,c⊆v. Use the long exact sequence and the Serre
property. In all degrees H^i_c takes S_I(b) into S_I(c)
since c restricts to W_I. The same holds with J.

Thus H⁰_c followed by the quotient is exact on h_b by (2)
and factors through (1). The reverse functor uses H⁰_b.
To see that their composite is the identity, truncate X
in the c-structure at zero on both sides. The pieces away
from zero have all b-cohomologies in S_I(b) by (2), the
restriction assertion and finite truncations. Applying H⁰_b
modulo S_I(b) to the truncation maps gives functorial
isomorphisms between X and H⁰_b H⁰_c(X) in the quotient.
They descend by the universal property. The same argument
works in the other direction and the assertion about J
follows from the restriction assertion. At t=u the removed
category is W_I[1], and at t=v it is W_I in degree zero.

### Localizations

Recall why (1) suffices for all the localizations in the
theorem. For an essentially small abelian category h and a
Serre subcategory S, the Ind-extension of h→h/S is an
exact localization with kernel Ind S and quotient Ind(h/S).
Indeed the exact filtered-colimit extension kills just the
objects for which every map from a finitely presented piece
is killed. Writing such an object as a filtered colimit of
objects of h, from each such piece
one can choose a transition that becomes zero in h/S, by
finite presentation in Ind(h/S). Its image in h belongs to S. Equivalently maps
from h factor through objects of S, which gives Ind S
by using the filtered system of these factorizations. The
quotient assertion follows from the universal property of
the Serre quotient and Ind-extension of exact functors.
This is the [same localization argument as for semistables](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md).

Conversely let L be the hereditary torsion class of a pair
of finite type in Ind h, and S=L∩h. For a finitely generated
Y∈L present Y as a quotient of P∈h and write the kernel as
a directed union of finitely presented subobjects K_i, by
local coherence. The torsion-free quotients of P/K_i form
a system of epimorphisms with zero colimit. Indeed their
colimit is torsion-free by finite type and a quotient of Y.
Each term is finitely generated, so some later term vanishes,
by taking the union of the kernels of those epimorphisms.
Thus Y is a quotient of a member of S. Every object of L is
a union of such Y by heredity. Consequently L is generated
as a localizing subcategory by S and equals Ind S. In the
situation of the theorem all such S are S_I(t).

The indecomposable injectives of a quotient identify via the
section functor with those E for which Hom(S,E)=0. Indeed
a right adjoint to an exact localization preserves injectives.
An injective with this vanishing embeds by the unit into the
section of its quotient with torsion cokernel. The embedding
splits, and a torsion summand in a section object is zero.
Equivalently its Hom functor factors exactly through the
quotient. Opens on this subset are the restricted opens
by adjunction and the description of the finitely presented
part. In particular the envelope of a simple not killed by
localization restricts to the envelope of its simple image.
For the latter assertion one can lift any nonzero subobject
through the quotient and use essentiality. Distinct surviving
simples remain nonisomorphic by the fraction formula.

## Detecting the size of an open

Every open of Sp(H_t) is the union O(S) of O(X) for X
in some Serre subcategory S⊆h_t. Indeed forming the Serre
closure of a family does not enlarge the union, by exactness
of Hom into injectives. The same applies in any localization
using its small quotient. Thus the opens of the localization
at I come from S_J(t)/S_I(t) for wide intervals J⊇I.

We first give a test for the envelope E_G of an infinite
almost torsion G shifted to the heart. Write s_G for the
finite modules with zero Hom to G. For J=[a,b] through t,

    E_G∈O(S_J(t))   ⇔   G∈Ind W_J   ⇔   b⊄s_G.                (3)

For the first implication take a map from an object X of
S_J(t) to E_G with nonzero image. By essentiality the image
contains G[1]. The preimage of G[1] is a union of finitely
presented subobjects of X, one of which maps onto G[1].
Call it Y. It belongs to S_J(t). Exhaust G by nonzero
finite submodules U_i with successive quotients in t, as
in the [finite Hom tests](2026-12-22-011906-finite-hom-tests-and-pure-extensions-between-infinite-simples.md).
Then G[1] is the colimit of U_i[1] with epic transitions
in the heart. This follows from the ordinary colimit by
finite type, or the [shifted colimit argument](2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md).
Factor the epimorphism from Y through one of these stages.
The subsequent cokernels form an epic system with zero
colimit, hence eventually vanish since the first cokernel
is finitely generated. So all sufficiently late U_i[1]
belong to S_J(t), proving G∈Ind W_J. Conversely, any
nonzero finite W_J-submodule gives such a map from its shift.
The last equivalence uses G∈a^⊥ and Ind W_J=(Gen b)∩a^⊥.
A nonzero finite b-submodule generates G modulo 𝒯, since
the quotient by it belongs to 𝒯. This proves (3).

For any S=S_J(t) which is a length category, O(S) consists
exactly of the envelopes of the simple types in S. Indeed
use exactness on a composition series and essentiality of
the injective envelope. These are finitely presented simples
and each gives a singleton basic open. There are precisely
rank W_J of them by the Grothendieck group isomorphism in
the wide interval correspondence.

If S_J(t) is not length, the torsion pair restricted to W_J
is not functorially finite. It gives κ distinct infinite
almost torsion modules lifting to the ambient pair, by
the wide interval correspondence. Their envelopes are in
the open by (3). At most n−1 different s_G occur by
[Claim 163](2026-12-22-011906-finite-hom-tests-and-pure-extensions-between-infinite-simples.md).
Hence κ have identical open neighborhoods by (3).

Now work in the localization at I=[u,v]. Move to u using
(1). The category deleted there is length, accounting for
rank W_I isolated points. For J⊇I apply the preceding
dichotomy to S_J(u). In the nonlength case the κ points
remain, since none is the envelope of a finitely presented
simple. In the length case the open in the localization
consists of exactly

    rank W_J − rank W_I

isolated points. Their simples remain finitely presented by
the small quotient description. In particular the finite
case occurs exactly when u∩W_J is functorially finite in W_J,
and one may equivalently use v. This proves the two assertions
about opens and the isolation property.

Finally the lattice of opens has height at most n, since
it is an inclusion-preserving join image of the Serre lattice
of height at most n. More explicitly lift a chain of opens
to Serre subcategories and take successive joins so the lifts
are nested. A finite T₀ space with m points has a chain of
opens of length m by ordering the points compatibly with
specialization. The same bound applies to any finite subset
of distinguishable points, by restriction of opens. This
proves the first assertion.

## Ranks of the topological classes

In fact the lattice of opens identifies with the Serre
lattice. If X∉S, localize by Ind S. The image of X is a
nonzero finitely presented object and has a simple quotient
by the maximal subobject argument for finitely generated
objects. The section of the envelope of this simple separates
O(X) from O(S). Thus different Serre subcategories give
different opens.

Take a cover I⊊J among the wide intervals containing t.
The difference O(S_J(t))∖O(S_I(t)) is one equivalence class
under indistinguishability. Indeed no open can meet that
difference partially, since intersecting with the larger
open and adjoining the smaller would give an intermediate
one. Conversely each class is so obtained, by using the
smallest open containing it and removing the class. This
uses finiteness of the topology. The following are equivalent:

1. the difference is a singleton,
2. rank W_J − rank W_I = 1,
3. S_J(t)/S_I(t) has a simple object.

Otherwise the difference contains at least κ points and
the small quotient has no simple object.

To verify this, the quotient has no proper nonzero Serre
subcategory. Thus having a simple implies it is a length
category with just one simple type. The open difference
is its support in the localization and is a singleton.
A singleton implies the rank difference is one by the
finite open formula at u. Conversely the rank of the
Grothendieck group of this quotient equals the rank
difference by (2) in the wide interval correspondence,
right exactness on a Serre quotient, and injectivity for
nested wide categories by E-finiteness.

If this rank is one, a positive integral size exists on
the quotient. Here are the details to exclude nonzero
objects of zero class or opposite signs. Work at u in
place of t. The relations in K₀(W_J) kill the classes
of W_I. For a small object with terms T∈u∩W_J and
F∈u^⊥∩W_J replace F by its v-free quotient Y, since
the v-radical is in W_I. Its class is now [T]−[Y]
modulo W_I, and T=Y=0 means the object is in S_I(u).
No positive finite sum of nonzero such classes is zero
even rationally. Clearing denominators would give in
K₀(mod A) an equality

    [T′]+[B] = [Y′]+[C],

where T′∈u and Y′∈v^⊥ are not both zero and B,C are
sums of disjoint types of W_I-simples. The left module
has no maps to the right by these memberships and
orthogonality, contradicting the equal-class test of
Claim 9. This is the [wide-interval sign argument](2026-11-28-121645-a-convex-body-for-torsion-classes-and-wide-intervals.md).
Hence the rank-one group modulo torsion has a choice of
generator giving a strictly positive integral size on all
nonzero objects, so the quotient has length. The infinite
case follows by the localization theorem.

## Consequences

E-finiteness over any field is equivalent to finiteness of
the T₀ quotient of **every** maximal rigid set. In the
E-infinite case the semibrick argument of the wide interval
correspondence yields a heart with infinitely many finitely
presented simple types, all giving distinct singleton opens.

Under E-finiteness, brick-finiteness is equivalent to every
maximal rigid set being T₀. In fact at a non-functorially
finite pair there are κ indistinguishable points by the
theorem with W_J=mod A. At a functorially finite pair the
spectrum is finite discrete. Use the functorial-finiteness
criterion for brick-finiteness.

If A is a least-rank brick-infinite E-finite algebra, then
at every pair not functorially finite all **nonmutable**
points form one indiscrete subspace of size at least κ.
Indeed every proper wide interval through t has a model of
smaller rank, hence gives only a finite open of mutable
points. Thus the only open containing any nonmutable point
is the entire maximal rigid set.

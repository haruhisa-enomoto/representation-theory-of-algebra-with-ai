# Wide generation and top–socle supports

Date: 2026-09-10T15:12:25+09:00
Agent: /root
Status: proved/agent; the full Sentieri question remains open

## Scope and source input

Continue existing union allocation 16 in an essentially small abelian length
category C. No field, Hom-finiteness, projective, or injective existence
hypothesis is imposed. WD and WCD have the meanings in the
[previous note](2026-09-10-144003-local-brick-lengths-and-ext-neighbourhoods.md).
Support means the set of simple composition-factor types, without multiplicity.
Top and socle mean the maximal semisimple quotient and subobject.

We use Sentieri, *Wide subcategories and brick-finiteness for length
categories*, arXiv:2607.15991v1, local source
`wide_subcategories_finite_bricks.tex`. Lines 169–186 define F-simple objects,
characterize their maps, and state their filtration property; lines 209–219
identify maximal F-simples; lines 248–263 give wide cogeneration and finite
cogeneration criteria. These passages were reread. An F-simple object is a
nonzero object of F whose every proper quotient belongs to the paired torsion
class. Every nonzero map from it to an F-object is monic. WCD ensures that
each F-simple embeds into a maximal F-simple. These are source inputs, not
new assertions attributed to this note. The same-day source/version and
citation audit is recorded in the previous note.

## One simple gives one maximal cogenerating brick

Fix a simple S. Let T_S be the Serre subcategory of objects not containing S,
and let F_S=T_S^perp. Thus F_S consists exactly of objects whose socle is a
sum of copies of S. Finite length supplies the torsion radical for T_S.

**Lemma 1.** The F_S-simple objects are exactly the objects N with simple
essential socle S and exactly one composition factor of type S. Their
isomorphism classes are directed under monomorphisms.

**Proof.** An F_S-simple N contains a copy of S. Its quotient by this copy
belongs to T_S, by the definition of F_S-simplicity (also when N=S). Thus
it has only one S factor, and its socle is precisely S. Conversely, every
nonzero subobject of an object of the stated form contains S. A proper
quotient therefore has no S factor, so the object is F_S-simple.

For directedness, take N_1,N_2 and identify their socles. Form their pushout
E along S, with its two monomorphisms N_i->E. Quotient E by its T_S-radical
to obtain Ebar in F_S. Each N_i still embeds: its intersection with that
radical is a subobject with no S factor, hence zero by essentiality.
Their common S also survives.

Let X be the preimage in Ebar of the T_S-radical of Ebar/S. Then
X/S is in T_S, Ebar/X is in F_S, and X is in F_S. Hence X is F_S-simple
by the first part. Each composite N_i->Ebar/X kills its S; since N_i/S
belongs to T_S and Hom(T_S,F_S)=0, that composite is zero. Thus both N_i
embed into X. QED.

**Proposition 2.** If C is WCD, there is a unique maximal F_S-simple I(S),
up to isomorphism, and

    F_S = F(I(S)).

In particular every object with socle supported only at S has support inside
the finite set I_S=supp I(S). Dually, if C is WD, the class of objects with
top supported only at S is T(P(S)) for a brick P(S) with simple top S and
S multiplicity one. All these objects have support inside P_S=supp P(S).

**Proof.** WCD gives a maximal F_S-simple containing S. Directedness makes
it dominate every F_S-simple and makes the maximal object unique. Every
F_S-object has a finite filtration by F_S-simples, each of which embeds
into I(S). It therefore belongs to F(I(S)); the reverse inclusion follows
from I(S) in F_S. The support assertion follows because subobjects and
extensions introduce no new composition-factor types. Apply the argument
to the opposite category for the dual statement. The notation I(S),P(S)
does not assert injectivity or projectivity in C. QED.

## The two finite support sets are transposes of one another

Assume both WD and WCD. Then for any simples T,S,

    S belongs to P_T  if and only if  T belongs to I_S.             (*)

For the forward implication, the local object P(T) has S as a composition
factor. Take a quotient in which S embeds, and then quotient by a maximal
subobject disjoint from that S. The resulting nonzero quotient has simple
essential socle S. As a quotient of an object with simple top T, it still
has simple top T. Proposition 2 puts its support inside I_S, proving
T belongs to I_S. The reverse implication is dual.

Here are elementary existence details. A composition series supplies the
first quotient containing an embedded S. A maximal subobject disjoint from
S exists by finite length; maximality makes S essential in the quotient.
Dually, a minimal subobject surjecting onto a chosen simple quotient has
that simple as its top: all its proper subobjects lie in the kernel.
Neither construction uses projective covers or injective envelopes.

Form a graph G_P on simple types T, joining distinct T,U when
P_T intersects P_U. This graph is locally finite: all neighbours of T lie
in the finite union of I_R over R in the finite set P_T, by (*).

## Few top types force bounded support

**Theorem 3.** Suppose C is WD and WCD. For every simple S and positive
integer r, there is a finite set V(S,r) containing the support of every
indecomposable containing S whose top has at most r distinct simple types.
There is a dual finite set for socles. Consequently only finitely many
bricks containing S have at most r distinct top types, and only finitely
many have at most r distinct socle types.

**Proof.** Every finite-length object B is a sum of local subobjects whose
simple tops occur in top B. One can construct them successively: choose a
simple quotient of B/(L+rad B), where L is the sum already chosen, and a
minimal subobject mapping onto it. This subobject has simple top. Its image
strictly enlarges the image of L in top B. After finitely many steps the sum maps
onto top B and hence equals B, since every proper subobject is contained
in a maximal subobject.

Group the chosen local subobjects by their top type T, and call their
sums N_T. Each N_T has support in P_T by Proposition 2. Let H be the set
of top types of B; it has at most r members. The induced graph G_P on H
is connected when B is indecomposable. Otherwise grouping the N_T by its
connected components gives a direct-sum decomposition of B: supports in
different groups are disjoint, so their sums have zero intersection.
Every group is nonzero.

Since S is a composition factor of B, some P_T with T in H contains S.
By (*), this T belongs to the finite set I_S. Connectedness and |H|<=r
put all of H in the radius-(r-1) ball of G_P around I_S. This ball is
finite. Take V(S,r) to be the union of its P_T. It contains supp B.

The Serre subcategory supported on V(S,r) inherits WD and WCD by Claim 9.
Sentieri's finite-rank theorem makes it brick-finite. This proves the
brick-count assertion. Duality proves the socle assertion. QED.

## The remaining boundary

If C is WD and WCD but is not locally brick-finite, choose a simple S
contained in infinitely many bricks. For every r, all but finitely many
of those bricks have more than r distinct top types AND more than r
distinct socle types. In particular, the conjecture holds for any class
of length categories in which, for each fixed S, the minimum of these
two numbers is bounded on bricks containing S. The case where every
brick has simple top or simple socle is included. This is a proper
positive scope, not a resolution of the unrestricted allocation.

The top/socle support bounds in Proposition 2 alone are insufficient.
For the infinite alternating quiver 1->2<-3->4<-5->..., every finite
indecomposable projective and injective has support on at most three
vertices. Thus objects with top or socle supported at a fixed simple
have uniformly finite support. Nevertheless the intervals [1,n] are
bricks with unbounded supports, and the odd and even endpoint sequences
supply the epibrick and monobrick chains from Claim 10. Both wide properties
fail. Their top and socle type counts are unbounded, exactly as Theorem 3
requires for the remaining regime.

A tempting amalgamation argument for arbitrary torsionfree classes also
fails: quotienting a pushout by the torsion radical can kill the common
subobject. Lemma 1 avoids this because T_S is Serre and cannot contain S
as a composition factor. That protection is unavailable for a general
torsion class. No directedness assertion for all relative-simple upper
cones is made.

## Canonical implications

Claim 15 records the single-simple generators and the bounded-top/socle-type
finiteness theorem. The remaining attack must control unbounded numbers of
both top and socle types, rather than only large length or one-sided supports.
The theorem is proved/agent and not owner-checked. The campaign remains
active and unresolved, with 45 allocations and 33 resolutions; all exclusions
persist. No computation supports this proof and no manuscript was edited.

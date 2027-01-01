# Separate rigidity and 2-cluster tilting in 2-representation infinite type

Date: 2027-01-01T09:14:17+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Statement

Let Λ be 2-representation infinite over a perfect field k.
Use finite left modules. Let τ=ν₂ be the derived Serre functor
followed by [−2]. Write T for the additive closure of the
2-preprojectives and 2-preinjectives and ℛ for the 2-regular
modules, those staying modules under every integer power of τ.
Write

    A = add(T ∪ ℛ).

Call an indecomposable **admissible** if it belongs to T,
or is regular and satisfies

    Ext¹(U,τ^m U)=0                              for every m∈ℤ.

Thus the entire orbit of such a regular U is internally
rigid. Let S be the additive closure of all admissible
indecomposables. Its members need not be rigid.

**Theorem.** There is a 2-cluster tilting subcategory in
mod Λ if and only if both of the following hold.

1. For all regular X,

       e(X) := ∑_{m∈ℤ} dim Ext¹(X,τ^m X) < ∞.

2. Every indecomposable module is a summand of some M admitting
   a short exact sequence

       0 → U → V → M → 0,                  U,V∈S.                 (1)

There is **no compatibility requirement** between distinct
summands of U or V or between the two terms.

If such a subcategory exists, **any prescribed finite collection
of pairwise compatible admissible orbits extends to one**.
Compatibility means vanishing of first extensions between all
members of all the indicated orbits. Here prescriptions concern
regulars, since T is always included. The orbits themselves can
be infinite.

The theorem also holds over arbitrary fields if one assumes
condition 1 throughout. Only its necessity below uses
perfectness. Over algebraically closed fields we give a
simultaneous version for all extensions at the end.

This adapts the [individual presentation criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md)
and [separate rigidity test](2027-01-01-013441-separately-rigid-summands-and-finite-cluster-tilting-by-socles.md)
for triangulated categories. Here the regular modules are only
extension closed. We do not require approximations
for Hom by full orbits. First extensions have finite support. We
use universal short exact sequences and total first extensions
throughout the reduction.

## Necessity and conventions

By the [trichotomy and translation formulas](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md#consequence-for-cluster-tilting)
from Herschend, Iyama and Oppermann and Serre duality,

    A = T^{⊥₁} = {}^{⊥₁}T,

where the perpendiculars use first extensions. In particular
A is extension closed. A 2-cluster tilting subcategory C
contains T and otherwise consists of whole orbits of regulars,
so C⊂S. A right C-approximation is epic since C contains
projectives. Its kernel lies in C by rigidity, approximation
and the perpendicular equality. This gives (1).

Over an algebraically closed field, condition 1 follows
from [the exclusion of bounded sheaves](2027-01-01-091417-bounded-sheaves-cannot-occur-in-two-representation-infinite-type-with-two-cluster-tilting.md).
For k perfect, pass to its algebraic closure by
[separable ascent](2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md).
The global dimension bound ascends here. Indeed the
semisimple quotient remains semisimple, so all simples upstairs
are summands of scalar extensions of sums of simples downstairs.
The functors τ and its inverse commute with scalar extension
by finite projective and injective resolutions. The
2-representation infinite condition thus passes to each
indecomposable ring factor, and the extended subcategory
restricts to a 2-cluster tilting subcategory on each factor.
The finite sum of the bounds there and base change for Ext
give condition 1.

In the rest of the construction k is arbitrary and we assume
condition 1. By applying it to X⊕Y all first extensions between
any two regular modules have finite support in the relative
twist. For regular objects use the duality

    D Ext¹(X,Y) ≅ Ext¹(Y,τX).                                  (2)

A **reservation** P will mean the additive closure of finitely
many compatible admissible regular orbits. Thus τP=P and P
is rigid.

## Universal extensions and the reduction in total first extensions

For regular X choose an exact sequence

    0 → P₀ → Y →ᵍ X → 0,                  P₀∈P,                   (3)

whose connecting morphism X→P₀[1] is a left P[1]-approximation.
One can take the components to be bases for the first extensions
of X by the indecomposables of P, using finite support. The
object Y is regular by extension closure, since every twist
of the triangle has ends in the module heart. Approximation
and rigidity give Ext¹(Y,P)=0, hence also Ext¹(P,Y)=0 by (2).

We have

    e(Y) ≤ e(X).                                                 (4)

The inequality is strict if some nonzero X→τ^m X[1] factors
through P[1]. In fact for each m the map

    Ext¹(Y,τ^m Y) → Ext¹(Y,τ^m X)

is injective by Ext¹(Y,P)=0. Its image restricts to zero
on P₀ by Ext¹(P,τ^mY)=0. Thus it is contained in the
image of pullback by g from Ext¹(X,τ^m X). That pullback
kills every map through P[1] by the choice in (3). Summing
proves both assertions.

We will also use the opposite universal extension of an
admissible regular Q,

    0 → Q → Q' → P_Q → 0,                 P_Q∈P,                 (5)

with boundary P_Q→Q[1] a right P-approximation. This allows
enlarging the reservation P by all translates of Q'.
First P is orthogonal to Q' in both orders by approximation
and (2). To see the rigidity within the new orbit, take a
map Q'→τ^m Q'[1]. It lifts to Q'→τ^m Q[1] by the preceding
orthogonality. Its restriction to Q is zero by admissibility,
so the lift factors through P_Q. But every P_Q→τ^m Q[1]
factors through τ^m P_Q→τ^m Q[1], hence dies upon passage
to τ^m Q'[1]. This proves rigidity. The dual operation
(3) with X itself admissible works as well.


## Detecting one extension suffices for regular testers

Assume condition 2 of the theorem, the summand condition
on every indecomposable. It passes to finite sums. We claim
that whenever X is regular with e(X)>0, there is some
nonzero map

    X → τ^m X[1]          factoring through Q[1]                 (6)

for some integer m and some admissible regular Q.

Indeed choose a nonzero a:X→τ^j X[1]. Use (1) with X a
summand of M and let r:M→X be the projection. If ar
vanishes on V, it factors through U[1] by the triangle,
and a itself then factors through U[1]. Some indecomposable
summand gives a nonzero composition, and this summand is
regular since Ext¹(X,T)=0.

Otherwise there is an indecomposable summand Q of V giving
f:Q→X with af nonzero. Here Q must be regular since
Ext¹(T,τ^j X)=0. Dual to pullback along f on first extensions,
(2) now gives a nonzero map

    τ^j X → τQ[1] → τX[1],

with second map τf[1]. Translate by τ^(−j) to obtain (6).

Fix a reservation P. Every regular X admits a presentation

    0 → R₁ → R₀ → X → 0                                         (7)

by objects of some larger reservation. To prove this, first
use (3) to replace X by Y orthogonal to P. If e(Y)=0 then
we may already add all translates of Y to P. Otherwise
apply (6) to Y. In the resulting factorization
Y→Q[1]→τ^m Y[1] replace Q by Q' as in (5). Indeed the
underlying map Q→τ^mY extends across Q' since
Ext¹(P_Q,τ^mY)=0. The same nonzero composition therefore
factors through Q'[1].

Enlarge P by the translates of Q' and apply (3) to Y with
the enlarged reservation. By (4) total first extensions
strictly decrease. The new object is orthogonal to the
enlarged reservation. Repeat to reach total zero and include
the last object with all its translates. The composite of
the successive epimorphisms onto X has kernel filtered by
members of the final reservation. Since that reservation
is rigid, these extensions split. This proves (7).

## Arbitrary testers

We show that after enlarging any given reservation P, any
prescribed module X has an exact presentation by T and the
enlarged reservation. Take (1) with X a summand of M.
First arrange a sequence

    0 → U → D₁ → D₂ → 0

with both terms on the right in the additive closure of T
and a larger reservation. For each indecomposable regular
summand of U in turn apply (5), adding the resulting translates
to the reservation as we go. Take the direct sum of these
sequences and the identity maps on the T-summands of U.
This uses only separate admissibility of the summands.

Push out along U→V to get exact sequences

    0 → D₁ → B → M → 0,
    0 → V → B → D₂ → 0.

The second gives B∈A by extension closure. Use (7) on the
regular part of B, retaining the enlarged reservation, and
take identities on the other summands. We obtain

    0 → E₁ → E₀ → B → 0

with Eᵢ in the additive closure D of T and the final
reservation. Composing to M gives a kernel which is an
extension of D₁ by E₁, hence split. Thus M has the required
presentation.

The result passes to the summand X. Indeed E₀→M is a right
D-approximation by rigidity. Projecting gives right
D-approximations of X and its complement. Choose minimal
ones by deleting redundant summands. Their sum is minimal,
so is a summand of the given approximation, and likewise
its kernel is a summand of the given kernel. Here one can
work inside add E₀ with the two projected maps. Minimality
and additivity of the minimal approximations follow there
from projective covers over End(E₀), and the lifting property
for D persists on deleting redundant summands. This proves
the assertion for X.

In particular the proof also gives the following alternative
to the separate rigidity condition in the theorem. Keep
condition 1, require (6) whenever e(X)>0 for a regular X,
and require (1) on all modules with **only U in S and V
allowed in A**. The proof from (7) onward applies unchanged.
Conversely these conditions were obtained above from
necessity and the detection argument.

## Simultaneous presentations

If k is countable there are at most countably many modules
up to isomorphism. Starting with the prescribed reservation
enlarge it successively as above to present each tester.
Take the union and include T. This gives a rigid additive
subcategory C with summands and right presentations for
all modules. For clarity we verify that this suffices for
2-cluster tilting.

The presentations are right approximations by rigidity.
They split off every X with Ext¹(X,C)=0, so this perpendicular
is C. For the dual argument embed X into an injective I
with cokernel Z and pull a presentation of Z back to I.
The pullback extension of I by the first term splits since
I∈C. Thus we have a short exact sequence with first term
X and the other terms in C. This gives left approximations
and the other perpendicular equality.

For uncountable k, use the [countable descent argument](2027-01-01-055738-individual-rigid-presentations-over-arbitrary-fields-and-simultaneous-completions.md#removing-the-cardinality-restriction).
Choose a countable subfield F of infinite transcendence
degree containing the structure constants and data for the
prescribed finitely many orbit generators. Successively for
every module over the current field, include coefficients
for (1) over k, including the splitting of the summand, the
decomposition of each term and identifications of any
transjective summands. Enlarge at each stage as in the cited
argument so that over the countable union, still denoted F,
the extension k/F is separable. For perfect k one may simply
close under taking p-th roots in characteristic p.

The descended algebra is 2-representation infinite.
Indecomposability as a ring reflects and the bound on global
dimension reflects by base change of Ext. Applying τ and
its inverse commutes with extension, so regularity,
admissibility of a regular orbit and condition 1 over F
all follow by reflection. Transjective membership with the
chosen identifications also descends, recording a splitting
in finite sums of the defining translates of the regular
representation or its dual. Every tester over F is already
defined at some finite stage, so the summand condition holds
over F. The countable case and [separable ascent at infinite
transcendence degree](2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md)
give the required subcategory over k, including the prescribed
orbits. This proves the theorem.


## Descent and a simultaneous choice over extensions

First suppose again that k is perfect and write Ω for
its algebraic closure. For an indecomposable regular module
over Ω impose on admissibility the extra condition that
**all Galois conjugates of its translates form one rigid
family**. Use the same definitions componentwise if Λ_Ω
has several ring factors, allowing different conjugates
to lie on different factors.

**Corollary.** Existence over k is equivalent to conditions
1 and 2 over Ω, with this extra test on each admissible
regular summand in condition 2.

Indeed a subcategory over k ascends and the labels of its
extension satisfy the extra test. Conversely condition 1
reflects. For any X over k, descend a diagram for condition
2 on X_Ω to a finite Galois extension L/k, including the
decompositions and identifications as before. Restricting
scalars to k gives a diagram presenting a module with X
as a summand. The restriction of any transjective term
is in T by the defining translations. A regular term
representing a single admissible summand upstairs stays
regular and its whole orbit is rigid after restriction.
Indeed back over Ω it is a sum over the embeddings of L
of precisely the conjugates in the extra test, with possible
repetitions. This proves condition 2 over k.

Now assume k itself is algebraically closed and Λ admits
a 2-cluster tilting subcategory. Then **one may choose a
single C over k, including any prescribed reservation, with**

    C_L is 2-cluster tilting  ⇔  Λ_L admits a 2-cluster tilting
                                   subcategory

**for every extension L/k at once**. The successful
transcendence degrees are all cardinals or exactly 0,…,d
for some finite d. In the space of maximal sets of pairwise
compatible admissible regular orbits, with the topology of
agreement on finite lists, these simultaneous choices form
a dense countable intersection of open sets.

Here are details following the [simultaneous choices
argument](2027-01-01-055738-individual-rigid-presentations-over-arbitrary-fields-and-simultaneous-completions.md#one-subcategory-for-all-extensions-where-existence-is-possible).
As there, all rigid labels over any L descend, and their
endomorphism residue fields are L. Admissibility and
compatibility of regular labels reflect and ascend by
translation and base change. Thus it suffices to work over
algebraically closed extensions, by the algebraic ascent
test and reflection in the cited argument. The property
of any fixed C after extension depends only on transcendence
degree. Success at all finite degrees implies success at all
degrees for that choice, since modules and presentation
diagrams use finitely many coefficients.

For countable k choose for each successful finite degree d
one algebraic closure k_d of k in d independent variables,
meaning the algebraic closure of the rational function
field. For every module over k_d impose the requirement
of a right presentation by the chosen orbits together with
T. This is open and dense. In fact any finite list of
presences and absences from a given maximal set can be
enforced by finitely many presences, including one witness
of incompatibility for each absence. The theorem over k_d
then gives a completion of that reservation. The finitely
many additional orbits used in its presentation are all
available over k.

The requirements are countable. Meet them successively by
enlarging a reservation and take the union. It gives
2-cluster tilting over each k_d by the argument for right
presentations, hence is already maximal over k. Conversely
these open requirements characterize simultaneous success.
The degrees form an initial segment by reflection, giving
the assertion for infinite degrees as well. For uncountable
k descend Λ to a countable algebraically closed subfield
of infinite transcendence degree, with the same rigid labels.
The 2-cluster tilting property reflects to that field and
ascends to all extensions by the cited scalar extension
theorem, giving the same assertion.

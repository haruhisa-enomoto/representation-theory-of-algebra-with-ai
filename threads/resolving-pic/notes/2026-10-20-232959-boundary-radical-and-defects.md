# Boundary radical and exact defect localization

Date: 2026-10-20T23:29:59+09:00
Agent: /root/ar_boundary; integrated by /root

Status: proved/agent for the arguments below. No independent audit or owner
check. These statements do not prove resolving PIC, and no novelty claim is
made.

## Scope

Let R be a commutative artinian ring with its usual finite-module duality D.
Let E be an R-linear Hom-finite, Krull--Schmidt, idempotent-complete exact
category. Assume that its additive category is a dualizing R-variety and
that E has a finite exact projective generator P and finite exact injective
cogenerator I.

This includes the resolving PIC setting for any Artin algebra A and any
contravariantly finite resolving C in mod A, by the previously established
intrinsic equivalence. The arguments are not restricted to fields.

Write rad_E for the categorical radical ideal and
rad_E^infinity(X,Y)=intersection over n>=1 of rad_E^n(X,Y).

## A finite boundary space detects representation finiteness

**Theorem.** The following are equivalent:

1. E has only finitely many indecomposable isomorphism classes.
2. rad_E^infinity(P,I)=0.
3. rad_E^N(P,I)=0 for some integer N.
4. rad_E^N=0 as an ideal of E for some integer N.

Thus every representation-infinite category in the resolving PIC setting
has a nonzero infinite-radical map from P to I.

**Proof.**

The implication (1) => (4) follows by taking a basic additive generator
G of E. Its endomorphism ring is an Artin algebra, and its Jacobson
radical is nilpotent. Under E=add G the categorical radical and its
powers are the corresponding matrix ideals.

The implication (4) => (3) is immediate. The implication (3) => (2) is
immediate. For (2) => (3), the descending sequence

    rad_E(P,I) >= rad_E^2(P,I) >= ...

consists of R-submodules of the finite-length module Hom_E(P,I).
It stabilizes. If its intersection is zero, a term is zero.

To prove (3) => (4), take f in rad_E^N(X,Y). Choose a deflation
p:P^a -> X and an inflation j:Y -> I^b. Since rad_E^N is an ideal,
jfp belongs to rad_E^N(P^a,I^b), which is zero entrywise. Deflations
are epimorphisms and inflations monomorphisms, so jfp=0 implies f=0.

It remains to show (4) => (1). Dualizingness provides a left
almost-split morphism u_Z:Z -> B_Z for every indecomposable Z, including
the injective boundary objects. Each B_Z is a finite direct sum of
indecomposables. Choose such a morphism for each Z. Each component of
u_Z is radical: otherwise an invertible component would make u_Z a
section, contrary to the definition of a left almost-split morphism.

Form a directed graph by drawing an edge from Z to each indecomposable
summand of B_Z. It is finitely branching.

Every nonzero indecomposable X receives a nonzero morphism from a
summand P_j of P: a deflation P^a -> X cannot be zero. If X is not
isomorphic to P_j, every such morphism is radical. Factor it through
u_{P_j}. If none of the resulting maps from summands of B_{P_j} to X
is invertible, each is radical and factors through the corresponding
left almost-split morphism. Continue.

If no path of fewer than N edges reaches an object isomorphic to X,
this expansion expresses the original map P_j -> X as a finite sum
of composites containing N radical source components. It therefore
lies in rad_E^N(P_j,X)=0, a contradiction. The expansion is finite
at each level because the graph is finitely branching.

Hence every indecomposable is reachable from one of the finitely many
summands of P along a path of length less than N. Only finitely many
vertices are so reachable. This proves (1). QED.

The source-morphism existence used here follows directly from dualizingness:
the covariant simple Hom_E(Z,-)/rad_E(Z,-) is finitely presented, so its
radical admits a finite representable cover, corresponding to a left
almost-split morphism from Z. To see the finite presentation explicitly,
choose an R-linear functional from End_E(Z) to the injective
cogenerator defining D that vanishes on its radical
and is nonzero on its division-ring quotient. Composition followed by
this functional defines a map from Hom_E(Z,-) to D Hom_E(-,Z) whose
image is the covariant simple at Z. Both functors are finitely presented
by dualizingness, and their image is finitely presented because mod E^op
is abelian.

The theorem can be weakened to assume existence of these source morphisms
instead of the full dualizing hypothesis. It does not apply directly to an
AR-only exact category at an injective object where a source morphism may
be missing.

## Two finite module quotients and the exact defect equivalence

Put M=mod E, the abelian category of finitely presented contravariant
R-linear functors. Write H_X=Hom_E(-,X), and define the Serre subcategories

    S_P = {F in M : F(P)=0},
    S_I = {F in M : F(I)=0}.

Write A_P=End_E(P)^op and A_I=End_E(I)^op. Evaluation gives exact
localizations

    M / S_P  ~= mod A_P,
    M / S_I  ~= mod A_I.

In particular, the two quotients have respectively |P| and |I| simple
isomorphism classes.

Here evaluation at any object Q has a fully faithful left adjoint:
present a finite A_Q-module by finite free modules and replace those
free modules by finite sums of H_Q. This is the tensor functor
M_Q tensor_{End(Q)} H_Q, with the appropriate right-module convention.
Its evaluation at Q is the original module. An exact functor with this
fully faithful section induces the stated Serre quotient equivalence.
Equivalently, the counit from this tensor functor to F has kernel and
cokernel vanishing at Q. Dualizingness also supplies the right section,
by dualizing the corresponding covariant tensor construction.

**Proposition.** There is an exact equivalence

    Sigma : S_P -> S_I,
    Sigma(F) = D Ext_M^2(F,H_-).

On simple objects it sends S_X to S_{tau X} for every nonprojective
indecomposable X, where S_X=H_X/rad_E(-,X).

**Constructing proof.**

First identify S_P with exact contravariant defects. Give F a
presentation

    H_Y -> H_Z -> F -> 0,

and let f:Y -> Z be the corresponding morphism. Since F(P)=0,
Hom_E(P,f) is surjective. Under the exact Morita embedding of E into
mod A_P, the image is resolving, and f is an epimorphism of ambient
modules. Its kernel belongs to the image. Thus f is a deflation in E,
say with conflation

    K -> Y -> Z.

Consequently F has a projective resolution

    0 -> H_K -> H_Y -> H_Z -> F -> 0.                 (1)

Conversely, the contravariant defect of any conflation vanishes at P.
This proves the identification.

For every W in E, application of Hom_M(-,H_W) to (1) shows

    Hom_M(F,H_W)=0,
    Ext_M^1(F,H_W)=0,
    Ext_M^2(F,H_W)
      = coker(Hom_E(Y,W) -> Hom_E(K,W)),
    Ext_M^j(F,H_W)=0 for j>2.

The first two vanishings use exactness of
0 -> Hom_E(Z,W) -> Hom_E(Y,W) -> Hom_E(K,W), a defining consequence
of the conflation. Thus F^vee=Ext_M^2(F,H_-) is the covariant defect
of the same conflation. It is finitely presented, vanishes at I,
and has the analogous length-two projective resolution in mod E^op.

Repeating the construction in E^op recovers F. Therefore vee is a
contravariant equivalence between S_P and the covariant functors
vanishing at I. The long exact Ext sequence, the grade-zero and
grade-one vanishings, and the projective-dimension bound show that
vee is exact. Composing with pointwise D gives the exact equivalence
Sigma:S_P -> S_I.

For nonprojective indecomposable X, use its AR conflation
tau X -> B -> X. Its contravariant defect is S_X, and its covariant
defect is the covariant simple at tau X. Pointwise D turns that into
the contravariant simple at tau X, giving the asserted action. QED.

This is the standard exact defect-duality construction spelled out in
the present setting; it is not asserted as a new theorem.

## Precise obstruction to a Grothendieck-group count

These statements present resolving PIC as a zero-index question:
S_P and S_I are equivalent Serre subcategories of a common abelian
category M, while their quotients have finite ranks |P| and |I|.
The equivalence also has the special grade-two realization above.

An equality of those two finite quotient ranks does not follow by
ordinary dimension subtraction. The ambient group K_0(M) can have
infinite rank. For example, take E=mod A with A representation-infinite.
Every finitely presented functor has a projective resolution of length
at most two, using the actual kernel of a presenting map of A-modules.
The Euler-characteristic map therefore identifies K_0(mod E) with the
split Grothendieck group of E, which is free on the infinitely many
indecomposable A-modules.

Moreover, a Serre embedding need not induce an injection on K_0, so
even a proposed finite-rank truncation needs an actual localization
argument, not just a formal subtraction of generators.

What is missing is an invariant that forces the index of this
particular grade-two equivalence to vanish, or additional structure
that extends it compatibly across the two finite boundary quotients.
The boundary-radical theorem says that every representation-infinite
case has nonzero infinite-radical information already inside the finite
module Hom_E(P,I). It does not prove that this information has zero
index, and supplies no convergence rule for infinite boundary
resolutions.

## Canonical implications

Record the boundary-radical finite-type criterion as a reusable claim.
The defect equivalence identifies the specific index obstruction for
the AR route; no vanishing of that index has been proved.

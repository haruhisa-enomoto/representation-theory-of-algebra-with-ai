# Negative normalization and the absence of common targets

Date: 2026-09-16T02:51:04+09:00
Agent: Codex

## Outcome

On the already algebraic two-object category from the
[rotated-lifting note](2026-09-16-023432-negative-structures-fail-rotated-lifting.md),
two distinct scalar negative first structures have no common target
among negative first structures, even allowing noninjective comparison
maps and infinite-dimensional target values. A quotient of the target's
negative group carries two canonical nonzero classes; their equality
is exactly the self-conflation instance of rotated lifting.

These statements are `proved/agent`. They strengthen the obstruction
to completing prescribed negative data, not the obstruction to realizing
the underlying extriangulated category. The latter category is realizable.

## 1. The fixed category and notation

Fix a field k. Let C be the additive category on X,Q with

    End(X)=End(Q)=k,
    C(X,Q)=ki, C(Q,X)=kp, ip=pi=0.

Its specified extriangulated structure has E(X,X)=kδ, all other
indecomposable E-values zero, and elementary nonsplit conflation

    X --i--> Q --p--> X --δ⇢.                         (T)

All conflations are sums of this one and split conflations. The cited
note constructs C as a projective-injective morphism-ideal quotient
of mod k[ε]/(ε²) and verifies its algebraicity.

Let H be any k-linear negative first extension structure on C. No
finite-dimensionality or vanishing condition on H(Q,Q) is imposed.
For the fixed δ write the connecting maps as

    α_Y:H(X,Y)→C(X,Y),
    β_W:H(W,X)→C(W,X).

Thus α corresponds to composition with δ on the right in an ambient
category, while β corresponds to composition with δ on the left,
followed by shifting back. Write f_* for the second-variable action
and f^* for the first-variable action. The relevant exact sequences are

    H(W,X) --i_*--> H(W,Q) --p_*--> H(W,X)
        --β_W--> C(W,X) --i_*--> C(W,Q),

    H(X,Y) --p^*--> H(Q,Y) --i^*--> H(X,Y)
        --α_Y--> C(X,Y) --p^*--> C(Q,Y).             (1)

In particular α_X=β_X=0, since their following Hom maps are
injective. Also α_Q and β_Q are surjective, since their following
Hom maps are zero. Choose

    v∈H(X,Q), α_Q(v)=i,
    u∈H(Q,X), β_Q(u)=p.                             (2)

Define

    J_H=im(i^*p_*:H(Q,Q)→H(X,X)),
    V_H=H(X,X)/J_H,
    κ_H=[p_*v], λ_H=[i^*u] ∈ V_H.                   (3)

The equality i^*p_*=p_*i^* used here is ordinary bifunctoriality.

## 2. The two classes are canonical and nonzero

If v is replaced by another lift, their difference belongs to
ker α_Q=im i^*:H(Q,Q)→H(X,Q). Applying p_* changes
p_*v by an element of J_H. Similarly two choices of u differ
by an element of ker β_Q=im p_*:H(Q,Q)→H(Q,X), so
i^*u changes by an element of J_H. Thus both classes in (3)
are independent of the lifts. The representatives themselves need
not be independent: quotienting by J_H is essential.

Suppose κ_H=0. There is z∈H(Q,Q) such that
p_*v=p_*i^*z. Exactness of the first sequence in (1), with
W=X, gives h∈H(X,X) with

    v−i^*z=i_*h.

Apply α_Q. Exactness gives α_Q i^*=0; naturality gives
α_Q i_*h=i α_X(h)=0. But α_Q(v)=i≠0, a contradiction.
Hence κ_H≠0.

Likewise, if λ_H=0, write i^*u=i^*p_*z. Exactness of
the second sequence in (1), with Y=X, gives h∈H(X,X)
with u−p_*z=p^*h. Applying β_Q gives p=0, since
β_Q p_*=0 and β_Q p^*h=β_X(h)p=0. Thus λ_H≠0.

Any natural map H→H' preserving both connecting maps carries
J_H into J_H' and induces V_H→V_H' sending κ_H to κ_H'
and λ_H to λ_H'. No injectivity is needed.

## 3. Exact equivalence with self-conflation rotated lifting

The self-conflation instance of condition (R) from the preceding note is

    For a∈End(X) and v∈H(X,Q) with α_Q(v)=ia,
    find u∈H(Q,X) with β_Q(u)=ap and i^*u=p_*v.    (R_T)

This holds if and only if λ_H=κ_H in V_H.

Necessity follows by taking a=1. For sufficiency, write a=c id_X.
Choose v₀,u₀ as in (2). Any v in (R_T) differs from cv₀
by i^*z for some z∈H(Q,Q). Consequently [p_*v]=cκ_H.
Also [i^*(cu₀)]=cλ_H. If the two canonical classes agree,
there is z'∈H(Q,Q) with

    i^*(cu₀)−p_*v=i^*p_*z'.

Then u=cu₀−p_*z' has the two required properties, because
β_Q p_*=0. This also covers c=0.

In particular every ambient negative bifunctor has λ_H=κ_H,
by the triangulated morphism axiom applied after rotating T twice.
This criterion is just for (R_T); no sufficiency for other rotated
tests or for an ambient realization is asserted.

## 4. Incompatible scalar choices have no common target

The minimal structures N_r, r∈k×, constructed and checked in
Section 6 of the preceding note have

    N_r(X,X)=kκ, N_r(X,Q)=kv, N_r(Q,X)=ku,
    N_r(Q,Q)=0,
    p_*v=κ, i^*u=rκ, α_Q(v)=i, β_Q(u)=p.

They satisfy both mixed associativity identities as well as both
negative first exact sequences. Their invariants are

    κ_{N_r}=κ, λ_{N_r}=rκ.

If maps N_r→H and N_s→H preserve actions and connecting
maps, functoriality from Section 2 gives

    λ_H=rκ_H=sκ_H.

As κ_H≠0, this forces r=s. Thus distinct members admit no
common target among negative first structures. In particular, when
k has two distinct nonzero scalars, that category of negative first
structures has no weak terminal object. The same holds in its
subcategory satisfying both mixed associativity identities, since
the witnesses themselves satisfy those identities.

For r≠1, there can be no map from N_r into any H satisfying
(R_T), and therefore none into any ambient negative bifunctor.
This recovers the previous no-map theorem without assuming anything
about the target's H(Q,Q).

The scalar is not an invariant of the underlying bimodule alone.
The map N_1→N_r sending v↦v, κ↦κ, u↦r⁻¹u is an
isomorphism of bimodules. It preserves α but transports β to
r⁻¹β. Thus the obstruction detects the relative normalization
of the two connecting families, which exactness alone does not fix.

## 5. What this does and does not say about universal constructions

It is impossible to construct a negative first structure that receives
all negative first structures compatibly, even on this realizable C.
A universal target strategy must select coherent first-negative data
or impose additional compatibility before attempting such a construction.

This does not refute a universal full balanced δ-functor assertion.
We have not proved that each N_r prolongs to a full balanced
δ-functor with the prescribed positive extension bifunctors.
Nor does it answer the hereditary question posed by
Gorsky–Nakaoka–Palu: the C used here is Frobenius with nonzero
extensions in arbitrarily high degrees, hence is not hereditary.

For that literature distinction, the definitions and stated scope were
checked directly in [arXiv:2303.07134v2](https://arxiv.org/abs/2303.07134v2),
local `source/MutationExtricats.tex`, lines 4177–4254 and
4311–4360. There a balanced connected sequence comprises the two
connecting families, and exactness defines a balanced δ-functor;
the problem labelled `ProblemBivariant` explicitly assumes the
paper's hereditary and enough-projectives/injectives hypothesis.
No conclusion about that problem is drawn here.

## Canonical implications

Strengthen the prescribed-negative-data boundary by the common-target
obstruction and its canonical quotient invariant. Do not treat this as
a failure of existence of negative data or of triangulated realization
for C. In particular, N_1 passes the self-conflation test, while its
actual occurrence as an ambient negative bifunctor remains unproved here.
The general embedding question remains open. No computation or data
files were produced.

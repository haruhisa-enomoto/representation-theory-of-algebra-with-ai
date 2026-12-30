# A second-extension class must fail to lift before either label disappears

Date: 2026-12-20T02:57:50+09:00
Agent: OpenAI Codex
Status: proved/agent, not independently audited or owner-checked.

Work over algebraically closed k in the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md),
with left modules and duality D. Assume stabilization of the original
interval simples. Use R for the interval limit, F for the simple target,
A for the finite image of R in F and I for the kernel of R→A. All stages
below are in F and contain A. Labels mean relative simples at the cut.
Write |−| for dimension over k and lower-case hom, ext for dimensions.

Let P be a positive and Y a negative label admitting A. Put

    K = ker(Ext²_A(P,Y) → Ext²_R(P,Y)),
    K(S) = K ∩ im(Ext²_S(P,Y) → Ext²_A(P,Y))

for every stage S admitting both labels. Thus K(A)=K. By the
[stationary kernel theorem](2026-12-16-081240-a-persistent-second-extension-kernel-at-the-stationary-image.md)
there is c>0 such that

    dim K ≥ c |P| |Y|                                               (1)

for all sufficiently long labels of these signs. In fact the proof
of the lower bound there puts the entire subspace in this kernel.

## Survival and failure of lifting

Suppose K(S)≠0. Every surjection X→P of S-modules with D X
embeddable in a finite power of F as a right S-module fails to factor
through a module of projective dimension at most one over S.
Dually no injection Y→Z with Z embeddable in a finite power of F
factors through a module of injective dimension at most one.
Here X,Z are finite.

Consider an S-bimodule map

    T ⊗ₖ D V → F/S,                     T∈t_S, V∈f_S.

Take the preimage in F of its image as the next stage. If D T embeds
in a finite power of F then P survives, meaning it admits this stage.
If V embeds in a finite power of F then Y survives. Thus **both**
survive every [elementary enlargement](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
from S, including steps involving a radical quotient.

It follows that on any elementary exhaustion starting at A,
K(S)=0 at the **last** stage admitting both labels. In fact it is
zero at every maximal common stage, whether reached in this way or
not. If K≠0, on each such exhaustion there is a step where both
labels still survive but some nonzero class in K lifts to the old
stage and fails to lift to the new one.

### Proof

The connecting isomorphism of the stationary kernel theorem identifies
K with

    Hom_{Aᵉ}(I/I², Y ⊗ₖ D P).                                      (2)

The same formula applies on replacing P by X and Y by Z under the
two embedding hypotheses, even if they are not labels. Indeed by
[extension comparison](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#other-coefficient-modules)
each derivation B→Z⊗D X extends to A, since inner derivations extend
using the same implementer. Hence each derivation R→Z⊗D X kills I.
After subtracting the derivation through A it factors B-bilinearly
through R/B, which is a union of left torsion modules. The left
factor Z embeds in a finite power of F and receives no nonzero map
from these. This proves the needed injectivity of the connecting
map, and its image is the kernel by the cocycle calculation there.

Take a nonzero class in K(S) and a lift to S. For any surjection
a:X→P and injection d:Y→Z as indicated, pulling back and pushing out
the restriction to A gives the map in (2) composed on the values
with d⊗D a. This is still nonzero. Taking either a or d to be an
identity is allowed by the label embeddings. Factorization of a
or d as in the assertion would kill the lifted class over S, hence
also its restriction. The same argument excludes projectively
trivial maps a in the tilted heart on t_S and dually injectively
trivial maps d[1] on f_S[1]. Indeed the lifting property against
a cover by lower tilting modules gives the first factorization,
and one uses the opposite cover for the other, as in the
[cover test](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md#testing-the-ideal).
The covers at S use local integral coverage and the regular
module signs.

For the tensor enlargement use the
[loss criterion](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md#a-tensor-need-not-map-injectively).
Loss of P would give a nonzero composite T→τ⁻_S V→P, necessarily
surjective since P is a positive label. But τ⁻_S V has projective
dimension at most one. In fact applying the inverse Nakayama functor
to the first two injectives of a minimal coresolution gives its
projective presentation, injective on the left since Hom_S(D S,V)=0.
This proves survival of P. Use the opposite proof for Y. Every label
eventually disappears on an exhaustion by escape of the minimum
simple dimension in the stages of F. Every stage has an elementary
enlargement, proving the maximal-stage assertion too.

## Cost of the failure

Here are bounds computing where the classes can be lost. For a step

    S ↪ W ↠ S',         W/S = T ⊗ₖ D V

as in the elementary construction, let Δ∈Ext¹_W(V,T) be the
extension given by the projection derivation. Suppose P,Y still
admit S'. Use the linear map

    m : Ext¹_W(T,Y) ⊗ₖ Ext¹_W(P,V) → Ext³_W(P,Y),
        β ⊗ γ ↦ β Δ γ.                                            (3)

Writing H_j=Torⱼ^W(S',P), we have

    dim K(S) − dim K(S') ≤ dim ker m
                 + ext¹_{S'}(H₁,Y) + hom_{S'}(H₂,Y).             (4)

In particular H₁ and H₂ vanish for a full step W=S'. For an
elementary exhaustion and long P,Y the sum of the right sides
over steps up to the last common stage is at least c |P| |Y|.
No term for the step at which one of the two disappears is used.
The first term in (4) is at most ext¹_B(T,Y) ext¹_B(P,V), by
extension comparison for the surviving labels, since extensions
over S already lift to S' and restriction from W is injective by
the source test. Here T,V themselves admit S' by the elementary
construction.

### Proof

For a map of finite algebras C→D' and modules P,Y over D' suppose
D'⊗_C P→P is an isomorphism. Put L=D'⊗ᴸ_C P and use the triangle

    L₋ → L → P → L₋[1],            L₋=τ_{≤−1}L.

By adjunction the cokernel of Ext²_{D'}(P,Y)→Ext²_C(P,Y)
embeds in Hom(L₋,Y[2]) over D'. Truncating at −2 bounds the
dimension of this last space by

    ext¹_{D'}(Tor₁^C(D',P),Y) + hom_{D'}(Tor₂^C(D',P),Y).

This gives the last two terms of (4) on taking C=W and D'=S'.
For nested images in Ext²_A the drop in dimension on intersection
with K is at most the codimension of the smaller image in the
larger one. Hence it remains to compute the cokernel for C=S,
D'=W.

The unit P→W⊗_S P is an isomorphism since P admits W and
(W/S)⊗_S P=0. For j≥1 there are W-module identifications

    Torⱼ^S(W,P) ≅ T ⊗ₖ D Extʲ_S(P,V).

Indeed the sequence S→W→W/S gives the formula over S, using
the unit for j=1. The actions are determined already over S by
the source in t_S. Since Hom_W(T,Y)=0, truncation identifies
Hom(L₋,Y[2]) with Ext¹_W(Tor₁^S(W,P),Y). Thus the cokernel
for this inclusion is the kernel of the map from this Ext¹
to Ext³_W(P,Y) induced by

    P → L₋[1] → Tor₁^S(W,P)[2].

We check that, up to the common sign of the boundary, this is
(3). For γ:P→V[1] over W apply W⊗ᴸ_S− to the restriction of γ
and then truncate the target to (W⊗_S V)[1]. This gives a map
of the augmentation triangle to the shift of the triangle for

    0 → T → W⊗_S V → V → 0.

The sequence represents Δ. Indeed w⊗v maps to (δ(w)v,wv)
in the extension with off-diagonal action δ:W→Homₖ(V,T).
This induces the identity on V and the canonical identification
(W/S)⊗_S V≅T on the kernel, using the splitting over S
at v↦1⊗v and End_S V=k. On first Tor the map into T is contraction
by γ. To see this project W→W/S in the tensor boundary for γ.
The resulting map Tor₁^S(D V,P)→D V⊗_S V is dual to the map
sending 1_V to the restriction of γ. The morphism of triangles
therefore gives Δ γ on contraction, as claimed. This proves (4).

## Canonical implications

Under stabilization the quadratic restriction kernel in (1) cannot
come from a stage admitting both labels that is maximal for this
property. The bound (4) distinguishes a kernel of triple Yoneda
multiplication at the tensor step from the possible additional
cost of passing to the radical quotient. It gives no upper bound
on their total smaller than (1).

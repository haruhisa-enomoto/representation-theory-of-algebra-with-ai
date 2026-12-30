# Passing a left triangle functor to the other side of the algebra

Date: 2026-12-24T06:54:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Retain the [adjoint theorem](2026-12-24-065248-a-left-adjoint-after-a-bounded-number-of-syzygies.md) and the
[conventions for left triangles](2026-12-24-064406-lifting-enhanced-singular-functors-to-ordinary-stable-categories-over-every-field.md#2-stable-diagrams-and-passage-to-one-stage).
We take stable categories C_A of finite left modules modulo
projectives, for finite-dimensional algebras over any field k.
All functors are k-linear. Write d_A for the Loewy length.

**Theorem.** Let H:C_A→C_B preserve left triangles via
HΩ_A≅Ω_B H. For t≥d_A put

    L_t ⊣ Ω_B^t H,                 K_t=Tr_A L_t Tr_{Bᵒᵖ}.

Then K_t:C_{Bᵒᵖ}→C_{Aᵒᵖ} preserves left triangles, with the
loop comparison induced by adjunction. It has the linear size
bound and Tor formula of the adjoint theorem.

Suppose H and G:C_B→C_A preserve left triangles and satisfy

    G H ≅ Ω_A^l,              H G ≅ Ω_B^l                              (1)

compatibly with their loop comparisons. Their opposite functors,
with extra shifts t≥d_A and u≥d_B, again satisfy (1) on the
opposite sides in the reverse order, with l+t+u in place of l.
In particular the two opposite singularity categories are
k-linearly triangle equivalent in this situation.

## 1. Right triangles and transpose

Use Auslander–Reiten's adjunction Σ⊣Ω with Σ=Tr Ω Tr,
as recalled by [Gélinas](https://arxiv.org/abs/2004.04828v1),
source lines 437–449. We specify the formulas because the loop
comparisons in the theorem use the unit. For a module U take a
left approximation e:U→P by finite projectives. One may use
a basis of maps to the regular module. Then ΣU=coker e, and
the unit

    ξ_U:U→ΩΣU

is the quotient to im e followed by the stable interpretation
of this image as a syzygy. Indeed any U→ΩV extends from e to a
map P→P_V over a map ΣU→V, by the approximation property.
This gives the inverse on stable maps to g↦Ωg ξ_U. Different
extensions differ by a map through ΣU into P_V. Changing
U→ΩV by a projective factorization allows the change of
extension into ΩV itself, again by approximation. These
formulas are natural.

For f:U→V use the right triangle

    U ─f→ V ─g→ W ─h→ ΣU,           W=coker(f,e),

using the column U→V⊕P. Here g is induced by the inclusion
of V and h by projection to P. Allow diagrams isomorphic to
these. If I=im(f,e) and π:U→I is the surjection, write
λ:I→ΩΣU for projection to im e. The short exact sequence
with first term I and last term W gives a left triangle

    ΩW ─δ→ I → V → W,           Ωh=λδ,             λπ=ξ_U.             (2)

The two identities follow using the morphism to the short
exact sequence for ΣU. We do not require e to be monic.

For clarity these right triangles are exactly transposes of
left triangles. Write * for the projective dual, using
presentations P₁→P₀→U and Q₁→Q₀→V with differentials p and q,
and lifts f₁,f₀. Take e from a projective surjection P*→U*
and denote the lift P₀→P by e₀. This is a left approximation.
Then Tr U=coker p* and Ω Tr U=im p* stably. Dualizing
P₀→P→ΣU using e₀ identifies Tr ΣU with im p*, since
im e₀*=U*=ker p*. This is the stated identification of Σ with
Tr Ω Tr, natural by lifting maps on the presentations.

The presentation of W uses Q₁⊕P₀→Q₀⊕P with columns (q,0)
and (f₀,e₀). It gives Tr W as the quotient of Q₁*⊕P₀* by
the elements (q*b, f₀*b+e₀*c). There is an isomorphism to
the kernel of

    (Tr f,−pr):Tr V⊕P₁* → Tr U,          pr:P₁*→Tr U,

taking (a,z) to ([a], f₁*a−p*z). Indeed one can lift the first
entry freely and the condition on the second is exactly that
the difference be in im p*. Choices differ by the indicated
relations. Under this identification Tr g is projection to
Tr V and Tr h is the map im p*→ker given by w↦(0,−w), the
connecting map using the lift (0,−1) of pr. This proves
the assertion since any left triangle is obtained, up to
stable isomorphism, by adding a projective cover to its last
arrow and taking the kernel. For the last fact one may change
a representative by a projective factorization using a shear
after adjoining the cover. A different projective cover up
to summands adds just projective summands to the kernel.
Thus Σ preserves right triangles with the sign −1, by the
corresponding assertion for Ω on left triangles.

## 2. What the adjoint does to a right triangle

Let F:C_A→C_B preserve left triangles with η:FΩ_A≅Ω_B F.
Suppose L⊣F with unit ν. There is a natural isomorphism

    θ:LΣ_B ≅ Σ_A L

by composing adjunctions with η, since the two right adjoints
are identified by η. Concretely the adjoint γ_U:Σ_B U→FΣ_A L U
of θ_U is specified by

    Ω_B γ_U ξ_U = η_{Σ_A L U} F(ξ_{L U}) ν_U.                          (3)

We prove that L with θ preserves each right triangle of Section 1
**for which Ext¹_B(W,B)=0**.

Take the right triangle of Lf, with terms LU,LV,D,Σ_A LU,
maps Lf,g',h', and notation I',π',λ',δ' from (2).
Apply F to its associated left triangle. This gives a left
triangle

    Ω_B F D → F I' → F L V → F D,                 first map Fδ' η_D^{−1}.

On the first two terms of the original right triangle the maps

    a = Fπ' ν_U:U→F I',               b=ν_V:V→F L V

commute with f and the arrow F I'→F L V. It follows that there
exist maps a₀:I→F I' and c:W→F D with

    a₀π=a,            c g=F g' b,          Fδ' η_D^{−1} Ω_B c=a₀δ.       (4)

Here is a direct justification. Identify the displayed left
triangle with one coming from a short exact sequence
0→X→Y→Z→0 and choose representatives of the two maps to X,Y.
The difference between b f and the inclusion after a factors
through a projective. The map from U to that projective factors
through e. Thus we can give b an additional component from P
so as to have literal commutation on U→V⊕P. The resulting map
from U to X kills ker(f,e) since X embeds in Y. It therefore
induces a₀ on I, and taking cokernels gives c. Naturality of
the connecting maps proves (4).

Use (2)–(4) to compute

    Ω_B(Fh' c) = η_{Σ_A L U} Fλ' a₀ δ
                = Ω_B γ_U λ δ = Ω_B(γ_U h).

The middle equality holds already on I before composition with
δ. Indeed it holds after precomposing with π by (3)–(4),
and precomposition by π is injective on stable maps. To see
this, any map from U to a projective kills ker π because it
factors through e, so any projective factorization after
precomposition descends along the surjection π.

By Ext¹_B(W,B)=0, Ω_B is faithful on stable maps out of W.
Indeed if the map on syzygies factors through a projective,
extend the intervening map out of ΩW to the projective cover
P_W by Ext vanishing. Subtract the resulting correction to
a lift between covers. It now kills ΩW, so the original map
factors through the target cover. This proves

    Fh' c = γ_U h.

Pass to the adjoint k:LW→D of c. We have k Lg=g' by (4)
and h' k=θ_U Lh by the last equality. To see k is invertible
apply stable Hom into any module M to the two diagrams, using
also the next map Σ f. On the original right triangle the row

    Hom(ΣV,−) → Hom(ΣU,−) → Hom(W,−) → Hom(V,−) → Hom(U,−)

is exact at the three interior terms. This follows by transpose
from exactness of Hom from any object on a left triangle and
its next syzygy term. For the latter, at a middle term of a
short exact sequence adjust a map whose composite factors
through a projective by lifting that factorization to the
middle term. At the preceding term use the pullback along the
projective cover, giving the rotated short exact sequence.
Thus for the row obtained by applying L first, exactness at
M follows by adjunction with F M and naturality of θ. The
other row is exact by the right triangle for Lf. The outside
vertical arrows are isomorphisms, so Hom(k,M) is invertible.
This proves the asserted preservation.

## 3. One further suspension

For H of the theorem use F=Ω_B^{t−1} H and L=L_{t−1}, which
exists since t−1≥d_A−1. Then L_t can be taken to be LΣ_B.
Applying Σ_B to a right triangle gives a right triangle whose
third term is Σ_B W. This module has vanishing first Ext to
projectives. Indeed in the short exact sequence

    0 → im e_W → P_W' → Σ_B W → 0

defined by a left approximation e_W, every map from im e_W
to a projective extends over P_W' since its composite with
W→im e_W factors through e_W. Consequently Section 2 applies
after this suspension. It shows that L_t preserves all right
triangles.

The comparison is precisely the one from the adjunction for
Ω_B^t H. For two composable loop comparisons the isomorphism
of the left adjoints is obtained by composing the two individual
isomorphisms in the reverse order. This follows by applying
the defining Hom adjunctions successively. In particular the
mate of the sign −1 for Ω_B is −1 for Σ_B. Transpose now gives
the required left triangle property of K_t, using the inverse
of the reversed comparison to write K_t Ω≅Ω K_t.

Finally if (1) holds, Ω_B^t H and Ω_A^u G compose in the two
orders to the powers Ω^{l+t+u}. These identifications commute
with the loop comparisons by naturality and the signs on powers.
Taking left adjoints in reverse order gives the corresponding
equations with Σ^{l+t+u}, and transposing gives the asserted
equations for the K's. In each step compatibility follows
by applying the same adjunctions to the commutative square or
transposing it. On stabilization the functors give triangle
functors, since they commute with Ω, preserve left triangles,
and every triangle can be represented by such a triangle with
a common shift, by lifting an arrow on tails and taking a short
exact sequence using a projective cover. The equations imply
equivalence after shifting one functor. This completes the
proof.

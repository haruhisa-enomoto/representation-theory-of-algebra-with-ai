# Socle quotients and their centers under the inverse tilt

Date: 2026-12-16T17:15:45+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Keep the classical tilting set-up and notation of
[the two-sided socle](2026-12-16-171203-the-two-sided-socle-in-chambers-approaching-a-strict-cut.md). In particular Γ=End_B M,
Hom_B(M,B)=0, and T_i, U_j[1] denote simple objects of the
tilting heart. Write S_i for the corresponding right Γ-simples.
Use I for the two-sided socle of Γ and J=rad Γ.

## Many central elements

For any ideal I'⊆I put m_ji=dim e_j I' e_i for i∈+, j∈−.
Then

    dim Z(Γ/I') ≥ dim Z(B) − dim HH¹(B)
                        + Σ m_ji hom_B(U_j,T_i).                   (1)

In particular in **every** lower sequence at the minimum model,

    dim Z(Γ/I) → ∞,

and at each sufficiently late chamber one can use just the socle
part supported on a single pair. With Z(B)=k the radical of each
of these centers is square-zero. The socle quotient of a tilting
algebra here need not have bounded center even though Γ has fixed
center.

Indeed I⊆J is off the diagonal by the socle formula. Split off the
primitive idempotents E=⊕ k e_i. Since I' is killed by J on both
sides, all E-bilinear maps J/J²→I' give derivations zero on E.
Their dimension is the sum in (1), since

    dim e_j(J/J²)e_i = ext¹_Γ(S_j,S_i) = hom_B(U_j,T_i)

for the indicated signs, using right modules and the tilted heart.
Every inner derivation of this form comes from an element central
modulo I'. These inner derivations inject into Z(Γ/I') modulo
the image of Z(Γ), by taking the class of the implementing element.
Indeed it commutes with E, so is diagonal, and I' has zero diagonal.
The center of Γ itself maps injectively for the same reason.

For the constants, M is faithfully balanced and self-orthogonal
also as a left Γ-module by classical tilting duality. Thus
Z(Γ)=Z(B), and HH¹(Γ) embeds in HH¹(B). Explicitly the deformation
of the Γ-action on M by a derivation δ splits by self-orthogonality,
so δ is [w,−] on Γ for some w∈Endₖ M. Then [w,−] restricts to a
derivation on B by the double centralizer and the commutator
identity. Its class does not depend on w and is zero only when
w∈B+Γ. This gives the bound in (1).

Since I is nonzero with supports only from + to −, some arrow has
these signs. In fact factor any nonzero socle component by radical
paths and take a step from + to − on a nonzero path. Apply (2)
of the socle note at this arrow to obtain divergence. For the
square-zero assertion, a central radical class has a diagonal
lift z∈J. Then [z,Γ]⊆I', and the product of any two such lifts
lies in Z(Γ)∩J=0. In the minimum model B has center k, for
instance by the faithful long bricks.

## Transporting the quotient

The same socle inputs give an enlargement of B. Namely Γ/I'
is derived equivalent, with opposite convention as below, to
a finite-dimensional algebra W having a unital inclusion B⊆W and

    W/B ≅ K := ⊕ (T_i⊗ₖD U_j)^{m_ji}                            (2)

as B-bimodules. In the extension class of B⊂W the components
at each pair are independent in Ext¹ over Bᵉ. With I'=I
they give a basis at each pair. Here W is not asserted to embed
into the simple epimorphic target.

For details let X=RHom_B(M,B), a complex with commuting right
actions of Γ and B. The tilting equivalence RHom_B(M,−) sends
B to X, a perfect tilting complex of right Γ-modules. Its inverse
is −⊗ᴸ_Γ M. Recall that for the inverse images L_l of the simples,
namely T_i and U_j[1], one has

    S_l ⊗ᴸ_Γ M = L_l,             X⊗ᴸ_Γ D S_l = D L_l.

For the second identity use D S_l≅D L_l⊗ᴸ_B M by finite
projective duality and X⊗ᴸ_Γ M=B. The corresponding equivalence
on bimodules is

    N ↦ X⊗ᴸ_Γ N⊗ᴸ_Γ M.

Indeed the inverse uses M on the left and X on the right by
the tilting evaluation identities, including M⊗ᴸ_B X≅Γ.
It takes Γ to B and the socle summands D S_j⊗ₖS_i to
T_i⊗ₖD U_j[−1]. This proves the independence and basis statements
under the equivalence, since the maps of these simple bimodules
into Γ have image in I.

Consequently the image of Γ/I' is concentrated in degree zero,
an extension of K by B. On the other hand with

    Q=X⊗ᴸ_Γ(Γ/I')

the same image identifies with RHom_{Γ/I'}(Q,Q) on underlying
complexes by adjunction and duality of the perfect right Γ-complex X.
In detail RHom_Γ(X,Γ) identifies with M by the equivalence, so
RHom_Γ(X,Q)≅Q⊗ᴸ_Γ M. The two B-actions are induced from the right
B-actions by source and target, in that order. Thus Q has no
nonzero shifted self-Hom and generates the perfect category by
extension of scalars. This proves the assertion with

    W = End_{D(Γ/I')}(Q)ᵒᵖ,

using left W-modules and right Γ/I'-modules. The inclusion of B
is the induced map on endomorphisms with these conventions, so
the extension above is precisely (2).

## The centralizer and its boundary

In fact Z(W) is the centralizer of B in W. Every bimodule map
K→W is zero. Indeed Hom_{Bᵉ}(K,B)=0 by Hom_B(T_i,B)=0, and
the boundary on End_{Bᵉ}(K) is injective by the independence in
(2) and the semibrick property on each sign. For any element
commuting with B its inner derivation on W would factor over this
zero space. Applying Hom_{Bᵉ}(B,−) now gives an exact sequence

    0 → Z(B) → Z(W) → ⊕ Hom_B(U_j,T_i)^{m_ji} → HH¹(B).

Also every T_i extends uniquely to W by induction and each U_j
by coinduction. Indeed both Hom_B(T_i,U_j) and Ext¹_B(T_i,U_j)
vanish by the heart simple conditions. Tensor (2) with T_i on
the right, or with D U_j on the left. The terms for K vanish
in degrees zero and one, proving that the relevant units are
isomorphisms.

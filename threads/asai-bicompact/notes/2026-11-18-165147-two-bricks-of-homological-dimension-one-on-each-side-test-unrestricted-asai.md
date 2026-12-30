# Two bricks of homological dimension at most one on each side test unrestricted Asai

Date: 2026-11-18T16:51:47+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** Over each field k, unrestricted Asai is equivalent to its assertion for bicompact pairs (T(M),F(N)) over k-algebras of global dimension at most two and radical fifth power zero satisfying the following conditions. Each of M and N is the sum of two bricks with endomorphism ring k. In each pair one cross-Hom is k and the reverse cross-Hom is zero. Both summands of M have projective dimension at most one, and both summands of N have injective dimension at most one. On each side one summand has no positive-degree self-extension. These are hypotheses on generators of the two classes. The [dimension-one criterion for canonical labels](../CLAIMS.md#45-one-sided-dimension-one-labels-and-quadratic-relation-tests-imply-functorial-finiteness) concerns the simple objects of their wide boundaries.

## A torsion generator consisting of two bricks

Start with a putative failure over k. Use the [faithful projective-coefficient test](2026-11-18-164934-every-faithful-two-dimensional-mark-generates-a-cyclic-coefficient-in-a-failure.md#encoding-every-pair-by-the-projective-coefficient) with old algebra L, e+f=1, j∈e(rad L)f and W=eL. The algebra L has radical cube zero and global dimension at most two. The incoming module on the one-point coextension B has projective presentation

    0 → Pₒ² → (L,eL,id) → M₀ → 0,

where Pₒ is the simple projective at the scalar sink, and the two copies map to e and j in eL. Its endomorphism ring is the opposite of the triangular algebra spanned by e,f,j in the marking stabilizer. Consequently it is a sum of two k-bricks with precisely the stated cross-Hom spaces. Denote the two summands by

    Mₑ=(L e, eLe/k e),                  M_f=(L f, eLf/k j),

with the natural quotient attachments. Each has projective dimension at most one. Moreover Ext¹_B(Mₑ,Mₑ)=0. Restriction to the kernel Pₒ of its projective cover maps Hom_B((L e,eLe,id),Mₑ)=eLe onto Hom_B(Pₒ,Mₑ)=eLe/k e by the quotient map. The same calculation with M_f in the target gives Ext¹_B(Mₑ,M_f)=0, using the surjection eLf→eLf/k j. Thus Mₑ also has zero first extension to the whole torsion class T(M₀): this vanishing is preserved by extensions and, since pd Mₑ≤1, by quotients.

The finite outgoing module N₀ of this test is the old target with identity sink attachment. The faithful arbitrary old witness with identity attachment is faithful on B as well. The two Hom tests still have a nonzero arbitrary witness and no nonzero finite one. In particular neither finite generator vanishes.

Write R=rad L. The radical of B has old block R, scalar block zero, and mixed block eL. Its fourth power is zero. The old induction X↦(X,eX,id) is exact and preserves projectives. For a B-module (X,V,p) the componentwise surjection from (X,eX,id)⊕(0,V) has kernel (0,eX), a sum of sink projectives. Consequently gl.dim B≤max(gl.dim L,1)≤2.

## Encoding the torsion-free generator by two bricks

Take a minimal injective copresentation of N₀ over B written 0→N₀→νPᵤ→νPᵥ with finite projectives and νP=Dₖ Hom_B(P,B). Use the Morita generator Pᵤ⊕(Pᵥ⊕B), and denote the new old algebra by D. Use M′,N′ for the transported modules. Write 1=u+v for the two complementary idempotents, so v is full. The old copresentation gives h∈u(rad D)v with N′=Dₖ(uD/hD). As in the [two radical actions](2026-11-18-164934-every-faithful-two-dimensional-mark-generates-a-cyclic-coefficient-in-a-failure.md#one-injective-action-and-one-surjective-action), right multiplication by h is injective on D u: an arbitrary faithful witness surjects onto the finite injective cogenerator DₖD from a finite power, and h acts surjectively on its v-space onto its u-space. In particular h is nonzero, since N′ is nonzero. The algebra D still has global dimension at most two and radical fourth power zero.

Adjoin a scalar source to D with mixed left module Dv, and call the resulting algebra E. Its modules are (U,X,α:U→vX). Put M=(vM′,M′,id). On the opposite algebra construct the projective quotient exactly as in the first step, with old idempotent v, mixed projective vDᵒᵖ and marks v,hᵒᵖ. Let N be its k-dual, a finite E-module. The regular injectivity just proved and h∈rad D give the same faithful triangular stabilizer on the opposite algebra. Dualizing the two projective presentations in the first step shows that N consists of two k-bricks of injective dimension at most one with the stated cross-Hom and with one summand having zero positive-degree self-extensions.

For clarity, an arbitrary E-module (U,X,α) has zero Hom into N precisely when

    α:U→vX is surjective,               h:vX→uX is surjective.

Indeed Hom into the finite dual is the algebraic k-dual of the tensor with its defining right projective quotient. Tensoring the right presentation gives the cokernel of U²→X, (r,s)↦α(r)+hα(s); the two images lie in the complementary vertex spaces vX and uX. This calculation requires no dual equivalence on infinite-dimensional modules.

For a common orthogonal, α is also injective. Otherwise any nonzero map vM′→ker α, which exists since v is full and M′≠0, gives a map out of M with zero old component. With α an isomorphism, maps from M identify exactly with old D-linear maps M′→X. Conversely an old common orthogonal gives the identity attachment (vX,X,id). Its outgoing vanishing is precisely Hom_D(X,N′)=0, by the same tensor calculation for uD/hD. Applying the latter calculation to M′ itself gives the cross-Hom Hom_E(M,N)=0. This proves equivalence of both finite and arbitrary witness tests, and hence transports the bicompact failure.

## Homological dimensions after adjoining the source

The identity-attachment functor X↦(vX,X,id) is fully faithful and exact. It is right adjoint to forgetting the source, since a map into an identity attachment is determined by its old map. The forgetful functor sends projectives to projectives: the old projectives restrict to themselves and the source projective restricts to Dv. Applying this adjunction to projective resolutions shows that the fully faithful functor preserves every Ext group between old objects in its image. Thus the two summands of M retain their brick endomorphisms, their cross-Hom spaces, and the self-extension vanishing of the distinguished summand.

For any (U,X,α), take an old projective epimorphism P→X. The sum of the source projective tensored with U and the old projective (0,P) surjects onto this module, with source map the identity. Its kernel is (0,K), where K is the kernel of the old epimorphism (Dv⊗U)⊕P→X. The middle old module is projective. If pd_D X≤1 then K is projective, and if pd_D X≤2 then pd_D K≤1. Old resolutions of K remain projective resolutions of (0,K). This proves pd_E M≤1 and gl.dim E≤2. One more scalar source on D contributes at most one further radical factor, so (rad E)⁵=0.

## Canonical implications

It suffices for the full conjecture to understand a bicompact pair with two brick generators on each side, of projective dimension at most one on the torsion side and injective dimension at most one on the torsion-free side, one exceptional on each side and a single nonzero direction of maps between the two generators there. The construction preserves finite and arbitrary witness existence separately over the specified field.

# Two regular cosyzygy summands with a Kronecker endomorphism ring

Date: 2026-12-04T13:53:05+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Over every field there is a 71-dimensional triangular algebra Λ with two primitive projectives whose second right cosyzygies Y₁,Y₂ have the following properties. Their stable endomorphism ring is the two-arrow Kronecker algebra E. Their first Ext bimodule M has two one-sided top cycles at distinct types, all higher self-Ext vanish, and no nonzero module filtered by the two cosyzygies is rigid. The actual action of the endomorphisms of these two projectives on their cosyzygies gives a Λ-bimodule Q with

    Q⊗_Λ Q = Tor₁^Λ(Q,Q) = 0,       Tor₂^Λ(Q,Q) ≅ Q ≠ 0.

Here the action of Λ uses its projection to the two-projective diagonal. The projective dimensions of both cosyzygies turn out to be infinite. This prevents Λ from having a finite left regular injective dimension and distinguishes the construction from the canonical dimension-two setting.

## The ordinary algebra and its two minimal coresolutions

Use the thirteen-dimensional algebra B₁₃ and its right module X=X₁⊕X₂ from the [two-brick construction](../../gorenstein-symmetry-proof/notes/2026-12-04-134554-two-stable-bricks-and-a-thirteen-dimensional-test-of-mixed-extensions.md). Thus End(X)=E and Ext¹(X,X)=V⊗_k DU, with U,V distinct thin left E-modules with arrow pairs (1,0) and (0,1). Take B=B₁₃⊗_k k(0→1) and Y=X⊗W for W the simple right projective at the sink 1. The module W is a noninjective brick. The tensor product of the projective resolutions shows again that End_B(Y)=E, Ext¹_B(Y,Y)=M=V⊗DU and that higher self-Ext vanish. No map between its summands factoring through a B-injective is nonzero. Indeed finite B-injectives are summands of sums of tensor products of finite injectives, Hom between external tensor products is the tensor of the two Hom spaces, and every composite W→I→W through an injective is zero.

Let σ exchange the two arrows of E and fix its idempotents. The algebra F=E⋉D(E_σ) is Frobenius of dimension eight since σ is an automorphism. Write π:F→E for projection. Regard Y as a left F-module via π commuting with its B-action. Form the upper triangular algebra

    Λ = [ B   DY    0 ]
        [ 0    F    F ]
        [ 0    0    F ].

The block between the two F-diagonals is the regular bimodule and its product with DY is zero. Thus dim Λ=39+8+8+8+8=71. Call the last two diagonal layers m and f. The right projectives in layer f are the summands of the regular right F, inflated to Λ. Write I_f=D(Λ e_f) and I_m=D(Λ e_m) for the sums of injectives at the two layers, with e_f,e_m the sums of their two primitive idempotents. As right modules their nonzero diagonal parts are (DF,DF) in layers m,f and (Y,DF) in layers B,m, respectively. The right regular F is isomorphic to DF since F is Frobenius. The entire f-part of I_f is essential: every nonzero m-component can be detected by multiplication by the identity of the off-diagonal regular bimodule. Similarly, the m-part of I_m is essential, since B-part vectors are separated by their duals in DY. Consequently splicing the two projections gives a minimal right injective coresolution segment

    0 → e_fΛ → I_f → I_m → Y → 0.

This calculation also determines the action. Write DF≅{}_ρF as an F-bimodule for a Nakayama automorphism ρ, with the untwisted regular action on the right. Precompose the left actions on both I_f and I_m by ρ⁻¹. Their f- and m-parts then identify with regular F on both overlap terms. The resulting induced left action on Y is through π∘ρ⁻¹. It is surjective onto E. In particular the two indecomposable summands of e_fΛ give, up to permutation, precisely Y₁ and Y₂. Their nonisomorphic isomorphism types follow from the Kronecker endomorphism algebra and the primitive images in E.

The projection Λ→B is homological: as a left Λ-module the inflated regular B is Λe_B, since no path enters the first layer. Thus derived Hom between inflated B-modules is unchanged. Injectives in the two added layers receive no map from Y, since Hom_Λ(Y,D(Λe))=D(Ye) and Ye_m=Ye_f=0. The old injectives are inflated B-injectives, so the stable endomorphism ring of Y is still E. Any iterated extension of the Y_i has zero fibres in the two added layers and is inflated. Over B the filtered modules have projective dimension at most one and zero Euler self-pairing by the calculation for B₁₃, so all nonzero ones retain nonzero self-Ext in Λ.

## The derived tensor over the action on these summands

The corner projection Λ→F at layer f is a homological epimorphism since its inflated regular right module is e_fΛ. The simultaneous automorphism twist ρ⁻¹ on both sides of Q does not change the tensor calculation except for the outer actions. It suffices to inflate V⊗DU along π. The calculation reduces to DU⊗ᴸ_F V with outer factors V and DU.

Let I=D(E_σ). In the two-sided bar complex for this tensor, split every middle F-factor as E⊕I. Products of two successive I-factors vanish, and the modules at the two ends are inflated. The summand with h copies of I computes

    (DU⊗ᴸ_E I⊗ᴸ_E ⋯ ⊗ᴸ_E I⊗ᴸ_E V)[h]

with h copies of I, since the intervening runs of E-factors are ordinary two-sided bar resolutions over k. The h=0 term is zero by orthogonality of the two distinct regular points. For a right thin regular Kronecker module R with arrow pair (1,0) or (0,1), the derived tensor with I exchanges these points and gives a cohomological suspension [1]. Indeed a minimal resolution is P₂→P₁ with differential the arrow that is zero on R. Under ordinary Nakayama it becomes the surjection I₂→I₁ with the same label and kernel the same thin module R at degree −1; the automorphism twist exchanges the two labels. It follows that the h=1 term is (D V⊗ᴸ_E V)[2]. Its degree −2 part in cohomology is k, the dual endomorphism space of V. All h≥2 terms have cohomology in degrees ≤−4, because each intervening Nakayama contributes a further [1]. This gives exactly the three asserted bimodule groups. It also explains why the tensor over E alone, which vanishes, misses the degree-two return in this model.

## The obstruction in projective dimension

For an inflated Y_i consider the natural map Y_i⊗ᴸ_B e_BΛ→Y_i. Its fibre is Y_i⊗ᴸ_B DY in layer m, inflated with zero f-part. This follows from the sequence of B–Λ-bimodules with kernel DY in layer m. The source is perfect since Y_i is B-perfect. If Y_i were Λ-perfect, the fibre would be Λ-perfect too. Restriction from Λ to the first two layers sends projectives to projectives, because only the last layer is deleted. For an object inflated from m alone, derived tensor over this two-layer algebra with its quotient F at m returns the original F-complex (the inflated regular right F is projective). Thus Y_i⊗ᴸ_B DY would be perfect as a right F-complex.

As a right F-module its Euler vector is that of D RHom_B(Y_i,Y). The degree-zero multiplicities are one column of E and the first Ext multiplicities are (1,1), so the two Euler vectors, in a common vertex order, are (0,−1) and (1,0). The Frobenius algebra F has Cartan matrix with every entry equal to two: its matrix is the sum of the Kronecker Cartan matrix and its transpose, since σ fixes the idempotents. Every F-perfect Euler vector is therefore an integral multiple of (2,2). Neither vector qualifies. Both cosyzygies have infinite projective dimension. A finite left regular injective dimension would give every right injective finite projective dimension and hence every finite right regular cosyzygy finite projective dimension, contradicting this calculation.

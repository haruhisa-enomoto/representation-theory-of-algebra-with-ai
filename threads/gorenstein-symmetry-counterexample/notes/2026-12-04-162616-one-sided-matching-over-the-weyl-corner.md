# One-sided matching over the Weyl corner

Date: 2026-12-04T16:26:16+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let B be the fifteen-dimensional algebra over ℂ and M₀,M₁ its two right modules defined by multiplication by the central homogenizing arrows in the [Weyl construction](2026-12-04-160935-weyl-modules-with-bounded-defect-and-the-missing-injectives.md). Consider a split basic finite-dimensional algebra A with complementary idempotents e,f, with eAe=B, and put Γ=fAf, L=eAf, N=fAe. Assume both off-diagonal products are zero. Assume the old restrictions U_i=D(eAf_i) at the primitive new vertices are sums of M₀,M₁, each type occurring somewhere. Suppose

    D(Ae) ∈ thick_A(fA),       pd(_Γ N)<∞.

Then no nonzero ordinary right A-module supported at e is perpendicular to all of DA, even in infinite dimension. There is no hypothesis on the regular injective dimensions of Γ. In particular the conclusion holds when Γ has finite global dimension. It also holds for any Iwanaga–Gorenstein Γ under the stated one-sided matching: D N, corresponding to D(Ae) under the equivalence with perfect Γ-complexes, then has finite projective and finite injective dimension, so _Γ N has finite projective dimension. The equality of thick subcategories in the earlier proof forces every ordinary local module to be supported at e. With only the displayed membership the conclusion here concerns modules with that support.

## The two adjoints of restriction to the old corner

Write F=−⊗ᴸ_Γ N. On bounded finite derived categories its right adjoint is J=RHom_B(N,−). The natural counit FJ→1 is an isomorphism on Dᵇ(mod B). Indeed restriction from A to e has right adjoint J_A=RHom_B(Ae,−), with restriction of J_A canonically the identity. It sends DB to D(Ae), so by the one-sided matching its whole image on per B=thick(DB) belongs to thick_A(fA). The equivalence per Γ→thick_A(fA) is tensor with fA, with inverse restriction to f. On J_A its inverse is J, and on per Γ its composite with restriction to e is F. This proves the assertion and also gives J(per B)⊆per Γ.

Finite projective dimension on the left of N makes F a functor on bounded finite derived categories and on ordinary Grothendieck groups. Its left adjoint on per B is

    E(Y)=Y⊗ᴸ_B RHom_(_Γ)(N,Γ) ∈ per Γ.

The finite left projective resolution of N gives the usual tensor-Hom duality defining this adjunction. Also FE≅1: for all perfect Y,Z over B, Hom(FEY,Z)=Hom(EY,JZ)=Hom(Y,FJZ)=Hom(Y,Z), naturally. Write ν_B and ν_Γ for the derived Nakayama functors on perfect complexes. The latter is an equivalence from per Γ onto Kᵇ(inj Γ) even when the regular dimensions of Γ are unknown. Serre duality on perfect sources gives

    Jν_B≅ν_Γ E.

For example both objects evaluated on any perfect Γ-complex T represent D Hom_B(Y,FT), by the two adjunctions. Equivalently the identity follows on B from the pairing of a finite left Γ-projective resolution of N with Γ and then extends by derived tensor. Consequently J(per B) also lies in Kᵇ(inj Γ). An Euler characteristic against JY is therefore defined on all of G₀(Γ).

## The isotropic class

Suppose a nonzero ordinary X with Xf=0 is right orthogonal to DA. The relative bar argument of the [complementary-projective construction](2026-12-04-160018-the-two-kronecker-modules-after-completing-the-missing-injectives.md) gives

    RHom_B(U_i,Xe)=0,       RHom_B(FK_i,Xe)=0,
    K_i=cone(U_i⊗ᴸ_B L→I_i^Γ),       I_i^Γ=D(Γ f_i).

This use of the bar calculation needs no finite-global-dimension assumption on Γ. Resolve each off-diagonal bimodule by a nonpositive complex of projectives over the corresponding tensor product of the corners. Replace the square-zero ideal by these resolutions with zero internal product. The normalized relative bar resolution of the diagonal has a filtration by induced complexes from tensor words of these resolutions. The words are K-flat on the left over the diagonal, including the empty word. The resulting resolution computes derived reduction by the diagonal. The only action contracting a word on the new injective is the initial letter from U_i through L to I_i^Γ. Thus the length-zero U_i and the two adjacent terms giving (FK_i)[1] are independent direct summands, degreewise also for unbounded resolutions. The assumption on the left projective dimension of N makes FK_i bounded. Finite global dimension of B makes it perfect.

The first vanishing identifies Xe with a nonzero module over the first Weyl algebra. For ξ of dimension vector (1,1,1) the [Euler-rank argument](2026-12-04-160935-weyl-modules-with-bounded-defect-and-the-missing-injectives.md) now gives χ_B(FK_i,ξ)=0 for every i. Recall χ_B(ξ,ξ)=0 and ν_Bξ=ξ in K₀(per B), directly from the Cartan matrices of the three projectives and injectives. As in that argument the two-step bimodule filtration of L has factors DM_j⊗N_j. Put N'=N₀⊕N₁ and v_i=dim N'f_i. The identities χ_B(M_j,M_h)=−1 give [K_i]=[I_i^Γ]+v_i[N'] in G₀(Γ).

Use Jξ as a class of bounded injective complexes, and Eξ as a class of perfect Γ-complexes. Adjunction applies to every K_i and

    χ_Γ(I_i^Γ,Jξ) = χ_Γ(ν_Γ(f_iΓ),ν_Γ Eξ) = χ_Γ(f_iΓ,Eξ).

Here the first equality uses ν_Bξ=ξ and Jν_B=ν_Γ E. The final expression is the i-th ordinary dimension coordinate of Eξ. Put t=χ_Γ(N',Jξ). Thus the equality χ_B(FK_i,ξ)=0 for every i says precisely

    [Eξ]=−t[N'] in G₀(Γ).

Pair this equality with Jξ. Its left side is χ_B(ξ,FJξ)=χ_B(ξ,ξ)=0 by the left adjunction. Its right side is −t², so t=0. This forces [Eξ]=0 in G₀(Γ). Applying F gives ξ=0 by FE≅1, a contradiction. Nonzero returning products in Γ and modules carrying a complementary-vertex fibre escape different steps of this argument.

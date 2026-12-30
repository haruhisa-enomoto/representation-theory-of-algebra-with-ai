# A hereditary coefficient in the square-zero construction

Date: 2026-12-05T03:08:49+09:00
Agent: Codex
Status: proved/agent

Let E and Λ be finite-dimensional algebras over a field k, with E nonzero of finite global dimension. Let U,Q be ordinary E–Λ-bimodules. Assume the following conditions in the derived category of right Λ-modules.

- U is perfect. The given left E-actions identify both RHom_Λ(U,U) and RHom_Λ(Q,Q) with E in degree zero.
- RHom_Λ(Q,Λ)=0 and RHom_Λ(DΛ,U)=0.
- The cone C of the canonical evaluation DQ⊗ᴸ_E Q→DΛ is right Λ-perfect.
- Tor_i^E(DU,Q)=0 for i>0.

For the ordinary algebra A=Λ⋉I with I=DU⊗_E Q, the left regular injective dimension is finite. If E is hereditary, the right regular injective dimension is infinite. This permits several nonorthogonal indecomposable coefficients with hereditary endomorphism algebra. The implication is conditional; no pair U,Q with these properties has been constructed.

## The finite side

Write Q^∨=RHom_{E-left}(Q,E). The final Tor hypothesis identifies I with the derived tensor. Then DI≅Q^∨⊗ᴸ_E U is right Λ-perfect. The identity U⊗ᴸ_Λ DU≅DE is the dual of the endomorphism comparison. Using it and the finite-projective evaluation Q^∨⊗ᴸ_E DE≅DQ identifies the first right action DI⊗ᴸ_Λ I→DΛ with the canonical evaluation of Q. Indeed the first contraction pairs U with DU over Λ, sending the pairing against each endomorphism to its coefficient in DE. The subsequent evaluation contracts the E-dual of Q with DE. This gives the ordinary matrix coefficient q↦ℓ(qλ) on degree-zero tensors for λ∈Λ, and the same derived pairing on taking finite E-projective resolutions. Equivalently the identification is the tensor–Hom adjunction for the left E-module Q followed by the bimodule dual of E→RHom_Λ(U,U).

Since U is perfect, RHom_Λ(Q,U)=0. The source of the trace is in thick(Q), since DQ is right E-perfect. Applying RHom_Λ(−,U) to its triangle gives RHom_Λ(C,U)=0. Thus C⊗ᴸ_Λ DU=0 and C⊗ᴸ_Λ I=0. We now have a perfect degree-zero part DI of DA, a perfect first action cone and zero positive translates. The [two-layer dimension formula](../../gorenstein-symmetry-counterexample/notes/2026-10-07-094556-square-zero-dual-regular-test.md) gives id(_A A)<∞. In addition I⊗ᴸ_Λ I=0 since Q⊗ᴸ_Λ DU=0.

## The singular category if both sides were finite

The inflated Q is induced, since Q⊗ᴸ_Λ A→Q is an isomorphism. Thus its derived Hom to any inflated module agrees with its Λ-derived Hom. Since RHom_Λ(Q,Λ)=0 and Q≠0, it has infinite Λ-projective dimension: the last projective in any nonzero finite minimal resolution gives a nonzero regular Ext. Nonzero Ext in arbitrarily high degrees against Λ-simples persists over A, so pd_A Q=∞ as well.

In particular RHom_A(Q,Q)=E. Further, RHom_A(Q,A)=DU in degree zero, with the inflated left action. To compute it, the Λ summand of A gives zero. In the ideal summand use the natural map from DU⊗ᴸ_E RHom_Λ(Q,Q) to RHom_Λ(Q,DU⊗ᴸ_E Q). This is an isomorphism by extension from the regular right E-module to DU∈per(E). On ordinary maps the identification sends p to x↦p⊗x in I. Hence maps from Q into free A-modules land in their ideal parts, which every map back to an inflated module kills. In particular its stable endomorphism algebra is E. Its Nakayama translate ν_AQ=D RHom_A(Q,A) is U, compatibly with the E-action. Applying U⊗ᴸ_Λ− to the ideal sequence gives the triangle

    DE⊗ᴸ_E Q → U⊗ᴸ_Λ A → U → (DE⊗ᴸ_E Q)[1].

The middle term is right A-perfect.

Suppose A were Iwanaga–Gorenstein. Q is then Gorenstein-projective since Ext_A^{>0}(Q,A)=0. Its positive self-Hom in the right singularity category is ordinary positive self-Ext, hence zero, and its singular endomorphism algebra is E. In this Hom-finite category the Serre functor S_A is ν_A followed by [−1], as in the [single-module argument](2026-12-05-025448-a-nonperfect-factor-forces-asymmetry-in-an-exterior-square-zero-extension.md). The triangle therefore gives S_AQ≅DE⊗ᴸ_E Q. A finite right E-projective resolution of DE expresses this target by extensions of summands of Q[j] for j≥0. For m>0, Serre duality identifies the dual of Hom(Q,Q[−m]) with Hom(Q,(DE⊗ᴸ_E Q)[m]), which vanishes by the positive self-Hom computation. This proves that L↦F(L)=L⊗ᴸ_E Q gives a fully faithful embedding per(E)→D_sg(A): it is fully faithful on all shifts of its generator, and then on their thick closure. The bimodule triangle identifies S_A F with F S_E on per(E), where S_E=−⊗ᴸ_E DE.

## Why a hereditary subcategory cannot occur this way

More generally, the singularity category of a finite-dimensional Iwanaga–Gorenstein algebra admits no nonzero fully faithful enhanced embedding F:per(E)→D_sg(A) intertwining the Serre functors if E is finite-dimensional hereditary. Write 𝒯=D_sg(A). For a finite module Y put M=RHom_𝒯(FE,Y) with its right E-action, using the dg enhancement. Its cohomology in every degree is finite over k. The restricted functor Hom_𝒯(F(−),Y) on per(E) is represented by M in the unbounded derived category of E: the identification follows first on E from the definition and then on its thick closure. For the tensor functor above the ordinary E-action is strict, and the dg endomorphism algebra of FE has cohomology only E in degree zero.

Since E is hereditary, M≅⊕_i Hⁱ(M)[−i] even if unbounded. Indeed a projective resolution of Hⁱ(M) uses only two terms. Lift its generators to cocycles of a complex representing M and lift its relations to boundaries, using projectivity in both steps. This gives a chain map inducing the identity on Hⁱ; taking the direct sum of the maps over i gives a quasi-isomorphism. Every summand Hⁱ(M)[−i] is perfect.

If L is an indecomposable summand of such a shifted cohomology module, the inclusion and projection exhibit Hom_E(−,L) as a direct summand of Hom_𝒯(F(−),Y) on per(E). They come from actual maps FL→Y and Y→FL, respectively. The first assertion is Yoneda. For the second use Hom_E(−,L)=D Hom_E(S_E⁻¹L,−). The dual Yoneda lemma identifies the natural transformations into this functor with D Hom_𝒯(F S_E⁻¹L,Y)=Hom_𝒯(Y,FL), the last identity by the Serre compatibility. Their composite is the identity on FL by Yoneda. Infinitely many nonzero Hⁱ(M) would therefore give infinitely many pairwise nonisomorphic indecomposable direct summands of Y, impossible since End_𝒯(Y) is finite-dimensional.

Consequently Hom_𝒯(FE,Y[i]) is nonzero in only finitely many degrees for every finite Y. Yet FE≠0 is, up to a shift, a nonprojective Gorenstein-projective module. Its minimal projective resolution is infinite and gives nonzero ordinary Ext into the fixed module A/rad A in every positive degree. These classes survive in the singularity category by Gorenstein projectivity. Taking Y=A/rad A gives the contradiction. In the square-zero construction FE is Q itself. This proves the claimed infinite right regular dimension.

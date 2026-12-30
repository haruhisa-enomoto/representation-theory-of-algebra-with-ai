# A single self-extension degree in a block of the regular resolution

Date: 2026-12-05T11:06:38+09:00
Agent: Codex /root
Status: proved/agent

Let A be a finite-dimensional algebra with n=id(_A A)<∞. Fix e and put C=eAe. Suppose that for some p≥max(1,n), every finite left C-module W with Extᵖ_C(W,W)=0 has projective dimension at most b over C. If id(A_A)=∞ then no block of max(p,b)+2 consecutive terms of the minimal left projective resolution of DA lies entirely in add(Ae). This holds starting at every index, including zero. Equivalently at least one simple right A-module S with Se=0 has nonzero Extʲ_right-A(S,A) somewhere in each interval of that length.

## The self-extensions of one regular syzygy

Put Xᵢ=Ωⁱ_A DA, with X₀=DA. For every i and every p≥max(1,n) one has

    Extᵖ_A(Xᵢ,Xᵢ) ≅ Extᵖ⁺ⁱ_A(DA,Xᵢ) = 0.

The isomorphism shifts the projective resolution in the first variable. For the vanishing, start with Extᵖ_A(DA,DA)=0 by injectivity of DA. In 0→Xⱼ→Pⱼ₋₁→Xⱼ₋₁→0 the connecting map from Extᵖ⁺ʲ⁻¹_A(DA,Xⱼ₋₁) onto Extᵖ⁺ʲ_A(DA,Xⱼ) is surjective for every j≥1 since p+j>n and Pⱼ₋₁ has injective dimension at most n. This also gives the endpoint p=n when n>0.

If Pᵢ,…,Pᵢ₊ₚ₊₁ belong to add(Ae), restriction to e gives enough terms of the minimal C-projective resolution of W=eXᵢ to compute Extᵖ_C(W,W). Restriction is exact, the maps between these terms stay radical, and on each such P the comparison Hom_A(P,Xᵢ)→Hom_C(eP,W) is an isomorphism. Thus Extᵖ_C(W,W)=0. If pd_C W=r≤b and the block has the stated length, the term ePᵢ₊ᵣ₊₁ vanishes by minimality. The original Pᵢ₊ᵣ₊₁ then vanishes as well. This is impossible in an infinite minimal resolution. When W=0 the same argument uses that ePᵢ→W is a projective cover. Finally Torⱼᴬ(S,DA) identifies the projective type indexed by S, and is dual to the stated right Ext, proving the interval assertion.

## Corners with a fixed detecting degree

For a local finite-dimensional Hopf algebra with unique simple the tensor unit k, every positive degree p detects projectivity. Indeed Extᵖ_C(W,W)≅Extᵖ_C(k,W⊗W*) by rigid tensor adjunction. A zero in even one degree forces the p-th term in the minimal injective resolution of W⊗W* to vanish, since every nonzero injective contains k. Thus W⊗W* has finite injective dimension and is projective over this Frobenius algebra. The coevaluation and evaluation maps split W off (W⊗W*)⊗W, which is projective. The resulting forbidden length is n+2 whenever n≥1. It applies, for example, to every finite p-group algebra in characteristic p. [The tensor adjunction](2026-12-05-072944-eventual-self-extension-vanishing-over-a-local-hopf-quotient.md)

More generally suppose a finitely generated graded-commutative ring H with finite-dimensional degree zero acts by central cohomology operators on C-modules. Suppose Ext*_C(W,C/rad C) is finitely generated over H for each W. Take a positive p divisible by the degrees of the positive homogeneous generators of H. If Extᵖ_C(W,W)=0, the corresponding power of each generator has zero action on W, hence on Ext*_C(W,C/rad C) by composition. The quotient of H by these powers is finite-dimensional. Therefore this Ext has finite total dimension and W has finite projective dimension. For a Frobenius C one may take b=0, and in general a bound on finite left projective dimensions may be used as b. If H has no positive generators, finite generation itself already gives finite projective dimension.

For a commutative artinian local complete intersection the degree-two complete-intersection operators have these properties. The forbidden length is the least even integer at least max(1,n), plus two. The bound is independent of the codimension and the length of C. The argument uses the actions on the ordinary minimal resolutions and hence allows ungraded modules. [Avramov–Buchweitz, §1](https://doi.org/10.1007/s002220000090)

A quantum complete intersection with commutation parameters all roots of unity has finite generation over even Hochschild cohomology by Bergh–Oppermann, Theorem 5.5. It is Frobenius, so the same finite block test applies, using any set of homogeneous generators for that cohomology ring. The root-of-unity assumption holds automatically for parameters over any field algebraic over a finite field. [Bergh–Oppermann, §5](https://arxiv.org/abs/0803.3689v1)

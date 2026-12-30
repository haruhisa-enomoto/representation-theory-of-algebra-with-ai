# A reflected dual-numbers vertex and a 16-dimensional projective ideal

Date: 2026-12-05T13:52:00+09:00
Agent: asymmetry sprint agent (constructing argument)
Status: proved/agent. Independent audit and owner check are outstanding.

Starting with the [736-dimensional algebra and its eight projectives](2026-12-05-133200-a-two-vertex-tilt-giving-a-736-dimensional-arc-algebra.md), one more tilt and a bimodule-projective quotient give an ARC counterexample of dimension 720 over ℚ. Its H-vertex names below refer to that ordering. Write D=ℚ[z]/z². The local algebra of vertex 3 is D and that of vertex 5 is R⊗D, where R=ℚ⟨x,y⟩/(x²,y²,yx−2xy).

For the assertion about vertex 5, write L₅=[P₅→A₅] for its cone over the 808 algebra. Every endomorphism of the P₅ term lifts to L₅ by the left approximation property. Restriction to that term defines an algebra surjection End(L₅)→End(P₅), since no retained projective maps to P₅, so this component is unchanged by homotopy. The two algebras both have dimension 8 by the Cartan calculation. This identifies them.

## Reversing vertex 3

Write P′ᵢ for the projectives over the 736 algebra. There are no maps from P′₃ to the other projectives. Each Hom(P′ᵢ,P′₃) is free as a right D-module. For the retained old projectives its right D-module is an ordinary E entry or an entry of the two branches of W in column pp. That column has zero extra kernel because Tpp=0. For the two cones L₄,L₅ the Hom is the kernel of Hom(Aᵢ,P₃)→Hom(Pᵢ,P₃). This map is surjective by the approximation property and both its source and target are free over D by the same description of column pp. Its kernel is again free.

Choose a right D-basis for Hom(P′ᵢ,P′₃) and replace each P′ᵢ with i≠3 by the cone of the map to copies of P′₃ defined by that basis. Keep P′₃. The result is a tilting complex. Indeed the basis makes Hom from each new cone to P′₃ vanish in every degree. Hom from P′₃ to a cone is concentrated in degree zero and is the right D-dual of Hom(P′ᵢ,P′₃). Between two cones the Hom triangles identify all degrees with the corresponding Hom between the two original projectives. The triangles generate every projective. The new algebra A has dimension 736, and its Cartan replaces the old third column away from the diagonal by its transpose in the third row, using zero-based numbering. In A the left projective Ae₃ is D and the right projective e₅A has dimension 8 and is the local algebra R⊗D. The 48-dimensional corner e₃Ae₅ is the right D-dual of U=Hom(L₅,P₃) before the reversal.

## A free summand in that corner

In the 808 algebra put i=ep in the Q₃ block. The first-block part of the minimal approximation for P₅ is a minimal right E-projective cover of the row Wᵢ=eᵢW, written as the corresponding map of projective objects. Its top is 4S_ee⊕4S_ep. The other target of the approximation is P₇². There are no maps between P₇ and the first-block cover summands P₀,P₁ in either direction. In one direction this is triangularity. In the other it follows because the pp row of W has zero ee and ep entries. Thus every endomorphism of L₅ preserves these two parts of its degree-zero term. The elements in U supported on the first-block cover identify the right syzygy Ω_E(Wᵢ)e_pp. This inclusion is equivariant for End(L₅)=R⊗D on the left and for D on the right.

There is a canonical identification as such a bimodule

    Ω_E(Wᵢ)e_pp ≅ Hom_B((G′⊗D)eᵢ,Bp⊗D).

To check it, set Fᵢ=Hom_B((G′⊗D)eᵢ,T⊗D). The quotient Wᵢ/Fᵢ is right E-projective. The surjection Hom_B((G′⊗D)eᵢ,E)→Fᵢ induced by B→T is a minimal right E-projective cover. Its domain is a sum of e_sE for s=ee,ep and its kernel Hom_B((G′⊗D)eᵢ,Bp⊗D) is supported only at pp in the right radical. The exact sequence of the W row splits as right modules. Its minimal cover therefore has the same kernel. This identification is equivariant even without an equivariant splitting of Wᵢ→Wᵢ/Fᵢ. Lift the inclusion of Fᵢ to the two covers. A lift is unique since the domain is generated at ee,ep and the target kernel is supported at pp. For the same reason each row endomorphism has a unique lift to its cover. Consequently the identification of the two kernels commutes with the action of End(L₅).

The last displayed bimodule is D*⊗V⊗D, where V=Hom_B(G′e_ep,Bp) has the left R action by precomposition on G′. The two outer factors carry the source and target dual-numbers actions. We show that V contains a free R summand. In the relative complex defining G, use its three generators in L₂ modulo the image of L₃,

    u=[v₀⊗w₂],    v=[v₁⊗w₁],    w=[v₂⊗w₀].

The first factors are the U-generators of the relative resolution and the second factors its W-generators. They identify G′e_ep on the left with (Be_ee)² ⊕ Be_ep. The companion finite certificate applies d₂ to their 44 left multiples by the ordinary path bases in the three corresponding projectives. Its image has rank 44, which is the dimension of the complete ep column. The two right columns G and G′ at ep agree.

In G′e_ep one has

    v (xy⊗p) = −2(xy⊗e)v − 2(x⊗m)w.

Indeed v₁x=2xv₁ and ∂v₂=yv₁+v₁y. The total boundary of v₂⊗w₁ is zero in the quotient. Its term v₂⊗∂w₁ uses ∂w₁=mw₀−v₀m, and v₂⊗v₀m vanishes in the collapsed first factor of positive degree. This gives the formula, which the finite certificate also checks directly after applying d₂.

Define θ:G′e_ep→Bp to send w to m⊗p and u,v to zero. This is B-linear by the projective decomposition. Evaluated at v the map (xy)θ takes the nonzero value −2xm⊗m. Every nonzero left ideal in the local Frobenius algebra R contains its one-dimensional socle ℚxy. Hence Rθ is the regular left R-module, and the inclusion splits by selfinjectivity of R. Since D*≅D as a D-bimodule, U contains a free 16-dimensional module for the local Frobenius algebra (R⊗D)⊗Dᵒᵖ. It splits off U by selfinjectivity of this tensor of Frobenius algebras. Taking the right D-dual gives a free 16-dimensional D-(R⊗D) bimodule summand in e₃Ae₅. For the freeness of this dual one may use D≅D* and the Frobenius identification of the k-dual of the left regular R⊗D with its right regular module.

Choose any such summand I. Because Ae₃=D and e₅A=R⊗D, the subspace is automatically a two-sided ideal and

    I ≅ Ae₃ ⊗_ℚ e₅A

as an A-bimodule. Its square is zero. The ordinary algebra A/I has dimension 720.

## The ARC witness in the quotient

Restriction and derived extension of scalars across A→A/I preserve bounded finite complexes on both sides, and preserve perfects in the relevant directions. Indeed I is projective as a left and as a right A-module, so A/I has projective dimension at most one on either side. If Y is a bounded finite A-complex, the unit Y→Res((A/I)⊗ᴸ_A Y) has a perfect cone. It is the shift of I⊗ᴸ_A Y=Ae₃⊗_ℚe₅Y. Since the bounded adjunction descends to the singularity categories, derived extension is fully faithful there. It carries the nonperfect marked object, with its vanishing positive singular self-Hom, to one with the same properties. Its ordinary Hom to the quotient regular algebra in high degrees is the original Hom to Res(A/I), which is perfect over A and hence eventually zero. A high syzygy gives the required finite nonprojective quotient module and vanishing of all its positive Ext groups against itself and the regular algebra.

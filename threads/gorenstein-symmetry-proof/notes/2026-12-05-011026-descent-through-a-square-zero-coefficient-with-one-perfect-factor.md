# Descent through a square-zero coefficient with one perfect factor

Date: 2026-12-05T01:10:26+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0. Write a finite generator up to additive equivalence as B⊕N, where N has no projective summand. Denote its top by T, its radical by W and its radical action by α:V⊗ₖT→W. Let K=ker α, and let H=End⁰_B(N)ᵒᵖ in the grading by top and radical. Both T and K are right H-modules. If pd(K_H) or id(T_H) is finite, any failure of Gorenstein symmetry for A=End_B(B⊕N)ᵒᵖ implies a failure in the same orientation for H. Finiteness of each little finitistic dimension of H also implies finiteness on that side for A. We may take N and V nonzero, since the omitted cases are local commutative or semisimple.

## Detecting the missing factor

Let Λ be a finite-dimensional algebra with eΛe=k, U=eΛ and P=DU. Let Q be any nonzero finite right Λ-module. Set J=P⊗ₖ Q and A′=Λ⋉J. Suppose at least one of the modules P on the left and Q on the right is perfect. Finiteness of either regular injective dimension of A′ implies finiteness on that side over Λ. If Λ has two finite regular dimensions then the two for A′ are finite together or infinite together, by the [two regular comparison maps](2026-12-05-004647-the-degree-zero-endomorphisms-and-regular-dimensions-of-two-layer-generators.md). These two assertions give descent of asymmetry.

Use the first evaluation cones K_r and K_l for DA′ as in the linked proof. Put E=Q⊗ᴸ_Λ P and F=Q⊗ᴸ_Λ DQ. The evaluations are

    DQ⊗ₖ Q→DΛ,                   P⊗ₖ F⊗ₖ U→DΛ.

Finite id on the left over A′ implies that K_r and K_r⊗ᴸ_Λ J are right-perfect. If Q is right-perfect, the evaluation triangle makes DΛ right-perfect, as required. Suppose instead that P is left-perfect. When K_r⊗ᴸ P≠0 the first translate is a nonzero field complex tensored with Q. Some shift of Q is a direct summand, giving the first case. When K_r⊗ᴸ P=0 the evaluation gives an isomorphism of left Λ-complexes

    DΛ⊗ᴸ_Λ P ≅ DQ⊗ₖ E.

The left side is a nonzero bounded complex of injectives. Indeed the Nakayama functor DΛ⊗ᴸ_Λ− identifies bounded complexes of finite projectives with bounded complexes of finite injectives. A shift of DQ splits off the right side. Thus DQ has finite injective dimension on the left, and Q is again right-perfect.

Finite id on the right over A′ makes DJ, K_l and J⊗ᴸ K_l left-perfect. The first term makes DQ left-perfect, so F is bounded. If P is left-perfect, the left evaluation triangle gives left perfection of DΛ. If Q is right-perfect, consider Q⊗ᴸ K_l. When it is nonzero, its tensor with P shows by the first translate that P is left-perfect. When it vanishes we have an isomorphism of right Λ-complexes

    Q⊗ᴸ_Λ DΛ ≅ E⊗ₖ F⊗ₖ U.

The left side is a nonzero bounded complex of injectives. A shift of U therefore has finite injective dimension, which makes P left-perfect. The argument applies to bounded complexes up to summands because bounded complexes of finite injectives form a thick subcategory.

## Finite projective dimensions under restriction and reduction

The following finitistic bounds hold for any nonzero finite left P and right Q, without the description P=DU. Write p=pd(_ΛP), q=pd(Q_Λ), f=findim_right Λ. Suppose f<∞. If p is finite, then findim_right A′≤f+p+1. If q is finite, then findim_right A′≤2f+1. The opposite bounds exchange p and q and use findim_left Λ.

For any finite right A′-module M of finite pd, let X=M⊗ᴸ_(A′)Λ and Z=X⊗ᴸ_Λ P. The complex X is perfect over Λ. In fact reducing a minimal right A′-projective resolution modulo the nilpotent ideal J leaves a minimal complex of Λ-projectives with the same last nonzero degree. Derived tensor of 0→J→A′→Λ→0, using the actual bimodule A′→Λ on J, gives a triangle in right Λ-modules

    Z⊗ₖ Q → M restricted to Λ → X → .

Tensoring over Λ with P gives a triangle of field complexes

    Z⊗ₖ E → M restricted to Λ ⊗ᴸ_Λ P → Z → .

The middle term has no homology in homological degrees above p when p is finite. If q is finite, restriction of every finite right A′-projective is Λ-perfect, because A′ restricts to Λ⊕Q^(dim P). Hence the restricted M has finite Λ-pd at most f, and f gives another bound on that middle term. Denote the available bound by c.

If E vanishes, Z is the middle term. Otherwise E is bounded, since the argument assumes at least one perfect factor. For Z≠0 let z and a be the highest homological degrees of Z and E. Both are nonnegative. At z+a the triangle injects the nonzero homology of Z⊗E into that of the middle term, since H_(z+a+1)(Z)=0. Hence z≤c. With Z=0 the same support bound holds. The preceding triangle now puts the homology of X in degrees 0 through c+1. In the minimal projective representative of X the exact tail above c+1 resolves the cokernel of the differential entering degree c+1. Its length is at most f. This gives pd_(A′)M≤f+c+1 and proves both asserted bounds.

## Application to the marked local algebra

For A the degree-zero algebra is Λ=[[k,T],[0,H]], the radical functor Q is (V,W;α) and A=Λ⋉(P⊗Q). These identifications also hold when N has a simple summand. The exact sequence

    0→(0,K)→V⊗ₖ U→Q→0

shows that Q is right-perfect exactly when K is right H-perfect. A finite left Λ-module has finite pd exactly when its component at the H vertex has finite H-pd. Restriction preserves left projectives. For the converse, a module with projective H-component has a projective cover which is an isomorphism there, leaving a kernel supported on the scalar projective vertex. Taking covers until the H-component is projective gives the general statement. In particular P is left-perfect exactly when DT is left H-perfect, equivalently when id(T_H)<∞.

For the same triangular algebra a failure always descends from Λ to H. If DΛ is right-perfect then its summand S_e=D(Λe) is right-perfect, so T is right H-perfect by 0→(0,T)→U→S_e→0. Restriction of right Λ-projectives now has finite H-pd, and (DΛ)f=D(fΛ)=DH gives finite left regular id for H, where f=1−e. If DΛ is left-perfect then f(DΛ)=D(Λf)=D(T⊕H) has finite left H-pd, giving finite right id for both T and the regular H. In either case, if H has both regular dimensions finite, T has finite right projective and injective dimensions over H. The triangular Λ then has two finite regular dimensions. On the left this uses the component criterion just proved. On the right a Λ-module is an extension of its bottom H-component by scalar simples; bottom modules have exactly their H-pd and S_e has finite pd. Applying this to DΛ proves the assertion.

Finally each little finitistic dimension of Λ is at most one plus the corresponding one of H. The left proof is the projective-cover argument above. On the right every first minimal syzygy is supported entirely at the H vertex, since the top map of a cover is an isomorphism at the scalar source. The finite-projective-dimension bounds for A′ therefore prove the assertion about A.

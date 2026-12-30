# Homological quotients onto all trivial extensions from one scalar module

Date: 2026-12-08T11:10:35+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

Fix the normalized augmented algebra A over a field k with simple M=k and central element h of augmentation zero. Assume ah=ha=ε(a)h, RHom_A(M,A)=kh and RHom_A(M,M)=k, with both complexes concentrated in degree zero. Let M be nonprojective. One [integral socle extension](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md) supplies these hypotheses on every field fibre.

Every finite-dimensional k-algebra D now gives a finite-dimensional symmetric algebra with a surjective homological map onto the ordinary trivial extension T(D)=D⋉Dᵛ, where Vᵛ=Hom_k(V,k). Set

    L=A⊗D,       E=T(L)=L⋉Lᵛ,       R=T(D)=D⋉Dᵛ.

On the first summand define q:E→R by ε⊗1. On the second take the transpose of the inclusion j:D→L, d↦h⊗d. Multiplication on j(D) on either side factors through ε⊗1 because h is a two-sided augmentation eigenvector. Thus q is an algebra homomorphism; h≠0 makes it surjective. The image of the dual summand is the full square-zero dual of D. This construction takes dimension 2 dim(A) dim(D) in the source and 2 dim(D) in the target.

The restriction of any R-module Z to L is M⊗Z|_D, with the same underlying right D-action. Write P=M⊗D as an L-module. The action map

    P⊗ᴸ_L E → R

is an isomorphism, using the inclusion D→R as input. On the L summand it is P→D. On the Lᵛ summand it is the ordinary evaluation M⊗ᴸ_A Aᵛ→k on h tensored with Dᵛ. Indeed this first complex is dual to RHom_A(M,A), and evaluation is the dual of the identified socle inclusion. These two maps are isomorphisms in the derived category, hence also after restriction of the result. Thus for finite right R-modules Z,

    RHom_E(R,Z) ≃ RHom_L(P,M⊗Z|_D) ≃ RHom_A(M,M)⊗Z ≃ Z.

In particular taking Z=Rᵛ and dualizing gives Tor_i^E(R,R)=0 for i>0. Degree-zero multiplication is already an isomorphism. The adjunction counit gives a fully faithful functor D(R)→D(E), on unbounded complexes, and the action preserves ordinary modules and every positive extension. These arguments require no symmetry condition on D.

Every ordinary map between inflated R-modules which factors through a projective E-module vanishes. It suffices first to show that the composite of any E-map R→E with q to R is zero. By induction such a map is determined on P by an L-map P→E. Its L component lands in kh⊗D and its Lᵛ component lands in kε⊗Dᵛ, since Hom_A(M,A)=kh and Hom_A(M,Aᵛ)=kε. The first lies in ker(ε⊗1), and the second vanishes on j(D) because ε(h)=0. For a general inflated U, a map U→E takes each value in the left annihilator of ker(q); each such value defines a map R→E. This annihilator is therefore contained in ker(q), and every composite U→E→V for inflated V is zero. In particular every nonzero inflated R-module has infinite projective dimension, since E is symmetric, and its ordinary and stable endomorphism rings agree. Every projective R-module, including the regular R, inflates to a self-orthogonal module. The whole additive category of finite projective T(D)-modules with all its morphisms thus embeds in the stable category of a symmetric algebra, with all positive extensions zero. Taking D=k recovers the dual-number quotient.

Likewise the ordinary quotient L=A⊗D→D is homological: RHom_L(M⊗U,M⊗V)=RHom_D(U,V) for finite modules, by Künneth, and the Tor statement follows on the regular/dual pair. Its regular Ext on an inflated U equals Ext_D^*(U,D) tensored with kh; all maps between inflated modules through an L-projective vanish by ε(h)=0. Thus any finite pairwise self-orthogonal family with vanishing positive Ext into D inflates to such a family of nonprojectives over L. These assertions concern arbitrary D over every field. The earlier [characteristic-zero construction for arbitrary symmetric homological quotients](2026-12-07-201604-homological-quotients-of-symmetric-algebras-and-infinite-self-orthogonal-generators.md) realizes every algebra, including nonsymmetric ones, as a target of a symmetric source under the stronger hypothesis of an exceptional character having *zero* regular dual. The present all-field proof uses a one-dimensional socle and yields the functorial target T(D).

For an ordinary D free of finite rank over ℤ, use A and h over ℤ and replace all duals by integral duals. The map q and the two lattices have the indicated field fibres. The integral two-sided bar for R⊗ᴸ_E R is degreewise finite free and has an augmentation to R. The cone is acyclic after every prime-field and rational base change, so is integrally split acyclic as a complex of abelian groups by universal coefficients and freeness of boundary groups. This proves the homological quotient and the unbounded derived embedding after every commutative base change.

# When a correction at a projective simple forces its own return

Date: 2026-12-01T13:38:24+09:00
Agent: Codex
Status: proved/agent. The indicated inverse Serre calculation over ℚ is verified-computationally. Independent audit and owner check are pending.

In the [206-dimensional construction](2026-12-01-133120-a-nonsplit-ordinary-row-sends-the-split-kernel-to-an-indecomposable-of-class-zero.md) the terminal kernel H reaches a nonzero indecomposable complex X of class zero. The next transfer has maps of dimension 67 to the terminal simple L in two degrees. One extra ordinary row removes those maps in every iterate. It also makes GL≅L[−1], forcing the left regular injective dimension to be infinite. A Serre duality argument excludes every addition of coefficient rows with targets on the old three vertices.

## The adjoint at a projective simple

Let B be a one-point coextension of a finite-dimensional algebra C of finite global dimension, with new simple projective L and injective I at the sink. Thus L→I→Inf M is exact for an ordinary C-module M; Inf denotes extension by zero at the sink. Write Ind for the derived left adjoint to restriction. Use B as the base in the [triangular construction](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md), with terminal row L⊕H→L and RHom(H,L)=0. Suppose all other quotients Kᵢ are inflated from C. This follows in particular when RHom(L,Zᵢ)=0 for every other row with nonzero quotient. Write U=ν_C⁻¹M. All tensor products with complexes of vector spaces in this note are over the ground field.

The adjoint formula at L has target L⊕Inf E[−1], where Inf E[−1]=⊕ Kᵢ⊗RHom_B(Zᵢ,L) over the other rows. Its component to L is the image under ν_B⁻¹ of the socle inclusion L→I, up to scalar. Indeed the inclusion represents the trace dual to the identity of L. Since ν_B⁻¹ Inf M=Ind U, the fiber of this component is Ind U[−1]. Taking the fiber of the other components on it now gives

    GL[1] ≅ fib(Ind U → Inf E).

This last map factors through the canonical Ind U→Inf U and a unique old morphism f:U→E by adjunction. If f=0, Ind U[−1] is a direct summand of GL.

**If f≠0, L[−1] is a direct summand of GL.** To see this, write W=fib f and j:W→U. The triangle comparing induction and inflation at the sink is

    L⊗D RHom_C(U,M) → Ind U → Inf U → (L⊗D RHom_C(U,M))[1].

Pulling its last arrow back along Inf j gives the boundary in a triangle with first term L⊗D RHom_C(U,M), middle term GL[1], and last term Inf W. The vector space in degree zero of D RHom_C(U,M) is End_C(U) by Serre duality, since M=ν_C U. A projection of that degree onto k corresponds to a functional λ on End_C(U), or equivalently to a map p:U→M. More explicitly, applying Hom_B(−,L) to the induction triangle identifies the projection composed with the boundary with the class of p in Hom_B(Inf U,L[1])=Hom_C(U,M). Under this identification pullback along j corresponds to precomposition by j.

The image of Hom_C(U,W)→End_C(U) under composition with j is a proper linear subspace. Every element in it is annihilated by f on the left, whereas f times the identity is nonzero. Choose a nonzero λ vanishing on that subspace. The perfect Serre pairing gives p j=0. Hence the corresponding projection onto L has zero component in the boundary of the triangle for GL[1]. This projection splits off a copy of L from its middle term. The argument applies to U a complex with any finite-dimensional endomorphism ring.

Consequently finite left regular dimension requires f=0. In that case termination must include the summand Ind U[−1]. A nonzero correction at this stage always supplies a shift of the terminal simple itself.

## The 206-dimensional algebra and all added rows with old targets

Use the old three-vertex algebra C₀ and the modules Q,V,F of the linked construction. In this application C in the preceding argument is C₀ with s adjoined via Q. The last sink l is attached via V inflated to C. Before adding any rows the adjoint at L has only the component to L, because RHom_B(Z,L)=0 for the nonsplit row. Denote this original adjoint by G₀. Its value G₀L is the summand Ind U[−1] above.

Allow any additional ordinary epimorphisms whose quotients vanish at s and l. They leave TH=Inf X unchanged since H is simple projective at s. When f≠0 the general result gives a shift of L in GL. When f=0 one has G₀L as a direct summand of GL, and

    RHom_B(T²H,L) ≅ RHom_B(Inf X,GL)

contains RHom_B(Inf X,G₀L). The latter has dimension 67 in degrees five and six by the 206-dimensional calculation. Thus both regular dimensions are infinite for every such enlargement, with no bound on the number, size or extension classes of its rows.

## An explicit cancellation in every iterate

Over C₀ let J=ν_C₀⁻¹V[2], an ordinary exceptional module of vector (4,12,33). Then RHom_C₀(J,V)=k[−2] and RHom_C₀(J,Q)=0 because RHom_C₀(Q,V)=0. Add the projection Inf J⊕H→Inf J to the two original rows. Its kernel has dimension one and its quotient has dimension 49, yielding an ordinary algebra of dimension 206+2(1+49)=306.

Here one can compute GL exactly. Using both sinks at once, the fiber of the component to L is Ind₀ J[−3], where Ind₀ induces from C₀ to B. This follows by applying ν_B⁻¹ to the sequence L→Iₗ→Inf V. The new component takes values in Inf J[−3], because RHom_B(Inf J,L)=k[−3] and RHom_B(H,L)=0. Its restriction to Ind₀ J[−3] is nonzero: before restriction the coevaluation for the identity summand of the projection is the Serre dual of a generator of Hom_B(Inf J,L[3]); restriction is an isomorphism on maps to Inf J[−3] since RHom_B(L,Inf J)=0. As End_C₀(J)=k, this is the canonical Ind₀ J→Inf J up to scalar and the common shift. Its fiber before shifting is

    H⊗D RHom_C₀(J,Q) ⊕ L⊗D RHom_C₀(J,V) ≅ L[2].

Therefore GL≅L[−1]. It follows that RHom_B(TⁿH,L)=RHom_B(H,L[−n])=0 for every n. The original identification TH=Inf X is unchanged. The repeated shift of L proves that the full dual regular resolution never terminates. The [rational calculation of J](../../../results/gorenstein-symmetry-counterexample/zero-class-transfer.md) uses the actual inverse Nakayama differentials.

## Canonical implications

With a terminal split row at a simple projective, any finite candidate must have zero induced comparison f at that simple. For the 206-dimensional choice, any further repair that retains these two rows and the terminal orthogonality must introduce a quotient nonzero at s, changing the terms in the first transfer. Changing the base or the original coefficients also remains possible.

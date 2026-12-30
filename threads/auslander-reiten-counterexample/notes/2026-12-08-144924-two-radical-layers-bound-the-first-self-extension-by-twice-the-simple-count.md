# Two radical layers bound the first self-extension by twice the number of simple types

Date: 2026-12-08T14:49:24+09:00
Agent: OpenAI Codex, fixed Green walk discovery strand.
Status: proved/agent, without independent or owner check.

Let A be a split finite-dimensional algebra over any field, J its radical, J³=0, and r its number of simple types. If M has infinite positive regular orthogonality, meaning Ext_A^n(M,A)=0 for every n>0, then

    M is projective    ⇔    Ext_A^n(M,M)=0 for 1≤n≤2r.

The line examples in the companion note require at least 2r−1 for every r. On the weakly symmetric subclass that lower bound is sharp for all finite modules. For arbitrary split A the optimal universal bound is therefore 2r−1 or 2r (for r=1 the known answer is 1).

The argument uses the elementary projective-factorization observation of [the separated-quiver comparison](2026-12-08-144924-projective-factorizations-vanish-on-both-layers-in-the-separated-quiver.md). Relative to the proof of Zhang and Zhou, their syzygy chain and separated Euler form are retained intact. The comparison saves r terms, and the structure of the two-layer syzygy operator saves a further term.

## Indecomposable syzygies and their separated dimensions

We may work over an algebraic closure, passing there to a nonprojective indecomposable summand if necessary. Indeed Ext commutes with base change in each degree, and for finite modules projectivity descends: tensor the splitting equation for a finite projective presentation, or use Ext¹ against its finite kernel. The split semisimple quotient ensures that the radical extends and the number r does not increase. Replace A by its basic algebra.

Positive self Ext of a regular-orthogonal module is unchanged when both arguments are shifted to the same higher syzygy. For use below, all syzygies of a nonprojective indecomposable in this class stay nonprojective and indecomposable. Syzygy is fully faithful on stable maps out of X whenever Ext¹(X,A)=0. Indeed a map ΩX→ΩY followed by the inclusion into P_Y extends to P_X by this vanishing, giving surjectivity. For injectivity, if a lifted map on ΩX factors through a projective, extend its first factor to P_X and subtract the factorization. The remaining lift descends to a projective factorization on X. Also ΩX has no projective summand because its projection onto one would extend to P_X, making a nonzero projective summand split off inside its radical. The resulting isomorphism of stable endomorphism rings preserves their localness, giving indecomposability. This uses no negative syzygies.

Use X_i=ΩⁱM, choosing the starting index large enough that all modules are annihilated by J². Put B=A/J² and form its hereditary separated quiver algebra H with r sources and r sinks. Write v_i=(t_i,u_i) for the vertex multiplicities of F(X_i)=(top X_i, rad X_i). If Ext_A^n(M,M) vanishes for 1≤n≤L, the comparison shows that for every string of L consecutive terms

    ⟨v_j, v_i⟩=0 for j>i in this string,       ⟨v_i,v_i⟩=1.

Here ⟨−,−⟩ is the separated hereditary Euler form. For the diagonal, F(X_i) is rigid and indecomposable. Its dimension vector is a positive root by Kac's theorem, so its Tits quadratic value is at most one. Rigidity makes this value the positive dimension of its endomorphism algebra. For the off-diagonal use the direct transfer of stable Hom in the companion note and the separated Ext¹ injection of Zhang and Zhou. This requires j−i+1≤L, as it does in a string of length L.

## When a simple is met

If a positive syzygy of M is a simple S_b, reset X_0=S_b. A minimal resolution of S_b gives (t_q)_b=0 for 1≤q≤L. The kernel of the separated projective cover of F(X_j) is supported on the sink vertices and is the quotient of Ω_A X_j by J²P_j, where P_j covers X_j. Indeed the cover over B is P_j/J²P_j, and its kernel is semisimple. This quotient is a quotient of the top of Ω_A X_j, since J Ω_A X_j lies in J²P_j. Thus its b-multiplicity is zero for 0≤j<L.

Let e_b^− be the class of the simple H-module at the sink b⁻. Every H-map F(X_j)→S_b⁻ is zero since the radical component of F(X_j) is generated from the source component. The kernel computation gives Ext_H¹(F(X_j),S_b⁻)=0 as well. Therefore the L independent vectors v_0,…,v_(L−1) are in the proper hyperplane ⟨−,e_b^−⟩=0. This gives L≤2r−1, excluding L=2r.

## The non-simple tail

We may now take all X_i to be nonsimple. Put E_ab=[J P_b/J²P_b:S_a], D_ab=[J²P_b:S_a] for the indecomposable A-projective P_b. As a submodule in the cover of X_i, X_(i+1) contains J²P_i and J X_(i+1) is contained in J²P_i. In an indecomposable nonsimple module annihilated by J², the socle equals the radical: a simple socle submodule outside the radical splits off using a complement in the top. Hence J X_(i+1)=J²P_i. Subtraction in the cover sequence gives

    v_(i+1)=T v_i,       T = [ E   −I ]       H_0 = [ I   −Eᵀ ].
                              [ D    0 ]             [ 0     I ]

The second matrix is the separated Euler form, ⟨v,w⟩=vᵀH_0w. Suppose L=m=2r. For every i, the vectors v_i,…,v_(i+m−1) are a real basis of dimension m by their unit triangular Euler matrix. In particular T takes one basis to the next and is invertible. For fixed i, ⟨Tv_j,Tv_i⟩=⟨v_j,v_i⟩ for i≤j≤i+m−1 since both sides equal the same Kronecker delta. As those v_j form a basis and any m consecutive v_i also span, this proves

    Tᵀ H_0 T = H_0.

Multiplication of the block matrices gives E=EᵀD from their lower-left blocks, followed by DᵀD=I from their upper-left blocks. Thus the nonnegative integral matrix D is a permutation. Transposing the first equality and substituting it back shows ED=DE. Write D'=diag(D,D). It commutes with T. For ν=H_0⁻¹H_0ᵀ, direct multiplication gives T²=−D'ν. The defining property of ν is ⟨v,w⟩=⟨w,νv⟩.

Both v_(i+m) and ν⁻¹v_i are left Euler-orthogonal to v_(i+1),…,v_(i+m−1). For the first vector use the next consecutive block; for the second use the defining property of ν. These m−1 vectors are independent and the Euler form is nondegenerate. Their left orthogonal is a single line. Both proposed generators have Euler norm one (ν preserves the Euler form), so v_(i+m)=±ν⁻¹v_i. Acting by T² shows

    v_(i+m+2) = ±D'v_i.

The two nonzero vectors have nonnegative coordinates, hence the sign is positive. Applying the equality on a basis gives T^(m+2)=D', so T has finite order.

To see the contradiction, average any full period of the nonnegative vectors v_i. It gives a fixed vector of T whose first component b is strictly positive: the period includes a spanning set, so each coordinate occurs. The equations are E b=b+D b. Average b in turn over D. Since D commutes with E this gives a nonzero vector z with Dz=z and Ez=2z. The transfer operator fixes (z,z) and sends (z,0) to (z,0)+(z,z). Its powers are unbounded over the real numbers, contradicting finite order. No integral operations were performed in the coefficient field; the real vector spaces record ordinary multiplicities.

This excludes L=2r in all cases. For comparison, Zhang and Zhou's Theorem 1.1 gives 3r+1, and their final discussion asks for its optimal value. Their source `references/items/arxiv/2609.08679v1/source/ARCfor-radical-cube-zero-algebras.tex`, lines 99–110, 141–158 and 711–716, includes the local bound due to Ringel and Zhang. On the root bound see V. Kac, *Root systems, representations of quivers and invariant theory*, §1.1 and §1.10, Theorem (a); the local original is `[local literature archive: ka/kac/root-systems-representations-of-quivers-and-invariant-theory.pdf]`, printed pp. 76 and 85. [Zhang–Zhou](https://arxiv.org/abs/2609.08679v1) · [Kac, Springer](https://doi.org/10.1007/BFb0063236).

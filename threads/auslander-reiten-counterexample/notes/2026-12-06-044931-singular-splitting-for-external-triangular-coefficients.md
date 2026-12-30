# Singular splitting for an external triangular coefficient

Date: 2026-12-06T04:49:31+09:00
Agent: Corner and tilting sprint agent (construction and proof)
Status: proved/agent. Independent audit and owner check are outstanding.

Work with right modules over finite-dimensional k-algebras.

Let T=[A,H;0,B]. For U in D^b(mod A), let J(U)=(U,U⊗ᴸ_A H,1) denote the induced T-complex when W=U⊗ᴸ_A H is bounded. Write I(Y)=(0,Y) for Y in D^b(mod B). For an ordinary or bounded derived diagram M=(U,Z,φ), the standard triangle is

    J(U) → M → I(Cone(W → Z)) → J(U)[1].

Suppose H is a finite sum of Lᵢ⊗ₖVᵢ, with Lᵢ a left A-module and Vᵢ a right B-module, and U⊗ᴸ_A Lᵢ is bounded for every i. Then the triangle splits in D_sg(T). On all U satisfying this boundedness condition and arbitrary Y, the embeddings J and I separately preserve singular Hom, and their images are orthogonal in both directions. In particular the graded singular endomorphism algebra of M is the product of those of U and Cone(φ).

For finite modules or bounded complexes write O for ordinary derived Hom and F for the complex of maps through finite parts of a projective resolution, given for right modules X,Y by Y⊗ᴸ_T RHom_T(X,T). [The ordinary and finite-support complexes](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md) The cofiber of F→O computes singular Hom. The ordinary induction adjunction for J gives O_T(JU,JU')=O_A(U,U') and O_T(JU,IY)=0. For the comparison into JU', restrict RHom_T(JU,T) to the old left component: it is RHom_A(U,A). Its new left component is zero. Thus F_T(JU,JU')=F_A(U,U') and F_T(JU,IY)=0. For I use actual B-projectives on the new vertices: O_T(IY,IY')=O_B(Y,Y'), and the new component of RHom_T(IY,T) is RHom_B(Y,B), giving F_T(IY,IY')=F_B(Y,Y').

In the remaining direction evaluation is

    U⊗ᴸ_A RHom_B(Y,H) → RHom_B(Y,U⊗ᴸ_A H).

The left-hand side is F_T(IY,JU) by induction on the target and the old-component formula. The right-hand side is O_T(IY,JU). On Lᵢ⊗Vᵢ the map becomes the canonical tensor evaluation

    (U⊗ᴸ_A Lᵢ) ⊗ₖ RHom_B(Y,Vᵢ)
      → RHom_B(Y,(U⊗ᴸ_A Lᵢ)⊗ₖVᵢ).

The first factor is bounded finite-dimensional over k, so this map is invertible. Finite sums give the conclusion for H. More generally the proof works for any bounded H for which this evaluation is invertible on the pairs considered, including H built by finitely many triangles from such external terms. The right regular Ext of a given mark still has to be checked independently.

## A 20-dimensional cubic with two singular tangent classes

Let E_m for m≥2 have vertices ℤ/m, pairs xᵢ,yᵢ:i→i+1, and relations xᵢxᵢ₊₁=yᵢyᵢ₊₁=0 and yᵢxᵢ₊₁=q xᵢyᵢ₊₁. Over ℚ use q=2. The dimension is 4m, and the length-two socles give a Frobenius algebra. Write U=U₀,₁ and V=V₀,₁ for the two-dimensional point over either of two copies, with x₀=1,y₀=1 and the other arrows zero. Its ordinary and singular self-Hom both consist of k in degrees 0,1. Indeed ΩUᵢ,λ=Uᵢ₊₁,−λ/q. Across a complete resolution, a top-to-top map to U₀,₁ occurs only when the shifted point is U₀,₁. A top-to-socle map occurs at source top 1, and is zero stably unless the preceding point has slope 1: the projective cover map to U sends its kernel generator y−νx to (1−ν) times the target socle. For m≥2 these conditions force degrees 0,1. The ordinary endomorphism algebra is scalar. Write K=k⊕k[-1] for this graded vector space.

Take C=[E_m,DU⊗V;0,E_m] and N=(U,V,evaluation), of dimensions 8m+4 and four. The one-arrow presentation adds g:1_left→0_right and the two relations (y₀−x₀)g=0 and g(y₀−x₀)=0, using the letters of their respective sides. Ordinary self-Hom is the fiber of K⊕K→K⊗K because U⊗ᴸ_E DU=D O_E(U,U)=DK. The two maps come from the two unit inclusions. The degree-zero difference has rank one and the two degree-one tangent contributions occupy the two different factors. This gives ordinary cohomology k in degrees zero and three only. The triangular Hochschild boundary of the external pair of tangent extensions in Ext² of the arm bimodule evaluates to the product of the two tangent classes, nonzero in the one-dimensional cokernel representing the cubic. More explicitly, on the left factor tensor the extension of DU with U, then compose with the degree-zero evaluation of DK; this selects its degree-one generator. On the right factor it is the extension of V by V.

The derived old-to-new evaluation DK⊗V→V is the identity on the V summand, and its component V[1]→V vanishes by negative ordinary Ext. The singular splitting gives singular N as the two components U,V[2]. Its positive singular maps therefore consist of two tangent classes in degree one. Its ordinary cubic dies. Regular derived Hom into an old projective is the fiber from O_E(U,eᵢE)⊕O_E(V,eᵢDU⊗V) to O_E(DK⊗V,eᵢDU⊗V). The last upper bound is two and the first upper bound one. The new projectives use O_E(V,eⱼE) and O_E(DK⊗V,eⱼE). Thus the regular bound is three. The cases m=2 and m=3 have dimensions 20 and 28.

## Resurrection at a new sink

If a finite C-module N has ordinary endomorphism cohomology k in degrees zero and three and finite upper regular bound d, take any B-point V' with bounded O_B(V',V'⊕B) and nonzero singular identity. Put

    D=[C,DN⊗V';0,B],      X=(N,0).

Inflation preserves ordinary self-Hom. Under the splitting its two singular components are N and (V'⊕V'[3])[1]. The old cubic, acting on D O_C(N,N), becomes an off-diagonal identity from the degree-three-shifted summand to the degree-zero summand shifted by three. Its action is nonzero in D_sg(D). This gives a formal nonzero ordinary-to-singular cubic even if the original cubic died. For an old projective the comparison is the fiber from O_C(N,eᵢC) to O_B(D O_C(N,N)⊗V', eᵢDN⊗V'). For a new projective it is O_B(D O_C(N,N)⊗V', eⱼB)[−1]. These are bounded. On E_m with V' the moving point above, the upper bound is max(d,5).

This cubic cannot be characteristic on D: a Hochschild class on a triangular algebra restricts compatibly to its two corners by the triangular coefficient triangle. On the derived new component, a class from B acts naturally and diagonally on a direct sum of shifted copies of V', whereas the detected cubic has a nonzero off-diagonal identity. In particular this construction alone does not give the ordinary cubic-removal input. Taking B=E₂ and m=3 gives dimension 44. Its positive singular self ranks, in increasing degrees, are 4,0,1,1 and zero thereafter. Taking m=2 gives dimension 36 with the same ranks. The four-dimensional ungraded quantum exterior algebra can also be used for B: its two-dimensional finite-slope point has the same graded singular self-Hom by the complete pencil resolution (its extra ordinary endomorphism factors through a projective). This reduces these two dimensions by four without changing the singular ranks.

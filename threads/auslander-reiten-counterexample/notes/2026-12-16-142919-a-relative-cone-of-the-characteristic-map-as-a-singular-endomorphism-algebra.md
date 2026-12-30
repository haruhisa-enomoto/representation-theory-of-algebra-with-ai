# A relative cone of the characteristic map as a singular endomorphism algebra

Date: 2026-12-16T14:29:19+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

The [two twists on one sphere](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md) implement a general operation on a Hochschild class. It retains the maps between different inputs. It even takes coefficients in an ordinary algebra of operators on the inputs. The output is computed as an associative dg algebra.

## Statement

Use finite left modules and cohomological shifts. Assume k contains a unit q of infinite order, or take q=1 in characteristic zero. Fix a finite-dimensional A, a finite A-module X with bounded regular dual and bounded self-Ext, and a finite-dimensional unital k-algebra D acting on X by A-linear maps. Write B=Dᵒᵖ, so X is an A–B-bimodule. No projectivity over B is required. Allow an arbitrary finite A-bimodule J projective on the left. Suppose J⊗ᴸ_A X is bounded. For d≥1 take

    η ∈ HHᵈ(A,J),        W = RHom_{sg,A}(X,J⊗ᴸ_A X)[d],
    χ : D → W,            a ↦ η_X a.

Here W is a complex of D-bimodules, and χ is a morphism in the derived category of D-bimodules. Use the actual bimodule class for this map, including the compatibility with D. More explicitly take a bounded-above finite-projective A–B resolution of X, tensor a resolution representative of η with it and represent the result by a chain map of A–B complexes. The target computed by tensoring J with that resolution is left A-projective term by term. Composing on the right with the D-action and projecting to singular cochains gives χ.

**Theorem.** An ordinary finite-dimensional algebra Λ has a bounded object Z of bounded regular dual with

    REnd_{sg,Λ}(Z)  ≃  D ⋉ Cone(χ)[−2].                                  (1)

The symbol ⋉ means that the new bimodule has zero products with itself. A complex representing the cone as a D-bimodule is used. In particular this statement makes sense even when that cone does not split over Dᵉ into its cohomology. The copy of D on the left is an actual action on Z. Any high syzygy therefore retains the displayed singular algebra. One may take a syzygy with zero positive regular Ext. For D≠0 this gives a witness to ARC exactly when H⁰χ is an isomorphism, HⁱW=0 for i>0 and H⁻¹W=0.

**Index convention for the last test.** The cokernel of H⁰χ occurs in degree 2, and the kernel and H⁻¹W occur in degree 1. Equivalently χ induces an isomorphism D→H⁰W and W is otherwise supported in degrees ≤−2. For J=A the part of W in degree −d includes the old identity whenever X has infinite projective dimension.

For D=k the result gives the **formal** square-zero algebra

    k ⋉ (H*W/kχ(1))[−2]            if χ(1)≠0 in H⁰W.                    (2)

If the value vanishes the extra term includes a copy of k in degree one from the source of χ. The result uses only one comparison and a finite initial piece of a bimodule resolution. In particular no previous ARC module or infinite returning orbit is an input.

## Proof

Retain the notation and the length-two comparison of [§§2–5 of the sphere proof](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md#2-move-the-class-into-an-off-diagonal-group), with the following modifications. To avoid a collision of notation, use L for its length-two algebra with basis 1,ε and λ(ε)=1, λ(1)=0. Put

    C = [ B  0 ],          s = (B,0),              E=C⊗R,     M=s⊗V.
        [ X  A ]

R is the radical-square-zero cycle, V its chosen simple and T=Endₖ(R) with the actions there. Use the upper idempotent e and old-column induction j. The triangle jX→Ce→s→jX[1] consists of C–B complexes. Ordinary self-maps of s are D, by applying Hom into s. Its regular dual is bounded by the two hypotheses on X, and M has bounded regular dual since R is self-injective. The projection π:C→A induces A⊗ᴸ_C s≃X[1] over A–B, and π_s identifies with the connecting map to jX[1]. Indeed ker π=Ce⊗_B eC also computes Ce⊗ᴸ_B eC as eC is free on the left. Tensor with s and use es=B. This works for the stated arbitrary right action on X.

Set K=J⊗T with C-actions through π, and use the same twist bimodule P and coefficient map ρ as in the sphere proof. In the notation of that proof replace γ by C→A→J[d] using η, and take

    F → P —γ⊗ρ→ K[d] → F[1].

Each kernel here is perfect on the left. Its derived tensor with M is bounded since this holds for K by J⊗ᴸ_A X. The map on M projected from the component 1⊗M of L⊗M vanishes even in D(E⊗Bᵒᵖ), because the R-factor is λ times the evaluation on V. Pick its lift v:M→F⊗ᴸ_E M in that category. Thus v can be chosen to respect the entire action, including when D is not semisimple.

### The mixed complex

Use bounded-above projective resolutions with bounded cohomology, and compute singular maps by all maps modulo finite-support maps. We use this enhanced form throughout, as in the [multiplicative join calculation](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md). Termwise tensor and composition below preserve finite support when required. Put U=REnd_{sg,E}(M) and V_F=RHom_{sg,E}(M,F⊗ᴸ_E M). In D(Dᵉ) we have a commutative diagram with fibre rows

    T₀=fib(χ)  →       D       —χ→      W
        ↓              ↓ ε⊗ι            ‖
       V_F     →     L⊗U       —g→      W,                               (3)

where ι:D→U is the action. The map from 1⊗D in the lower row to W is zero.

Here are details of the identifications in (3). Use a C–B projective resolution P_s of s tensored with an R-projective resolution P_V of V for M. First the projection P_s→A⊗_C P_s after restriction to C has perfect cone on the left C-side by the triangle of s. Precomposition by this projection identifies the singular maps from A⊗_C P_s into J⊗_C P_s with those from P_s. Both old complexes are induced from A, so the former group of cochains computes the singular Hom from X[1] to (J⊗ᴸ_A X)[1]. Under this identification the map obtained by composing γ_s with the D-action is precisely χ, choosing the same identification of the two shifts. All these comparisons are D-bilinear. For the external R-factor replace T⊗_R P_V by the projective TV. Tensor a singular cochain on the C-side with the evaluation P_V→TV. This respects finite support because the latter chain map is supported in degree zero. It is a quasi-isomorphism onto the mixed singular cochains since the corresponding ordinary and finite-support maps are quasi-isomorphisms, as in formula (5) of the sphere proof. This identifies the last object of the lower row. Finally the evaluation of ρ on V is λ times this map. To compute the first two objects one can resolve P as a bimodule and take the actual fibre of its map to K[d]. Its projection to P is a chain map after augmentation. This gives (3) in D(Dᵉ) and shows that all the maps used on cohomology have the indicated simultaneous actions.

Weight zero in H*U consists exactly of D in degree zero. Ordinary cochains give D⊗k[t] on cohomology. The finite-support complex tensors the finite-support complex over C with I_R(V,V), whose weights are strictly positive. The same argument as in (4) of the sphere proof therefore works, independently of the kernel of D→H⁰REnd_{sg,C}(s). All of H*W has weight zero. Write p:H*V_F→L⊗H*U for projection. The projected endpoint difference on homogeneous pairs is

    pΔ(a,b)=(a−b, [w]_q a),             Δ(a,b)=F(a)v−vb.                (4)

It surjects onto every nonzero weight. At weight zero its image is 1⊗D and its kernel is the diagonal D, which already dies under Δ by D-linearity of v. The remaining part of im p is ε⊗ker H⁰χ. Comparing the long exact sequences of (3) gives

    H*T₀  ≅  coker Δ.                                                  (5)

Indeed both have the same shifted cokernel of H*χ as subspace and the same kernel of H*χ as quotient, and (3) identifies both terms.

### The ordinary realization and the product

Use the extension 0→K→G→Ω^{d−1}P→0 defined by dimension shifting γ⊗ρ in E-bimodules. For d=1 this is the extension itself. G is projective on the left, and F→G[d−1] has bimodule-perfect cone, so G⊗ᴸ_E M is bounded. The cross maps computed with G[d−1] identify with V_F, by a quasi-isomorphism of D-bimodules, since the cone after evaluation at M is perfect over E. No finite projective dimension on the right is needed for G.

Put Λ=[E,0;G,E], and let i,j' be induction at the two columns. Write P_M for the resolution used above. Use the projective complexes

    L₁=iP_M[d−1],      L₂=j'P_M,       P_Z=Cone(L₂→L₁).

Use the image of v to give the cone map by adjunction. It has a D-linear chain representative since P_M is projective over E⊗Bᵒᵖ term by term and bounded above. These complexes have bounded cohomology, and their derived regular duals are bounded by induction adjunction into E and G⊕E on the E-side. The diagonal singular map complexes identify with U, the reverse block of maps from L₁ to L₂ is zero termwise, and the forward block identifies with V_F up to quasi-isomorphism. Indeed the Hom identifications on the projective complexes are termwise adjunctions and take finite-support maps to finite-support maps in both directions. This proves the required singular calculation without applying induction to an arbitrary object of Dᵇ(E).

The singular endomorphism algebra of P_Z is therefore triangular with a differential involving the arrow v. It contains D via the simultaneous diagonal action, and its upper off-diagonal ideal consists of cochains L₂[1]→L₁ modulo finite support. On this ideal the differential is just the internal differential. Products of any two such cochains are zero. The ideal represents V_F[−1] as a complex of D-bimodules. Take a projective dg replacement T₁→T₀ over Dᵉ and represent the left vertical arrow of (3) shifted by −1 by a chain map from T₁[−1] to this ideal. Together with D this gives a unital dg algebra map

    D ⋉ T₁[−1] → REnd_{sg,Λ}(Z).

On the off-diagonal part it induces the isomorphism (5) shifted by one onto the cokernel term of the orthogonal-triangle sequence. On D it is the diagonal isomorphism onto the kernel term by (4). The map is therefore a quasi-isomorphism. This proves (1) including the extension by D and its bimodule structure. For a bounded representative of Z take the syzygy as in §5 of the sphere proof far enough both for the resolution to be exact below it and for the positive regular Ext to vanish. The result on ARC follows. Over k every complex splits up to quasi-isomorphism into its cohomology, proving (2).

## Several marks and the degree shift

Take X=⊕ᵢ Xᵢ with all mixed ordinary extensions bounded and all regular duals bounded, and let D=k^r act by the projections. Suppose η acts nontrivially in singular maps on every Xᵢ. Then on a single ordinary algebra there are objects Zᵢ with the self-algebras (2), and for i≠j

    Hom_{sg}^n(Zᵢ,Zⱼ) ≅ Hom_{sg,A}^{n+d−2}(Xᵢ,J⊗ᴸ_A Xⱼ).

All products of two reduced maps vanish, even those going out and back between different marks. The whole finite dg category is formal since Dᵉ is semisimple and the quasi-isomorphism in (1) respects the idempotents. The Zᵢ come from the actual diagonal action on P_Z, so one common syzygy can be used. If the diagonal tests give ARC, the positive groups in this formula are ordinary mixed Ext between ARC modules.

For example use the handbook cubic X₀ with a unit of infinite order and the regular coefficient. Tensor the input algebra with the radical-square-zero line 0→1→⋯→m for m≥1. Choose its two end simples P,Q in the order with Extᵐ(P,Q)=k. Their self-maps are scalar and their reverse maps vanish, by the projective resolutions on the line. Use X₀⊠P and X₀⊠Q and the original Hochschild class tensored with the identity. All finite-support terms for the pairs vanish by the first factor and the inputs satisfy the bounds. Hence both new modules are ARC witnesses with one reduced singular class in degree −1. All reverse singular maps vanish and the forward singular maps are k in degrees m−1 and m+2 only. For m=1 the first is a stable map, for m≥2 both are positive extensions. The two forward classes occur because the entire input comparison, including the old identity times the length-m extension, contributes on that off-diagonal.

## Canonical implications

The two-twist construction implements the cone of the characteristic map with an explicit shift of two, including for nonregular coefficients and maps between marks. The operator action is retained at the dg level. Over a nonsimple ring of operators one must use the derived bimodule map in (1) before passing to cohomology.

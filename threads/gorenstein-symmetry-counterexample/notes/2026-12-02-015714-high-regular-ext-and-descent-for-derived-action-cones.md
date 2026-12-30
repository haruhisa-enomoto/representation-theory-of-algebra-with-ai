# High regular Ext groups and triangular algebras with an injective-perfect action cone

Date: 2026-12-02T01:57:14+09:00
Agent: Codex /root
Status: proved/agent. Independent and owner checks pending.

Let B be a finite-dimensional algebra and Y a bounded complex of finite left B-modules. Write DY for its field dual, a right complex, and a_Y:B→Y⊗ₖDY for the derived action. Call a left complex injective-perfect if it is isomorphic to a bounded complex of finite injectives. The [scalar sink construction](2026-12-02-004557-the-action-on-a-module-at-a-triangular-sink.md) asks for a Y with injective-perfect action cone which is itself outside that subcategory.

## Regular Ext has boundedly many summand types

If cone(a_Y) is injective-perfect on the left, the modules Extⁿ_B(X,B) on the right belong to add(⊕ᵢHⁱ(DY)) for every finite left B-module X and all sufficiently large n, uniformly in X. Apply RHom_B(X,−) to the action triangle. A bounded injective representative of the cone gives the uniform comparison in high degrees. Its cohomology respects the right B-action because a_Y is a bimodule morphism. Using a projective resolution with finite terms gives the complex RHom_B(X,Y)⊗ₖDY on the other side of the comparison. Over k the first vector-space complex splits into cohomology and a contractible complex. Taking degree n therefore gives a finite direct sum of the indicated right modules. After restriction to any subalgebra, Krull–Schmidt still permits only finitely many indecomposable summand types.

For the rational five-vertex algebra R=Γ⋉J, no bounded Y has injective-perfect action cone, on either orientation. For every n=2p+6 there is an infinite family of pairwise nonisomorphic indecomposable Γ-points Pₓ among the direct summands of the regular Ext groups in degree n over right R-modules. Their top is simple and the kernel line at the first arrow level recovers x. The reflection of R transports the result to the other side. [The regular Ext calculation](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md)

## Descent without a finite-global-dimension diagonal

Suppose H=[[B,0],[V,E]] has a bounded left Y outside the injective-perfect subcategory with injective-perfect action cone. Then one of the following holds:

1. E has such a complex.
2. E already has finite left and infinite right regular injective dimension.
3. B has such a complex.

Write U=e_B Y and W=e_E Y. Restriction e_E preserves injectives since its left adjoint uses He_E, free on the right over E. Applying e_E to the columns of the action shows that both cones of E→W⊗DW and V→W⊗DU are E-injective-perfect. If W is singular, this gives the first conclusion. Otherwise the two targets are injective-perfect, so E and V have finite injective dimension over E on the left. If E has infinite right regular dimension, the second conclusion holds. Otherwise E is Iwanaga–Gorenstein, so V has finite projective dimension on the left as well.

Apply T=RHom_E(V,−). Put K=cone(U→TW) over B, using the adjoint of the structure map. All complexes used here are bounded. The comparison of Y with the coinduction of W from E has source-supported cone K. The coinduction is injective-perfect since W is. Inflation from the source sends injectives to injectives and detects injective-perfectness, by testing the old simples. Hence K is singular.

For clarity, the [column argument for a finite-global-dimension sink](2026-12-02-004557-the-action-on-a-module-at-a-triangular-sink.md#finite-global-dimension-sink-blocks-and-derived-action-cones) needs only the conditions just established. In the left injective-singularity category over B its comparison for each sink projective extends functorially to

    T(P) ≅ K⊗ₖD RHom_E(P,W)         (P a perfect E-complex).

The E-components of the columns involved are injective-perfect, so their coinductions drop out of the comparison. Every V eⱼ is E-perfect and can be substituted for P. For the source projective at j, the defect triangle starts B eⱼ→T(V eⱼ). On the target the corresponding map comes from the dual of the j-component of U→TW. Taking the fiber gives the jth action column B eⱼ→K⊗D(eⱼK) as in the cited cone calculation. Thus a_K has injective-perfect cone. This proves the third conclusion.

In particular triangular joins of the 336-dimensional example and Iwanaga–Gorenstein factors admit no singular complex with this action property, provided no intermediate sink factor already violates symmetry. Over an Iwanaga–Gorenstein factor itself the action property forces Y⊗DY to be injective-perfect, which for nonzero Y forces Y to be injective-perfect. This is a test for the action construction. It leaves other approaches to Gorenstein symmetry over triangular algebras available.

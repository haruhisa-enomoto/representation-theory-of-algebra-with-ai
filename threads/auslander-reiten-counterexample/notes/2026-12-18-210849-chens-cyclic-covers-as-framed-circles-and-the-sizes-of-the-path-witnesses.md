# Chen's cyclic covers as framed circles and the sizes of the path witnesses

Date: 2026-12-18T21:08:49+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent, without independent audit or owner check. The counts follow from exact sequences.

The two-vertex cyclic cover in [Hongxing Chen, arXiv:2611.12176v1](https://arxiv.org/abs/2611.12176v1), Appendix A, Proposition A.1 (TC2-revised.tex, lines 4081–4094 and 4146–4168), gives a direct input to the circle and join construction. Two copies give an ARC witness already at the first syzygy in characteristic zero. This uses Chen's original modules before passing to endomorphism algebras.

## The two circles in Chen's construction

For any Frobenius seed of Chen's Theorem 6.2, the stable Serre functor sends M₀ to M₀[1] because τM₀ ≅ M₀. Hence the stable self-maps in degrees i and 1−i are dual. The seed hypotheses give a line in degrees 0 and 1 only. This is an isotropic algebraic circle exactly when End(M₀) = k. Indeed the regular dual is concentrated in degree zero, positive ordinary Ext agrees with stable Hom, and only the quotient in degree zero remains to check.

Chen's marked simple S over C = End(H ⊕ M₀)ᵒᵖ is a different representative of the circle pattern. By Proposition 3.1 (lines 1541–1570), REnd(S) ≃ k and RHom(S,C) ≃ DS[−2]. Thus the finite-support term is k[−2], since D(DS ⊗ᴸ_C S) ≃ REnd(S). The tensor with Chen's signed auxiliary simple gives finite-support term k[−4] and ordinary self-maps k. The comparison triangle gives singular self-maps in degrees 0 and 3, one line each. This is the [singular tensor formula](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md). The cubic cannot lift from ordinary self-Ext on that module because its ordinary Ext³ is zero.

## A direct input to the ordinary join

Use Chen's left convention over Hₙ, or equivalently right modules over Hₙᵒᵖ. Take n ≥ 2 and q of infinite order. The module V = Mₙ(1,0) has two one-dimensional spaces with arrows x₀ = 1 and y₀ = −1. Proposition A.1 gives ordinary End = k, so the preceding criterion applies. The derivation fixing the idempotents infinitesimally (δ(eᵢ) = 0) with δ(xᵢ) = 0 and δ(yᵢ) = yᵢ preserves the relations by homogeneity in the y-arrows. Its extension varies y₀ and leaves x₀ fixed. An infinitesimal change of basis at the two vertices preserving x₀ has equal components and hence preserves y₀ as well. Thus the extension is nonsplit and frames the circle.

Take two such inputs with n = 2 and assume characteristic zero. Each has algebra dimension 8, module dimension 2 and regular dual of dimension 2 in degree zero by the Frobenius property. By the [join formulas](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md) the join T has dimension 8+8+64+16+16 = 112, and X has dimension 8. Its regular dual has dimension 4 in degree 1 from the overlap and 2+2 in degree 2 from the arms. The [Hochschild lift](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md) and the path theorem (Theorems 5.6 and 7.8 in the manuscript at e7c43e632) give an isotropic exceptional inflation N with positive regular Ext of dimension 4 in degree 1 only. Hence M = ΩN violates ARC, whereas N fails the regular test.

The two arm generators cover X since the maps to the overlap are onto. Each has a four-dimensional projective over its circle algebra, giving a projective row of dimension 4(1+2) = 12 over T. The [cover formula](2026-12-14-075306-two-minimal-covers-for-a-cubic-path-space-and-the-module-at-the-new-vertex.md) for F = T yields dim P₀ = 24·113 = 2712. Thus dim M = 2704.

## Counting after symmetric induction

Write L for the path algebra with coefficient F, a faithful projective left T-module of dimension f, and v for the new vertex. For every projective right L-module P we have dim Hom_L(P,L) = dim P. Indeed, for a lifted old idempotent p the quotient J = Endₖ(F)/T gives

    dim Lp = dim Tp + (f dim pF − dim Tp) + dim pF = (f+1) dim pF,

which equals dim pL. At v both dimensions are f+1. The [regular dual triangle](2026-12-14-011148-the-coefficient-in-each-degree-and-the-height-of-every-inflated-module.md), formula (4) with m = 0, has middle term Lv ⊗ D(X ⊗_T F). Hence the Euler characteristic χ of RHom_L(N,L) is (f+1) dim(X ⊗_T F) minus the Euler characteristic of RHom_T(X,T).

For M = ΩᵈN with positive regular Ext zero, dualizing the first d projectives and taking alternating sums gives

    dim Hom_L(M,L) − dim M = (−1)ᵈ (χ − dim N).

The [symmetric transfer](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md) over L ⋉ DL has dimension dim M + dim Hom_L(M,L) by tensor–Hom duality. The two mapping-torus rows use the [previous cover counts](2026-12-14-075306-two-minimal-covers-for-a-cubic-path-space-and-the-module-at-the-new-vertex.md) and regular dual of X of dimension 8 in degree 3. In the last row p is the sink pair.

| Inputs and F | dim L | dim(X ⊗_T F) | χ | d | dim M | dim Hom_L(M,L) | dim induced |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cyclic covers, T | 12769 | 8 | 904 | 1 | 2704 | 1808 | 4512 |
| Mapping tori, T | 12769 | 8 | 912 | 2 | 6336 | 7240 | 13576 |
| Mapping tori, Tp | 2401 | 1 | 57 | 2 | 1037 | 1086 | 2123 |

These are dimensions of the specified constructions before any removal of projective summands. For comparison the rational specialization of Chen's own construction uses the four-dimensional quantum exterior input and gives dimensions 60896 and 4736 for the symmetric algebra and induced module.

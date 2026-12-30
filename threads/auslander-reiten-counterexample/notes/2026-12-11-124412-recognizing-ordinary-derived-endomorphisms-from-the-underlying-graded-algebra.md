# Recognizing ordinary derived endomorphism algebras from the underlying graded algebra

Date: 2026-12-11T12:44:12+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

## Criterion

Let k be any field. A nonzero strictly unital dg or A∞ algebra E occurs, up to unital quasi-isomorphism, as REnd_R(X) for a bounded complex of finite modules over a finite-dimensional ordinary unital k-algebra R if and only if E admits a dg model whose underlying graded algebra is

    End_k(V) ⊗ T_k(W),       |W|=1.

Here V is a finite-dimensional graded vector space, W is finite-dimensional, T is the free associative algebra, and the tensor product uses the Koszul sign. There is **no condition on the differential beyond being a square-zero degree-one derivation**. In particular the matrix units need not be cycles. Only the existence of a model of this graded shape is required. For fixed V and W it takes finitely many scalar coefficients to specify the differential and finitely many polynomial identities to test its square on generators.

More precisely, every such model with r letters yields an ordinary algebra of dimension r+1. Conversely an ambient algebra of dimension r+1 gives a model with exactly r letters. Thus the minimum possible dimension of R is one plus the least number of letters among these models. If one prescribes the graded vector space H*(X), one can take V=H*(X) and require the constant term of the differential on matrices to vanish. In particular a model with V in degree zero realizes an actual module. These statements are criteria on the enhanced quasi-isomorphism class; they do not assume that one can decide from an arbitrary input whether a suitable model exists.

## The forward construction

Represent X by a bounded complex on the graded space V. Its normalized bar endomorphisms consist of maps with n inputs from R/k·1 and coefficients in End_k(V), with concatenation and composition as product. Hence the displayed graded algebra has W=(R/k·1)* placed in degree one. One may split off the unit as a vector space over every field. Normalized cochains form a dg algebra even when the chosen complement is not an ideal: it is the *whole* Hochschild differential with the two module actions that preserves normalized cochains. The bar resolution computes derived endomorphisms with their composition. There is no completion issue since in each total degree only finitely many word lengths contribute. Alternatively transfer to the minimal strictly unital A∞ module on H*(X). This changes the differential on normalized cochains and gives the stated version with zero constant differential. The bar description and the equivalence for homologically unital modules over an ordinary algebra are standard. See [Keller, Introduction to A-infinity algebras and modules](https://arxiv.org/abs/math/9910179v2), especially §§3.6, 4.3–4.4 (local source `ainf.tex`, lines 1043ff. and 1373–1389).

## Recovering the ordinary algebra from an arbitrary differential

Write Ω=T(W), B=End(V)⊗Ω and ∂ for the given differential. All brackets are graded commutators. Choose homogeneous matrix units E_ij and set H=Σ_i ∂(E_i1) E_1i. Differentiating E_ab E_i1=δ_bi E_a1 gives [H,E_ab]=∂(E_ab). Thus ∂−[H,−] vanishes on matrices and preserves their graded centralizer 1⊗Ω. Write δ for its restriction and also for its extension acting trivially on matrices. In particular δ(W)⊂W⊗W. Define Θ=δH+H². Squaring ∂ on the matrices shows Θ lies in the graded centralizer, hence in Ω². Squaring it on Ω and differentiating Θ gives

    δ² = −[Θ,−],       δΘ = 0.

For the second identity, δΘ=δ²H+(δH)H−H(δH)=−[Θ,H]+[Θ−H²,H]=0. No division by 2 occurs.

Adjoin a degree-one letter s. On the free algebra Ω′=T(W⊕ks) set

    d x = δx+[s,x]     (x∈Ω),          d s = s²+Θ.

This is an ordinary quadratic differential. On Ω its square is δ²+[ds−s²,−]=0, and on s the terms [Θ,s] and [s,Θ] cancel. On extending d to matrices, the matrix K=H−s satisfies dK+K²=0. The twisted differential d+[K,−] restricts on B to the original ∂.

Put L=W⊕ks and define multiplication on R=L* by minus the transpose of d:L→L⊗L, evaluating words in input order. The equality d²=0 on L is precisely associativity. The element −s* (extended by zero on W) is the unit: the terms sw+ws of dw give both unit actions on W*, and the term s² of ds gives its square. In particular no augmentation of R had to be assumed. Matrices of total degree one in End(V)⊗T(L) are twisting cochains on its tensor bar coalgebra. In the convention where a degree-one letter has bar differential minus the transpose of multiplication, dK+K²=0 is the A∞ module equation (equivalently the bar-comodule differential squares to zero). The constant part K₀ squares to zero and is the differential on V. At word length one K evaluates to the identity on −s*, and all operations of length ≥2 vanish with a unit input. Thus the module is strictly unital. Equivalently for left modules one can read the tensor coalgebra action by evaluation on the leftmost inputs; reversing the convention gives the opposite ordinary algebra, of the same dimension.

Normalized endomorphism cochains of this module have no s input, so are exactly End(V)⊗T(W) with the restriction of d+[K,−], including the original product. To recall why this identifies the enhanced algebra, bar morphisms compose by deconcatenation with matrix composition; their differential is the commutator with the module bar differential. Strictification by the ordinary free bar module identifies these morphism complexes with derived morphisms. Concretely the induced maps on free bar resolutions respect composition, and comparison with the bar augmentation is a quasi-isomorphism (the unital bar contraction inserts the unit). Equivalently one may take a strictly unital A∞ quasi-isomorphism to a strict representative and use composition on bar morphism complexes, which then induces quasi-isomorphisms on all Hom complexes. See also [Keller, A-infinity algebras, modules and functor categories](https://arxiv.org/abs/math/0510508v3), the bar-comodule description of module morphisms.

Strictification has underlying cohomology H*(V,K₀), bounded and finite-dimensional. It therefore lies in Dᵇ(mod R): its finitely many cohomology modules have bounded-above resolutions by finite projectives; their finite Postnikov extensions have such resolutions too, and truncation below cohomology gives a bounded complex of finite modules. For the prescribed-cohomology version, zero constant differential on all matrices implies K₀ is scalar of degree one and hence zero. This proves the converse and the dimension assertion.

## Why the curvature term matters

Over ℝ put V=ℝ² in degree zero, Ω=T(w) and let J be a matrix with J²=−1. Set ∂=[Jw,−]. The square vanishes because −w² is central. In the decomposition with H=Jw and δ=0 the curvature is −w². The reconstructed algebra has basis 1,t and relation t²=−1, and V is its regular module. In fact the endomorphism cohomology is ℂ in degree zero only. No one-dimensional real ambient algebra can realize it: the degree-zero endomorphism algebra of a nonzero bounded complex of real vector spaces is a product of full real matrix algebras. The minimum ambient dimension is exactly two. This also illustrates why requiring the input differential to preserve the scalar tensor factor as an uncurved module presentation would lose natural presentations.

## Canonical implications

This settles [ARC-Q04, item 1](../QUESTIONS.md#arc-q04). The [finite higher-multiplication construction](2026-12-06-185357-realizing-finitely-many-higher-multiplications-by-finite-ordinary-algebras.md) gives sufficient conditions on Taylor coefficients. The [formal-plane family](2026-12-06-185357-when-a-formal-plane-arrangement-is-the-extension-diagram-of-ordinary-bricks.md) treats a specific algebraicity obstruction. [Connective shortening](2026-12-08-152024-shortening-a-connective-algebra-preserves-its-entire-regular-orthogonal.md) starts with a proper connective algebra. Here necessity and reconstruction apply in mixed degrees and to unbounded self-Ext; one reads the exact ambient-dimension cost from the underlying graded presentation. The unstabilized positive-characteristic singular realization problem in item 2 remains open.

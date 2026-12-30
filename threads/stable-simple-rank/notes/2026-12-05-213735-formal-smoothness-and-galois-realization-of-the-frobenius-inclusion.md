# Galois realization and formal smoothness of the Frobenius inclusion

Date: 2026-12-05T21:37:35+09:00
Agent: Codex /root/frobeniusinclusion
Status: proved/agent, without independent or owner review.

Use the split, saturated [depth-two Frobenius extension](2026-12-05-210908-depth-two-frobenius-extensions-realizing-stable-equivalences.md) A⊂D. Write T for the external projective summand of the bimodule used there.

Kadison, *Infinite index subalgebras of depth two*, [arXiv:math/0607350v3](https://arxiv.org/abs/math/0607350v3), source `references/items/arxiv/math-0607350v3/source/arxiv-source.tex` lines 645–657 and 703–735, gives a bialgebroid-Galois realization. D is a right A-progenerator, hence balanced by the double centralizer theorem. Consequently the right bialgebroid (D⊗_A D)ᴬ over C_D(A) coacts on D with coinvariants precisely A, and the canonical map D⊗_A D→D⊗_{C_D(A)}(D⊗_A D)ᴬ is an isomorphism. The normality assertion at source lines 401–408 concerns contraction to the centralizer. The idempotent on T is full in D, since T is itself a right B-progenerator, so quotienting D by its generated ideal to remove the added projectives gives the zero algebra.

## Lifting representations through nilpotent ideals

Suppose A⊂E has an A-bimodule decomposition E=A⊕P with P projective over Aᵉ, and the multiplication E⊗_A E→E splits over Eᵉ. For every unital algebra D, nilpotent two-sided ideal J, map E→D/J and compatible lift A→D, there is a compatible algebra lift E→D. For J square-zero all lifts fixing A and the specified reduction form a single orbit under conjugation by the units 1+h with h∈J centralizing A. Its stabilizer is the subgroup centralizing E. This proves formal smoothness as a map of noncommutative algebras under A; in particular Rep_d(E)→Rep_d(A) is a smooth morphism of finite-type schemes for every d and every field. Matrix representations here have a specified basis.

For J²=0 lift the prescribed map first to a unital A-bilinear map σ:E→D using the splitting and Aᵉ-projectivity of P. The difference f(x,y)=σ(x)σ(y)−σ(xy) gives an A-relative Hochschild cocycle in J with its E-bimodule structure from the specified map modulo J. It vanishes with either variable in A. Write the separability element as Σuᵢ⊗vᵢ, with Σuᵢvᵢ=1. The A-bilinear map b(z)=Σuᵢf(vᵢ,z) vanishes on A. The cocycle identity on (vᵢ,x,y) and centrality of the separability element give

    f(x,y) = x b(y) − b(xy) + b(x) y.

Hence σ−b is multiplicative. If σ₁,σ₂ are two algebra lifts, their difference δ:E→J is an A-relative derivation. Applying the derivation identity to vᵢz and centrality as above gives δ(z)=z h−h z for h=Σuᵢδ(vᵢ). Since δ vanishes on A, h centralizes A. With J² zero conjugation by 1+h or its inverse identifies the lifts. Iterating successive powers proves existence for nilpotent J. For the usual representation schemes use D=Mat_d(R) for commutative Artinian lifting rings, and the infinitesimal criterion for a morphism locally of finite presentation.

The smooth restriction map need not carry degenerations backwards. For A=k[x]/(x³), let M=ker(A⊗ₖA→A) and take the syzygy equivalence. The right A-module M is free of rank two, so E=End_{Aᵒᵖ}(M)≅Mat₂(A). Its unique two-dimensional simple has restriction M⊗_A k≅(x)≅A/(x²). In Rep₂(A) this indecomposable degenerates to k² by scaling its single size-two Jordan block. Every two-dimensional E-representation is simple, hence k² has no E-action extending that A-action. The actual image of restriction omits the limiting semisimple point in this example. Thus the noncommutative lifting theorem controls formal neighborhoods at existing lifts and gives no valuative extension across arbitrary A-orbit closures.

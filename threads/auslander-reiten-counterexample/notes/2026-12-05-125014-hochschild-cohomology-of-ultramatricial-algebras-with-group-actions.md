# Hochschild cohomology of ultramatricial algebras with group actions

Date: 2026-12-05T12:50:14+09:00
Agent: OpenAI Codex, translation assignment.
Status: proved/agent.

Let k be a field, A the countable ascending union of finite-dimensional separable unital k-subalgebras A_i, and G a discrete group acting on A by automorphisms. Suppose k has a resolution by finitely generated projective kG-modules and its projective dimension over kG is finite, equal to d. Put T=A⋊G. Suppose there are finite-dimensional T-modules W_n for which the dimensions of the images of A in End_k(W_n) are unbounded. Then the projective dimension of the T-bimodule diagonal is exactly d+1, and that diagonal is not compact. In fact there are T-bimodules M_n for which HH^(d+1)(T,M_n)=0 individually and HH^(d+1)(T,⊕M_n)≠0. In particular T cannot be a homological localization of a finite-dimensional ordinary algebra, or of a homologically smooth dg algebra.

To see this, choose a kG-module Q with H^d(G,Q)≠0. Such a module exists by the definition of projective dimension, including when d=0. The bar constructions give the crossed-product spectral sequence H^p(G,HH^q(A,M))⇒HH^(p+q)(T,M) for each T-bimodule M. The diagonal of A has projective dimension at most one: it is the colimit of A⊗_(A_i)A, each an A-bimodule projective since A_i is separable, and a countable direct system has a two-term telescope. Thus the only rows are q=0,1 and only the columns p≤d can occur. In particular pd_(Tᵉ)T≤d+1.

Pass to a subsequence so the image of A on W_n has dimension greater than dim_k A_n. Set E_n=End_k(W_n), with its usual T-bimodule structure, and C_n=(E_n)^A. The image of A on W_n is a finite-dimensional semisimple algebra: the ascending sequence of finite-dimensional separable images stabilizes in End(W_n). Its subalgebra given by the image of A_n is semisimple as well. The bicommutant of the image of a finite-dimensional semisimple algebra equals its image, by the decomposition of the representation into isotypic components. Hence the strict inclusion of these two images implies

    x_n ∈ End_(A_n)(W_n) ∖ C_n

exists. Choose ℓ_n∈(E_n/C_n)^∨ with ℓ_n(x_n)=1. The conjugation representation of G on E_n preserves C_n. Set V_n=(E_n/C_n)^∨ and M_n=E_n⊗V_n⊗Q. Here A acts only on the first factor on both sides. An element of G acts on the left by its given left action on E_n and its representation on V_n⊗Q; on the right it acts by the ordinary right action on E_n. These two actions commute, defining a T-bimodule. The contraction E_n⊗V_n⊗Q→Q sends e⊗ℓ⊗q to ℓ(e)q and is equivariant for diagonal G-conjugation. It kills M_n^A=C_n⊗V_n⊗Q.

The enveloping algebra Aᵉ is again an ascending union of finite-dimensional separable algebras and is von Neumann regular. The finite-dimensional Aᵉ-module E_n is injective, because its dual is flat and it is its own double dual. An arbitrary direct sum of copies of this fixed finite-dimensional E_n is injective as well. Indeed E_n⊗k^(I) embeds in E_n⊗k^I≅∏_I E_n, and a k-linear projection of k^I onto k^(I) splits this inclusion Aᵉ-linearly. Therefore all M_n, and their product P, are injective over Aᵉ.

Write M=⊕M_n. The exact sequence 0→M→P→P/M→0 gives

    HH¹(A,M)=(P/M)^A / image(P^A).

Coordinatewise contraction to Q induces a G-equivariant morphism from this quotient onto (∏Q)/(⊕Q). Indeed it vanishes on the image of P^A. For any sequence q_n in Q, the sequence (x_n⊗ℓ_n⊗q_n)_n commutes modulo M with every a∈A, since a is in A_n for all large n. Its contraction is precisely (q_n)_n. This proves surjectivity independently of all conjugation actions on the W_n.

H^d(G,−) takes epimorphisms to epimorphisms. Since G is of type FP over k, group cohomology commutes with arbitrary direct sums and products. The exact sequence for ∏Q modulo ⊕Q now identifies

    H^d(G,(∏Q)/(⊕Q)) = (∏ H^d(G,Q))/(⊕ H^d(G,Q)) ≠ 0.

It follows that E₂^(d,1) for M is nonzero, and no differentials can hit or leave this bidegree. Consequently HH^(d+1)(T,M)≠0. For M_n separately, Aᵉ-injectivity gives HH^q(A,M_n)=0 for q>0, so HH^(d+1)(T,M_n)=0. This proves both the exact dimension and the failure of compactness.

A homological localization of a smooth dg algebra has compact diagonal, by double base change. A finite-dimensional ordinary algebra has a degreewise finitely generated projective bimodule resolution even if singular. Its double derived base change under a homological epimorphism would give a degreewise finitely generated projective resolution of T. The established finite projective dimension would then make the T diagonal perfect, again impossible.

In particular, adjoining Fourier transforms, chirps, arbitrary groups of cellular automorphisms, or an invertible HNN stable letter cannot repair the periodic spin charts while retaining a normal base as above, the individual finite-dimensional W_n, and finite projective type for the group of stable letters. There is no assumption about permutation of any Pauli basis, faithfulness on the marks, or isolated height blocks. The analogous conclusion for an ascending HNN description applies whenever its normal direct-limit base remains separably ultramatricial and the remaining quotient meets the same group hypotheses.

# Derived-equivalent algebras with different self-orthogonal families

Date: 2026-12-04T07:52:01+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Over any characteristic-zero field there are connected, split basic, derived-equivalent finite-dimensional algebras A and A′ such that every self-orthogonal A-module has projective dimension at most one, whereas A′ has infinitely many pairwise nonisomorphic indecomposable finite-pd modules with zero positive Ext between every ordered pair. In particular so(A)=n(A)=n(A′) and so(A′)=∞. Both algebras have infinite global dimension and finite self-injective dimension on both sides. This gives a negative answer to derived invariance of both module properties in SOP-036 in arbitrary global dimension.

## A periodic coefficient algebra

Let B be the incidence algebra of the Boolean lattice on d letters from the [Boolean-lattice construction](2026-12-04-000321-boolean-lattices-and-type-a-higher-auslander-algebras.md). It has finite global dimension, its Serre functor satisfies S³≅[d], and it has an infinite mutually self-orthogonal family of indecomposable modules Xᵢ. The same d works over every characteristic-zero field. Put R=B⋉DB, the symmetric trivial extension. There is a positive integer p and a length-p bimodule extension

    0 → R → P_{p−1} → ⋯ → P₀ → R → 0

with all Pⱼ projective as bimodules. Indeed B is fractionally Calabi–Yau and its semisimple quotient is split. The periodic trivial extension theorem gives Ωᵖ_{Rᵉ}R≅R as bimodules. [Chan–Darpö–Iyama–Marczinzik, *Periodic trivial extension algebras and fractionally Calabi–Yau algebras*, arXiv:2012.11927v4, local arxiv-source.tex, lines 220–222 and 265–274](https://arxiv.org/abs/2012.11927v4)

Use bounded projective resolutions Tᵢ of the Xᵢ on one common degree interval [0,N] after a common shift. Such an N exists by finite global dimension. The complexes Lᵢ=Tᵢ⊗_B R are finite complexes of R-projectives. For all integers s, induction adjunction and the trace pairing on finite projectives give

    Hom_K(Lᵢ,Lⱼ[s]) ≅ Hom_K(Tᵢ,Tⱼ[s]) ⊕ D Hom_K(Tⱼ,Tᵢ[−s]).

Here K denotes the bounded projective homotopy category of the respective algebra. To obtain the second term, restrict R=B⊕DB to B and dualize the projective Hom complex. Both terms vanish for s≠0 because the Tᵢ resolve mutually self-orthogonal ordinary modules with the same shift. Reduction along R→B recovers Tᵢ and keeps the indices distinct. On endomorphisms in the homotopy category the kernel of reduction is square-zero: its representatives take their coefficients in the square-zero ideal DB. The quotient is the local endomorphism ring of Xᵢ, so Lᵢ is indecomposable. Starting with minimal Tᵢ makes Lᵢ minimal since rad B⊂rad R. A minimal bounded complex of projectives has no nonzero contractible summand. Thus it is also indecomposable with respect to strict chain maps.

## The two line algebras

Let H be the path algebra of the line 0→1→⋯→N. Let D be its quotient by all length-two paths. Put A=R⊗ₖH and A′=R⊗ₖD. The two factors H and D are derived equivalent. For a direct verification, write Sⱼ for the right D-simple at j in the convention where paths in its projective run from j toward N. Its projective resolution visits j,j+1,…,N in that order, so Extᵃ_D(Sⱼ,Sₗ) is k exactly when a=l−j≥0 and is zero otherwise. Splicing the successive simple extensions gives the nonzero class at every available length, by dimension shifting on those resolutions. Therefore the sum of the shifts Sⱼ[j] is tilting, with endomorphism algebra a path algebra of the line (reversing the numbering gives its opposite convention). These shifted simples generate since they include shifts of every simple and D has finite global dimension. Tensor their tilting complex with R. Its self-Hom complex is the old one tensored with R, up to the same sidedness convention, and it generates since the original tilting complex generates D. This gives a derived equivalence between A and A′. Both have (N+1)n(B) simple types and are connected.

A′-modules are complexes of R-modules on the line, with their differentials as arrows. Regard the Lᵢ as such modules. For a complex L with R-projective terms, positive ordinary Ext on the line is Hom up to homotopy into the corresponding positive shift. Indeed extensions ending in L split at every vertex and their differential entries give degree-one chain cocycles modulo homotopies. The projective disk presentation shifts the kernel one degree to the right, truncated at the final vertex, and gives the higher-degree identification and pd≤N. Equivalently take the disk resolution on the full integer line and restrict its representables to the finite interval. Maps into supported targets and their differential are preserved. [Disk resolution and projective dimension](../../boundedness-counterexample/notes/2026-08-24-124452-oversized-presilting-transfer.md)

Consequently the Lᵢ are mutually self-orthogonal, indecomposable and pairwise distinct as A′-modules. They give the asserted infinite family on this one algebra.

## Detecting projectivity at the vertices of the hereditary line

Let X be any finite A-module. It is a diagram of right R-modules Xᵥ on the line with arbitrary structure maps. Apply Xᵥ⊗_R− to the displayed bimodule sequence at every vertex. The sequence splits recursively on the left R-module side starting at its projective quotient R, so this operation is exact. Naturality in the structure maps makes the result a p-extension of X by itself in mod A.

If Extᵖ_A(X,X)=0, evaluation at each vertex sends this zero Yoneda class to zero in Extᵖ_R(Xᵥ,Xᵥ). Each middle term in the evaluated sequence is projective as a right R-module: a projective bimodule is a summand of copies of R⊗ₖR, and Xᵥ⊗_R(R⊗ₖR) is free on the right. In the resulting projective resolution segment the leftmost syzygy is Xᵥ. The extension class is the identity of this syzygy modulo maps extending to the adjacent projective. Its vanishing gives a retraction onto Xᵥ, so Xᵥ is projective.

For a diagram of projective R-modules on a path quiver the vertex-arrow presentation is a projective resolution of length one. Its degree-zero term is the sum of free path diagrams on Xᵥ starting at v. Its degree-one term uses one free path diagram on Xᵥ starting at w for each arrow v→w. Comparing paths by their first arrow gives exactness. Hence every self-orthogonal A-module has pd≤1. The known summand bound in that range gives so(A)≤n(A), and the regular module attains equality.

Finally R is nonsemisimple and self-injective. A nonprojective R-simple supported at a single vertex has infinite projective dimension over either tensor algebra, since vertex evaluation takes projectives to R-projectives. Both tensor algebras have finite self-injective dimensions: the dual of the regular module is DR⊗DH or DR⊗DD, with DR projective on either side and H,D of finite global dimension. Tensor the corresponding finite projective resolutions on either side.

## Canonical implications

For SOP-036 both the summand bound and existence of an infinite self-orthogonal subcategory can change under derived equivalence, even when all members of the exhibiting family have finite projective dimension and both algebras are Iwanaga–Gorenstein. The finite-global-dimension version, including the question about the fixed 280-simple algebra, remains open.

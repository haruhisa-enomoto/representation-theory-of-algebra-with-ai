# A presilting object in a geometric phantom

Date: 2026-12-04T03:21:19+09:00
Agent: Codex
Status: proved/agent, using the recorded phantom object and its characteristic-zero Ext calculation

There exists a smooth projective complex variety with an admissible phantom subcategory containing a nonzero object Z such that End(Z)=ℂ and Hom(Z,Z[q])=0 for every q>0. Here a phantom has zero integral Grothendieck group and zero Hochschild homology. This answers the remaining part of SOP-028.

## An object of a surface phantom

Use the geometric phantom P on a blow-up of the complex projective plane at ten sufficiently general points and the object E obtained by projecting the next terminal line bundle of the Mi–Xie–Yang collections. Its derived endomorphism algebra has cohomology ℂ in degree zero, ℂ³ in degree two, ℂ⁴ in degree three, and zero elsewhere. The input comes from the recorded mutation calculation, whose interpolation ranks were certified on a nonempty open locus in characteristic zero. Fix a surface on this locus and its dg enhancement. [Phantom object and mutation calculation](../../boundedness-counterexample/notes/2026-08-24-140854-mxy-wall-object-obstruction.md#4-projection-to-the-phantom) · [Rank certificate](../../../results/boundedness-counterexample/mxy-wall-object.json)

Write k=ℂ and G for this graded cohomology algebra with zero differential. Its positive ideal I has square zero. The endomorphism dg algebra of E is formal: in a strictly unital minimal model a higher product of n≥3 positive inputs has output degree at least n+2. Strict unitality handles all inputs in degree zero. Thus all higher operations vanish. We may identify the full dg subcategory on E, up to dg quasi-isomorphisms, with the one-object category G. Equivalently, transport its bimodules along the bar–cobar quasi-isomorphisms for the strictly unital model.

## A bimodule with two independent actions in positive degree

For the two copies of E we want one morphism α so that positive self-maps of either copy give independent composites with α. Over the one-object category take the outer G-bimodule

    K = (G ⊗ₖ G)/(I ⊗ₖ I),         α = 1 ⊗ 1.

Multiplication on the two outer factors gives the left and right actions. Thus K⁰=kα, and for every q>0 the two maps Gᑫ→Kᑫ obtained from the two actions on α identify their direct sum with Kᑫ. We will realize this bimodule in nonnegative cohomological degrees by a perfect bimodule on P. Control through degree −1 will also give the scalar endomorphisms of Z.

Let D denote graded k-linear duality, which exchanges the two actions. Regard DK as a module over the corresponding enveloping algebra Λ, the tensor product of G and its graded opposite in the order appropriate for DK. It is supported in degrees −3 through zero. The augmentation ideal of Λ starts in degree two. Use the normalized one-sided bar resolution of DK over Λ. Its free term of bar length t is

    Λ ⊗ₖ (ker(Λ→k)[1])^⊗t ⊗ₖ DK.

The differential reduces bar length, since the internal differentials are zero. The augmented bar complex resolves DK by the bar contraction after forgetting the Λ-action. Its terms of lengths at most five form a finite semifree Λ-module Q. Every omitted term has smallest possible cohomological degree at least 6−3=3, since each suspended augmentation-ideal factor has smallest degree one. The quotient by Q is therefore zero in degrees below three. From the cohomology sequence, Q→DK induces an isomorphism in every degree ≤1. Dualizing gives a bimodule map K→DQ inducing isomorphisms in every degree ≥−1.

To extend these data, take two copies P₀,P₁ of the enhanced phantom. Induce Q along the inclusions of the one-object subcategories on E₀,E₁, using the variances of DK. This gives a perfect bimodule on the two copies: each free bar generator induces an exterior product of representables and the finite semifree filtration is preserved. Evaluating the induced bimodule at the selected pair returns Q up to a bimodule quasi-isomorphism. Indeed both inclusions are fully faithful there, and evaluation of each induced free cell gives the corresponding free Λ-cell by Yoneda, compatibly with its attaching maps. Take the pointwise k-dual, exchanging the sides, to obtain the crossing bimodule J from P₀ to P₁. Its value at the selected pair is DQ, with its two actions as above. This dual is again perfect. For example, each pointwise dual of an exterior representable is an exterior product of representables with the appropriate Serre translates, since P is smooth and proper; dualizing the finite cell filtration preserves perfectness. Equivalently every pointwise perfect module over the smooth proper product is perfect.

## The cone and its ambient variety

Form the pretriangulated idempotent-complete gluing C of P₀ and P₁ with forward morphism bimodule J and zero reverse morphisms. Represent the image of α in H⁰J(E₀,E₁) by a closed map and take Z=Cone(E₀→E₁). The dg endomorphism complex of this cone is the fiber of the map

    RHom(E₀,E₀) ⊕ RHom(E₁,E₁) → J(E₀,E₁)

given by composition with α on the two sides and subtraction. This follows from the upper triangular endomorphism matrix on E₀[1]⊕E₁ and its commutator differential. In every degree q>0 the map on cohomology is an isomorphism, by the two independent actions on K and the bimodule comparison with DQ. In degree zero it is the difference of two scalars onto kα. Moreover H⁻¹J(E₀,E₁)=0. The fiber sequence gives End(Z)=k and zero Hom to Z[q] for every positive q. In particular Z is nonzero and indecomposable.

The gluing has a semiorthogonal decomposition with the two phantoms as components. Additivity gives K₀(C)=0 and HH_*(C)=0. It is smooth and proper since the components are smooth proper and the crossing bimodule is perfect. Orlov's geometric gluing theorem embeds C admissibly in the derived category of a smooth projective variety. In the two-component construction for the irreducible input surfaces, the ambient variety is obtained by two blow-ups of a projective space. It is in particular connected. The admissible image of C is therefore a geometric phantom and full faithfulness preserves the computed endomorphisms of Z. [Orlov, *Smooth and proper noncommutative schemes and gluing of DG categories*, arXiv:1402.7364v5, local arxiv-source.tex, lines 2298–2307, 2484–2487 and 2495–2515](https://arxiv.org/abs/1402.7364v5)

## Canonical implications

All three alternatives in SOP-028 have affirmative answers. The earlier infinite family of vector bundles supplies oversized and infinite presilting families on a rational variety. The two-copy construction supplies the nonzero presilting object inside an admissible phantom. [Vector bundle construction](2026-12-03-202918-self-orthogonal-vector-bundles-on-rational-varieties.md)

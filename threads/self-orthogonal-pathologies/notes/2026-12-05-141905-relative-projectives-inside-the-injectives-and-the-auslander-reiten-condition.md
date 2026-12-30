# When the relative projectives are among the relative injectives

Date: 2026-12-05T14:19:05+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Here is a criterion for two of the relative counting phenomena. Work over a field k. Fix a positive integer p and a cardinal r>0. The following existence statements are equivalent.

1. There is a full, extension- and summand-closed subcategory of finite modules over a finite-dimensional k-algebra, with enough relative projectives and injectives. It has exactly p projective types, all of them injective, and exactly r further indecomposable injective types.
2. There is a finite-dimensional k-algebra B with p simple types and a family of r pairwise nonisomorphic indecomposable nonprojective B-modules Zᵢ such that

       Extᵐ_B(Zᵢ,B)=0,       Extᵐ_B(Zᵢ,Zⱼ)=0           (m>0, all i,j).

3. The exact subcategory in the first assertion occurs in finite modules over a three-simple algebra of global dimension two.

For r=1, assertion 2 is exactly the existence of a nonprojective indecomposable violating the Auslander–Reiten projectivity criterion. Thus the finite unequal-count question already has a class-specific construction from a single such module. For infinitely many extra injectives, the same argument explains what one needs simultaneously of the different labels. Equality of the counts without the containment hypothesis is a broader question.

## From the exact category to the algebra

Use left modules. Choose a basic additive generator P of the relative projectives and put B=End(P)ᵒᵖ. It is finite dimensional with exactly p simple types. The functor H=Hom(P,−) takes each conflation to a short exact sequence of finite B-modules, and identifies add P with the finite projective B-modules. Each object Y has a projective presentation inside the exact category: first choose a deflation P₀→Y from add P, then a deflation from add P onto its kernel. This proves that H is fully faithful. Indeed a map HY→HZ lifts on the presented projectives to a map P₀→Z. The lift kills the kernel since it kills a deflation from a projective onto that kernel. It induces Y→Z. Vanishing after H likewise forces vanishing after an admissible epimorphism from add P and hence before applying H.

A projective resolution obtained by continuing this construction is still a projective resolution after applying H. For a relative injective J, the Hom complex from such a resolution to HJ is exact in positive degrees: each syzygy conflation remains exact under Hom(−,J). Thus Extᵐ_B(HY,HJ)=0 in those degrees for every Y in the category. Apply this to the extra indecomposable injectives and to P, which is injective by assumption. Full faithfulness and the identification on projectives show that the extra types stay indecomposable, distinct and nonprojective. This gives precisely assertion 2.

## From a module to an exact category

Let W be the additive summand closure of B and the Zᵢ in mod B. Form E by adjoining all extensions, direct summands and kernels of epimorphisms to W. Since W contains the projectives, E has enough projectives and its projective types are exactly the p projective B-modules: a relatively projective object splits off its ordinary projective cover. Ordinary positive Ext from E into W vanishes, since the left positive perpendicular of W is resolving. In particular the objects of W are relatively injective.

To see that these suffice for embeddings, E is the summand closure of modules with a finite filtration by projectives and the syzygies ΩⁿZᵢ, n≥0. The horseshoe lemma shows that this extension- and summand-closure is closed under syzygies. Pulling back a projective cover along an epimorphism then gives closure under its kernel. The generator Zᵢ embeds in itself. For n≥1 the projective-cover sequence

    0 → Ωⁿ Zᵢ → P′ → Ωⁿ⁻¹ Zᵢ → 0

embeds its next syzygy in the relative injective P′. The class of objects admitting an embedding into W with cokernel in E is closed under extensions and summands. For extensions, push out along such an embedding of the subobject. The resulting extension splits by relative injectivity, and embedding the quotient into another object of W gives the desired embedding of the middle term. For a summand, restricting the embedding of a direct sum gives a cokernel which is an extension of the old cokernel by the other summand. Therefore E has enough injectives. Any further relative injective would split off its embedding in W, proving exactly the asserted list. This direction is the original resolving-closure argument. [Resolving closure and enough injectives](../../enomoto-questions/notes/2026-10-08-230244-eno004-resolving-realization-and-finiteness.md)

Finally apply the three-vertex algebra with B on every forward step and multiplication as composition. The image of mod B under its constant-diagram functor preserves and reflects all short exact sequences between its objects, is extension- and summand-closed, and has exactly the same relative projective and injective types. Since r>0, B has dimension greater than one, so that algebra has global dimension two. This proves 2⇒3, and 3⇒1 is immediate. [Finite-dimensional realization](2026-12-05-134519-a-finite-chain-of-multiplication-tables-preserves-truncated-extensions.md)

## Six projectives and seven injectives

For an instance over both ℚ and ℂ, take the split rational algebra B of dimension 520 on six simple types with a finite nonprojective module N satisfying Extᵐ_B(N,N⊕B)=0 for all m>0. Select one nonprojective indecomposable summand Z. Flat scalar extension preserves every indicated vanishing degree by degree. If N became projective over ℂ, a finite projective presentation over ℚ would split over ℂ and hence over ℚ, since existence of the splitting is a consistent finite linear system. Thus one can select a nonprojective indecomposable summand over each field. Absolute indecomposability of the particular rational summand is unnecessary. The algebra stays split with six simple types. [Six-simple rational input](../../auslander-reiten-counterexample/notes/2026-12-05-140354-identifying-the-two-middle-vertices-and-a-520-dimensional-arc-algebra.md)

The resulting category has **six** relative projective types and **seven** relative injective types. Its three-simple ambient algebra in assertion 3 has dimension **1,563** and global dimension **2**, since there are three copies of the 520-dimensional multiplication table and three diagonal scalars. Alternatively its exact structure embeds in a three-level point-line poset. The earlier 50-simple input supplies the countably infinite case. [Point-line incidences](2026-12-05-135754-point-and-line-incidences-realize-exact-categories-in-global-dimension-two.md) · [Simultaneous family and the two counts](2026-12-05-130439-syzygy-intervals-and-unequal-counts-of-relative-injectives-and-projectives.md)

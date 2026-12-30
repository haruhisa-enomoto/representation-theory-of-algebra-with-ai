# Indecomposable presilting complexes of class zero

Date: 2026-12-03T20:55:30+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-029).** Over every field k there is a connected finite-dimensional algebra of finite global dimension with a nonzero indecomposable presilting complex of class zero in integral K₀. More precisely, for each positive integer b one such algebra admits b perfect complexes Zᵢ with

    [Zᵢ] = 0,       Hom⁰(Zᵢ,Zⱼ) = k if i=j and 0 otherwise,
    Homᵖ(Zᵢ,Zⱼ) = 0 for all p > 0,       Hom⁻¹(Zᵢ,Zᵢ) ≠ 0.

Over every characteristic-zero field and every field of positive transcendence degree over 𝔽ₚ, one algebra admits an infinite family satisfying these formulas. In characteristic zero its global dimension can be taken at most 138. The endomorphism calculation implies absolute indecomposability. Over ℂ the infinite family also occurs in the derived category of a smooth projective variety.

Write per A = Kᵇ(proj A) for perfect complexes of right modules, and Homᵖ(X,Y) = Hom(X,Y[p]). The construction first removes maps factoring through specified projectives. A two-term complex over a four-vertex algebra then makes an alternating sum of Grothendieck classes the class of a single indecomposable object.

## Removing maps through projectives

Let A have finite global dimension, let Q=eA for an idempotent e, and suppose S=eAe also has finite global dimension. Suppose finite modules Mᵢ have zero mutual positive Ext and Extᵖ_A(Mᵢ,Q)=0 for p>0. For each i form the evaluation triangle

    Lᵢ = (Mᵢe) ⊗ᴸ_S eA  →  Mᵢ  →  Yᵢ  →  Lᵢ[1],

where ⊗ᴸ denotes the derived tensor product and add Q consists of summands of finite direct sums of Q. Resolving Mᵢe over S puts Lᵢ in nonpositive degrees with terms in add Q. Evaluation becomes an isomorphism after applying (−)e, so Homᵖ(Q,Yᵢ)=0 for every integer p. The same vanishing holds with Lⱼ in the first argument. The triangle for i gives Homᵖ(Yᵢ,Yⱼ) ≅ Homᵖ(Mᵢ,Yⱼ).

For p>0 we have Homᵖ(Mᵢ,Lⱼ)=0. Indeed the successive terms in the degree filtration are shifts Q′[a] with Q′ in add Q and a ≥ 0. The same filtration shows that each degree-zero map Mᵢ → Lⱼ factors through its term in degree zero, since terms in strictly negative degrees have a>0. Conversely every map Q → Mⱼ lifts to Lⱼ by the evaluation triangle. Applying Hom(Mᵢ,−) to that triangle now gives

    Homᵖ(Yᵢ,Yⱼ) = 0  for p>0,
    Hom⁰(Yᵢ,Yⱼ) ≅ Hom_A(Mᵢ,Mⱼ) / {maps factoring through add Q}.

The assignment [Mᵢ] ↦ [Yᵢ] is given by one homomorphism on integral K₀, the identity minus restriction to e followed by derived tensor with eA. Consequently every linear relation among the input classes persists.

In characteristic zero use the 142-simple connected factor A of the 35-level interval, with its modules Mᵢ=Uᵢ and Q the sum of their seven projective cover types. The quiver is directed, so every corner at a set of vertices is still directed and has finite global dimension. The interval calculation gives the required positive Ext vanishings. Between different Uᵢ every map factors through a graded projective. On Uᵢ the quotient by these maps is k. Each such factorization lifts through the full graded projective cover of its target, which lies in add Q in the interval. Thus the displayed degree-zero Hom is k on the diagonal and zero off it. The classes [Uᵢ] are of the form c+i b+5i²h with c,b,h fixed, so the [Yᵢ] lie in a subgroup of rank at most three. Exchange sequences and the seven projectives · [Integral class formula](../../boundedness-counterexample/CLAIMS.md#107-integral-obstructions-to-tilting-completion-on-pairs-of-summands)

## A two-term complex on which an involution negates the class

Let H be the path algebra of the oriented four-cycle with arrows aᵢ from i to i+1, indices modulo four, and relations a₁a₂ = a₃a₀ = 0. Read paths from left to right and put Pᵢ = eᵢH. For even i the radical of Pᵢ is Pᵢ₊₁. For odd i its radical is the simple at i+1. Hence the even simples have projective dimension one and the odd simples have projective dimension two.

Let N have P₀ in degree −1, P₂ in degree zero, and differential given by the path a₂a₃. Rotation ρ by two vertices preserves the relations. We have

    [ρN] = −[N]    in K₀(per H).

Both projectives have scalar endomorphisms. In either direction the Hom between them is spanned by the corresponding length-two path, and the two composites are zero. Thus the chain endomorphisms of N are the scalars. In its endomorphism complex the entire degree-one space is hit by the differential from degree zero, and the reverse path represents a nonzero class in degree −1. This gives Hom⁰(N,N)=k, Hom⁻¹(N,N)=k and Homᵖ(N,N)=0 for p>0. For either choice N′=N or ρN we have Homᵖ(N,N′)=0 for p>1 by the two-term support.

## The alternating sum as one indecomposable complex

Suppose the Yᵢ in per A have zero positive Hom between every ordered pair, scalar endomorphisms and zero degree-zero Hom between distinct members. Take m ≥ 2 greater than the rational rank of their classes. Split the indices into disjoint blocks of size m. For each block t let Wₜ be the ordered external tensor product of its Yᵢ over k. Set

    T = A^⊗m ⊗ₖ H,                 Γ = T ⋊ Sₘ,
    Zₜ = (Wₜ ⊠ N) ⊗_T Γ.

The symmetric group permutes the A factors. On H an even permutation acts trivially and an odd permutation acts by ρ. The action on complexes uses the usual signs for permuting tensor factors. Induction preserves perfect complexes since Γ is free over T. This uses the permutation induction of the equal-dimension-vector construction, with the additional H factor recording the parity on K₀. [Earlier permutation construction](2026-12-03-153508-indecomposable-self-orthogonal-modules-of-one-dimension-vector.md#two-indecomposables-of-the-same-class)

Restriction of an induced complex is the sum of its translates. Thus Homᵖ(Zₛ,Zₜ) is the direct sum over g ∈ Sₘ of Homᵖ_T(Wₛ ⊠ N, g(Wₜ ⊠ N)). The Hom complex between bounded external products of finite projectives is the tensor product of the factor Hom complexes. By Künneth, if the two words in the Yᵢ differ in j positions, their Hom vanishes in all degrees greater than −j. Each mismatched position contributes at most degree −1, and each matched position at most zero.

Between distinct blocks all m positions differ. Within one block a nonidentity permutation changes at least two positions. The H factor adds at most one degree, so none of these terms contributes in degree zero or higher. For s=t and g=1 the summand has zero positive Hom and degree-zero Hom k, since Wₜ and N are presilting with scalar endomorphisms. It also contains Hom⁰(Wₜ,Wₜ) ⊗ Hom⁻¹(N,N) in degree −1. This proves the entire Hom assertion, including nonvanishing and indecomposability of Zₜ.

For the class calculation, exterior alternation of the m input classes is zero over ℚ because they span a space of dimension less than m. The external product induces a multilinear map on K₀. Using [ρN]=−[N] therefore gives

    ∑_(g∈Sₘ) [g(Wₜ ⊠ N)] = (∑_(g∈Sₘ) sign(g)[gWₜ]) ⊠ [N] = 0.

The equality holds integrally because the Grothendieck group of perfect complexes of a finite-dimensional algebra is free on its indecomposable projectives, by the alternating sum of projective terms. Applying induction gives m!·[Zₜ]=0 in K₀(per Γ), since induction takes each translate of Wₜ ⊠ N to a complex isomorphic to Zₜ. This group too is free, so [Zₜ]=0. Both uses of torsion-freeness are valid when the characteristic divides m!.

In characteristic zero take m=4. The input A is split basic of global dimension at most 34. The simples of T are external products of simples because the semisimple quotients of A and H are split. Tensoring their resolutions gives gl.dim T ≤ 4·34+2 = 138. Since 24 is invertible, the multiplication map from the induced restriction of a Γ-module back to the module has the Γ-linear section x ↦ (1/24)∑_g xg⁻¹ ⊗ g. Induction is exact and preserves projectives, so gl.dim Γ ≤ 138. Some connected direct factor supports infinitely many Zₜ, and passage to that factor preserves the Hom groups and zero classes.

## Other fields

In characteristic p start over a field k with an element of infinite multiplicative order, equivalently of positive transcendence degree over 𝔽ₚ. The positive-characteristic interval construction gives a split directed algebra A with 1,592 simples over F=k in characteristic two and F=k(√−1) otherwise. Use the indecomposable nonprojective summands of its normalized graded cycles as Mᵢ, before restriction of the algebra to k. They are graded Gorenstein-projective, with mutually vanishing positive Ext, stable endomorphisms F, and zero stable Hom between distinct indices. Their covers are summands of the full shifted projective terms mapping onto the cycles, all supported in the fixed 199-level interval. Only finitely many projective types occur in those covers. Let Q be their basic sum. The interval Ext comparison gives Extᵖ_A(Mᵢ,Q)=0 for p>0, and maps factoring through any graded projective again lift through the target's cover. The evaluation triangles therefore give the same degree-zero and positive Hom formulas over F. Now m=1,593 suffices for the class relation by the rank of K₀(per A). [Positive-characteristic cycles, full projective terms and interval comparison](2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md#infinitely-many-syzygies-in-199-levels)

Two operations finish the field argument. First, perfect complexes as above over a finite Galois extension F/k can be descended after taking external products. Tensor all conjugates of the F-algebra Γ, one factor for each element of Gal(F/k), and likewise tensor all conjugates of each Zᵢ. These tensor products have semilinear descent data permuting the factors, with the complex signs. The descended algebra is finite-dimensional over k. The descended terms are finite projective by faithfully flat descent. After extension to F, Künneth gives the same positive and degree-zero Hom, and a nonzero degree −1 summand on the diagonal. These properties descend by flat base change for perfect Hom. The external product class is zero since each factor class is zero. Restriction after extension multiplies K₀ by [F:k], so the class downstairs is zero by torsion-freeness.

Second, any finite-dimensional algebra C occurs as an idempotent corner of an algebra D of finite global dimension. Let J be the radical of C, let ℓ be its Loewy length, and set

    D = End_C(⊕_{j=1}^ℓ C/Jʲ)

using right modules. The idempotent f for the summand C gives fDf ≅ C, and Auslander's finite-global-dimension theorem applies to D. Tensoring with fD identifies morphisms between copies of the generator C with those between copies of fD, hence identifies the Hom complexes between bounded complexes of their finite sums and summands. The resulting fully faithful functor per C → per D preserves zero classes. This applies even when the characteristic divides the group order in the construction of Γ. To obtain a connected ambient algebra, adjoin a source to D by the upper triangular matrix algebra with diagonal k,D and upper entry the regular right D-module. The same corner argument embeds per D. The old projectives are still projective, the new simple has projective syzygy D, and the source is joined to every component. [Auslander's construction and Tsukamoto's global-dimension bound, arXiv:1805.08085v2, TeX lines 169–171 and 511–521](https://arxiv.org/abs/1805.08085v2)

For the finite assertion over an arbitrary field of characteristic p, start over an algebraic closure of 𝔽ₚ(t) and select the desired finite number of Zᵢ. Spread out the algebra, the projective complexes and their Hom data over a finitely generated 𝔽ₚ-subalgebra. Concretely, give the algebra in a basis, each projective term by an idempotent on a finite free module, and each differential by a matrix. Since [Zᵢ]=0, its even and odd terms have isomorphic direct sums as projectives by Krull–Schmidt. Include one such isomorphism and its inverse in the data. The termwise Hom spaces are images of idempotents on matrix spaces. After localizing the coefficient ring, choose bases for these images and invert a maximal nonzero minor of each positive-rank Hom differential for every ordered pair. All larger minors already vanish. This preserves every cohomology dimension as well as the integral class equalities in every fiber and after every residue field extension. A closed point gives a finite field k₀. For the given ground field k, pass to the finite Galois compositum F=kk₀ inside an algebraic closure of k and apply the two operations above. [Finite specialization for the interval examples](../../boundedness-counterexample/notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md#passage-to-a-finite-residue-field)

## Geometric consequence

Over ℂ the finite-dimensional algebra Γ has separable semisimple quotient. Orlov's geometric realization embeds per Γ fully faithfully into the perfect complexes on a smooth projective scheme with a full separable semi-exceptional collection. Splitting the matrix blocks of its endomorphism algebras gives a full exceptional collection over ℂ. The embedding preserves the Hom formulas, and the integral classes of the images are zero by functoriality. One connected component contains infinitely many of these indecomposables and is a smooth projective variety. Whether an admissible geometric phantom contains such an object remains open. [Orlov, *Finite-dimensional differential graded algebras and their geometric realizations*, Theorem 3.3, arXiv:1907.08162v2, TeX lines 1800–1811](https://arxiv.org/abs/1907.08162v2) · [SOP-028](../QUESTIONS.md#sop-028)

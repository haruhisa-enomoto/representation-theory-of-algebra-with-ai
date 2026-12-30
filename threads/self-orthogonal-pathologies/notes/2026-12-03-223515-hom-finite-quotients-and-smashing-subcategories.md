# Hom-finite quotients and a smashing subcategory in global dimension two

Date: 2026-12-03T22:35:15+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Both questions in SOP-033 have affirmative answers. Quotienting perfect complexes by a single perfect self-orthogonal module always gives finite-dimensional Hom spaces. Over every field of positive characteristic there is a finite-dimensional incidence algebra of global dimension two whose unbounded derived category has a smashing subcategory that its perfect complexes do not generate. We also realize such a subcategory inside the localizing category of an oversized self-orthogonal module over a connected algebra of finite global dimension. [SOP-033](../QUESTIONS.md#sop-033)

Write D(R) for the unbounded derived category of right R-modules, per R for its compact objects, and Loc for closure under shifts, triangles and coproducts. A localizing subcategory is smashing if its inclusion has a coproduct-preserving right adjoint. Equivalently, its Verdier quotient functor has a coproduct-preserving fully faithful right adjoint. Compact generation in the telescope assertion means generation by objects compact in D(R). For a finite module W, write |W| for the number of isomorphism classes of its indecomposable summands. It is oversized when this exceeds the number n(R) of simple module types.

## Hom in the perfect quotient

Let A be a finite-dimensional algebra over a field k. In fact, for every presilting object P of per A the quotient by thick(P) is Hom-finite. Here presilting means Hom(P,P[i]) = 0 for i > 0. The subcategory add P has left and right approximations, obtained from bases of the finite-dimensional Hom spaces. For any X in per A, both Hom(X,P[i]) and Hom(P,X[i]) vanish for i sufficiently large, since both complexes are bounded projectives. These are the hypotheses of Iyama–Yang's silting reduction. They identify the Verdier quotient with the additive quotient of a full subcategory of per A by the maps factoring through add P. Each morphism space is consequently a quotient of a finite-dimensional space. [Iyama–Yang, *Silting reduction and Calabi–Yau reduction of triangulated categories*, arXiv:1408.2678v5, TeX lines 619–638](https://arxiv.org/abs/1408.2678v5)

For a finite self-orthogonal module M of finite projective dimension there is also control over shifts. Let B = End_A(M), acting on the left of M by evaluation, and consider the adjunction

    F = − ⊗ᴸ_B M : D(B) ⇄ D(A) : G = RHom_A(M,−).

The unit is an isomorphism on B by self-orthogonality. Both functors preserve coproducts, since M is perfect over A. The unit is therefore an isomorphism everywhere, and F identifies D(B) with Loc(M). For Y in per A let LY be the cone of the counit FGY → Y. Applying G shows that LY is right orthogonal to Loc(M), so it represents Y in the quotient by Loc(M). Neeman's finite localization theorem embeds per A / thick(M) fully faithfully in this unbounded quotient. [Krause, *Localization theory for triangulated categories*, arXiv:0806.1324v2, TeX lines 2040–2060, 2298–2300](https://arxiv.org/abs/0806.1324v2)

Writing q for the projection on perfect objects gives

    Hom(qX,qY[i]) ≅ Hom_D(A)(X,LY[i]).

The right B-complex GY has bounded, finite-dimensional cohomology. Over the finite-dimensional algebra B it has a bounded-above resolution by finitely generated projectives, obtained by resolving successively from the highest cohomology degree. Tensoring this resolution with M gives a bounded-above complex of finite-dimensional A-modules. The counit triangle now shows that Hⁱ(LY) is finite-dimensional in every degree and vanishes for i sufficiently large. This proves the same assertions about the displayed Hom for X = A. The class of X satisfying them for fixed Y is thick, so they hold for all X in per A.

For finite gl.dim A and oversized M, put DA = Hom_k(A,k). The counit triangle for Y = DA identifies Hom(qA,qDA[−j]) with Torᴮ_(j−1)(DM,M) for j ≥ 2. These groups are nonzero for infinitely many j by the endomorphism-side obstruction. Thus even this fixed pair has finite-dimensional Hom at every shift and infinite-dimensional total graded Hom. [Endomorphism-side self-extensions and the derived quotient](../../boundedness-counterexample/notes/2026-12-02-224542-replication-endomorphism-action-and-rigid-orbits.md#infinite-self-extensions-over-the-endomorphism-algebra)

For an infinite family of pairwise nonisomorphic perfect indecomposable modules with all mutual positive Ext zero, the family compactly generates its own localizing closure. Any single compact generator would belong to thick(W) for some finite sum W of family members, by finite localization. Choose a further member U. The categories thick(W) and thick(W ⊕ U) are equivalent to the perfect categories of the respective endomorphism rings by the functor F above. Their Grothendieck ranks differ by one, since the indecomposable projectives of each endomorphism ring correspond to the distinct summands. Thus U lies outside thick(W), excluding a single compact generator.

## A homological epimorphism of group algebras

Fix a field k of characteristic p > 0, and let N be the additive group ℤ[1/p]. Form Γ = N ⋊ ℤ, where the generator t acts on N by multiplication by p. This is the Baumslag–Solitar group BS(1,p). Use the notation

    S = kN = ⋃_{n≥0} k[xₙ,xₙ⁻¹],       xₙ₊₁ᵖ = xₙ,
    T = kΓ = S[t,t⁻¹;σ],               tst⁻¹ = σ(s),   σ(xₙ) = xₙᵖ,
    L = k[t,t⁻¹].

Here xₙ denotes the group element p⁻ⁿ in N. Projection Γ → ℤ gives a surjection T → L sending each xₙ to 1. As a right T-module, L is k ⊗_S T with the augmentation action on k. The ring T is free as a left S-module, and N acts trivially on the left of L. It follows that

    Torᵀ_i(L,L) ≅ H_i(N;k) ⊗_k L.

The bar complex for N is the filtered union of those for the cyclic groups p⁻ⁿℤ. Each has homology k in degrees zero and one alone. On degree one the inclusions induce multiplication by p, which is zero over k. Thus the only homology of N over k is k in degree zero. Multiplication L ⊗ᴸ_T L → L is an isomorphism. A ring map with this property is a homological epimorphism. For any such map, extension of scalars is a localization, since its counit is invertible on the target ring and hence throughout its derived category. The right adjoint is restriction of scalars and preserves coproducts. In particular 𝒦_T = ker(− ⊗ᴸ_T L) is smashing.

## A rank test for the compact objects

Let K be the fraction field of S. Equip it with the valuation whose restriction to k(xₙ) is p⁻ⁿ times the order at xₙ = 1. The restrictions agree because xₙ−1 = (xₙ₊₁−1)ᵖ. The valuation ring V contains S and has residue field k. The automorphism σ multiplies valuations by p, preserves V and induces the identity on k. Reduction therefore defines a ring map V[t,t⁻¹;σ] → L.

Let Δ be the division ring of fractions of K[t,t⁻¹;σ]. For the right Ore condition, two nonzero skew polynomials f,g of degrees a,b have a nonzero common right multiple. In the right K-vector space of polynomials of degree at most a+b, the subspaces f·K[t;σ]_{≤b} and g·K[t;σ]_{≤a} have dimensions b+1 and a+1. They intersect nontrivially. Clearing powers of t gives the same condition for Laurent polynomials. Thus a finite list of right fractions can be cleared with a common right denominator.

For a rectangular matrix D over T write D̄ for its image over L. We claim

    rank_Δ D ≥ rank_{k(t)} D̄.

Take columns of D̄ that are independent over k(t). A right dependence of the corresponding columns over Δ would, after clearing denominators, give a nonzero vector of coefficients in K[t,t⁻¹;σ]. Write its entries as finite sums of tʲcⱼ with the coefficients on the right. Multiply the vector on the right by the inverse of a coefficient of least valuation among all nonzero coefficients. All coefficients are then in V and one equals 1. After reduction the vector is still nonzero, and gives a dependence of the chosen columns over L. This proves the claim.

For an idempotent matrix e the ranks over Δ and k(t) are equal. Indeed, the inequalities for e and 1−e add up to the dimension of the same free module on both sides. Now let P be a bounded complex of finitely generated projective right T-modules killed by − ⊗ᴸ_T L. Realize each term by an idempotent in a finite free module and extend its differential by zero on the complement. Over k(t) the complex is exact. The dimension of each term stays the same over Δ, and the two adjacent differential ranks can only increase. Their sum is bounded above by the term dimension because their product is zero. Equality follows at every term, proving P ⊗_T Δ is acyclic.

On the other hand C_T = cone(T → L) belongs to 𝒦_T and survives derived tensoring with Δ. Indeed L ⊗_T Δ = 0 since x₀−1 annihilates L and becomes invertible in Δ. Consequently the map Δ → L ⊗ᴸ_T Δ cannot be an isomorphism on H⁰. The kernel of − ⊗ᴸ_T Δ is localizing and contains every perfect object of 𝒦_T while missing C_T. This proves failure of compact generation.

Keller's counterexample uses Wodzicki's tower of roots and a homological quotient of a commutative local ring. Here the degree-p automorphism puts the root tower inside the finitely presented group Γ. The valuation comparison detects the compact objects after adjoining t. [Keller, *A remark on the generalized smashing conjecture*, §2, pp. 194–196](https://doi.org/10.1007/BF02567453)

## A finite incidence algebra of global dimension two

Take an oriented circle U with 2p vertices u₀,…,u₂ₚ₋₁ in cyclic order, and an oriented circle V with two vertices v₀,v₁ and two edges, one in each direction around the circle. Define two cellular maps a,b from U to V. On the edge from uᵢ to uᵢ₊₁ (indices modulo 2p), b traverses the edge starting at v_{i mod 2}. For a, send the first p vertices to v₀ and the next p to v₁. Collapse each edge within a block and traverse the oriented edge at the end of each block. The degrees of a and b are 1 and p.

Form X by attaching the two ends of U × [0,1] to V by a and b. Keep the middle circle as a copy of U. This gives a regular cell structure with 2p+2 vertices. The edges of U and V and the two vertical edges for each uᵢ give 6p+2 edges in all. There is one face for each edge of U on each half-cylinder, giving 4p faces. Each face is a triangle when its end edge collapses and a quadrilateral otherwise, with distinct vertices and edges around its boundary. Let P be the poset of these cells ordered by inclusion of closures. Its order complex is the barycentric subdivision of X, obtained by coning the subdivided boundary of each cell to its centre. In particular P has m = 12p+4 elements, giving 28 simple modules in characteristic two.

The degree-one map a is homotopic, fixing the basepoint, to an orientation-preserving homeomorphism. Homotopy invariance of mapping cylinders with their ends attached identifies the homotopy type of X with the mapping torus of a based degree-p circle map. Its infinite cyclic cover is the two-sided mapping telescope of that map. Each finite subtelescope retracts to its last circle, and maps and homotopies from compact spheres meet a bounded range of levels. The cover has fundamental group colim(ℤ, ×p) = N and zero higher homotopy groups. The basepoint loop splits π₁(X) → ℤ. With one of the two orientations, the generator acts by multiplication by p on N. Thus π₁(X) = Γ, and the universal cover of X is contractible by Whitehead's theorem.

Write H = kP for the incidence algebra. Its basis elements uᵢⱼ for i ≤ j satisfy uᵢⱼuⱼₗ = uᵢₗ, with noncomposable products zero. In a minimal projective resolution of a simple, each syzygy increases the minimum cell dimension of its generators. Thus gl.dim H ≤ 2. For a vertex v on a face h, exactly two edges lie strictly between v and h. The projective cover of rad(eᵥH) has one summand per edge through v. Its kernel is supported on maximal faces and its component at h is the one-dimensional relation between the two paths. Hence Ext²_H(Sᵥ,Sₕ) ≅ k. This gives equality. The face poset is connected.

Choose paths in the order complex from a basepoint to each of its vertices. For i < j let gᵢⱼ be the element of Γ obtained by following the path to i, the edge to j, then the reverse of the path to j. Put gᵢᵢ = 1. Triangles give gᵢⱼgⱼₗ = gᵢₗ. With matrix units Eᵢⱼ this defines a unital algebra map

    H → E = M_m(T),       uᵢⱼ ↦ Eᵢⱼ gᵢⱼ.

We check derived multiplication using the normalized bar complex relative to the diagonal kᵐ. This computes E ⊗ᴸ_H E because all modules over the diagonal are projective. Its (a,b) matrix block in degree n has basis (u; i₀ < ⋯ < iₙ; v), with u,v in Γ labeling the two outside factors. The first face multiplies u on the right by g_{i₀i₁}, the last multiplies v on the left by g_{iₙ₋₁iₙ}, and the interior faces omit a vertex. All faces preserve w = u g_{i₀iₙ} v. For fixed w the choice of the first sheet u and the simplex determines v. These pairs are precisely the lifted simplices of the universal cover, with the stated first-face transport. In degree zero multiplication sends every lift with label w to Eₐᵦw. The augmented block for w is therefore the augmented simplicial chain complex of the contractible cover. This proves E ⊗ᴸ_H E ≅ E via multiplication.

Extension of scalars followed by matrix Morita equivalence gives a localization U from D(H) onto D(T) taking perfects to perfects. Its composite with extension to D(L) is a smashing localization. Equivalently its kernel 𝒦_H is given by the homological epimorphism

    f : H → J = M_m(L)

obtained by applying T → L entrywise after H → E. If perfects generated 𝒦_H, their U-images would generate 𝒦_T. Indeed U preserves coproducts, every object of 𝒦_T has a lift under U, and every such lift belongs to 𝒦_H. This contradicts the rank test. The example attains the first possible global dimension, since the telescope assertion holds for hereditary rings. [Krause–Šťovíček, *The telescope conjecture for hereditary rings via Ext-orthogonal pairs*, arXiv:0810.1401v2, TeX lines 1156–1181](https://arxiv.org/abs/0810.1401v2)

## The smashing subcategory inside Loc(M)

The map f is injective as a k-linear map. Each basis element goes to a nonzero Laurent monomial in its own matrix position. Put C = J/f(H), viewed as a right H-module. In particular C represents cone(H → J). For a homological epimorphism the kernel of extension of scalars is generated as a localizing subcategory by this cone. Indeed the fibre of the localization unit is an exact coproduct-preserving functor with image the kernel, is the identity on the kernel, and sends the regular module to the cone shifted by −1. Hence 𝒦_H = Loc(C).

Let R be a finite-dimensional k-algebra of finite global dimension and W a nonzero finite self-orthogonal right R-module. Set

    A = R ⊗_k H,       M = W ⊗_k H,       B = End_R(W).

The simples of A are the external products of the simples of R and H. Indeed the sum of the two extended radical ideals is nilpotent and the quotient is (R/rad R)ᵐ. Tensoring resolutions of these simples gives gl.dim A ≤ gl.dim R + 2. If R is connected then so is A, since Z(H) = k by connectedness of P, and commuting with the two tensor factors gives Z(A) = Z(R) ⊗ Z(H).

For each indecomposable summand Wᵢ of W and each face j, the endomorphism ring of Wᵢ ⊗ eⱼH is End_R(Wᵢ), since eⱼHeⱼ = k. Thus this tensor product is indecomposable. Restricting to H determines j and restricting to R determines Wᵢ by Krull–Schmidt. Tensoring resolutions over k gives vanishing of all positive Ext between these summands, since the H-factors are projective. In particular |M| = m|W|, while n(A) = m n(R). The same argument applies to every member of an infinite self-orthogonal family.

We claim that the single right A-module W ⊗_k C generates a smashing subcategory of D(A) that its perfect objects cannot generate. The endomorphism algebra of M is B ⊗ H, and the fully faithful tensor functor F of the first section identifies D(B ⊗ H) with Loc(M). Its right adjoint preserves coproducts.

Consider the homological epimorphism B ⊗ H → B ⊗ J. Its derived multiplication is B tensored over k with J ⊗ᴸ_H J → J, as one sees by tensoring a projective H-resolution of J with B. Its smashing kernel 𝒦_B is Loc(B ⊗ C) by the cone description. Restriction from B ⊗ H to H preserves coproducts and perfects because B is finite-dimensional. It carries 𝒦_B into 𝒦_H, since after forgetting B the derived extension to B ⊗ J agrees with extension from H to J. For every X in 𝒦_H, the object B ⊗_k X belongs to 𝒦_B, and its restriction is a nonzero number of copies of X. If perfects generated 𝒦_B, their restrictions would therefore generate 𝒦_H, by closure under direct summands. This is impossible.

Finally F(B ⊗ C) = W ⊗ C, as one sees by taking an H-projective resolution of C. Hence F(𝒦_B) = Loc_A(W ⊗ C) inside Loc(M). Its inclusion in D(A) has a coproduct-preserving right adjoint, obtained by composing the two right adjoints of the inclusions. An ambient perfect object in this image is compact also in Loc(M), since the inclusion of Loc(M) preserves coproducts. Generating F(𝒦_B) by such objects would pull back along F to a generation of 𝒦_B by perfects. Thus Loc_A(W ⊗ C) is the desired proper smashing subcategory of Loc(M). The category Loc(M) itself is generated by the perfect module M.

An oversized W over a connected R exists over every field of positive characteristic. Apply finite-pd Boundedness failure over that field and retain a connected factor on which the summand count exceeds the simple count. If k has positive transcendence degree over 𝔽ₚ, take instead a connected factor supporting infinitely many members of the family of Claim 3, and choose more than n(R) of them for W. Then gl.dim A ≤ 200 and the summands of M belong to one infinite self-orthogonal family over A. [Boundedness over every field](../../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field) · [Infinite family in 199 levels](2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md#infinitely-many-syzygies-in-199-levels)

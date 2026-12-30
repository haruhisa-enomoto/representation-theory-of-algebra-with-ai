# Exceptional extensions are ordered factorizations after identifying their endpoints

Date: 2026-12-16T11:43:07+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The ARC extension from the [two polynomial endpoints](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md) belongs to two existing theories. In the sense of Land and Tamme the extension class is the point of a **Milnor context**. On cohomology its success says that we have an **exact context** in the sense of Chen and Xi, with scalar intersection. These contexts come with a noncommutative product on a tensor product. The criterion here runs also in reverse. The exceptional object can be detected in the category in which it has been killed, provided one remembers the two endpoint algebras.

## 1. The test

Use dg categories over a field k, with composition written in operator order. Fix two objects P,Q, complexes of maps A=End(P), B=End(Q), N=Hom(P,Q), Hom(Q,P)=0, and a closed z:P→Q of degree zero. Write

    E = Cone(z),                 R = End(E).

Adjoin a contraction of E to the category containing this cone. Now z is invertible up to homotopy. Use z to identify the two objects in cohomology, and call the dg endomorphism algebra of P in this quotient D. It comes with maps from H(A), H(B) on cohomology. Suppose H(A), H(B), H(R) are nonnegative and each has degree zero k (unit classes). Then the following are equivalent.

1. E is exceptional, that is, k→R is a quasi-isomorphism.
2. The sequence of graded vector spaces

       0 → k → H(A) ⊕ H(B) → H(N) → 0,             (a,b) ↦ za−bz              (1)

   with diagonal first arrow is exact.
3. The ordered multiplication map

       H(A) ⊗ₖ H(B) → H(D),                  a ⊗ b ↦ a z⁻¹ b z               (2)

   is a vector space isomorphism. Equivalently H(D) is a twisted tensor product of the indicated algebras in this order.

If m≥1 is the first positive cohomology degree of R, the cofiber of ordered multiplication at complex level has its first nonzero cohomology in degree m−1. For m≥2 this first group is Hᵐ(R).

In particular take P=X and Q=Y[1] from ordinary modules, and let z represent a short extension with middle term C. Then E=C[1] up to isomorphism. The hypotheses hold if X,Y are bricks with endomorphisms k, Ext*(Y,X)=0, Hom(X,Y)=0, z≠0. Indeed remove the acyclic reverse entry by passage to the directed subcategory. In degree zero the two scalars must agree on z and there is no extra class from Hom(X,Y). There are no negative maps of the module C to itself.

If X,Y also have no derived maps to the regular module, the equivalent conditions say exactly that C has scalar derived endomorphisms and infinite grade. This gives an ARC witness. They are also the regular vanishing test for the injective simple at the source added with radical C, and the self-extension test at that simple over the symmetric trivial extension, by [the calculation with the source](2026-12-16-112756-the-symmetric-trivial-extension-of-a-source-freely-recovers-its-regular-obstruction.md). Nonprojectivity here follows from infinite grade of the nonzero C, the nonzero kernel of the source projective, and the nonzero socle loop at the source of the trivial extension, respectively.

## 2. Proof

The complex R is the fibre of A⊕B→N from (1), by the triangular matrices on the cone. Projection to the diagonals gives the two algebra maps from R, using the shift identification on P[1]. This proves (1) as a criterion, including the role of the common scalar.

Write E=Q⊕P[1], with differential entry z. Use the degree-zero inclusion i of Q and projection l to Q, the inclusion j of P of degree −1 and projection p to P of degree one. Thus di=dp=0, dj=i z, dl=−z p. The quotient freely adjoins ε:E→E of degree −1 with dε=1. Then r=p ε i is closed and represents the inverse to z, since

    d(p ε j) = −1+r z,                    d(l ε i) = 1−z r.

Every new map Q→P is a sum of words going through E. There are no old maps in that direction. The words are precisely the two-sided bar complex

    Hom(E,P) ε (R ε)^⊗* Hom(Q,E)  ≅  Bar(A,R,B) ≃ A ⊗ᴸ_R B.              (3)

Indeed the left end is A p and the right end i B. Moving the shift at p past the suspension identifies the differential with the two-sided bar differential, up to the usual suspension signs. Deleting an ε by dε=1 multiplies neighbors, using the indicated diagonal projection at either end. At bar length zero the would-be extra face is p i=0. Thus a⊗b at length zero gives a r b. Precomposition by z is a homotopy equivalence to D and gives (2). The bar may be normalized, since unit insertions give the split degenerate subcomplex with its simplicial contraction.

If k→R is a quasi-isomorphism the positive lengths of this normalized bar are acyclic on the associated graded, so (2) is an isomorphism. Conversely the cofiber of the inclusion of length zero is the quotient by length zero. Filter it by maximum bar length. The length h≥1 quotient has cohomology

    H(A) ⊗ ( H(R)/k [1] )^⊗h ⊗ H(B),

where the shift lowers degree by one on each of the h interior factors. If m exists this starts in degree h(m−1). In length one the group in degree m−1 is Hᵐ(R). It injects at every subsequent step since each successive quotient vanishes in degree m−2. For m≥2 all later quotients vanish also in degree m−1. Filtered union is exact, even for m=1. This proves all assertions without completeness assumptions.

## 3. The reverse order remembers the bimodule

For an exceptional E, (1) identifies H(N) with the **sum** of the two endpoint algebras inside H(D), intersecting in the scalars. Indeed map a class w:P→Q to z⁻¹ w in H(D). On the two pure parts these are the standard inclusions, hence the map is injective by (1) and (2). It respects the left H(B) and right H(A) actions. In particular multiplication in the opposite order lands in this sum.

This gives a useful classification at the level of graded data. Given connected nonnegative graded algebras A₀,B₀, the following determine each other up to isomorphism respecting the endpoints.

* A pointed (B₀,A₀)-bimodule N₀ satisfying (1).
* A graded algebra D₀ with ordered factorization A₀⊗B₀≅D₀ such that B₀ A₀ ⊂ A₀+B₀.

For the first implication take the dg category with these graded data and zero differential. The preceding proof applies. In the other direction take N₀=A₀+B₀ inside D₀ pointed by 1. It is stable under both required actions and satisfies (1). These operations are inverse, since the product of a b with a′ b′ is determined by the value of b a′ in the sum. The classification concerns cohomology. It supplies no general formality assertion and no general realization by finite ordinary algebras.

For any two augmented connected algebras the simplest solution has all products B₀⁺ A₀⁺ zero. The bimodule is the fibre product A₀×ₖ B₀ via the two augmentations, with the actions through the natural inclusions into this fibre product. For A₀=k[x], B₀=k[y] this is precisely the ring of the two coordinate axes. Thus the choice xy=0 has an intrinsic description even without polynomial coordinates.

## 4. Sources and scope

* Chen and Xi, [arXiv:1203.5168v3](https://arxiv.org/abs/1203.5168v3), source arxiv-source.tex lines 217–245, define the exact context and associated noncommutative tensor product. In that notation take S=H(B), T=H(A), R=k, and the marked bimodule H(N). Exactness is unchanged by reversing the two summands and the sign of the difference.
* Land and Tamme, [arXiv:2304.12812v2](https://arxiv.org/abs/2304.12812v2), source On_the_K-theory_of_pushouts.tex lines 316–338, 557–594, 673–756, give the Milnor context, its endomorphism algebra and the quotient with the underlying bimodule and reverse product. Here their A′, B, M are A, B, N. The proof in §2 is a direct dg computation of this construction and the additional converse in the indicated range.

The power of the test in this example is that the original vanishing of infinitely many Ext groups can be read from ordinary multiplication in a very small algebra. The identification remembers the two maps into the quotient. An abstract isomorphism class of a plane by itself would lose part of the question.

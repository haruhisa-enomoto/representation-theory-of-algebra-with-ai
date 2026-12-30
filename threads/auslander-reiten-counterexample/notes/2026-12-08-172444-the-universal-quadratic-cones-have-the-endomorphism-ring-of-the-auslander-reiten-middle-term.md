# The universal quadratic cones have the same endomorphism algebra as the Auslander–Reiten middle term

Date: 2026-12-08T17:24:44+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent over every field, without independent or owner check.

Let C be a k-linear, Hom-finite, idempotent-complete triangulated category with Serre functor [−1], for example the stable module category of a finite-dimensional symmetric algebra. Let S be a rigid scalar object, so A⁰=k and A¹=0 for Aⁱ=Hom(S,S[i]); put r=dim A². Take the nonzero Serre-dual class δ:S→S[−1], and form the triangle

    S →δ S[−1] →i H →p S[1].

Its shift by −1, rotated to end in S, is the Auslander–Reiten triangle H[−1]→S→δ S[−1] continued on the left by S[−2]→H[−1]. Indeed, under the Serre pairing δ corresponds to a nonzero functional on End(S)=k. For any nonretraction u:T→S and any v:S→T, the endomorphism uv is noninvertible, and hence zero. Naturality gives δu=0. Dually postcomposing δ by a nonsection gives zero. Thus the triangle has the two almost split factorizations, with indecomposable ends.

Choose any basis of A². Let Y be the cone of the column S[−2]→Sʳ consisting of those maps. Let Z be the cone of the row (S[−2])ʳ→S. Then there are algebra isomorphisms

    End(Y) ≅ End(H) ≅ End(Z),       dim End(H)=r+1.

In particular the primitive idempotents and all the degree-zero maps between the associated summands on each side correspond. The objects themselves need not be isomorphic. For a quadratic polynomial stable brick (r=1), the degree-two cone splits precisely when the middle of the Auslander–Reiten triangle splits. For an ordinary scalar simple this recovers the projective-heart criterion, since the stable almost split middle of a simple identifies, up to suspension, with the heart of its projective cover.

## Proof by universal extensions

The morphism induced by δ from A⁰ to A⁻¹ is an isomorphism by Serre duality. The same duality gives A⁻²=0. The triangle implies Hom(S,H)=Hom(S,H[−1])=0. Applying Hom(−,S[1]) to the triangle gives an exact sequence

    0 → kp → Hom(H,S[1]) → A² → 0.

Here the right map is precomposition by i, and surjectivity uses A¹=0. Complete p to a basis (p,h₁,…,hᵣ) using lifts of the given basis of A². The cone triangle of this basis map gives

    Sʳ⁺¹ → Y →g H →(p,h₁,…,hᵣ) (S[1])ʳ⁺¹.

To see the middle identification, first take the fiber of p, which is S[−1]. The remaining coordinates restrict on that fiber to the basis column S[−1]→(S[1])ʳ. Its fiber is exactly Y. The octahedral axiom for projection onto the p-coordinate gives this iterated-fiber description.

The defining column triangle gives Hom(Y,S)=Hom(Y,S[1])=0. Indeed the map Hom(Sʳ,S)→Hom(S[−2],S) is the basis isomorphism, and A¹=0. Applying Hom(Y,−) to the universal-extension triangle now gives an isomorphism End(Y)→Hom(Y,H) by composition with g. Applying Hom(−,H) to the same triangle gives an isomorphism End(H)→Hom(Y,H) since Hom(S,H)=Hom(S[1],H)=0. Matching u and v by gu=vg is therefore a multiplicative bijection. Precomposition with i also identifies End(H) with Hom(S[−1],H) since the same two groups vanish. This last space is dual to Hom(H,S[−2]) after the Serre shift, or directly has dimension r+1 by applying Hom(S,−) to the δ-triangle shifted by one. Passing to the opposite triangulated category recovers the row. Its Serre functor is again its own shift by −1; the opposite δ is δ[1] in C, its cone is H, and its column cone in the original category is Z[1]. Taking opposites of the resulting algebra isomorphism gives the assertion for Z.

## The first mesh around a free quadratic point

Suppose the nonnegative self-algebra of S is the free associative algebra on r≥1 letters of degree two. Both Y and Z have all their positive self-extensions zero. For Y the column triangle gives Hom(Y,S[n])=0 for n≥0: for n≥0 the map (Aⁿ)ʳ→Aⁿ⁺² is the basis isomorphism obtained by reading the last letter. The preceding map (Aⁿ⁻¹)ʳ→Aⁿ⁺¹ is surjective as well, including n=0 because A¹=0. Applying Hom(Y,−) to the column triangle proves the claim. For Z use the opposite category or read the first letter. Serre duality then leaves only degrees 0 and −1 in their entire stable self-algebras. Each has degree-zero dimension r+1, and its degree −1 group is its dual bimodule.

The Auslander–Reiten middle term has an entirely different positive self-algebra. For n≥1,

    dim Hom(H,H[2n])=(r+1)²rⁿ⁻¹,        Hom(H,H[2n−1])=0.

Indeed put Bʲ=Hom(S,H[j]). The original triangle gives B²ʲ=0 for j≥0, and dim B²ʲ⁺¹=(r+1)rʲ for j≥0, since only even nonnegative degrees occur in A. The opposite Hom sequence gives

    Bᵐ → Bᵐ⁻¹ → Hom(H,H[m]) → Bᵐ⁺¹ → Bᵐ.

The displayed dimensions follow for both parities. In particular the quadratic cone and the Auslander–Reiten middle have the same splitting algebra even though the cone itself is self-orthogonal and the middle has infinitely many self-extensions.

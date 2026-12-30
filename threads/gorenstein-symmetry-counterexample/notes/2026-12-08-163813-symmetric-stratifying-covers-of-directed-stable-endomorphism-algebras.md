# A symmetric stratifying cover for a directed stable endomorphism algebra

Date: 2026-12-08T16:38:13+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent, without independent or owner check.

Let K be a symmetric finite-dimensional algebra over a field k, with trace λ. Let T have pairwise nonisomorphic nonprojective indecomposable summands Tᵢ, each with endomorphism residue k. Suppose A=stable End_K(T) is directed in the following sense. Its diagonal corners are k, and the vertices are ordered so that every radical arrow goes strictly forward. Then Z=End_K(K⊕T) is a stratifying quotient of a symmetric algebra as soon as A has a symmetric stratifying cover C→A with zero induced trace and no inherited primitive of A. Over characteristic zero, the symmetric homological quotient construction in the ARC thread gives such a C for every A.

Write B=End_K(T), T*=Hom_K(T,K), and J=T⊗_K T*. The λ-pairing between B and J is perfect. The product map μ:J→B onto the projective-factor ideal is self-adjoint, with ker μ identified with DA as an A-bimodule. For j,j′ in J one has μ(j)j′=jμ(j′), giving J its associative nonunital multiplication. In particular the kernel annihilates J on both sides, and the B-actions on J restrict to the native A-actions on the kernel.

Choose a linear section s:A→B of the quotient that carries the primitive idempotents to their summand projections and respects every pair of vertices. Normalize so that all product defects with an idempotent vanish. For composable radical elements a,b, choose a bilinear, vertex-preserving lift t(a,b) in J of s(a)s(b)−s(ab) and set it to zero on the remaining pairs. On A⊕J put

    (a,j)(b,j′)=(ab, t(a,b)+s(a)j′+js(b)+jj′).

Sending (a,j) to s(a)+μ(j) is a surjective algebra map to B once associativity holds. For any triple with one factor in J, associativity follows from the defining identity for μ and its bimodule property. By normalization and the vertex condition, only three composable forward radical elements remain. Their associator has zero image under μ. It lies in the strictly forward corner of ker μ=DA for the endpoints of that triple. This corner is zero. Thus the multiplication is associative.

Make a four-block algebra with corners K,T*,T,A⊕J and use native evaluation T*×T→K and the pure tensor T×T*→J. The last block acts on T and T* via B. The identities already used and the balancing over K check all mixed triples. Give the four-block algebra the trace λ on K, zero on A and the crossing slots, and λ(φ(x)) on j=x⊗φ. Cyclicity when one marked-block factor lies in J follows from the perfect B–J pairing. The diagonal components of t(a,b) vanish for each pair of forward radical elements. Hence the two remaining products of lifts have equal zero trace, including idempotents by normalization. The crossing pairing is perfect. The radical of the J–J pairing is ker μ=DA and its pairing with A is perfect. These give nondegeneracy of the entire form.

This symmetric algebra E₀ maps onto Z with kernel DA in its marked block, and projects to A by killing K, the crossings and J. In C the symmetric dual inclusion i:DA→C lands in its augmentation ideal. Its image is the annihilator of that ideal. Taking the fibre product E₀×_A C and dividing by the anti-diagonal (j,−i(j)) gives a symmetric E by the orthogonal-complement calculation in the [two-mark cover](2026-12-08-141659-symmetric-covers-and-mixed-blocks-for-a-connected-stable-endomorphism-algebra.md). The kernel of E→Z is isomorphic to the old stratifying ideal in C, with its two adjoining modules unchanged. On the marked block the induced trace DB→B is precisely μ, by the pairing with every lift s(a)+j. It is an isomorphism on each slot with a K endpoint.

In particular this applies to any finite list of consecutive syzygies of a positive-self-orthogonal stable scalar over symmetric K. Their stable end algebra has consecutive radical arrows and all consecutive arrow products vanish, by stable Serre duality. The result allows nonzero maps through projectives between these modules and nonzero projective-factor radical endomorphisms.

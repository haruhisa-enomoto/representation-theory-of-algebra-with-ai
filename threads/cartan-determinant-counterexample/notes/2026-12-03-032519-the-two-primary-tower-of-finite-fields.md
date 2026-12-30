# The two-primary tower of finite fields

Date: 2026-12-03T03:25:19+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

Let K be any algebraic extension of 𝔽ₚ in a fixed algebraic closure. Let a be the supremum of the integers n such that K contains 𝔽_(p^(2ⁿ)). If a is finite, CDC over K is equivalent to CDC over 𝔽_(p^(2ᵃ)). If a is infinite, CDC over K is equivalent to CDC over 𝔽̄ₚ. Thus at each characteristic the fields in this entire lattice where CDC holds form a final segment of the ordered levels 0,1,…,∞, possibly empty. The theorem does not determine the segment.

There is also a dimension-uniform criterion for failure at arbitrarily high finite levels. The following are equivalent in each characteristic p.

1. Over some extension of 𝔽̄ₚ there exists a counterexample with separable residues and cyclic permutation image on the geometric simple labels.
2. Some common dimension bound supplies a counterexample over every finite field of characteristic p.
3. Some common dimension bound supplies counterexamples over finite fields 𝔽_(pᵏ) with the 2-adic valuation of k arbitrarily large.

The algebra dimension in (1) need not be the bound used in (2). Condition (1) also has an equivalent with a single ground field, any characteristic-p pseudofinite field containing 𝔽̄ₚ. With separable residues, finite global dimension persists after extension to the algebraic closure. Cyclicity is required only of the induced permutation group on labels.

## Parity for a cyclic permutation image

The finite levels and the parity identity are due here to the [earlier field reduction, §§2–3](../../cartan-determinant-proof/notes/2026-10-24-022210-field-specialization-and-frobenius-signs.md). We use them for infinite algebraic extensions and for the uniform test.

Let g generate the finite cyclic label group of a finite-global-dimension algebra over a perfect field, and let M be its real geometric Cartan operator. Put W equal to the real sum of generalized eigenspaces of M for negative real eigenvalues. For any subgroup H the sign is (−1)^(dim Wᴴ), since other eigenvalues have positive total contribution. In W restricted to ⟨g⟩, nonreal characters come in conjugate pairs and the only real characters send g to 1 or −1. Therefore for every odd b the sign at ⟨gᵇ⟩ equals that at ⟨g⟩, and for every even b it equals the geometric sign at the trivial group. This applies also when g has odd order. In particular over a finite field a single quadratic extension already gives the geometric sign of the individual algebra, whether or not it splits the labels.

If a is finite, K is an algebraic extension of 𝔽_(p^(2ᵃ)) of supernatural odd degree. Extending any algebra from that base preserves its Cartan sign by the odd case and preserves finite global dimension. Conversely a counterexample over K descends to a finite field in K containing that base: descend its multiplication constants and, if necessary, enlarge the finite field; finite global dimension is equivalent after separable extension. The sign is likewise unchanged since the remaining degree is odd. Restriction of scalars from the finite field to the base preserves the ring and proves the equivalence.

If a is infinite, any algebra over K descends to a finite subfield and K contains the quadratic extension of that subfield. The even case, or the fact that the absolute Galois group of K is pro-odd, makes its sign geometric. Conversely a split counterexample over 𝔽̄ₚ descends as a split algebra to a finite subfield by descending the multiplication in radical block bases and the vertex idempotents. Finite global dimension descends as well. Extend to the compositum with K, a finite extension of K, and forget scalars to K. The sign remains negative. Finally, restriction of scalars between successive finite two-power levels shows that truth is upward closed. These arguments also show why passing from a base to its quadratic extension need not settle CDC for *all new algebras* over the latter field.

## Uniform dimensions at unbounded two-primary degrees

Use the geometric radical law spaces and the finite stratification from the [Frobenius test](2026-12-03-031003-frobenius-tests-in-bounded-algebra-dimension.md), now carried out entirely over the one fixed field 𝔽̄ₚ. The finite set of smooth integral strata for any fixed dimension bound is defined over a finite field; let γ be arithmetic Frobenius on it. This construction is valid in every p, including p≤D, since the inputs in (2) and (3) have separable commutative residues and those in (1) have separable residues. In (1) remove any Schur indices by the regular function-field extension in the linked note.

A witness in (1) gives a stratum stabilized by a label permutation h of negative fixed determinant, because the constants 𝔽̄ₚ are fixed. Choose b divisible by the order of γ and sufficiently large. For each k≥1, over 𝔽_(p^(bk)) the twist of this stratum by h has a rational point by Lang–Weil: all the twists have bounded ambient dimension and degrees, and the order condition fixes the stratum. Taking the law over that field and restricting to 𝔽_(pᵏ) costs the fixed factor b in dimension. This proves (2), which implies (3).

For (3), with a uniform dimension bound choose k divisible by the full 2-part of the order of γ in the finite permutation group on all strata. The Frobenius criterion gives a stratum stabilized by (h,γᵏ) with negative determinant on the h-fixed subspace. The order b of γᵏ is odd. Raising this pair to b gives (hᵇ,1) stabilizing the same stratum with the same sign by cyclic parity. Generic descent from its function field over 𝔽̄ₚ then supplies (1). Over a pseudofinite field containing 𝔽̄ₚ the same stratum twisted by sending a procyclic generator to hᵇ has a rational point by pseudo-algebraic closedness. Every example over such a field is already of the type in (1).

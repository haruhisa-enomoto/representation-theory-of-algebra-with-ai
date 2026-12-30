# A finite criterion using the projective Hom spaces across each orthant

Date: 2026-11-27T04:31:33+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let A be a basic finite-dimensional algebra over k with indecomposable projectives P_i. Assume their endomorphism rings R_i are split local Frobenius algebras and each off-diagonal projective Hom space is projective over the endomorphism ring at either end, with the actions by composition. The same statement holds with local Nakayama endomorphism rings, including nonsplit ones. For a choice of negative labels I and complementary positive labels J put

    q_(I,J)(p)=Σ_i dim_k(R_i) p_i² − Σ_{i∈I,j∈J} dim_k Hom(P_i,P_j) p_i p_j.

If all these quadratic forms are positive definite, A is brick-finite. This condition is also necessary for E-finiteness when every composite of projective maps through three pairwise distinct labels vanishes. Under that additional hypothesis the following three conditions are equivalent in all ranks: positive definiteness in every orthant, E-finiteness, and brick-finiteness. A form failing the test supplies a missing integral weight with the prescribed coordinate signs. The algebra can have oriented cycles and relations between the products of maps in opposite directions.

## Passing from a bipartite quiver to all the projective maps

Fix I,J. Form the additive category with the named indecomposable objects P'_i, the diagonal endomorphisms R_i, and the spaces Hom(P_i,P_j) from I to J as its only off-diagonal maps. Composition inside each R_i and the two actions on these bimodules are those from A. No two off-diagonal maps are composable there. After adding summands this is a category of projectives over a bipartite tensor algebra (up to the side convention). The corresponding Euler form is q_(I,J), independently of which algebra convention reverses the arrow. The results for [local Nakayama vertices](2026-11-27-040024-quadratic-classification-for-acyclic-tensor-algebras-over-local-nakayama-algebras.md) and [split local Frobenius vertices](2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md) prove that the bipartite algebra is brick-finite when its form is positive definite.

There is an additive functor sending these objects and maps to the given projectives over A. On the space of differentials from a sum on I to a sum on J it is a vector-space isomorphism. It includes the separate diagonal changes of bases in the full groups of base changes over A. Given any integral weight in the closed orthant, its two-term presilting representative for the bipartite algebra is also presilting over A. Indeed its tangent map from endomorphisms of the two projectives onto the space of differentials remains surjective when the allowable endomorphisms are enlarged. This argument is linear and works over k itself. There are finitely many indecomposable two-term presilting complexes for each bipartite algebra. The images of those that occur in this orthant, together with their finitely many indecomposable summands after applying the functor, supply every indecomposable presilting complex of A in the orthant. For a complex with specified integral class this uses uniqueness of a two-term presilting object with the given g-vector, including multiplicities. The finitely many orthants therefore exhaust a finite collection of indecomposable two-term presilting objects; hence A is brick-finite.

## Detecting a missing weight

If a form is not positive definite, there is a nonzero integral p≥0 with q_(I,J)(p)≤0. Its off-diagonal entries are nonpositive: take coordinatewise absolute values and rational approximation in the negative case, or a nonzero integral kernel vector followed by absolute values in the positive semidefinite case. Use g_i=−p_i for i∈I and g_j=p_j for j∈J. A presilting representative of g would have a minimal presentation with exactly those source and target terms. At any differential f, the tangent map is (a,b)↦bf−fa. Under the three-distinct-label vanishing hypothesis, an off-diagonal block of a within I or of b within J acts trivially on f. The diagonal blocks have total dimension Σ_i dim(R_i)p_i² and their kernel contains the simultaneous scalar identity. The target has dimension Σ_{i∈I,j∈J} dim Hom(P_i,P_j)p_i p_j, at least that total by the choice of p. The tangent map cannot be onto. This proves that g is missing, without any field or smoothness assumption. The three-label condition is used only in this necessity argument.

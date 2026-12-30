# Rank-one tangent vectors with no small preimage

Date: 2026-12-20T09:05:05+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. The lead suggested seeking a linear lower bound on ranks of preimages of a single rank-one tangent vector. The proof uses the local stabilizer of an indecomposable presilting, as in 2026-12-20-080600-a-rectangular-rank-obstruction-for-stabilizers-of-presilting-rays.md. No minimum model hypothesis is needed for the general bound.

## Statement

Let B be finite dimensional basic over an algebraically closed field, D=dimₖ B, and d:P₁→P₀ a minimal indecomposable two-term presilting complex with d≠0. Write

    L: End_B(P₀) ⊕ End_B(P₁) → Hom_B(P₁,P₀),     L(a,b)=a d−d b.

In both terms choose the decomposition into indecomposable projectives with multiplicity spaces. Fix arbitrary bases of the spaces of B-maps between indecomposable projectives. A single rank-one coefficient means a map supported on one basis map, with a rank-one matrix on the corresponding multiplicity spaces. Let m be the total multiplicity in both terms. Write r(a,b) for the sum of ranks induced on the simple tops Pᵢ/(rad B)Pᵢ.

There exists a single rank-one coefficient z such that every preimage of z under L satisfies

    r(a,b) ≥ c = min{ m/3, (m−1)/D } ≥ m/(2D).                     (1)

In particular the sum of ordinary k-ranks is at least (dimₖ P₀+dimₖ P₁)/(2 D²). For at least one fixed basis map β, every lift of β⊗u vᵀ has rank ≥c/4 for (u,v) in a dense open subset.

For any direct sum forming a presilting, the same conclusion holds with m the total multiplicity of any chosen nonstalk indecomposable summand. Indeed compress the lifts to that summand, which cannot increase ranks. The generic statement then follows either by compression or by the same four-term argument. Along any infinite sequence one can pass to a subsequence to fix the map β.

## Proof

The tangent map L is surjective by presilting. Its kernel H is the algebra of chain endomorphisms of the complex. This algebra is local. Indeed the finite-dimensional Fitting decomposition of any chain endomorphism is a direct sum decomposition of complexes with projective terms, and a minimal nonzero complex of projectives cannot be contractible. Indecomposability in the homotopy category therefore suffices. Every element of H outside R=rad H is invertible and has rank r equal to m.

Assume that every single rank-one coefficient has a lift of rank strictly less than c. We can include zero with its zero lift. The class of such a lift modulo the linear subspace R of the domain is unique, since the difference of two lifts belongs to H and has rank <m. Moreover on each coefficient space this class is bilinear in u,v. Indeed fixing one vector, additivity in the other follows since the three lifts in the asserted identity have total rank <3c≤m. Homogeneity follows in the same way. Thus the classes define a linear section

    s : Hom_B(P₁,P₀) → (End_B(P₀) ⊕ End_B(P₁))/R

of the map induced by L.

For a single rank-one coefficient A in either domain component, r(A)≤1 and L(A) is a sum of at most D single rank-one coefficients. In fact if A multiplies d on the left, each output multiplicity matrix has column space in the line of the chosen first vector of A. If A multiplies on the right, use the row spaces instead. There are at most D basis maps in total since the sum of all spaces of maps between indecomposable projectives has dimension D. Thus sL(A)−A modulo R belongs to H/R and has a representative of rank <D c+1≤m. It follows that sL(A)=A modulo R. Such A span the entire domain. This contradicts L(1,1)=0 with (1,1) outside R. We have m≥2 and D≥2 because d is minimal nonzero, giving the final numerical bound.

For the generic assertion, the pairs (u,v) having a lift of rank strictly less than c/4 form a constructible set by projection from the equations and rank conditions on a lift. If dense on every coefficient space they would contain a dense open set there. Given any u,v one could write u=u₁+u₂ and v=v₁+v₂ with all four pairs (u_i,v_j) in this open set, by intersecting the four dense open conditions on the freely chosen u₁,v₁. Summing the four lifts would give a lift of rank <c, already disproved.

## A consequence for limits

For a sequence of such indecomposables with m→∞ normalize all coefficient ranks by m. Use the algebraic ultraproduct of matrices and its ideal J of maps of normalized rank tending to zero, including rectangular maps. On taking the quotient by J the induced map on tangent spaces is still onto, since L is onto before taking the quotient. The map on kernels from the algebraic to the rank quotient is not onto. In fact choose the rank-one vectors in (1) and any lifts. The vectors vanish in the rank quotient, so the lifts become chain endomorphisms. If these sequences could be altered by elements of J into exact chain endomorphisms, the differences would be lifts of rank o(m), contradicting (1). The same holds after factoring out chain homotopies, since homotopies are given by matrix formulas and lift exactly.

Thus the image of the exact stabilizers is strictly smaller than the endomorphism ring of the limiting complex even modulo homotopy. This is an obstruction to lifting and does not alone contradict presilting or settle the conjecture.

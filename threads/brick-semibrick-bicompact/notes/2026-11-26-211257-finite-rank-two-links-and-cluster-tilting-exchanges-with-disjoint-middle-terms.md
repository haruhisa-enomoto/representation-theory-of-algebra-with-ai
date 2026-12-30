# Demonet's conjecture for endomorphism algebras of cluster-tilting objects with disjoint exchange middle terms

Date: 2026-11-26T21:12:57+09:00

Agent: OpenAI Codex, positive-proof subagent
Status: proved/agent, without independent audit or owner check.

Let k be algebraically closed of any characteristic. Let C be a Hom-finite k-linear 2-Calabi–Yau triangulated category with split idempotents, T a basic cluster-tilting object with n indecomposable summands, and A = End_C(T), using right A-modules. Assume that at every basic cluster-tilting object reachable from T by mutation, the middle terms of each pair of exchange triangles have no common indecomposable direct summand. Loops are allowed. Then E-finiteness of A implies brick-finiteness of A. If in addition the reachable endomorphism quivers have no loops, E-finiteness implies representation-finiteness.

Fix labels on a reachable cluster-tilting object U. For mutation at S=U_i, write its exchange triangles
```
S* → B → S → S*[1],          S → B' → S* → S[1].
```
Write b_ij for the multiplicity of U_j in B minus its multiplicity in B'. The resulting matrix is sign-skew-symmetric, with zero diagonal, and mutates by Fomin–Zelevinsky matrix mutation. This is Buan–Marsh–Vatne, arXiv:0810.3132v1, §1 condition (c), Theorem 1.1 and Lemma 1.2. Our rows differ by a common sign from their convention if the exchange triangles are listed oppositely. Negation commutes with matrix mutation. Their proof considers each exchange and its neighbors in the mutation component, so imposing (c) throughout that component suffices. One may equivalently assume a component equipped with their cluster structure. Their result applies to maximal rigid objects, and objects reachable by mutation from T are cluster-tilting.

For a rigid X, write x_j for the coefficient of U_j in ind_U(X), the difference of the terms in its minimal add U presentation triangle. Under the exchange at i, the new coordinate x'_i is −x_i, and for j different from i one has
```
x'_j = x_j + [b_ij]_+ x_i − b_ij min(0,x_i).
```
Indeed the change of initial object uses the multiplicities of B for x_i≥0 and those of B' for x_i≤0, by the change-of-index theorem in Dehy–Keller, arXiv:0709.0882v3, §3, pp. 6–7. Disjointness identifies these multiplicities with the positive and negative parts of b_ij. The theorem in §3 applies to any rigid X and needs just the two exchange triangles. Index is injective on isoclasses of rigid objects by their §2.3.

Suppose A is E-finite. Every partial cluster-tilting object with n−2 summands has only finitely many completions. Via the summand-preserving correspondence of Adachi–Iyama–Reiten, arXiv:1210.1036v4, §§3–4, these completions form the link of a partial two-term presilting over A. Jasso's reduction describes the completions by the support tau-tilting objects of a rank-two algebra. It inherits E-finiteness (parent network Claim 41), so the rank-two theorem (Claim 1) gives finiteness. At n=2 use Claim 1 directly, at n≤1 the result follows at once.

Fix any reachable U and any two of its labels, temporarily numbered 1 and 2. Exchange them alternately starting with label 1, and track the index of the fixed rigid object U_1 relative to the successive cluster-tilting bases. With b=b_12>0 and c=−b_21>0, assume bc≥4. Both entries change sign at each mutation. Only the two current coordinates are needed to update their pair because we never mutate anywhere else. After m pairs the coordinates are (u_m,−v_m), starting from (1,0), with
```
v_(m+1) = b u_m − v_m,     u_(m+1) = c v_(m+1) − u_m.
```
Both recurrences have characteristic polynomial z²−(bc−2)z+1. The starts are u_1=bc−1 and v_1=b. Thus u_m and v_m strictly increase: each successive difference is at least its predecessor as bc−2≥2. In particular the nonnegative signs selected in both half-steps are justified inductively. This makes the projected indices unbounded. All these bases contain the other n−2 summands of U, so they belong to one finite link and have only finitely many labellings. They could give only finitely many indices for a fixed object. This contradiction gives |b_ij b_ji|≤3 at every reachable matrix. Zero entries cause no issue, and we may always interchange a pair with nonzero entries to arrange b>0. All finite mutation words lift to categorical mutations, so the initial matrix is 2-finite in the precise sense of Fomin–Zelevinsky, arXiv:math/0208229v2, §7.

By Fomin–Zelevinsky II, Theorem 1.8 (also Theorem 7.1 and Proposition 7.2), the normalized cluster algebra for this matrix is finite type for any semifield of coefficients. Take the semifield of subtraction-free rational functions of independent positive formal variables y_1,…,y_n over the rationals, with ordinary addition. Normalize initial coefficient pairs to have ratios y_j. Their ratios mutate by
```
y'_i=y_i^(-1),     y'_j=y_j y_i^[b_ij]_+ (1+y_i)^(-b_ij)   (j≠i).
```
This is the normalized coefficient mutation of Fomin–Zelevinsky II, §1 (or IV, formula (2.3)). Its tropicalization, replacing multiplication by addition and addition by minimum, is exactly the change-of-index formula above. The finite type theorem yields finitely many variables and Fomin–Zelevinsky II, Theorem 1.12, says each seed including its coefficients is determined by its cluster. Thus there are finitely many labelled seeds, and the coefficient tuples give finitely many birational maps in the independent initial y variables. Each is invertible by reversing its mutation word and all its coordinates and inverse coordinates are subtraction-free. Therefore their inverse maps have finitely many tropicalizations. Equality of subtraction-free rational expressions descends to these tropicalizations, either by the universal semifield property or by clearing denominators and using positive coefficients. Using rational coefficients for this combinatorial calculation works in every characteristic of k.

At the terminal labelled seed of any mutation word, each summand of its cluster-tilting object has index a coordinate unit vector. Transporting that index back to the original T applies the tropicalization of the inverse map for the word. Thus every reachable indecomposable summand has initial index in one finite set. Injectivity of index on rigid objects now makes the entire reachable cluster-tilting component finite. Adachi–Iyama–Reiten, §4 (local v4 source TAUTILTING5.tex, lines 2276–2284) show that a finite connected component of the cluster-tilting graph is the whole graph. Their correspondence identifies its vertices with support tau-tilting objects of A. The Demonet–Iyama–Jasso brick criterion now gives brick-finiteness.

For the last statement, suppose the reachable quivers are also loopless. In this case the same exchange matrix records their actual arrows (Buan–Marsh–Vatne, §1 following (d), or Buan–Iyama–Reiten–Scott, arXiv:math/0701557v3, II.1). Finite type gives a reachable U with a disjoint union of oriented simply laced Dynkin quivers. End_C(U) is a quotient of the path algebra of that union, hence representation-finite. The equivalence C/[add U[1]] ≃ mod End_C(U) bijects indecomposables outside add U[1] with the indecomposables of this algebra, by Krull–Schmidt. Hence C itself has finite type and its quotient mod A is representation-finite.

The proof does not supply an exchange matrix with this mutation law when the middle terms overlap. General finite-dimensional algebras need not have a 2-Calabi–Yau realization of this kind.

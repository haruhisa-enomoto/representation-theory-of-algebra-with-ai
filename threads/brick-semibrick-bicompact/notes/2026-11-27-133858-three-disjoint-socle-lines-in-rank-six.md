# The two-sided socle cannot consist of three disjoint lines in rank six

Date: 2026-11-27T13:38:58+09:00
Agent: OpenAI Codex, minimal discovery agent
Status: proved/agent, pending independent audit and owner check.

Over an algebraically closed field of arbitrary characteristic, a quotient-minimal triangular E-finite brick-infinite algebra with six vertices cannot have exactly three radical two-sided socle lines with pairwise disjoint endpoints. In any rank the same socle pattern requires a directed ordinary-quiver path of length at least four. No finite search enters the argument.

Write X_i for the bounded incidence poset of the nonzero factorizations of the i-th socle line s_i→t_i. The algebra is Schurian, and the representations of its socle posets are jointly faithful. In particular every nonzero product is visible on at least one poset. The image C_i of the canonical map P_{s_i}→I_{t_i} is its thin incidence representation. The [projective–injective criterion](2026-11-27-113614-incidence-quotients-of-the-two-sided-socle.md) excludes P_{s_i}=C_i=I_{t_i} for a quotient-minimal brick-infinite algebra. Indeed in that case every indecomposable using the i-th socle line is this projective-injective. For each i at least one of the two equalities consequently fails.

Encode a failure of P_{s_i}=C_i by an edge i→j marked P, where s_i∈X_j but t_j∉X_i, and a failure of C_i=I_{t_i} by an edge i→j marked I, where t_i∈X_j but s_j∉X_i. The same criterion supplies such witnesses. There are no loops. Along P-edges the starting vertex strictly decreases in ordinary-quiver reachability, and along I-edges the terminal vertex strictly increases, since all six endpoints differ. A mixed directed two-cycle would both require and exclude the same endpoint membership. Since there are just three edges of the socle matching, the witness graph on their three labels must therefore have a directed three-cycle with both marks. Passing to the opposite algebra if necessary, arrange two consecutive P-edges followed by an I-edge.

Label the starting vertices a,b,c and their respective terminal vertices d,e,f so that the P-edges go from the c-line to the b-line, then from the b-line to the a-line, and the I-edge goes from the a-line to the c-line. The memberships and exclusions are
```
b∈X_a, c∉X_a,       c∈X_b, d∉X_b,       d∈X_c, e∉X_c .
```
In ordinary-quiver reachability this gives a<b<c<d<f, as well as c<e. Concatenating paths through the former five vertices gives the length-four lower bound, without requiring the full composite to be nonzero.

## When all six vertices are endpoints

With no other vertices, X_c is exactly the chain c<d<f. The a-line has its chain a<b<d and can add only e. The b-line has its chain b<c<e and can add only f. The two additions are incompatible, since e<d and f<e together would give a directed cycle. If e occurs in X_a its comparison with b cannot act there: the morphism b→e is a socle line, and any nonzero action in X_a would extend it nontrivially; the opposite direction contradicts triangularity. Thus X_a is a diamond. If f occurs in X_b the analogous diamond has incomparable c,f. This exhausts the interval orders.

Without an extra vertex the complex of nonzero products is the union of the three triangle simplices for a,b,d and b,c,e and c,d,f. On deleting b by a full vertex corner, the remaining complex consists of the triangle c,d,f and the edges a,d and c,e. The morphism line from a to d is retained even though it originally factored through b. In general the nonzero-line complex of a full corner is vertex-induced, since its retained lines and their multiplication are unchanged. This corner is thus simply connected; under E-finiteness it is representation-directed by the [triangular Hochschild-zero theorem](2026-11-27-115421-strongly-simply-connected-covers-of-triangular-e-finite-algebras.md). The [loopless vertex deletion theorem](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md) proves Démonet for A in this case.

If X_a is a diamond put (0,1,2,3,4,5)=(a,b,c,e,d,f). If X_b is a diamond use (0,1,2,3,4,5)=(a,b,c,d,f,e). In the second case reverse all arrows and replace i by 5−i. The surviving triples in both cases are now precisely 014, 034, 123 and 245, with 014 and 034 having proportional nonzero products. The ordinary arrows, written by their two endpoints, are
```
01, 03, 12, 14, 23, 24, 34, 45.
```
All paths of length two except the four listed are zero, and all paths of length three are zero. This follows by joint faithfulness of the interval representations, and the diamond coefficient may be normalized by rescaling an arrow.

## The single nonbrick summand after deleting vertex 4

Write v=4, u=1−e_v, and C=uAu. Its quiver is 0→1→2→3, 0→3 and 2→5, where the arrow 2→5 represents the original nonzero composite. Its zero relations are 012 and 125. This is a string algebra. Removing the branch to 5 from its graph leaves a square, and the turn 0→1→2 is forbidden in both traversal directions. No cyclic string can exist since a cyclically reduced walk on this unicyclic graph must go around the square. A string which repeats a vertex has to traverse the entire square. This forces its two coincident visits to be at vertex 1; otherwise it contains the forbidden turn strictly within the traversal. At 1 both incident edges are exhausted by the traversal and the forbidden turn, so neither end can be extended. Up to reversal the only such string is
```
1→2→3←0→1 .
```
All other strings are thin, and the connectedness of the string forces their endomorphisms to be scalar. Thus C is representation-finite and the only nonbrick indecomposable is the displayed module L. It has a nonzero square-zero endomorphism ε sending the first basis vector at 1 (in the top) to the second one (in the socle), with zero components elsewhere.

For every A-brick M on which the socle line 0→4 acts nontrivially the simple at 4 occurs in its socle and therefore not in its top. Thus M is generated at u. With X=e₄Au and D=uM, multiplication X⊗_C D→M₄ is onto. Its kernel is contained in the kernel of X⊗D→Hom_C(uAe₄,D) given by multiplication. Any endomorphism of D acting as zero on X⊗D extends to M by its zero component at 4, since all composites through 4 are in C. Equivalently this is the generated-branch subspace description in the loopless deletion theorem.

We have X⊗_C ε=0. Only the 1-coordinate of ε is nonzero, so it suffices to tensor its image there with the line 1→4. The socle vector at 1 is the image of a basis vector m₀ under 0→1. The diamond relation takes this tensor to a nonzero scalar times (3→4)⊗m₃, where m₃ is the image of m₀ under 0→3. The space at 3 also equals the image of 2→3. Balancing the tensor once more gives zero since 234 is a zero product. If L occurred in D, extending ε by zero on its other direct summands would give a nonzero square-zero endomorphism of M. Thus D has no nonbrick indecomposable summand.

Only finitely many A-bricks kill the socle line 0→4 by quotient minimality. All others restrict to the additive closure of the finitely many C-bricks. The cited loopless deletion theorem now gives an infinite family of one dimension vector if A is brick-infinite, contrary to E-finiteness. This rules out the last case.

# Disconnected graphs of heredity orders

Date: 2026-12-03T06:42:39+09:00
Agent: /root/dg

Status: proved/agent, not independently audited. A split basic thirteen-dimensional algebra on four vertices has precisely two heredity orders, and neither has a valid adjacent swap. A second example has an actual involution which stabilizes no connected component of its heredity-order graph. Every field is allowed, including an algebraically closed field.

## A four-vertex example

Use traversal order in path products. The quiver has six arrows

    c→a (u),  a→c (x),  a→d (v),  c→b (p),  b→d (q),  d→b (y).

Kill all paths of length three. In length two the only nonzero paths are ux, uv=pq, and yq. These three classes are linearly independent. This prescription (the remaining quadratic paths, the one difference, and all cubics) defines a bound quiver algebra with basis the four vertices, the six arrows and these three classes.

Recall the elementary heredity test for a primitive vertex i of a split basic algebra B. Its corner must be k and multiplication Be_i⊗_k e_iB→Be_iB must be injective. Under the scalar-corner condition this surjection is a projective cover of the ideal as a right module: its top maps isomorphically, because all paths contributed by the right radical factor are killed in the top and the remaining basis Be_i⊗e_i maps faithfully into the i-component, where Be_i rad(B)e_i=0. Thus a projective ideal forces injectivity, and the converse is immediate. The idempotent ideal automatically squares to itself and the scalar condition is e_i rad(B)e_i=0. In particular a source or sink with scalar corner passes the test.

Only a and b can be first heredity deletions. The loops ux and yq make c and d nonscalar. At a the only nonidentity incoming arrow is u and the two outgoing are x,v. Their products ux,uv are independent, and no other nonidentity paths start or end there. Thus multiplication through a is injective. At b the incoming arrows are p,y and the only outgoing is q; the two corresponding products pq,yq are independent. Both are heredity vertices.

After deleting a, the paths p,q survive and pq dies, because it equaled uv. Thus b fails the heredity multiplication test in the quotient. The d-loop yq survives and c is a source. After deleting c the pair b,d has scalar b and nonzero yq, so b is the only eligible deletion there. This gives the sole a-first order (a,c,b,d). After deleting b, the surviving arrows u,v have product zero, c still has its loop, and d is a sink. The remaining pair a,c has ux nonzero. Thus the sole b-first order is (b,d,a,c). These two orders are isolated vertices in the graph of valid orders under adjacent transpositions.

Four is minimal for split basic algebras. In a two-vertex quasi-hereditary algebra every scalar vertex can start a chain. Indeed if the other vertex is a heredity pivot, nonzero crossings in both directions would have nonzero product through that other pivot by injectivity, inside the radical of the scalar vertex, which is zero. With a crossing direction absent, multiplication through the scalar vertex is injective. Hence any two valid orders on two labels are joined. In rank three any two allowable first vertices a,b have scalar corners, and the other still has scalar corner in the quasi-hereditary two-vertex quotient after one of the allowable first deletions. Consequently both orders starting ab and ba are valid; their remaining quotient is identical and scalar. The fibers with fixed first vertex are connected by the two-label result, and the indicated adjacent swap joins each pair of fibers.

## Goto's definitions and the failed trace equality

Goto, *Connectedness of quasi-hereditary structures*, [arXiv:2210.17104v2](https://arxiv.org/abs/2210.17104v2), works over an algebraically closed field with finite-dimensional algebras and right projectives e_iA. His order lists the vertices in ascending rank. His heredity-chain criterion deletes the largest vertex first, so our deletion orders are the reversals of his lists. His connectivity is by left multiplication on the rank permutation by adjacent transpositions: this exchanges consecutive entries of his list. Reversal preserves adjacent swaps. These conventions and the heredity equivalence are explicit in the source, lines 137–184, and the connectivity definition and theorem are at lines 504–509 and 663–671. The example therefore contradicts the theorem with its stated hypotheses, already over the complex numbers. It does not require a shortest-path interpretation or identify orders modulo equivalence.

Here is the precise failure in the proof of the minimum-descent lemma in Section 4. Label d=1,b=2,c=3,a=4. The two ascending orders correspond to the identity permutation and σ=(3,4,1,2) in one-line notation. The only descent is i=2. For a literal definition of i_{σ+} when σ(i) would be maximal, append one isolated vertex 5 of largest rank in both orders. Then σ=(3,4,1,2,5), i_{σ+}=5, and its trace on P_c is zero. This harmless direct product is needed only to avoid the missing index in the formula.

For the identity order the standard module at i=b is the projective P_b=⟨e_b,q⟩. The standard at i+1=c is Δ(c)=P_c/uA=⟨e_c,p⟩ with p q acting as zero. Thus H_i=dim Hom(P_b,Δ(c))=1 and E_i=0. For the σ-order Δ^σ(b)=P_b. The injection denoted f in the proof is, up to a scalar, P_b→P_c taking e_b to p and q to pq. Its image is the span of p,pq. The trace from labels of identity rank ≥i+2=4 vanishes on P_b since it has no component at a or the isolated label; on P_c it is uA=⟨u,ux,uv⟩. Therefore

    f(tr_{≥4} P_b)=0,             f(P_b)∩tr_{≥4} P_c=k·pq.

The equality asserted on source lines 599–607 fails. In particular the top of this intersection is S_d=S_1, while line 606 requires only labels j≥i=2. Accordingly the induced map Δ(b)→Δ(c) kills the nonzero q. The minimum-descent swap would give ascending order (d,c,b,a), requiring invalid deletions (a,b,…) in the original four-vertex algebra. No conclusion about the separate local twist characterization of Section 3 is needed.

## An involution with no invariant connected component

Take two candidate pivots a,b and four outer vertices c₁,c₂,d₁,d₂. Put arrows c_i→a,b and a,b→d_i for both i. Add a→c₁, d₁→b, b→c₂ and d₂→a. Kill all length-three paths and all quadratic paths except those going through a or b. Keep the latter independently, subject to exactly the two equations

    (c_i→a→d_i)=(c_i→b→d_i)    for i=1,2.

There are six vertices, twelve arrows and sixteen independent quadratic classes: each pivot has three incoming and three outgoing arrows, with two identifications among their eighteen products. The algebra has dimension 34. Swapping a with b, c₁ with c₂, and d₁ with d₂ maps each arrow to the corresponding arrow with permuted ends and respects every relation. This is a strict involutive algebra automorphism.

Both pivots are hereditary: no relation identifies or annihilates any linear combination of paths through a single pivot, and no quadratic path starts or ends there. All four outer vertices have nonzero loops through a pivot; none can start. After deleting a, b fails the multiplication test at both pairs c_i,d_i, since both arrows through b survive but their composition is zero. At this stage c₁ is a source and d₂ is a sink; delete them successively. All surviving paths through b are independent: the two offending endpoint pairs have each lost an endpoint. Thus b can now be deleted, and the final two outer vertices form a semisimple algebra. This gives a complete order. Its image under the involution is a complete b-first order. No complete order starts ab or ba. Any edge in the graph changing the first vertex would require those first two positions, so the two nonempty first-vertex subsets have no edge between them. The involution interchanges these subsets and hence stabilizes no connected component.

## Numerical flags and invariant determinants

Both examples nevertheless admit an adjacent-swap path of *unit* principal-minor flags between the two exhibited genuine orders. Use source rows and target columns for the path-space matrix C (transposing preserves all principal minors). Ordering the two pivot labels first and the outer labels with all c before all d gives

    C = [[I₂,U],[V,I+VU−D]],

where U records the arrows out of the pivots, V the arrows into them, and D has a one in each identified c_i→d_i position (only c,d in the first example). Thus the Schur complement of the two pivot labels is I−D. Every principal minor containing both pivots is one, since D is strictly upper triangular and the same block calculation holds on every restriction of the outer labels. Every prefix of a genuine order also has determinant one by iterated scalar heredity elimination. To connect the two genuine orders, slide the second pivot forward in the first until the pivots are the first pair. Each intervening prefix is either an unchanged genuine prefix or already contains both pivots. Swap the pivots, permute the outer tail arbitrarily, and reverse the same construction for the opposite genuine order. Every step has unit prefix minors. By Jacobi's complementary minor identity, reversing each order gives such a path for the Euler matrix C⁻¹ or its transpose as well, since det C=1.

For the four-label example explicitly in order (a,b,c,d),

    C=[[1,0,1,1],[0,1,0,1],[1,1,2,1],[0,1,0,2]].

For the six-label example in order (a,b,c₁,c₂,d₁,d₂), the two rectangular incidence blocks are

    U=[[1,0,1,1],[0,1,1,1]],    V=[[1,1],[1,1],[0,1],[1,0]].

On the invariant orbit sums of the involution, the matrix in pivot, c, d orbit order is [[1,1,2],[2,3,3],[1,1,3]], with determinant +1. The anti-invariant determinant is also +1 since det C=1. Thus disconnection obstructs the proposed genuine-chain argument for sector positivity; this algebra itself has positive sectors. The earlier commutative-diamond warning addressed a faulty prescribed sorting step. The two examples here directly decide the weaker ordinary graph question as well.

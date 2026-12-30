# One-dimensional components of submodule Grassmannians in E-finite type

Date: 2026-11-27T22:01:25+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Assume that A is finite-dimensional and E-finite over an algebraically closed field. Put G=Gr_e(M) for a finite module M. Give submodules of the same vector the integer distance d(U,V)=dim U−dim(U∩V), and use the Plücker embedding of subspaces of the entire underlying vector space.

**Theorem.** The reduced structure on every one-dimensional irreducible component C of G is a rational normal curve in its linear span. There are fixed submodules K⊂H with H/K=B⊕B for a brick B and C consists exactly of the submodules between K and H given by scalar lines in this double. For every V∈G there is a unique a∈C such that for all U∈C different from a,

    d(U,V)=d(a,V)+dim B.

If G itself is one-dimensional, the incidence graph of its irreducible components and their multiple intersection points is a tree. In particular any cycle of irreducible curves in a one-dimensional submodule Grassmannian rules out E-finiteness, even for a connected Grassmannian all of whose components are projective lines.

## The curve and its distinguished point

Choose U on C outside every other component of G, and V a different point of G. Set I=U∩V. Use a least-positive-rank map f:U/I→V/I. Its image B is a brick by the [equal-class exchange construction](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md). In (U+V)/I the pencil of graphs of tf joins U/I to ker f ⊕ im f. Denote by P the inverse image of the latter. All of the pencil lies in C since it is irreducible and contains U. Its image is closed and one-dimensional, so is all of C with its reduced structure. Its common intersection is K=U∩P and its sum is H=U+P. Modulo K both ends are B and the members are the scalar lines in B². These intrinsic descriptions determine K,H from C. For r=dim B the moving part of the Plücker coordinates is the wedge of s x_i+t y_i for matching bases 1≤i≤r of the two copies. For each j the coefficient of s^{r−j}t^j contains basis wedge monomials occurring for no other j, each with coefficient ±1. The coefficient vectors are linearly independent in every characteristic, proving the rational normal form and degree r.

For a prescribed V put W=((H∩V)+K)/K in H/K. Choose U on C as above, different from V, with dim(U∩V) minimal on C. Exchange towards V again. The resulting pencil fills C, hence its common intersection and sum are K,H. Its exchange degree is r and its endpoint P has dim(P∩V)=dim(U∩V)+r. For any Z∈C,

    dim((Z/K)∩W)=dim(Z∩V)−dim(K∩V).

Every left side is between 0 and r. It equals 0 for U and r for P. Thus W contains the B-line P/K and meets the complementary B-line U/K trivially, forcing W=P/K by dimensions. All other B-lines in C have trivial intersection with W, proving uniqueness and the distance formula. Intrinsically a is the inverse image of W.

## The incidence graph in dimension one

The previous [connectedness theorem](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md) makes G connected, so in dimension one every point belongs to a curve component. Two components share at most one point: any two different points on one pencil recover K,H as their intersection and sum. They also recover the full pencil since isomorphisms between the two copies of a brick differ only by scalars. Make a finite bipartite graph of components and their junctions, inserting one additional distinguished point V if needed. This is connected because G is connected and projective.

For each point U≠V there is exactly one component through U admitting a step to some P≠U such that d(U,V)=d(U,P)+d(P,V). Existence follows from the exchange construction. For uniqueness consider such a step on any of the pencil components through U. Equality in the subspace triangle inequality gives I=U∩V⊂P⊂U+V: inside P the sum of U∩P and V∩P has dimension at most dim P, and equality in the distance inequality forces equality here and I⊂P. All members of this pencil lie between U∩P and U+P, hence in the fixed interval between I and U+V. In this interval a graph chart at U consists of the affine space Hom_A(U/I,V/I). Its dimension is exactly one, since it embeds in the one-dimensional G and contains an open portion of the pencil. Every such component therefore contains the same one-dimensional chart densely and is unique. Within any component admitting this step P must be the distinguished closest point supplied by the formula above.

For a component C its closest point a to V is a graph vertex. If a≠V, exchange from a towards V is possible and must use a different component, so a is a junction. Give a point vertex its distance to V, and C the height d(a,V)+(dim B)/2. Orient graph edges towards lower height. Each component has exactly one downward edge, to a. Each point other than V has exactly one downward edge by the previous paragraph, and V has none. Hence the connected finite graph has one fewer edges than vertices. It is a tree.

## A connected countertest for three arrows

For the three-arrow Kronecker algebra take vertex spaces k³ and arrows

    F(x,y,z)=(x,0,0),   G(x,y,z)=(z,y,0),   H(x,y,z)=(y,x,z).

This module is a brick. H is invertible; the common centralizer of H⁻¹F=e₂₁ and H⁻¹G=N=e₁₂+e₂₃ is scalar. Indeed the centralizer of the single Jordan block is k[N] and the commutators of N,N² with e₂₁ are independent. To choose a submodule of vector (1,2), pick a source line [x:y:z] and a target plane containing its three images. The determinant of the matrix of images is xyz. On xyz=0 its rank is everywhere two: H never vanishes, on x≠0 a second direction comes from F or G, on x=0,y≠0 from G, and at [0:0:1] from G. More explicitly when x≠0 and H were proportional to F its second coordinate x would have to vanish. When x=0 and y≠0 the second coordinate of G is nonzero and that of H is zero. A nonvanishing two-by-two minor determines the unique plane regularly on each such chart, also scheme-theoretically by elimination of the remaining incidence equation. Thus the Grassmannian is the reduced triangle of coordinate lines. Its incidence graph is a cycle.

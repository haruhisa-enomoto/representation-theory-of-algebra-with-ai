# Short uniserial summands and local modules on acyclic quivers

Date: 2026-12-04T05:45:41+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a split basic finite-dimensional algebra with n simple modules. A mutually self-orthogonal family of pairwise nonisomorphic uniserial modules of composition length at most two, each of finite projective and injective dimension, has at most n members. In particular this bound holds in finite global dimension, with no grading assumption. There is also a bound of n for local summands of arbitrary length when the ordinary quiver is acyclic.

## A graph for the length-two calculation

It suffices to consider a finite family with r members. Make one vertex for each simple and an extra vertex *. For a length-two member put a directed edge from its simple top to its simple socle. Parallel edges and loops are initially allowed. For a simple member S_v put an undirected edge joining v to *. We show that every component containing a cycle is a single directed cycle disjoint from *. This implies the bound: trees have one fewer edge than vertices, directed cycles have equally many, and the component containing * is a tree.

Index the columns of the n×r matrices T and S by the family. Each column of T marks the top and each column of S the socle. Write L for the r×r diagonal matrix marking the length-two members by one and the simples by zero. The dimension-vector matrix is D=T+SL=S+TL. The matrix H of ordinary Hom dimensions with domain indexing the rows satisfies

    H = Tᵗ S + L.

For a pair of length-two uniserials, any map with proper nonzero image factors from the simple top of its source to the simple socle of its target. Any other nonzero map is an isomorphism. On an indecomposable diagonal the induced action on its one-dimensional top gives the scalar quotient of its endomorphism algebra. The same top-to-socle formula, without the extra identity term, covers every pair with a simple member.

Taking a finite projective resolution of each member gives H=GᵗD for an integral matrix G, since all higher Ext between members vanish. Finite injective resolutions similarly give H=DᵗJ for an integral matrix J. These identities use that the vertex simples are split. In particular, over the field with two elements every c in the kernel of D lies in the kernels of both H and Hᵗ. Writing x=Lc and using the two expressions for D gives

    x = TᵗT x = SᵗS x.

Take for c the indicator of any undirected circuit, including a loop or two parallel edges. It belongs to the kernel since D is the graph incidence matrix modulo two with the * row deleted. At each vertex, every edge with that top must have the same x-coordinate, namely the parity of the length-two circuit edges leaving the vertex. The corresponding statement holds for edges with that socle. The coordinate of a simple member is zero in x. Consequently a circuit cannot pass through *: at any vertex where a simple circuit edge meets a length-two circuit edge the corresponding top or socle equality would equate zero and one. There is only one simple edge at any given ordinary vertex.

At a vertex on a circuit disjoint from *, two outgoing circuit edges would have even outgoing count and therefore both would have coordinate zero. The same holds for two incoming circuit edges. The circuit is thus directed, with one incoming and one outgoing edge at each of its vertices. The common-coordinate equalities force every other edge incident there to have coordinate one as well, which is impossible outside the circuit or for a simple edge. The circuit forms its entire component. This proves the graph assertion and hence r≤n.

## Local modules over triangular algebras

Suppose the ordinary quiver of A is acyclic. Order its vertices topologically, with the composition factors of the projective at v occurring at v or later vertices in the path direction. In every module with simple top S_v, this top occurs with multiplicity one: the module is a quotient of that vertex projective, and only the length-zero path returns to v.

For local modules U,V, a nonzero map requires the top vertex of U to occur in V. If the two tops coincide, any nonzero map hits the top of V and hence surjects. Order the family first by its top vertices and within each top by composition length. A nonzero map runs in one direction in the vertex order and, for a common top, from longer to shorter modules unless it is an isomorphism. Thus the ordinary Hom matrix is triangular after ordering the two criteria consistently. Its diagonal entries are positive. The finite projective Euler factorization H=GᵗD then gives r≤n. Finite projective resolutions exist here since the quiver is acyclic. This argument allows inhomogeneous relations and any split field.

## Canonical implications

Any uniserial counterexample to SOP-024 over a split algebra of finite global dimension needs a summand of composition length at least three, and its quiver must contain an oriented cycle. The [six-simple family of local bricks](2026-12-04-053553-local-bricks-of-projective-dimension-three.md) satisfies the local conclusion sought in SOP-024 but has nonsimple socles.

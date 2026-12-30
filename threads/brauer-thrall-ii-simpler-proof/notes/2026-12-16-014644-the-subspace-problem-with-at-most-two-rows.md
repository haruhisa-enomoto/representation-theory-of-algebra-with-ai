# The subspace problem with at most two rows per indecomposable

Date: 2026-12-16T01:46:44+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner check. No priority claim.

Let k be algebraically closed. Let P be a Hom-finite idempotent-complete additive k-category with an additive generator. Fix a k-linear functor F to finite-dimensional vector spaces. Objects under consideration are maps U→F(X), with commuting squares using arbitrary maps on U and maps in P on X. Assume there are only finitely many isomorphism classes at each fixed dim U and X. Call this discreteness.

**Theorem.** If dim F(i)≤2 for each indecomposable i in P, there are only finitely many indecomposable objects in all shapes together.

This is a case of the [first-family input needed for the Artin argument](2026-12-16-012548-deletion-and-the-first-family.md). The proof uses ordinary finite-type posets. Positions tied by row operations form chains. Separate the two rows by an edge in a tree and solve the problem at one vertex at a time. Each indecomposable on one side of a cut has at most one dimension at the cut. Long trees would then repeat identical data about endomorphisms at two cuts, and joining the cuts gives a scalar family. The last argument works even over an algebraic closure of a finite field.

## 1. The elementary row operations

Objects i with F(i)=0 split off. On the others kill the ideal of maps acting by zero. This does not affect isomorphism classes or indecomposability, since the ideal on each sum lies in the radical by locality. We can henceforth describe maps in P by their actions. We call i a single or a double according to dim F(i). The following description is the elementary two-row part of the methods of Nazarova–Roiter and Roiter–Sergeichuk. Compare [arXiv:0709.2455v1](https://arxiv.org/abs/0709.2455v1), source, especially the slot order and Lemmas 7, 10 and 11. We give the arguments under discreteness.

For later use, discreteness alone forces dim F(i)≤3 over an algebraically closed field. Each nonzero Loewy layer of F(i) under End(i) is one-dimensional. Otherwise lift different lines in the layer to obtain inequivalent lines, since every unit acts on that layer by a scalar. If there are at least four layers, take two copies and mark four ordered lines in k², one on each of four layers, lifting them on fixed separate coordinates of the radical flag. The subspace they span has those lines as its associated graded. All four lines must transform by the same invertible matrix on the two copies, which leaves a cross ratio. Compare Tang's capacity argument, lines 1213–1299.

For a double, the radical of End(i) cannot act trivially. Otherwise the lines in F(i) give an infinite family. In a suitable basis the action of End(i) is kI+kE₂₁, by triangularizing its nilpotent radical. Write i₁,i₂ for its positions. A morphism space between two different doubles is stable under multiplication by E₂₁ on each side. If any upper right entry occurs, the space is full, by the two multiplications. Otherwise any nonzero space contains E₂₁ and its diagonal part is a subspace of k². Thus the operations are individual entries, with the one possible exception of a tied pair of diagonal entries (a,b) in a fixed line with ab≠0 on a generator. With a single involved all allowed entries are individual by the same multiplication.

Order the positions by x<y if the entry from x to y occurs in a radical operation. This is a strict poset. Use the individual or paired generators above to compose along a chain. Each has at most one nonzero entry in each column, so the composite is nonzero on the starting position. A cycle would contradict nilpotence. In particular i₁<i₂. Write i→j if the diagonal entries from i to j are tied.

The graph of these arrows is a union of chains with possible extra forward arrows. To see this, suppose i→j and i→h. If j₁,h₁ are incomparable and j₂,h₂ are incomparable, the planes with generators

    j₁+h₁,       j₂+λh₂

in F(j⊕h) give infinitely many orbits as λ runs through nonzero scalars. Indeed the first two coordinates force equal invertible scalars and the last two then identify λ. If for example j₁<h₁ or j₂<h₂, composing with the tie out of i forces j→h. An individual entry would have given a forbidden individual entry from i to h. The incoming case follows dually, or by the same plane test and composition on the other side. Thus the transitive reduction has at most one incoming and one outgoing arrow per double. It has no cycles and each component is linearly ordered with each consecutive pair tied.

Every pair i<j in such a chain has both corresponding entries. If those are tied, every intermediate comparison between i₁ and j₁, or i₂ and j₂, has to use matching tied entries. Otherwise composition yields an individual entry from i to j. In particular all subintervals are tied. Rescale the two bases successively along each chain so the tied entries always agree. This works first for consecutive pairs, then for longer ties by composition.

For a chain with multiplicity spaces Vᵢ let D denote the triangular matrix algebra on that chain retaining only diagonal blocks and tied blocks. Multiplication discards every other block. It is a quotient of the row-operation algebra on either set of chain positions by the intermediate-comparison property. The two projections to D must agree. All remaining individual entries are independent. This description works for rectangular morphisms as well.

## 2. Ordinary posets and a chain observation

For a poset of positions, ordinary row operations allow a block from x to y for x≤y, independently, and arbitrary column operations on the source. We use these classical facts.

* Discreteness implies positive integral values on nonzero nonnegative vectors for the Tits form
  `u² + Σ vₓ² + Σ_{x<y} vₓvᵧ − uΣ vₓ`. Indeed the object space is affine of dimension uΣ vₓ, and the acting group has dimension the sum of the first three terms and has the common scalar in each stabilizer. Consequently the poset has finite type and its indecomposables have only scalar endomorphisms in the matrix problem. See the poset results collected in Babych–Golovashchuk, [On schurity of one-sided bimodule problems](https://admjournal.luguniv.edu.ua/index.php/adm/article/download/1469/pdf), Lemma 4, p. 160. The poset results suffice here.
* There is an absolute bound on u+Σ vₓ for these indecomposables. We use M. M. Kleiner, *On the exact representations of partially ordered sets of finite type*, Theorem 1, p. 618 and Proposition 2, p. 627. Transpose matrices to use column positions. The support of an indecomposable is one of the sincere posets in the theorem, possibly with the order reversed. Pure sources and targets satisfy the bound directly.

**Chain observation.** Let p₁<...<pₘ be a chain in this poset. If no indecomposable has positive multiplicity at two consecutive positions of this chain, none has positive multiplicity at two different positions in it.

Here are details from Kleiner's short list. If p<r occur together in an indecomposable, use its support. Except for one case, one of the following holds.

* Two incomparable points are both incomparable with p and r.
* There are points a>p and b<r with a incomparable with r and b, and b incomparable with p. A point z is incomparable with all four.

To spell out the list check, the primitive supports with comparable points are three disjoint chains and give the first alternative. The other supports are three chains A,B,C, with subscript 1 the greatest in each. The table lists the additional comparisons, using letters in place of the names of the posets. There are no other cross comparisons.

| Chain lengths | Additional comparisons |
| --- | --- |
| 2,2,2 or 2,2,3 | a₁>b₂ |
| 3,1,3 | a₁>c₃ |
| 3,2,3 | a₁>b₂ and b₁>a₃ |
| 2,2,4 | a₁>b₂ and c₁>b₂ |
| 2,2,4 | a₁>b₂ and a₁>c₄ |

For pairs on a single chain take one incomparable point on each other chain. This works except for a₃<a₁ in the pattern (3,2,3). For each cross pair take the next point on either of its chains towards the interior and an uninvolved point of the third chain, giving the second alternative. For (2,2,4) use an endpoint of the third chain away from the extra comparison. Reversal preserves both alternatives.

Two comparable positions with two common mutually incomparable points occur together in an indecomposable. Use the plane with the two comparable positions spanning a flag of a line in the plane and the other two giving two more distinct lines. In column form the four vectors can be e₁,e₂,e₂,e₁+e₂ in the corresponding order. Every endomorphism preserves three different lines, and all position maps are forced by the plane map.

Suppose p and r are nonconsecutive members of the chain. In the first alternative both common incomparable points stay incomparable with the intervening positions, proving the observation. In the second let q be the first after p, q′ the last before r. To avoid the preceding four-point test at p,q with b,z we need b<q. Indeed q≤b would force p<b. Dually q′<a. This contradicts b incomparable with a.

In the exceptional case p=a₃,r=a₁, the same test forces b₂<q≤q′<b₁, using any c as z. Then a₂ is incomparable with q, since a₂ is incomparable with b₂ and b₁. The point a₂, the chain b₂<q<b₁ and the three c's form three mutually incomparable chains of lengths 1,3,3. This contradicts weak positivity (take u=4 and multiplicities 2 on the singleton and 1 elsewhere). This proves the observation.

## 3. Put the two positions at opposite ends of an edge

Use a graph with oriented edges labelled by the chains of doubles, including singleton chains. At each vertex at most one edge of each label starts and at most one ends. Loops are allowed. At a vertex s put a source Uₛ and copies of all single positions with their own multiplicity spaces. On an edge e of label C put one multiplicity space Vᵢ for each i in C. Position i₁ occurs at the starting vertex and i₂ at the end, with the same Vᵢ. Unused positions have zero space. At each vertex take an arbitrary matrix of rows from its Uₛ to the indicated spaces. Morphisms are ordinary poset squares at the vertices, with the two projections to D agreeing across each edge. The graph with one vertex and all possible loops gives the original problem.

These are additive Hom-finite categories with split idempotents. For example an idempotent row operation is conjugate to its diagonal blocks by a unit congruent to one modulo the strictly triangular entries, simultaneously in the algebra satisfying the ties. Then split diagonally and on the sources. Thus Krull–Schmidt applies.

Every finite graph problem is discrete. Complete the graph to permutations of its vertex set for each label by inserting zero edges. Send an object to the one-vertex problem by direct sums of the spaces for each position, with the same edge indexing at its two ends. Conversely pull an object back by copying it everywhere. The original graph object is a summand of the pullback of its direct sum. Select at each vertex the summands indexed by that vertex and at each edge the ones indexed by that edge. These projections give commuting squares and respect the ties, since on a fixed label each vertex has a unique incoming and outgoing edge. At fixed sizes this puts all objects among summands of a finite list. Extension by zero on missing edges and vertices preserves and reflects isomorphisms. In particular we can also use trees with an extra boundary edge, with spaces Vᵢ but no rows at the far end. To realize a missing end add a fresh vertex with source zero. Forgetting the extra independent row operations there has nilpotent kernel and is full, since the tied entries and diagonal entries lift at that end.

Conversely, every indecomposable of the original problem comes by direct sum from an indecomposable on a finite tree. For fixed total size maximize the number of active vertices of such a lift to finite graphs. Count a vertex if a source or a single there is nonzero or a nonzero edge touches it. The count is bounded by the sum of source and single dimensions plus twice the sum of edge multiplicities. Remove unused edges and vertices. The active graph is connected since the object is indecomposable.

If there is a cycle, assign weight one to one edge on a simple cycle and zero to all other edges. Scale all the second positions at that edge by a scalar c. This respects isomorphism, since the tied entries do not change and the other operations transform separately. By discreteness the stabilizer of the isomorphism class under k* has finite index and hence is all of k*, by divisibility. Take c of finite order greater than one. An isomorphism to the scaled object can be taken semisimple on the multiplicity spaces and the sources in the following precise sense. View all its row matrices as one unit h satisfying the ties, and its column matrices as a unit g. Let w be the diagonal row scaling just specified. The equation is hX=wXg. Thus w⁻¹h intertwines X with g. The unit w⁻¹h is an ordinary poset operation at each vertex, with diagonal and tied parts at the scaled end multiplied by c⁻¹.

At each vertex conjugate w⁻¹h to block diagonal form with respect to the generalized eigenspaces of its diagonal blocks, preserving the tie conditions on the conjugators. Here are the details. First diagonalize the decompositions of the multiplicity spaces into generalized eigenspaces, using the same decomposition on both ends of an edge since their diagonal actions differ by a scalar. Let p_λ be the spectral idempotents of w⁻¹h, and q_λ their block diagonals. The poset unit Σ p_λ q_λ has identity diagonal and conjugates q_λ to p_λ. Its projections on opposite ends agree, since in D the corresponding operators differ by an overall scalar and the sum is unchanged by the induced relabeling. This is an allowed change of coordinates. Therefore X splits into rows matching the generalized eigenvalue of the source, and matching labels of the same edge at its two ends differ by c⁻¹ on the chosen edge and agree elsewhere.

This gives a new lift by copying each vertex with its eigenvalue and copying the edges with the corresponding label change. Its direct sum is isomorphic to the original object, so it is indecomposable. Equality of vertex counts would give a single eigenvalue at each vertex, impossible on traversing the cycle. Thus the maximal graph is a tree.

## 4. Solving finite trees

We prove by induction that every finite tree has finite type and that for a tree with one boundary edge every indecomposable has

    Σ_{i in the boundary chain} dim Vᵢ ≤ 1.

Root a tree with a boundary at the vertex adjacent to that edge. Otherwise choose any root. At the root, cut off all branches, giving the adjacent edges as boundaries to the branches. By induction each branch has finitely many indecomposables, and any indecomposable with nonzero boundary contributes just one row at one position. Those with zero boundary are independent summands. Keep the others, allowing multiplicities. At a tree with only one vertex there are simply no branches.

The remaining local problem is an ordinary poset problem. We detail the reduction since the row operations at the two ends of an edge were linked. Use one position for each surviving branch indecomposable, with multiplicity given by its number of copies, along with the single positions at the root and all positions of the uncut boundary if present. The latter form the original chain at that end. Between different branches and between these and the other positions use the individual entries from the root poset. Within a branch the diagonal and tied entries must come from maps between the chosen branch objects. Each ordered pair of branch indecomposables contributes at most one such entry because each has just one boundary dimension. Hence the entry is free or zero. On individual untied entries at the root there is no constraint. All these entries are independent because morphisms between sums are matrices of morphisms. They compose, and distinct positions cannot admit entries both ways. This follows from the order on original positions unless they represent two different indecomposables at the same boundary position. Maps inducing nonzero scalars both ways there would give an invertible composite by locality and identify the indecomposables.

The functor to this poset problem is full and dense. Every allowed square lifts by the very definition of the entries. Its kernel on endomorphisms is nilpotent since on every retained branch the maps are radical between indecomposables, as seen on their one-dimensional boundaries. It thus preserves and reflects isomorphism classes and indecomposability. The poset problem is discrete because fixed shapes lift to bounded sizes on the original finite tree. Section 2 gives finite type, as asserted.

Consider now an indecomposable with nonzero uncut boundary. On the boundary diagonals and tied entries its endomorphisms act by a common scalar and zero off the diagonal, by the scalar-endomorphism assertion for the last poset problem. If one label had dimension at least two, adjoining a one-dimensional source at the missing end and using lines at that label alone would give infinitely many isomorphism classes. A commuting square at the new end acts on that label by the old scalar when the other rows are zero. Likewise if two consecutive labels of the chain occur, use lines on that pair alone. The off-diagonal entry between them is tied, so again the lines are distinguished. Both contradict discreteness. The chain observation of Section 2 applied to the root poset excludes every other pair. This proves the induction.

There is also a uniform bound on the total multiplicity on each edge of an indecomposable tree object. Take one of its endpoints as the final root. In the poset at that root each retained branch summand contributes just one row, and Kleiner's absolute bound applies. An indecomposable that is an omitted zero-boundary summand has zero multiplicity on the cut. Thus the bound is independent of the tree.

## 5. Repeated endomorphism data force a family

Here is the argument bounding the size of the tree. Along a simple path record at each cut edge its label and traversal direction, the dimensions Vᵢ there, and the image L in D of the endomorphism algebra of the part to the left, including the edge as boundary. Record L up to conjugacy by units of D. Only finitely many records are possible. The sizes are bounded by Section 4. After decomposing the left part into indecomposables, its nonzero boundary pieces have dimension one. Thus in bases adapted to that decomposition the image is spanned by a subset of matrix units. This follows entry by entry from additivity of Hom and the one-dimensional boundaries, including repeated copies of a summand. Passage to the adapted form acts on the boundary by a unit of D.

Suppose two cuts have the same record. Choose boundary coordinates identifying D and L at the two cuts. Such coordinate changes lift on both sides, since each triangular projection defining D lifts units. Retain the middle part with both ends of the two cut edges open, and keep all branches on that part. Let T⊂D×D be the image of the endomorphism algebra of this part on its two boundaries. It is a unital subalgebra and is also a linear relation. We have

    T(L) ⊂ L,      (x,y) in T, x in L, y invertible  ⇒  x invertible.

Indeed the first statement follows by gluing a left endomorphism to the middle part. Equality of the D-images is the entire gluing condition. For the second choose a polynomial p with p(0)=0 and p(y)=1, using invertibility of y. Apply p on both parts and attach the identity to the right. This gives an endomorphism of the entire indecomposable acting by the identity on the second nonzero boundary. Hence it is invertible by locality. Its action p(x) on the first boundary is invertible, so x is invertible.

Join the two open ends to make one edge. This is a permitted finite graph by the matching labels and directions. Vary the identification by λ times the identity for λ in k*. Equivalently multiply the rows at one end of the joined edge by λ, leaving all others as they were before joining. An isomorphism at two parameters, on cutting open and undoing the scalings, gives

    (x,cx) in T      with x invertible,

where c is their ratio up to inversion. This follows by transporting the row maps at the scaled end. Every diagonal and tied block there receives the same factor, since both its positions belong to that end, while all external entries are individual.

Write m=Σ dim Vᵢ at the cut. We claim that c has order at most m². Otherwise choose n≥1 so that cⁿ avoids the ratios of the at most m eigenvalues of x, using its diagonal blocks. The relation power Tⁿ contains (x,cⁿx), by matching successive scalar multiples. It is a unital subalgebra, since matching chains compose under componentwise multiplication. The spectra of x and cⁿx are disjoint, so a polynomial gives (0,1) in Tⁿ by the Chinese remainder theorem on the minimal polynomials. The spectra can be computed in D by its nilpotent strictly triangular ideal. But a chain from 0 to 1 in T stays in L, and invertibility then propagates backwards all the way to 0 by the display. This is impossible.

Each isomorphism class therefore contains only finitely many parameters. This contradicts discreteness on the joined graph. No path has a repeated record, so all the trees have bounded diameter. The degree bound from the finite label set gives bounded size. There are only finitely many such labelled trees, each of finite type by Section 4. The lifting result of Section 3 now proves the theorem.

## Canonical implications

The first-family problem for subspaces is settled here when all lower indecomposables contribute at most two rows. The original algebra or any ambient Drozd category need not be discrete. A third row introduces three-position ties and simultaneous attachments to more than one branch. Neither the tree construction nor the assertion about one-dimensional boundaries has been proved here for that case.

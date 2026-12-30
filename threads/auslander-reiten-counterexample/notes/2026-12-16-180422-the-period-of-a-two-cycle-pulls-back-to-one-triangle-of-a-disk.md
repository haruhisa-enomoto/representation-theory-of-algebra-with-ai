# The period of a two-cycle pulls back to one triangle of a disk

Date: 2026-12-16T18:04:22+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

This is an ordinary representation-theoretic model of the map from equivariant cochains to ordinary cochains on the pair (D²,S¹). Its simplest nonzero calculation takes a path of length two to one of four triangles. The labelled version is needed for all the mixed maps on a moment-angle space.

Use right modules with paths multiplied in traversal order or, equivalently, covariant diagrams. Use the opposite of an algebra with left representations when necessary. Over ℤ take any finite free algebra B with a family of finite free representations M_i and an idempotent b such that

    RHom_B(M_i,M_j) ≃ δ_ij k,           M_i b = k                             (1)

with specified bases at b, after arbitrary base change to k. The [infinite semibrick](2026-12-16-175644-an-infinite-self-orthogonal-semibrick-over-every-field-from-the-integral-comparison.md) supplies all nonnegative integers as labels. For a single label even B=k works.

## 1. Four ordinary categories and a square

Let H have vertices e,f, arrows x:e→f, y:f→e, both length-two paths zero. Let S be the simple line at e. Use two categories of diagrams for the top row of the square.

* Active. Take an H-module X, a B-module Z and a map Xe→Zb of k-modules.
* Inactive. Keep just Z.

Restriction to the inactive term is an exact functor. The marks N_i are (S,M_i,1). In algebra notation the active term is triangular with off-diagonal entry He⊗bB.

For the bottom row use the poset D with two minimal elements a,a′, one middle element m and two maximal elements c,c′. The two lower and two upper covering arrows are all present. Let ∂ be the full subposet omitting m. Its nerve is a square, and D gives the cone subdivided into four triangles.

* Active. Take a diagram X′ on D, a B-module diagram Z′ on ∂ and an arrow X′|∂→Z′b of diagrams.
* Inactive. Keep just Z′.

Again restriction is exact. These are modules over ordinary triangular or tensor product algebras. For the active crossing use the bimodule inducing restriction on D and tensor on the right with bB. Explicitly this is the column on the four boundary vertices of the category algebra of D, with right action of the category algebra of ∂. All entries in these four ordinary algebras are finite free over ℤ.

The downward exact functor on tags takes the constant diagram. On the core it sends X to the following diagram.

    vertices of ∂        Xe
    m                    Xe ⊕ Xf
    a→m                  column (1,x)
    a′→m                 column (1,0)
    m→c                  row (1,y)
    m→c′                 row (1,0).

All composites on ∂ are identities by xy=0. Use the given map on Xe at each boundary vertex. This defines a strictly commutative square of exact functors. Each acts by specifying sums of vertices and matrices of arrows, so the square also acts in the presence of commuting coefficients. The bottom marks are the constant core and constant tag diagrams with identity at b.

## 2. What happens on the relative complexes

For a pair of labels call the mapping fibre from the active to the inactive maps the relative complex. Put |v|=2. At the top the relative cohomology is v k[v] for **every** ordered pair. At the bottom it is a line in degree two for every ordered pair. The downward map takes v to a generator, with the orientation chosen below.

Here is a way to do the calculation only once. For a triangular diagram (X,Z,a) the mapping complex to (Y,T,d) is the fibre of

    [X,Y] ⊕ [Z,T] → [rX,tT],         (u,w) ↦ d r(u) − t(w) a,

where r is core evaluation at e or boundary restriction, t is evaluation at b, and brackets denote derived maps. This follows from the induced resolution with the two vertices and the connecting arrow. Both evaluations are exact and the crossing is derived tensor with the stated bimodule. Thus taking the fibre over the tag maps gives just the fibre from the core to the overlap via d. This description commutes with the map forgetting all but b on the tags. Since d is an identity there, this last map induces isomorphisms on the relative complexes. It commutes with the downward functors.

For scalar tags we may induce a core by taking its own restriction and the identity. Restriction to the core then gives a quasi-isomorphism on active maps by the same formula, compatibly with inactive restriction. Thus we need only the square of maps on a single object,

    [S,S]_H         →      [k,k]
       ↓                     ↓
    [1,1]_D         →      [1,1]_∂ ,

where 1 is the constant line. The top map has cohomology k[v]→k, by the two-periodic resolution, and the bottom pair computes cochains of the disk relative to the boundary.

To see the comparison, use normalized bar cochains relative to the vertex rings, with matrix substitution on a functor given by sums and matrices. In H all nonidentity strings are alternating arrows with zero adjacent products. At S the length-two cochain taking (x,y) to one represents v. It is zero after restriction to the line. The core functor pulls it back to the cochain taking just the triangle a→m→c to one. Indeed only this string uses the two off-diagonal entries in order. The normalized cochains on ∂ see just identities and hence vanish on this class at chain level. The indicated relative cochain evaluates to ±1 on a fundamental relative cycle of the disk. Fix the sign by orienting the disk accordingly. This proves the relative assertion including its coefficient over ℤ.

For clarity, relative bar cochains compute here the enhanced maps on representations free over the vertices. They act on the bar resolutions by cutting off strings, applying the cochain and leaving the rest of the word. This respects composition and induces the ordinary cochain identification after augmentation. Substitution expands the intermediate direct sums and kills vertex identities in positive bar lengths, just as the displayed calculation does. The chain comparison to actual restriction is induced by sending each bar arrow to its matrix and summing the compatible intermediate indices. These comparisons commute under successive substitutions. This also gives a model of the entire square without any choice of lifts of extension classes.

## 3. The full diagram with composition

The square of dg categories of maps on all the marks is equivalent to the following one. All four corners have objects the labels.

    O → T₀
    ↓    ↓
    A → T₁ .

* O(i,i)=k[v], O(i,j)=v k[v] at inequality, with ordinary multiplication. T₀ has just the identity lines and the arrow is evaluation at v=0.
* A(i,i)=k{1,u,v} with |u|=1, du=v. At inequality A(i,j)=k v. Products of positive entries are zero. T₁ has just k{1,u} on its diagonal with u²=0 and the restriction kills v.
* The left arrow takes each v to v, the right arrow includes identities.

In particular on an equal label the relative degree-two comparison is significant even though the map in ordinary degree-two cohomology is zero.

Here are details proving simultaneous formality in this sense. They avoid a potential mistake of comparing only the four individual graded map categories. Work first over ℤ. The cohomology of the actual top inactive category follows from (1), and for the lower one use tensor with the constant diagram of ∂. One may tensor a vertexwise free bar resolution with a finite projective resolution of the constant diagram. The comparison takes the identity generators to identities. The relative calculation and the unit give the asserted shape for the top active cohomology. Products agree with multiplication by projection to the core since that projection is an isomorphism in positive degrees. For the lower active cohomology, the map from degree one of the tag to relative degree two on the diagonal is an isomorphism. This follows already on forgetting to b, as the tag generator is the identity of M_i times the circle class. Thus at the bottom the only active cohomology is identities and the degree-two lines at inequality. We have obtained all the claimed graded groups.

One can make both horizontal maps of the actual square surjective on complexes by replacing their sources by the mapping paths, using the ordered cochain interval on the target. Use the same replacement vertically on the two sources so that the square still commutes. In this sentence the vertical map on the replacements uses the two original vertical maps and the identity on the interval. The relative complexes are now the ordinary kernels. Choose the positive degree-two cycles in the upper kernel using §2. The subcategories at the four corners can now be compared to the displayed square through one common free resolution as follows.

1. In the upper left take the bar-cobar resolution of O on positive letters. Single generators for all powers on all pairs are mapped to the corresponding relative cycles in the actual upper row, and to the powers themselves in the displayed square. All longer strings can be filled in the actual kernel. Indeed at length two the obstruction vanishes by multiplication, and for longer strings one can use the following more precise choice in place of arbitrary lifts.
   Project the actual upper kernel onto the normalized core bar cochains, forgetting the mapping path as well. In every positive degree on which the kernel has cohomology this is an isomorphism on cohomology, and the core cochains are k[v] with **zero differential** on every pair. Choose lifts of the longer generators with projection zero. Inductively the prescribed differential projects to zero by the bar-cobar augmentation. Its degree is positive, so it is exact in the kernel. Any primitive can be adjusted by a cycle to have projection zero in the required degree. This proves the lifting assertion. The bar-cobar generator for a string of length l and total polynomial exponent n has degree 2n−l+1≥l+1. Projection of the resolution to O is a quasi-isomorphism by the cut contraction, filtered by number of bar letters before multiplying. Use just the units for the upper right corner. Thus every positive generator upstairs maps strictly to zero there.
2. Map the same free upper left category into both lower left targets, using the specified vertical maps. Adjoin a loop u_i in degree one with differential the single v at (i,i). Its value in each target exists by the active cohomology calculation. On restriction to the lower tags it gives a circle generator, since the relative image of v is a generator. This is where §2 is needed also for i=j. At this step the new free category has exactly the desired cohomology through degree two. In degree two there are only the v arrows and the words u_i², the latter with nonzero differentials v u_i−u_i v. Kill all cohomology in degrees ≥3 by adjoining generators mapping to primitives in both lower left targets. The new generators have degrees ≥2 and neither target has cohomology above degree two. Denote the resulting common resolution by A′.
3. For the lower right start with the quotient of A′ by the positive generators of the original upper left category. Both maps to the tag targets factor through it. In degrees zero and one it has precisely the identities and the closed u_i, sent to cohomology generators. Kill all cohomology in degrees ≥2 by adjoining generators mapping to primitives in both targets. This gives the desired comparison of squares, strictly respecting each of the four arrows.

For the free extensions just used, one explicit integral procedure to kill degrees ≥h is to repeat the following step countably often. In degree h use a basis of Hʰ and attach generators of degree h−1 with those differentials. The inclusion of boundaries into all cochains in degree h is split initially. For h=3 this uses the distinct words in the differentials of u_i² and for h=2 in step 3 it is the zero subgroup. When the inclusion splits, the cycles modulo boundaries are free, and adjoining lifts of their basis keeps the boundary subgroup split, since the old cycles are a direct summand. No new cycle appears in degree h−1, as the differentials are independent modulo the old boundaries. In degrees above h attach generators on any generating lists of cohomology classes in that step. They do not affect these low-degree assertions. Products with other generators of positive degree give no additional terms in degree h−1. Take the union. Every cycle of degree ≥h involves finitely many letters, so it eventually becomes a boundary. This gives the claimed quasi-isomorphisms, simultaneously for arbitrary label sets as in (1).

All mapping complexes in the bar models and free resolutions are degreewise free over ℤ for each pair, including the mapping paths. Acyclic cones of the comparisons split over ℤ as complexes. The finite bar cochains in each degree and the direct sums of words commute with extension of scalars. Thus the comparison works over every k.

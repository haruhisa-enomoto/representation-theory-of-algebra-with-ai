# Twelve is the unrestricted dimension minimum at level three

Date: 2026-12-31T20:16:52+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, no independent audit or owner check

## Statement

Let A be an algebra over any field k with gl.dim A≤3 and dimₖ A≤11.
Then c.gldim A≤2. In particular, among algebras with
gl.dim A=c.gldim A=3 the [twelve-dimensional directed example](2026-12-05-010306-three-simple-and-minimal-directed-level-three-algebras.md)
is dimension-minimal without any hypothesis of splitness or direction.
Together with the [two-simple example](2026-12-31-200110-two-simple-algebras-of-corner-and-global-dimension-three.md)
this gives both numerical minima in CGD-008. The minima need not be
realized on the same algebra.

We work with right modules and traversal-order products. Pass to a
basic connected factor, since this only lowers vector-space dimension
and the corner invariant is Morita invariant and takes maxima on
products. Write J for the radical and n for the number of vertices.
The vertex division algebras D_i have dimensions d_i. An arrow space
is e_i(J/J²)e_j, a D_i–D_j bimodule. Put

    h = dimₖ J²,     a = dimₖ J/J²,     ∑ d_i + a + h ≤ 11.

An edge is an ordered pair with nonzero arrow space. We count its
k-dimension in a, with the two endpoint dimensions both dividing
this contribution. All path counts below refer to a split algebra
unless the division rings are displayed.

## Reduction tools

We use three known corner constructions in their proved/agent scope.

- Split [monomial algebras](../../self-orthogonal-pathologies/notes/2026-12-04-162956-all-monomial-algebras-are-corners-in-global-dimension-two.md)
  have level at most two.
- Having only finitely many indecomposable torsionless modules on
  either side suffices. An arbitrary new source over a right
  torsionless-finite algebra also has level at most two, and dually
  for a sink. The [source construction](../../self-orthogonal-pathologies/notes/2026-12-04-165216-one-point-extensions-of-torsionless-finite-algebras-and-boundary-relations.md)
  works unchanged for a source with division ring D. On a radical
  bimodule M use Hom(T,M) for the additive generator T of the old
  torsionless modules, keeping the D-action by postcomposition.
  The old and new simple resolutions have length at most two by the
  same proof.
- For split directed algebras use the cited directed minimum.

Here are some elementary details for the small representation-type
tests used below. Each torsionless module embeds in a finite projective
and is a minimal first syzygy up to projective summands, by taking the
quotient and splitting redundant projective covers. Thus it suffices
to control submodules of sums of J.

Suppose J³=0 and there are no loops. For the right-handed test keep
only arrow spaces modulo the kernel of their action on J on the right.
Call the remaining spaces effective. Make the separated graph with
vertices i⁺ and i⁻ and edges i⁺→j⁻ from these spaces. A module
contained in a sum of J is killed by J². Over A/J² the diagonal
rings are the D_i. Choosing division-space complements to the radical
gives a representation of the separated graph on top and radical.
A decomposition of this representation gives a module decomposition,
and its isomorphism class determines the module. The left-handed
test uses the effective spaces for left multiplication instead.
In the split case one can use the same argument when J³≠0 at all
vertices i satisfying J²e_i J=0, keeping any other vertices unsplit.
An arrow goes from the top at its split start to the radical at its
split end, using the full space at an unsplit endpoint. Arrows acting
by zero can be discarded. Forgetting the relations gives a sufficient
finite-type test whenever this unfolded quiver is acyclic of finite
representation type.

For clarity, the finite-type graphs used here are paths, D₄,D₅
and paths with one end edge of division ranks (1,2) or (2,1),
also a single edge of ranks (1,3) or (3,1). Here is a proof over the
given fields. For a representation M put z_i=dim_{D_i} M_i. The
form

    q(z)=∑ d_i z_i² − ∑_{edges i,j} (dimₖ arrow space) z_i z_j

is positive definite for these graphs. After normalizing the diagonal
to one, the off-diagonal entries are −1/2, except that a valued end
edge has −√2/2 or −√3/2. For a unit-edge path of length r in vertices
the determinant is (r+1)/2^r by the tridiagonal recurrence. With
a double end edge last the determinant is 1/2^(r−1), and the triple
edge on two vertices has determinant 1/4. For D₄ and D₅ eliminate
the two short leaf pivots at the fork, reducing its diagonal to 1/2.
The remaining path has positive successive pivots 1/2 in that order.

At a sink i the sum of the incoming tensor maps onto M_i is
surjective on any indecomposable other than that vertex simple,
since a complementary cokernel splits off. Replace M_i by the
kernel and reverse the incident arrows, using the dual bimodules
and tensor–Hom adjunction. Explicitly a bimodule U from j to i is
replaced by its left D_j-linear dual, a bimodule from i to j, so
the projection of the new kernel into M_j⊗_{D_j}U is adjoint to
the reversed arrow map. The outgoing joint map is then injective.
The cokernel operation at the new source recovers the old object,
so this preserves indecomposability. On dimension vectors this is
the reflection replacing z_i by

    −z_i + ∑_{j adjacent to i} (dimₖ arrow space / d_i) z_j.

Iterate a full sink order, each vertex once, and repeat. Unless a
simple is reached, the cycle of reflections gives infinitely many
nonzero nonnegative vectors of one fixed q-value. They must be
periodic since q is positive definite and reflections are invertible.
Summing a period would give a nonzero fixed vector of the cycle.
A fixed vector is fixed at each reflection since each coordinate
changes only once per cycle. This contradicts nonsingularity of q.
The lengths to a simple are uniformly bounded as well. Otherwise
normalize the starting vectors to q=1, take a convergent subsequence,
and get a nonzero real vector whose forward cycle orbit stays in the
nonnegative orthant. The cycle has finite order since its integral
powers preserve q and only finitely many images of each basis vector
are possible. Summing the finite orbit gives the same contradiction.
The inverse operations therefore give only finitely many types.
This argument allows the bimodules to change under duality since
the ranks do not change.

## Loops and the radical budget

There is no loop at a split vertex. For a brief proof, projective
matrix trace with values in A/[A,A] is cyclic, by embedding projectives
as direct summands of free modules. For a module endomorphism use the
alternating trace on a finite projective resolution. Homotopies have
zero alternating trace by cyclicity, and the comparison maps in both
directions between resolutions give independence by the same rule.
This trace is additive along invariant short exact sequences, by
the horseshoe resolution and a block-triangular lift obtained by
projectivity, lifting first on the submodule and then on the quotient
summands. Thus multiplication on the left by z∈e_i J e_i on e_i A
has zero trace by its radical filtration, so z∈[A,A]. At a split
vertex all commutators project to zero in e_iJe_i/e_iJ²e_i, as is
seen in A/J² by multiplying the diagonal scalars and radical entries.

In a nonsplit loop the contributing vertex has d_i≥2. It must
belong to a strongly connected component with at least two vertices.
Indeed a component algebra inherits the global-dimension bound.
For a simple in that component take its minimal projective resolution
and restrict to the component. Summands at vertices reachable outside
it vanish on restriction since no return path exists. The others are
the component projectives. A one-vertex local algebra of finite global
dimension is a division ring by the last-differential argument in
the two-simple note.

Also e_iJ²e_i≠0 at a loop vertex. Otherwise, choose a loop lift
z∉J² with z²=0. In the first minimal syzygy of its vertex simple
z is a top generator. In the next syzygy the entry z in that
generator's projective slot again gives a top element, because all
entries of a minimal syzygy are radical and this entry is outside
J². This repeats forever.

The vertex, another vertex, the loop, incoming and outgoing edges,
and the nonzero square component now cost at least 5d_i+1. Only
equality at d_i=2 fits. There are two vertices i,j, with d_j=1.
Every counted space has dimension two except D_j, and all of J²
is supported at i,i. Then J³=0 by nilpotence and simplicity of J²
as a left division space once one passes to its first nonzero layer.
The two projective composition vectors in order i,j are (3,2),(1,1).
The radical of P_j is S_i, so pd S_i≤2. The radical of P_i has
projective cover P_i⊕P_j², and its kernel of composition vector (3,2)
would be projective. It cannot contain P_i because the projective
radical has shorter Loewy length, and it is not a sum of P_j's.
This finishes the loop exclusion.

In a loopless algebra any nonzero product of three consecutive arrows
modulo J⁴ gives two nonzero length-two products modulo J³ with
different initial vertices. Thus J³≠0 costs h≥3. Likewise J⁴≠0
costs h≥5, by also considering the two consecutive triples. We always
mean a product of arrow lifts for this observation. The radical
layers are generated by these products.

## Two split vertices

Write r,s for the arrow counts 1→2 and 2→1. We may assume
r,s≥1 and gl.dim A=3. In a minimal projective resolution the
last projective of any simple embeds in a projective radical.
Consequently at most one projective type occurs in degree three
across all simples, because a projective of maximal Loewy length
cannot occur. Applying this on the opposite side too shows that
the matrix E of third-extension dimensions has at most one nonzero
entry.

Use the Cartan matrix C with rows the composition vectors of the
projectives. The alternating sums of the minimal resolutions give

    C^(−1) = I − Q + R − E,

where Q counts arrows and R counts the second projective terms.
The determinant of C is ±1. At least one diagonal of its inverse
is positive since E occupies only one position, so the determinant
is +1. The off-diagonal comparison shows that any excess of C₁₂
over r requires E₁₂>0, and similarly for C₂₁. Thus nonzero
length-three products can start in just one direction. In particular
J⁴=0, since a surviving length-four product would give both directions.
If J³=0 the [split two-vertex calculation](../../self-orthogonal-pathologies/notes/2026-12-04-074556-two-simple-algebras-with-radical-cube-zero.md)
already gives gl.dim A≤2.

Number the vertices so that the length-three space starting at 1
has dimension t>0. The presentation is homogeneous in path length.
Indeed paths of length two and three have different endpoints for a
fixed start, and all longer paths vanish. Let u,v be the dimensions
of the length-two spaces based at 1,2 respectively. Both are positive.
The matrix of projective Hilbert series is

    [ 1+u z²      r z+t z³ ]
    [ s z         1+v z²   ].

Its determinant is one since the finite graded minimal simple resolutions
give a polynomial inverse over ℤ[z]. Thus u+v=rs, uv=st, and

    2+r+s+rs+t ≤ 11.

If r,s≥2, only r=s=2 and t=1 fit, and u+v=4, uv=2 are impossible.
If r=1 then s≤3 and uv≤s²/4<s, also impossible. Hence s=1 and
r≤3.

There are no minimal cubic relations. Indeed the second term of the
resolution of S₁ has one generator per minimal homogeneous relation
starting at 1, in the relation degree, by presenting the radical
from its arrow generators. No minimal relation has degree above three
since every longer path contains a zero triple starting at 2.
The inverse Hilbert matrix is its adjugate, of degree at most three.
The third projective terms therefore all have generator degree three,
by the alternating equations and minimality. They cannot map into a
cubic-relation projective slot since their differential is radical.
Such a slot would give an injection of P₂ into a sum of radicals of
P₂ in the first projective term, impossible by Loewy length. At 2
a cubic relation would contribute a generator at vertex 1, and both
the inverse entry in degree three and the corresponding third term
are zero. This proves the assertion. Since s=1, the two quadratic
relation spaces are subspaces of the same r-dimensional arrow space
via the other arrow. Choose a basis adapted to their intersection
and then to each subspace. The presentation is monomial.

We record also that every split two-vertex algebra of global dimension
at most three and dimension at most nine is torsionless-finite on
both sides. In the preceding global-dimension-three case only r=2,
s=1, u=v=t=1 fits this smaller budget. Only one arrow in each
direction acts effectively on J on either side, so the acting quotient
is Nakayama. In global dimension at most two the same inverse-Cartan
argument gives J³=0. The two-vertex calculation then shows that all
products in one direction vanish and the others are freely independent.
On either side the projective radicals are sums of simple modules at
one vertex and projectives for a hereditary parallel-arrow quiver.
More explicitly, if the products starting at 1 vanish, then rad P₁
is a sum of S₂ and rad P₂ is a sum of P₁. The acting quiver on J
has the arrows 1→2 and these modules are its projectives. Its
submodules of projectives are projective. The hereditary case is
immediate as well.

## Nonsplit vertices

Assume h≥1, as otherwise all first syzygies are semisimple. We treat
the cases with some d_i>1. We can take gl.dim A=3 throughout.

For n≥4, connectedness costs at least n−1 distinct edges, one of
dimension at least two. The only possibility is n=4, with one
quadratic vertex, the others split, and h≤2. Indeed if the nonsplit
vertex has degree at least three over k, or there are two nonsplit
vertices, the budget with h≥1 is already exceeded. When h=2 there
are exactly three edges in a tree with one edge of dimension two.
No loop or length-three product occurs. At least one edge leaves
a source, so the effective separated graph for right multiplication
has at most two edges and is of the finite types above.

The following observation handles h=1 here and in the three-vertex
case with one quadratic vertex. The endpoints of the unique
length-two space must be split. Effective right multiplications are
arrows from possible intermediate vertices into the common terminal
vertex. A split intermediate contributes at most one effective arrow
unless both adjacent spaces have dimension at least two, by the rank
of the scalar-valued product pairing. A quadratic intermediate
contributes at most a single arrow of valuation two in the same
count, since a larger rank on that side and its paired side would
cost eight arrow dimensions. With four vertices there are at most
five arrow dimensions available. Two adjacent split spaces of
dimension two together with a nonsplit incident edge would cost
at least six. There are at most two intermediate vertices with
active products, since each needs two distinct edges and the
corresponding pairs are disjoint for distinct intermediates. This
gives a finite-type graph. The same count applies with three vertices
when the quadratic vertex is on a directed cycle. Then at least four
arrow dimensions are incident with it and at most six are available
in total with h=1.

With n=3 a directed cycle is necessary, since in an acyclic quiver
successive minimal projective terms move strictly along paths.
If a nonsplit vertex is outside all cycles, remove it as a source
or sink. The remaining two vertices have total algebra dimension at
most seven, and inherit gl.dim≤3 by the component argument. If both
are split use the preceding torsionless-finiteness statement.
If one is nonsplit, even one edge each way at that two-vertex
component consumes at least four arrow dimensions in addition to
the vertex dimensions, leaving no products. The source or sink
construction applies in either case.

Otherwise every nonsplit vertex lies on a directed cycle. Three
vertices with a vertex of degree at least three over k would cost
at least five vertex dimensions and six incident arrow dimensions.
Two quadratic vertices together require at least five vertex dimensions
and at least six arrow dimensions in a connected graph with both on
cycles. Hence there is just one quadratic vertex. There are at least
five arrow dimensions, so h≤2. The h=1 case was treated above.
For h=2 the three edges have dimensions two, two, one, and comprise
either a directed three-cycle or a two-cycle with an attached edge.
In the separated graph the two valued edges at the quadratic vertex
are separated. Each component is of finite type, with at most one
additional unit edge in a component.

For n=2 both directions must occur. If both vertices are nonsplit,
h≥1 allows only two quadratic vertices with one edge of dimension
two each way. Larger division dimensions are excluded by divisibility
and the budget, and a four-dimensional arrow would leave h≤1 while
a nonzero product costs two. Then J³=0 since the two length-two
products alone would cost four. Both separated edges are of unit
rank. If just one vertex is nonsplit of degree d, the budget gives
d≤3. For d=3 only h≤1 is possible, and both separated edges are of
finite type. For d=2 the two arrow dimensions are two and two or
two and four, up to order. Again J³=0, since a nonzero triple costs
at least 1+2+2=5 in h and at most four are available. Two edges of
dimension two give the finite-type test. With a four-dimensional
edge, h≤2 and products can survive at only one vertex since the
two diagonal spaces would cost at least three dimensions. Hence
on one side of J only the smaller arrow space can act, and that
side has finite torsionless type. This completes all nonsplit cases.

## Split cyclic quivers with J³=0

Assume from now on that A is split, has at least three vertices, and
its quiver contains a directed cycle. If n=3 and the quiver is not
strongly connected, removing the outside source or sink leaves a
split two-vertex component of dimension at most nine. The preceding
source or sink construction suffices even when J³≠0. Thus on three
vertices we take the quiver strongly connected.

For this section let J³=0, with h≥1. Let Q count arrows and let
W count dimensions of the length-two spaces. The algebra is graded
by path length, so

    det(I+zQ+z²W)=1.

In particular the trace of W equals the sum, over unordered pairs,
of the products of the two opposite arrow counts. In the inverse
matrix no coefficient of degree four can be positive, since the
second projective terms come from relations of degree at most three
and there is no fourth projective term.

For n≥4 there are at least n distinct edges, so n≤5. If h=1 the
effective graph for either side is a star of the scalar multiplication
pairings as in the nonsplit count, now all split. There are at most
three active intermediate vertices. If any pairing has rank at least
two, there must be at least two arrows on both steps. This forces
n=4 and a=6 with just four distinct edges, since a≤10−n and
there is a directed cycle. The two double edges form a path
u→i→v. If u=v the trace of W would be at least four. If u≠v,
a rank-two pairing and h=1 imply that only the products from u to v
can be nonzero. Every directed cycle must pass through this segment.
In fact the four distinct edges of a connected graph on four vertices
with a cycle have only one underlying cycle, counting a two-cycle
as two edges. No second two-step route from u to v can occur since it would
use all four edges in an acyclic diamond. A cycle missing either
edge of this segment has all its cyclic adjacent products zero
and gives infinite projective dimension by the same repeated-top-
generator argument used for a square-zero loop.
If the cycle uses both doubled edges, any nonzero first arrow admits
a nonzero second arrow with zero product, by the scalar pairing.
All cyclic adjacent products then vanish, again impossible. Thus
only the unit-edge stars occur, giving finite torsionless type.

If n≥4 and h≥2, then n=4 and a≤5. The separated graph cannot contain
a star with four distinct leaves because there are only three other
vertices, or a cycle of length at least six by the arrow budget.
An effective four-cycle with distinct edges would use two sources and
two targets, all four different by looplessness. Both sources would
need incoming edges in addition to its four edges, exceeding a≤5.
There is at most one parallel pair. To be effective with rank two
on the right it needs at least two product dimensions, since each
preceding arrow space has dimension one. To be effective with rank
two on the left it needs two further dimensions. The product spaces
are disjoint, since for a pair i→j their endpoints are respectively
(−,j) with start different from i and (i,−) with end different from j.
But h≤3. Thus on at least one side the effective graph is a forest
of finite type. To spell out the last count, with a parallel pair
there are at most four distinct edges, hence paths or a three-leaf
fork with at most one leaf extended. With five distinct edges a
tree may have two adjacent forks or a longer arm. In that case
a=5, h=2, and the five edges cannot all act effectively on the
right unless their targets use at most two vertices and all their
starts have predecessors. A loopless quiver on four vertices with
five distinct edges ending at at most two vertices then has every
start among those two, impossible. Thus this case too reduces to
at most four effective edges.

On three vertices the simple separated graph is a subgraph of a
six-cycle. If all six edges occur the trace of W is at least three,
which the budget excludes. With at most one edge of multiplicity
greater than one, a failure of the finite-type test on both sides
requires that same edge to have effective rank at least two on
both sides. As just observed, this costs h≥4. Only three distinct
edges then fit with a parallel pair, making the quiver a directed
three-cycle by strong connectivity.

In fact every directed three-cycle with arbitrary arrow multiplicities
has a monomial presentation in this section. Write the counts as
a₀,a₁,a₂ in cyclic order and b_i for the product dimension on steps
i,i+1. The degree-four off-diagonal entries of the adjugate include
each pairwise product of distinct b_i, as is seen by taking the
two-step route in the reverse cycle of length-two spaces. Thus at
most one b_i is nonzero. The coefficient of z³ in the determinant is

    a₀ a₁ a₂ − ∑ b_i a_(i+2) = 0.

The unique surviving product space has full dimension and every
other quadratic product vanishes. Every longer path contains such a
zero pair.

Finally on three vertices with at least two different parallel
groups and at least four distinct edges, a≥6 and h≤2. If the
edges are the two directions on each of two links, the trace bound
is at least four. With a directed triangle and a reverse edge, the
two extra arrows must both lie on steps outside the reversed pair,
or the trace bound uses both available dimensions or exceeds them.
If it uses both, all products necessarily lie on the unique reversed
pair and the parallel group there cannot be effective on both sides.
If the two double steps are outside that pair, write the arrows

    a:1→2,     b:2→1,     c:2→3,     d:3→1

with c,d doubled. The trace consumes one dimension. At most one
off-diagonal product dimension remains, and the coefficient of z³
requires

    4 = 2 W₁₃ + W₂₁ + 2 W₃₂,

which is impossible. Here W₁₃,W₂₁,W₃₂ count the products ac,cd,da.
Five distinct edges with two parallel groups require a≥7, h≤1,
whereas there are two reversed pairs. This completes J³=0.

## Split cyclic quivers with J³≠0

We have h≥3. For n≥4 this forces n=a=4 and h=3, with one
oriented cycle and no parallel pair. There is at most one path
of a given length between any two vertices. Indeed the graph is
unicyclic and the cycle is directed, so different paths with the
same endpoints can only differ by full turns. Since J⁴=0, a
nonmonomial minimal relation would have to mix lengths two and
three, impossible for a loopless cycle.

For n=3 there are at most five arrows. The simple directed
three-cycle is Nakayama. With any parallel pair there are at least
four arrows and h≤4, implying J⁴=0. We first handle the small
budget h=3, also allowing no parallel arrows. Then J³ has dimension
one, and J²/J³ has dimension two. Choose a nonzero triple

    i₀ → i₁ → i₂ → i₃.

Its two adjacent products occupy the two different one-dimensional
blocks of J²/J³, at (i₀,i₂) and (i₁,i₃). All other nonzero
triples necessarily follow the same vertices, since their endpoints
agree and these are the only possible two blocks. Each product
pairing onto one of those blocks factors as the product of two
nonzero linear forms on the indicated arrow spaces and is zero via
any other middle vertex. Indeed composing the first pairing with
the chosen third arrow gives the same trilinear form as composing
the chosen first arrow with the second pairing. Fixing the third
arrow exhibits rank one in the first two positions, and fixing the
first arrow gives the corresponding assertion for the second pair.
The middle form is the same up to scalar. Thus the three linear
forms can be made coordinate forms by arrow basis choices, even
if the first and last spaces coincide, when at most two forms on
that space need consideration. These two product blocks do not
support the triple itself by looplessness. At (i₀,i₃) there could
still be a product of two arrows equal to a multiple of the triple.

If all three vertices occur, such a product can be eliminated by
changing arrow lifts. If i₀=i₃, its intermediate vertex is i₁
or i₂. In the first case the return arrow i₁→i₀ can be adjusted
by the last two steps of the triple, and in the second case the
arrow i₀→i₂ by the first two steps. For this argument with
parallel spaces the following qualification is needed. The triple
uses the oriented triangle, and any additional such reverse edge
gives a two-cycle. Its two products are zero modulo J³, and the
product based at the vertex other than i₀ vanishes identically.
The product based at i₀ must pair the two arrow spaces without
any nonzero zero-product pair, since a zero pair in both orders
forces infinite projective dimension. Being scalar-valued, this
requires both spaces to be one-dimensional. Thus the adjustments
just given apply.

If i₀=i₂ but i₁≠i₃, write the triple as a b c on the vertices
1→2→1→3. A two-step product at its endpoints must use a and
some arrow d:2→3. There must be an arrow out of 3. If such d
exists, these are already five distinct edges, so no multiplicities
occur. Adjust d by b c. The case i₁=i₃ with i₀≠i₂ is dual. All
these changes leave length-three products fixed, and no other
quadratic products are changed except at the triple's endpoints,
because J³ has just that block. The resulting presentation is
monomial.

If only two vertices occur in the triple, write it as 2→1→2→1.
An extra product at these endpoints can occur only along 2→3→1.
If it is nonzero then the quiver consists of

    a:1→2,     b:2→1,     c:2→3,     d:3→1

with at most one additional parallel arrow. The only products
modulo J³ are at (2,2) and (1,1). The extra product on cd, if
present, has rank one since at most one space is doubled. For
right multiplication on J the only effective actions are one
arrow on each of a,b,d. For a and b this follows from the
coordinate forms on the last two positions of the triple and
its two products, and for d it follows from the extra product.
In particular the only vertex i for which J²e_i J can be nonzero
is 2. Leaving 2 unsplit gives the path

    1⁺ → 2 → 1⁻ ← 3⁺.

Thus the right torsionless type is finite in this case too.

It remains to consider h≥4 on three strongly connected vertices.
Apart from the simple cycle, there are exactly four arrows, h=4,
and J⁴=0. There are three possible arrow configurations.

1. **The directed triangle with one double step.** Call the double
   arrow space U and denote the other arrows b,c in cyclic order.
   Since lengths two and three have different endpoints there is
   a homogeneous presentation. In U let L,R be the kernels on
   U b and c U respectively. The triple kernels for U b c,
   c U b and b c U contain respectively L, L+R and R. All
   these subspaces of the plane can be put in coordinate form
   together. If both L and R are lines only those lines can
   occur. If just one is a line, at most one further line occurs.
   If one is all of U this is immediate. If both vanish the two
   quadratic spaces already use the entire budget. This proves
   monomiality.

2. **A bidirected path.** Write the arrows a:1→2, b:2→1,
   c:2→3, d:3→2. Again endpoint parity gives a homogeneous
   presentation. Only the two backtracks b a and c d can
   participate in a quadratic binomial. If these are independent
   or one is zero, a nonmonomial cubic relation would require
   two surviving triples with the same endpoints. For example
   a b a and a c d require the four independent products a b,
   a c, b a, c d, and the other cases follow by symmetry. This
   exceeds h=4 with any surviving triple.

   If the backtracks are nonzero and proportional, a surviving
   triple has, up to reversal of the line and passage to the
   opposite, the two expressions a b a and a c d up to scalar.
   Their adjacent products already cost three dimensions. Thus
   this is the only length-three block. The algebra acting on J
   on the right is a quotient of the bidirected path with all
   length-two products zero except the proportional nonzero
   b a and c d. This last algebra is representation-finite.
   Its central indecomposable projective is also the injective
   at 2, by pairing the four path basis elements with complementary
   paths giving the surviving loop. Its socle is that simple loop
   line. If any module has nonzero radical square, a vector with
   nonzero loop action gives an injection of this projective,
   since it is injective on the simple socle. It splits off.
   The modules with zero radical square use the separated graph
   of two three-vertex paths.

3. **A triangle and one reverse edge.** Use a,b,c,d as in the
   display in the h=3 argument. At either length two or length
   three there is at most one path per ordered pair. A mixed
   relation must therefore identify nonzero multiples in one
   of the pairs

       (a b, a c d),      (b a, c d a),      (c d, b a b).

   The first two cannot both occur because the two triples require
   three independent adjacent products modulo J³ and two triple
   dimensions. Either can be removed by subtracting a multiple
   of c d from b. This leaves the other quadratic product unchanged
   since its corresponding triple is zero. Neither case can coexist
   with the third identification, since the latter kills c d
   modulo J³.

   In the last case a b and b a are nonzero modulo J³ and b a b
   is nonzero. Together with the vertices and arrows these give the
   following Cartan matrix before the one remaining dimension is
   counted,

       [ 2  1  0 ]
       [ 2  2  1 ]
       [ 1  0  1 ].

   Its determinant is three. Adding a single unit to one entry
   yields determinant ±1 only at entries (1,3) and (3,2), as
   follows from the cofactors. By duality assume (1,3), so
   a c is the remaining path. The only nonzero triple is b a b.
   For the right action on J leave vertex 2 unsplit and split
   vertices 1 and 3. The effective arrows give a subquiver of

       1⁺ → 2 → 1⁻ ← 3⁺,      2 → 3⁻,

   a Dynkin D₅ graph. The finite-type test applies.

These possibilities exhaust the connected basic factors. Thus no
algebra of dimension at most eleven has gl.dim A=c.gldim A=3.

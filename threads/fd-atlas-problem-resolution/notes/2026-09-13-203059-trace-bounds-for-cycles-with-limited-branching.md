# Trace bounds for cycles with limited branching

Date: 2026-09-13T20:30:59+09:00
Agent: /root

## Statement

Let Q be the directed n-cycle, n≥2, with p≥1 parallel arrows on one
edge and exactly one arrow on each remaining edge. Let k be any field,
I an admissible ideal, A=kQ/I and r=rad A. No homogeneity or monomial
hypothesis is imposed. If the natural map

    A/[A,A] → A/r

is an isomorphism, then

    r^(3n−2)=0.

For p=1 the stronger bound r^(2n−1)=0 holds. Here [A,A] denotes the
k-linear span of commutators, not the two-sided commutator ideal.
In particular these bounds hold when A has finite global dimension.
For p≥2 the Loewy-length bound 3n−2 is sharp for every n; for p=1,
the bound 2n−1 is sharp.

More generally, suppose every strongly connected component C of Q is
either a single vertex without a loop, or a directed cycle whose only
multiple arrows occur on one edge. Put

    b(C)=1                          for a singleton;
    b(C)=2|C|−1                    for an ordinary directed cycle;
    b(C)=3|C|−2                    for a cycle with a multiple edge;
    B(Q)=sum_C b(C).

Every admissible finite-global-dimension quotient A of kQ satisfies

    (rad A)^B(Q)=0,
    dim_k A ≤ sum_(0≤l<B(Q)) #{paths of length l in Q}.

Consequently both d(Q) and g(Q) are finite for these quivers, over each
field k. The explicit dimension bound is independent of the field.
The assertion is proved/agent. It is a proper class in FDA23-042,
not a full resolution or a claim of publication novelty.

## Trace vanishing and the base field

The literature input is Keller's trace-vanishing theorem for split
finite-dimensional algebras of finite global dimension. The checked TeX
statement is Happel–Zacharia, *Algebras of finite global dimension*,
arXiv:1209.2093v1, `Happel-Zacharia-global.tex`, lines 450–455;
lines 484–493 identify the surviving classes as the vertex idempotents.
The survey attributes this to Keller, *Invariance and localization for
cyclic homology of DG algebras*, J. Pure Appl. Algebra 123 (1998),
223–273. The survey works over an algebraically closed field, as stated
at lines 94–102. The following elementary descent supplies our field scope.

For A=kQ/I and a field extension K/k, the radical of A_K is r⊗K,
because it is nilpotent and the quotient is K^Q_0. Tensoring the minimal
projective resolutions of the vertex simples with K preserves exactness,
projectivity and minimality. These are all the simple A_K-modules.
Thus gl.dim A_K=gl.dim A, including the possibility of infinity.
Moreover

    HH_0(A)⊗K = HH_0(A_K),

since commutators commute with scalar extension. Apply the checked
theorem over an algebraic closure K. The natural map HH_0(A)→k^Q_0
becomes an isomorphism after the faithfully flat extension, so it was
already an isomorphism over k.

This also corrects a source-scope sentence in the earlier
[two-vertex monomial note](2026-09-13-193543-two-vertex-monomial-fixed-quiver-bounds.md).
The survey itself does not state an arbitrary-field convention; scalar
extension is the missing justification. Claim 18 and its field scope
remain valid.

## Relations among the shortest cycles

Write the parallel arrows as a_1,...,a_p:0→1, and the remaining arrows
as β_i:i→i+1 for 1≤i<n−1, with β_(n−1):n−1→0. Let V be the
p-dimensional vector space spanned by the a_j. For each vertex i, let
c_i(v) denote the length-n cycle obtained by cyclically rotating

    v β_1 ... β_(n−1)

to begin at i. This notation is linear in v.

Let F=kQ and let J be its arrow ideal. In F/(I+J^(n+1)), the relations
are homogeneous: in a fixed corner, paths of length at most n have just
one possible positive length modulo n; the possible length-zero term
cannot occur in an admissible relation. Define

    U_i = {v in V : c_i(v) belongs to I+J^(n+1)}.

The degree-n part of HH_0(F/(I+J^(n+1))) is

    V/(U_0+...+U_(n−1)).

Indeed its closed path space is the direct sum of the n copies c_i(V).
Commutators identify their cyclic rotations, and the degree-n relations
then impose exactly the images of the U_i. Relations of smaller degree
that yield a closed relation after multiplication are already included
in these U_i by their definition.

On the other hand HH_0(A) surjects onto the Hochschild quotient of this
truncation. The vertex idempotents remain linearly independent under
the augmentation to k^n. The trace hypothesis therefore makes its
positive-degree part zero. We have proved

    U_0+...+U_(n−1)=V.                 (1)

## Killing long paths without a monomial assumption

Consider a path w of length L=3n−2. Among the n arrow positions
n,n+1,...,2n−1, exactly one belongs to the multiple edge. That arrow
has at least n−1 arrows on either side. The surrounding window of
length 2n−1 contains no other arrow of the multiple edge; every other
arrow in this window is forced by Q.

Temporarily replace the central arrow by v∈V, retaining the rest of w.
For every i the resulting expression contains c_i(v) as a contiguous
subword. If v∈U_i, multiplication of its defining relation on the left
and right shows

    w(v) belongs to I+J^(L+1).

By (1), the same conclusion holds for every v∈V. Hence every path of
length L lies in I+J^(L+1), and

    r^L = r^(L+1).

Nilpotence of r now gives r^L=0. Notice that the higher terms of an
inhomogeneous relation have only contributed to J^(L+1); they have not
been discarded as if the algebra were graded.

If p=1, equation (1) means U_i=V for at least one i. Every path of
length 2n−1 contains that specific rotation of the unique length-n
cycle. The same filtration argument gives r^(2n−1)=0.

## Sharpness

For p≥2 partition the parallel arrows into two nonempty sets L and R,
and write β=β_1...β_(n−1). Take the monomial relations

    β a_i = 0  for a_i in L,
    a_j β = 0  for a_j in R.

Choose a_i∈L and a_j∈R. The path

    β_2...β_(n−1) a_i β a_j β_1...β_(n−2)

is nonzero and has length 3n−3. Empty strings at either end are
understood when n=2.

These algebras are finite dimensional because every primitive length-n cycle
has a zero rotation, and the same length-(3n−2) window argument applies
directly to these monomial relations. They have global dimension three.
For right modules, the
principal ideals a_i A for i∈L and β_t A for t≥2 are projective.
The syzygy of β_1 A is a direct sum of the projective path ideals
(β_2...β_(n−1)a_i)A, i∈L. The ideal βA has syzygy the direct sum
of a_i A, i∈L, and hence projective dimension one. Each a_j A,
j∈R, has syzygy βA and projective dimension two. The radicals of
the vertex projectives now show that the vertex-0 simple has projective
dimension three and all other simples have projective dimension at most
two. The monomial principal-ideal decomposition used here is proved in
the earlier two-vertex note and is valid for any quiver.

For p=1, impose just a_1β=0. This relation has no proper self-overlap;
equivalently its proper terminal path ideal is projective. The algebra
has global dimension two, and the path
β a_1 β_1...β_(n−2) of length 2n−2 is nonzero. This attains the
ordinary-cycle bound.

## Strongly connected components and both Atlas bounds

Let C be a strongly connected component and e its vertex idempotent sum.
A path cannot leave C and return. Consequently eAe identifies with
A/A(1−e)A; in particular it is a quotient algebra of A. Trace vanishing
passes to this quotient, by the same surjection and augmentation argument.
Its radical power b(C) therefore vanishes by the preceding proof. For a
singleton component its corner algebra is k.

A path visits the strongly connected components in an acyclic order.
If it has s internal runs in distinct components C_1,...,C_s, any
nonzero residue has at most b(C_j)−1 arrows in its j-th internal run,
and exactly s−1 arrows between the runs. Its length is at most

    sum_j b(C_j)−1 ≤ B(Q)−1.

This proves the asserted radical and dimension bounds, even when the
relations also connect different components.

Finally Schofield's theorem bounds finite global dimensions in terms of
algebra dimension. The checked statement and its immediate fixed-quiver
corollary are at Happel–Zacharia lines 801–820; the original reference is
A. Schofield, *Bounding the global dimension in terms of the dimension*,
Bull. London Math. Soc. 17 (1985), 393–394. Apply it after extension to
an algebraic closure and use preservation of global dimension above.
For each field this proves g(Q)<∞ from the explicit bound on d(Q).
No explicit numerical estimate for Schofield's function is asserted.

## The smallest two-edge branching case

There is also a uniform bound for monomial quotients of the quiver

    a,b:0→1,       c,d:1→2,       e:2→0.

If an admissible monomial quotient A has finite global dimension, then
(rad A)^13=0. This bound is not claimed sharp. More generally it is
enough that every closed path has a zero cyclic rotation, so the argument
can be used for component quotients that inherit trace vanishing.

Define a directed graph D on the four arrow symbols a,b,c,d. For
x∈{a,b} and y∈{c,d}, put

    x→y in D  iff both xye and exy are nonzero in A;
    y→x in D  iff yex is nonzero in A.

Both directed edges cannot occur: that would make all three rotations
of the closed path xye nonzero. Thus D is an orientation of a subgraph
of K_(2,2). It is either acyclic or exactly a directed four-cycle.
Indeed every directed cycle in this bipartite graph without opposite
edges must use all four vertices and all four undirected edges.

Suppose a normal path w of length thirteen existed, and remove its first
and last arrows to get a normal subpath u of length eleven. Delete each
occurrence of e from u. The resulting sequence is a directed walk in D.
For a consecutive pair x,y in the forward direction, the original w
contains both exy and xye: the two deleted boundary arrows ensure that
the required adjacent e's exist even at the ends of u. In the reverse
direction the intervening yex is a subpath of u itself.

If D is acyclic, this walk has at most four vertices. There are at most
three e's interspersed with or adjoining four such arrow positions, so
u has length at most seven, a contradiction.

If D is a directed four-cycle, the walk follows its unique periodic
order. Inserting the forced e's makes u a segment of a periodic path
whose primitive closed period W has length six. Any eleven consecutive
arrows in that periodic path contain every rotation of W as a subpath.
One of those rotations is zero by the monomial cyclic-rotation
obstruction. This again contradicts normality of u.

Therefore no normal path has length thirteen. The dimension bound is
the number of paths in this quiver of length less than thirteen, and
Schofield's theorem gives finiteness of g(Q). The argument allows all
initial relation lengths, including quadratic relations and multiple
zero rotations of a primitive triangle.

For monomial quotients, components of this type may also be included in
the preceding strongly-connected-component theorem, assigning b(C)=13.
Trace vanishing descends to each component quotient; in a monomial
algebra it forces a zero rotation of every closed path. The latter
assertion follows by summing the coefficients in a cyclic path orbit:
if every rotation survives, that linear functional kills commutators
but is nonzero on the chosen closed path. The earlier component-path
argument then applies without change.

## Canonical implications

FDA23-042 is proved for this quiver class, allowing arbitrary admissible
relations over every field. Its unrestricted statement remains open.
The earlier two-vertex monomial classification is not subsumed: it allows
multiple arrows in both directions and gives a sharper explicit bound on
global dimension. The present theorem instead covers nonmonomial and
inhomogeneous quotients and arbitrary assemblies of the stated components.

For oriented-cycle quivers, an unresolved search must have multiple
arrows on at least two different edges. The additional monomial result
also excludes multiplicities (2,2,1), including arbitrary relation
lengths. Nonmonomial quotients at (2,2,1) and the earlier doubled triangle
(2,2,2) remain outside these proofs. The full campaign and its goal
remain active, and the Atlas resolved total is unchanged.

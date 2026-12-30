# The two triangles sharing an edge in a presilting lift

Date: 2026-11-18T14:36:29+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

In the [residual quiver of an ordinary projective sign orthant](2026-11-18-142409-stable-brick-brauer-thrall-for-three-simples-and-radical-cube-zero.md),
assume the cross radical is semisimple on both sides and every integral
vector of the orthant is covered. Let a residual component consist of
two triangles sharing an edge, on a compatible first-layer list.

**Theorem.** There are finitely many indecomposable presilting lifts
on this component in all multiplicities. Consequently a four-simple
E-finite, brick-infinite algebra with radical cube zero would have
a full four-object first-layer list with residual graph K₄.

Write E:A→B for the shared edge and X,Y for the two nonadjacent
peripheral vertex spaces. An elementary operation is either a
postcomposition or a precomposition which adds one arrow to another
with the same initial or terminal vertex. At X or Y it comes from a
first-layer morphism between the labels a,b. Such a morphism may act
at both X and Y with the same parameter matrix and prescribed scalar
coefficients. Similarly only a morphism between x,y can act at both
A and B. A morphism between one of a,b and one of x,y can act only
at their unique common neighbor, between E and another edge.
The independent vertex groups and these elementary operations generate
the action. Every triangle has an effective operation on its own edges,
by coverage and the three-arrow dimension count at multiplicity one.
We can use a subgroup whenever its normal forms already bound the
indecomposable presilting lifts.

An open orbit contains representatives where any specified free maps
have maximal rank, also after fixing one map of maximal rank and
using the unrestricted remaining coordinates. We will sometimes obtain
an ordinary square diagram instead of a finite type diagram. In those
cases its four dimensions recover the original multiplicities by a
fixed integral linear map with nonnegative entries, sending each basis
vector to a nonzero multiplicity vector. A decomposition of that diagram
lifts by the explicit choices of splittings. Thus an indecomposable
presilting object gives an indecomposable square representation. Its
ordinary Tits form is at most one, so any unbounded sequence tends in
direction to the null root (1,1,1,1). The signed class of its image
is nonzero, by the common sign orthant, and integral. The
[ordinary torsion-neighborhood argument](2026-11-18-142833-missing-null-root-directions-and-posets-at-branching-vertices.md)
excludes this rational limit for distinct indecomposable presilting
objects under coverage. This uses no claim about finiteness of all
ordinary square representations.

## A change acting at just one peripheral vertex

Suppose a change between the labels a,b is effective at X alone.
After duality and an interchange of the shared labels, the two maps
there are P:X→A, C:X→B, with C↦C+uP. With P of maximal rank, either
P is injective and C disappears, or P is surjective and C survives
only on ker P. In the first case there remains a pendant inclusion
at A. In the second there remains a pendant map ker P→B and we recover
X=ker P⊕A. Hence the unaffected triangle at Y now has just one
pendant edge. Its required effective change can be used independently
of this edge. If it acts at A or B, its two labels have only one
common neighbor in the original graph. If it acts at Y, subtract
an appropriate multiple of the indicated X-only change when necessary
to isolate its coefficient at Y. Opposite directions at X cannot
both be nonzero since their composite would act nontrivially on its
arrow line through a radical endomorphism of a Schur first-layer type.
The [pendant-triangle reduction](2026-11-18-143412-finite-presilting-type-on-residual-trees-with-separated-branches.md)
therefore applies, preserving the inclusion when present. This covers
also two independent coefficient vectors acting at the peripheral
vertices, since their linear span isolates one of the two operations.

## One change of the shared labels acting at both peripheral vertices

In the remaining case with a nonzero action between a,b there is a
single effective direction α with nonzero coefficients at both X and Y.
Each peripheral vertex is a source or a sink. Rescale the two disjoint
pairs of arrow bases. Their data are then one arbitrary map to or from
W per peripheral vertex, where W is the sum of A and B with the target
of α distinguished as a subspace. The group on W is the corresponding
parabolic. E still goes from A to B on the two graded spaces, and α
leaves E unchanged.

First suppose there is an effective change between the labels x,y.
Then X,Y are both sources or both sinks. Dualize to take them as
sources. Such a change acts at both A and B with the same coefficient
in the bases normalized for α. Indeed the left multiplication by α
is an isomorphism on each pair of arrow lines, and it commutes with
the right multiplication giving the x,y change. Thus the four
outer maps form a single map Z→W where Z=X⊕Y has one distinguished
subspace. Up to this parabolic at Z the map gives a two-step image
flag in W and redundant domain vectors. This follows by splitting
its kernel compatibly with the one flag on Z. Redundant vectors
split into isolated peripheral objects.

Normalize E to maximal rank. On W the group preserving E has a flag
with at most three successive quotients. Two of the quotients are the
same multiplicity space T of the rank of E; their general linear
bases must agree through E. The remaining quotient, when nonzero,
is the surplus kernel or cokernel with an independent basis. The
group contains the entire unipotent radical of this flag. To see
this, start with the distinguished A or B in W. If E is injective,
refine B by im E. If E is surjective, refine A by ker E. Changes
lowering the original two-step filtration are arbitrary by α, and
those lowering either refinement are arbitrary while preserving E.
The actions on A/ker E and im E are exactly the tied actions described.
A single second flag can be split along the successive quotients of
the first by extending adapted bases, using this full unipotent radical.
What remains on T is a pair of flags, and on the surplus a single
flag. Two flags in a vector space admit a common decomposition into
lines: choose bases successively for the intersections modulo their
two preceding intersections. This gives only finitely many
indecomposable types as flag lengths are bounded. Each decomposition
lifts using the identification via E, the splittings of W and of the
domain flag. This conclusion uses just α, the change between x,y,
and the vertex groups, so it covers any additional actions.

We may now assume no change between x,y. At multiplicities one the
vertex torus acts with dimension at most three and α adds at most one
parameter on five edges. Consequently some additional operation
compares E to a spoke.

When α runs a→b, each such operation adds E to the spoke. For example
at a peripheral source X the line X→B is α times the line X→A.
Precomposing this product to obtain E would factor through the zero
diagonal residual line at A. At a peripheral sink the argument with
postcomposition is dual. Choose one such operation and dualize the
diagram, if needed, so X is its source. Now B is the distinguished
subspace and the X-data are a map X→W modulo arbitrary maps into
T=im E inside B. The other peripheral vertex contributes an arbitrary
map to or from W. Normalize E to maximal rank. The flag on W is

    T ⊆ W₁ ⊆ W,     W/W₁ ≅ T,

with successive middle space W₁/T the surplus, and full lower-block
unipotent group, by the same normalization. In W/T the X-map gives
one arbitrary subspace. The Y-map gives an arbitrary subspace of W,
using image for a source and kernel for a sink. Zero redundant
vectors on these peripheral vertices split off. The available
Hom(W/T,T) changes split the Y-subspace into a subspace of T and a
subspace of W/T, without affecting the X-subspace. In W/T there now
are two arbitrary subspaces, and a flag of length two consisting of
W₁/T and the inverse image of the indicated subspace of T≅W/W₁.
This is a subspace diagram on the Dynkin tree D₅. Its decompositions
lift through the two tied quotients and recover the original maps.

When α runs b→a, every additional operation instead adds a spoke to E.
At a peripheral source X, multiplying the line X→B by α gives the
nonzero line X→A, whereas multiplying E on the same side gives the
zero diagonal block. Thus X→B cannot be produced from E. Again the
sink assertion is dual. The four outer edges, together with α, give
the ordinary D₄ subspace diagram with center W, distinguished subspace
A, quotient B, and the two peripheral maps. Every operation involving
E is a translation, independent because its pair of labels has a
unique common neighbor. The remaining E-coordinate is precisely

    Hom(K,Q),     K⊆A,     Q a quotient of B.

Intersect the kernels of those spokes A→X or A→Y usable in E for K,
and divide B by the sum of the images of the usable spokes X→B or
Y→B for Q. These are additive functors on the outer D₄ diagram since
the spokes involved are restrictions to A or projections onto W/A.
All maps vanishing on K and all maps into the indicated sum are
translations. The residual action is that of the D₄ stabilizer on
K and Q. The injective flag-arrow condition is open in the D₄
matrix space and preserved by decomposition. Its generic diagrams
are sums on finitely many compatible lists of indecomposable Schur
representations, open at all multiplicities on each list. By the
[kernel-to-quotient and bipartite-poset proof](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md),
coverage tests on single types and pairs force K and Q to be lines
on disjoint sets of active types. Arbitrary multiplicities then give
two incidence groups on a full matrix, of finite prinjective type
by weak positivity. This proves finite presilting type here.

## All peripheral changes between a,b act by zero

In this case each triangle needs a comparison between E and one of
its spokes at A or B. Choose one for each triangle. The parameter
of each chosen operation affects only that pair of arrows.

If both choices are at the same center, dualize when necessary so
all three arrows there have common source A. If E can be added
to both spokes, take E of maximal rank. For E injective both spokes
are removable, leaving the inclusion A↪B and the two other edges at B,
an orientation of D₄. For E surjective put A=K⊕B. The spokes survive
only on K. The remaining edges on K,B,X,Y form a square, for which
the rational-limit argument applies with A recovered by direct sum.
If both spokes add to E, normalize the joint map A→X⊕Y to maximal
rank. When it is injective E disappears and only the square remains.
When it is surjective write A=K⊕X⊕Y. E survives only on K and the
two other edges meet B. This is again D₄.

If one spoke adds to E and E adds to the other, the three arrows are
totally ordered. The two independent additions and their commutator
give every strictly triangular addition on this chain: rank-one
multiplicity matrices factor through a nonzero intervening B-space.
If that space vanishes we are on a proper Dynkin or triangle sublist.
These changes fix the other edges. Regard the arrows as three columns
in A* with generator spaces the duals at the three neighbors. Modulo
the full triangular additions and GL(A), this is exactly a subspace
in each neighbor's dual, namely the kernel of its map modulo the
preceding column images, together with an isolated surplus at A.
For recovery choose independent image spaces on the three successive
flag quotients, identify each with its generator space modulo the
specified kernel, and take their direct sum in A*. Changing the
lifts is precisely a triangular addition. Including the two remaining
edges, the graph is the three-vertex path X–B–Y with one flag leaf
at each of its vertices. It is Dynkin E₆. Taking annihilators of
kernel spaces where needed realizes it with ordinary subspace arrows.
Its direct sums recover the three image quotients and hence the lifts.

It remains to consider choices at opposite centers. If a spoke adds
to E at one center and E adds to the other spoke at the opposite
center, associativity moves the second multiplication across the
first one and gives the nonexistent line between X and Y. This
case cannot occur. Label the spokes under consideration A→X and
Y→B.

If E can be added to both, assume E injective, by duality and an
interchange of X,Y and A,B. Identify A⊆B and put Q=B/A.
Then A→X disappears and Y→B reduces to Y→Q. The remaining edge
incident to Y joins it to A. The remaining edge at X joins it to B.
In a splitting B=A⊕Q the unipotent Hom(Q,A) acts only on this X-edge,
up to the already available translations. If X→B, split X into
the kernel of its projection to Q and a copy of its image. The
residue is a map of the kernel to A and an injection into Q. If
B→X, split X into the image from A and its quotient. The residue
consists of an epimorphism from A and a map from Q to the quotient.
In each case the two new peripheral spaces extend the path A–Y–Q
by a leaf at either end. This is Dynkin A₅ and its decompositions lift.

Finally suppose both spokes add to E. Write P:A→X and J:Y→B
for them. E is an arbitrary map ker P→B/im J after translations.
If either of these spaces vanishes, E disappears and the square
bound applies. Otherwise at generic rank we may write

    A=K⊕X,       B=Y⊕Q,        E represented by e:K→Q,

with P the projection and J the inclusion. No additional operation
can add E to a spoke: it would conflict by associativity with an
operation adding to E at the other end (the diagonal residual block
also vanishes when the peripheral label agrees). If every other
change also had only E as its destination, the orbit at all ones
would have dimension at most 3+1 on the five entries. Thus an
effective change between x,y is necessary. If it adds the other
spoke to P at A or to J at B, transitivity gives two spokes adding
to E at that same center, a case already proved. Otherwise it
adds a multiple uP to A→Y or Ju to X→B, or both using the same
u:X→Y and nonzero scalar coefficients.

In the displayed splitting the two edges just mentioned, when they
have those orientations, have one X→Y block each. The change removes
one such block, leaving one linear combination when both are affected.
If it acts at only one end, the unaltered edge at the other contributes
one block between X and Y in its original direction. In all cases the
remaining maps are e:K→Q, one between K and Y, one between X and Q,
and one between X and Y. Independent bases at K,X,Y,Q lift to the
chosen two splittings and act in the ordinary quiver way on these
maps. The result is again a square, with additive recovery of A,B.
This exhausts the possible effective actions and proves the theorem.

# Edge lengths from brick labels and a triangular construction of polytopes

Date: 2026-12-22T14:02:02+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

We give the common argument for two applications, to bricks and to
shards. The key is to prescribe the **minimum** of a jump over all
edges of one label. The construction was suggested by the
[calculation with the longest bricks](2026-11-28-122115-integral-brick-coordinates-for-submodule-polytopes.md)
and the exactness on adjoining a member to a semibrick. Only
polygons and one linear extension will be needed.

## The data

Let a polytope P have a generic linear orientation of its graph
with a unique source 0. Work in its affine span, translated to
a vector space V. Assume the following data and properties.

* There is a finite poset D of labels. Every directed edge has
  a label B and direction a positive multiple of a specified
  vector v_B. Every label occurs. Exactly one vertex with just
  one incoming edge carries each label on that edge. That is,
  the incoming edges at these vertices form a transversal.
* Any two incoming edges at a vertex lie in a common two-face.
  The two directed paths from the source to the sink of that
  polygon start with different labels B,C and end with the
  exchanged labels C,B. Every intermediate edge has a label
  strictly above B and C in D.

A deformation is a polytope whose support function is linear on
each cone of the normal fan of P. We include points, and work
modulo translation. For the proofs also use arbitrary continuous
piecewise linear homogeneous functions on this fan, modulo
linear functions. Write g(x) for the gradient on the cone of
vertex x, normalized by g(0)=0. For an edge x→y of label B set

    g(y) − g(x) = λ(x,y) v_B.

The scalar λ is the jump at this edge. Define

    μ_B = min{λ(x,y) : label B}.                                  (1)

## The theorem

1. The map μ is a piecewise linear homogeneous homeomorphism
   to ℝ^D (homogeneity here uses nonnegative scalars). It takes
   deformations bijectively to the nonnegative orthant. The jumps
   on the transversal instead give **linear** coordinates on the
   full space.
2. For every lower set E⊆D, requiring zero jumps outside E cuts
   out a face of the deformation cone, of dimension |E|. Positive
   μ on E and zero off E gives exactly the deformations with
   positive jumps on all edges labelled in E and zero elsewhere.
   Its maximal cones glue the old ones along the connected
   components of edges with labels outside E.
3. There is a distinguished Minkowski indecomposable polytope
   P_B for each label, given by μ_B=1 and all other μ zero.
   Its jump on every B-edge is 1, and all its other nonzero
   jumps are on strictly smaller labels. Any positive weighted
   sum for B∈E gives the fan in 2. The P_B form a linear basis
   of the virtual deformations modulo translation. For a lower
   set E the corresponding sublist is a basis of the span of
   its face.
4. If v_B are lattice vectors and each intermediate direction
   vector on a polygon is an integral combination of the two
   initial vectors, integral jumps on the transversal, integral
   jumps on every edge and integral μ are equivalent. They give
   lattice gradients. The P_B are a ℤ-basis for the group with
   integral jumps, without requiring v_B primitive.

The normalizations of the vectors affect the scale of P_B only.
In particular we obtain canonical rays. There can be other extreme
rays. Equation (1) need not be additive.

## Proof of the linear coordinates

Gradient assignments satisfying the displayed edge conditions
are exactly the functions in question. The linear pieces agree
across adjacent cones, hence on every common face, by connectedness
of the graph of the exposed face. Nonnegative jumps are equivalent
to convexity. Restrict to generic straight lines and check that the
slopes are nondecreasing at each crossing, then use continuity on
arbitrary segments. A convex such function is the support function
of the convex hull of its gradients.

Prescribe the jumps at the vertices with one incoming edge.
Construct g upwards in a linear extension of the orientation.
For a vertex y with two or more incoming edges, each predecessor
x prescribes an affine line through g(x) with the appropriate
direction. For any two predecessors these lines meet. Indeed
all the other sides of the polygon between them have already
been treated, and have directions in the span of the two final
directions. Those two directions are independent. Any three
of the lines have independent directions, since edge rays at a
vertex are extreme in a pointed cone and a pointed plane cone
has at most two extreme rays. Pairwise intersecting lines with
three independent directions are concurrent. Thus there is a
unique choice for g(y), solving all equations at once. This
proves the linear bijection.

## Why the recursion is triangular

Compare the two sums of gradient differences along a polygon.
Subtracting shows that the jump on a final B-edge differs from
that on the initial B-edge by a fixed linear combination of
jumps on the intermediate edges. Use the v_B coordinate in the
basis v_B,v_C of the plane. The coefficients are integral under
the hypothesis of 4. This comparison strictly lowers the upper
vertex of the B-edge. As long as there is a second incoming edge
at that vertex we can repeat. Thus for every edge e of label B,

    λ(e) = t_B + L_e((t_C)_{C>B}),                               (2)

where t is the transversal and L_e is linear, integral under
the hypothesis in 4. One first proves this for maximal labels
and then works down. Taking the minimum recovers t_B from μ_B
and the higher coordinates. This proves 1 and the integrality
statements for the coordinates.

A lower set leaves its complement closed upwards. Thus μ zero
on the complement means all jumps there vanish by (2), and
also means t vanishes there. This defines a face by nonnegativity
of each jump. A point positive on all remaining edges proves
the dimension assertion. Equal gradients of a convex function
are connected by edges of zero jump. Indeed the linearity locus
of that gradient is a convex cone, and a generic segment between
interior points of two full cones with that gradient crosses
only facets in its interior. The converse is immediate. This
proves 2.

Equation (2) gives the triangular basis and all asserted support
properties of P_B, including integrality of the inverse basis
change in 4. For indecomposability, suppose P_B decomposes as a
Minkowski sum. Both support functions are linear on each old cone,
since their sum is linear there and both are convex. For every
label C≠B choose one edge with jump zero in P_B. Both summands
have jump zero there. These |D|−1 equations are independent by
(2), so both summands are nonnegative multiples of P_B up to
translation. This proves 3 and 4.

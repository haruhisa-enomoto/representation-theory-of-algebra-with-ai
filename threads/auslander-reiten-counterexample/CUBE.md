# An Auslander–Reiten counterexample from one cycle

This guide assumes quiver representations, projective covers
and the long exact sequence of Ext, as in a first reading
of Auslander, Reiten and Smalø. Use finite-dimensional
algebras and finite left modules over a field k. Take q=2
in characteristic zero. More generally take any q in k of
infinite multiplicative order.

We will construct an algebra Γ and a nonprojective module
K such that

    Extⁱ_Γ(K,K) = Extⁱ_Γ(K,Γ) = 0          for all i>0.

This contradicts the Auslander–Reiten conjecture (ARC).
The proof has status `proved/agent`, pending independent
audit and owner review.

For a construction with just tensor products and exact
functors on quivers, see [three quiver diagrams and one
nonsplit extension](notes/2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md).
The first two diagrams have shape • → • ← •.
The third is an alternating path on seven vertices.
One short exact sequence does all three calculations.
For the version with two maps in §3a there is a
[complete elementary proof](notes/2026-12-25-172218-an-elementary-proof-of-arc-failure-from-a-cycle.md).
It starts from the quiver, includes the shift argument
and ends by counting the projectives in the resolution.

## 1. One undirected cycle supplies the representations

Take two parallel arrows 1 ⇉ 2. Or take any finite connected
quiver without directed cycles and with as many arrows as
vertices. Its underlying graph has just one cycle. Cut one
edge a on that cycle to get a spanning tree. Choose a vertex
p anywhere.

Put k at every vertex. Take value 1 on the tree and value u
on a. Call this representation X_u. For two parameters u,v,
the equations for a homomorphism X_u→X_v identify all the
vertex scalars on the tree. One equation remains,

    (u−v) f = 0.

In the usual projective presentation the matrix of the
equations has one column per vertex and one row per arrow.
Its kernel is Hom and its cokernel is Ext¹. Since the matrix
is square, **both spaces are zero at different points and
both have dimension one at the same point**. Higher Ext
vanishes by heredity.

We will use all the points qⁿ, n an integer. The one
representation that enters the recipe is X₁.

## 2. Make the points occur in one resolution

Add a differential d_i at each vertex. Require d_i²=0.
Every arrow commutes with d except the cut edge a:i→j,
where we require

    Y(a) d_i = q d_j Y(a).

Call this algebra R. For the Kronecker quiver this is just
two vector spaces with square-zero maps and a pair of
arrows, one commuting and one commuting up to q. Take
M=X₁ with d=0.

Why does a resolution see qⁿ? Write σ for multiplying
the cut arrow by q. The equations just say d:σY→Y and
d σ(d)=0. Freely adding the differential gives Y⊕σY
with d identifying the first copy, twisted once, with
the second. On mapping this onto Y with zero differential,
the kernel is σY with zero differential. Repeat and use
the two projectives resolving each X_{qⁿ}.

It follows that for i≥1 the two contributions to Extⁱ_R(M,M)
are

    Hom(X_{qⁱ},X₁)       and       Ext¹(X_{q^{i−1}},X₁)

over the original quiver. Thus only the first self-extension
remains. Also Extⁱ_R(M,R)=0 for i>1. This module has
infinite projective dimension. We already contradict the
generalized conjecture which asks for finite projective
dimension if the two Ext lists eventually vanish.

The [calculation with a twisted differential](../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#2-both-tests-from-one-projective-resolution)
also explains why we tested both directions in §1.
When mapping M **into the projectives of its own
resolution**, the tests are from X₁ to the later points.
Those pairs give zero even at the first comparison.
We will need this to preserve our calculations after
taking syzygies.

## 3. The algebra and the module for ARC

First put a source s and a sink t around R to make an
algebra B. Give the source one arrow to p, with no further
condition. Give the sink an arrow p_i into it from each
old vertex i. For every old arrow b:i→j require

    p_j Y(b)=p_i,              p_i d_i=0.

These are simply compatible maps to a constant diagram.
The injective L at t has k everywhere, all arrows except
the d_i equal to 1, and d_i=0. Set the sink space to
zero to obtain E.

Take D=B⊗B⊗B. A D-module is a diagram indexed by triples
of vertices. In each coordinate impose the rules of B,
and require operators in different coordinates to commute.
Put N=L⊗L⊗E. This is the constant diagram with differential
zero, with the entire face at t in the last coordinate
set to zero.

For any D-module Y perform two operations to get F(Y).

* **Delete the corner (t,t)** in the first two coordinates
  for every value of the third.
* **Glue at the source** in the third coordinate. For each
  slice W in this direction take W and E⊗W_s and give
  them the same source space W_s. In other words take
  their pullback over the diagram supported at s with
  value W_s. At the other vertices the spaces add. The
  two remaining coordinate actions are retained throughout.

The algebra Γ has representations given by a single arrow

    F(Y) → Z       with Y,Z over D.

Equivalently its diagonal blocks are D,D and its only
off-diagonal block is F(D) in the lower left. Its right
action comes from applying F to right multiplications.

Write Ω for the kernel of a projective cover. There is
exactly one line of extension classes

    0 → F(Ω⁶N) → Z → Ω⁸N → 0.

**Take any nonsplit one. The arrow given by its inclusion,
with Y=Ω⁶N, is the ARC counterexample K.**

## 3a. Two maps of a boundary

Here is a second construction from §2. It makes the
connection with topology especially direct. A cone C
on our graph means adding the sink t of §3, with no
new source. Make two copies of C and take their product.
Leave out the double sink to obtain J. For an alternating
cycle the picture is two disks multiplied together, with
J modelling the boundary. That boundary is S³.

Take two more copies of the graph with the extra d's
of §2 and connect their marked vertices p by a short
path p→o←p. There is no d at o and no extra rule on
these two arrows. Call this W. It has the two circles
of a figure eight.

Take the following three diagrams, requiring different
coordinates to commute as in §3.

    first end                 middle                  second end
    C × C × graph             J × W                   C × C × graph

There are two maps of indices from the middle to the
ends. Both include the boundary J in C×C. Going left,
keep the left circle of W and collapse the other to p.
Going right, keep the right circle and collapse the
other. The connecting path goes to p in both cases.

A representation consists of diagrams on the three
pieces and **maps into the middle** from the two
end diagrams pulled back along these index maps.
To pull back, use the indicated spaces and arrows,
the identity on collapsed edges and zero for d in
the collapsed coordinate. This defines the algebra Γ
for this version.

Put a constant line on the first end and zero
elsewhere to make X. Put a constant line on the
complement to make Y. The d's are all zero. Over
this Γ take

    0 → Y → Z → Ω³X → 0          nonsplit,
    K = Ω⁶ Z.

Again there is exactly one line of classes. Equivalently
K itself fits into a nonsplit short exact sequence

    0 → Ω⁶Y → K → Ω⁹X → 0.

[The elementary proof](notes/2026-12-25-172218-an-elementary-proof-of-arc-failure-from-a-cycle.md#5-splicing-with-the-syzygy-sequences)
explains why this gives the same module. For an
alternating cycle [one simplex on J](notes/2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#6-choosing-the-extension-by-one-simplex)
specifies a class. The last comparison now reads the
two maps from the circles on the ends into first
cohomology of W. They give (1,0) and (0,1). Using
the same collapse twice would leave a line of
self-extensions in each of degrees one and two.
[Proof and the criterion for arbitrary branch choices](notes/2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#2-algebraic-form-and-the-exact-test-for-the-maps)

### Why keep the boundary?

One could try to omit C×C and J altogether. Take the
graph at both ends, W in the middle, and the constant
line everywhere, with all d's zero. Call this module Z.
The two columns on first extensions are still the
coordinate vectors. Indeed Z has no positive self-Ext.

Here is what goes wrong. Its regular Ext stops at two,
so one might take Ω²Z to make all positive regular Ext
vanish. But **every syzygy from Ω²Z on has two independent
first self-extensions**. To see where they come from,
take a projective resolution and discard the arrows
which collapse a branch. At each end this leaves a copy
of the old problem with one first self-extension. The
[calculation on the resolution](../representation-at-infinity/notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md#4-the-calculation-with-no-boundary-factor)
explains exactly which arrows one may discard.

In the full construction, even when a map collapses its
branch, it still has to carry a diagram on the boundary.
This keeps the two actions visible after taking syzygies.

## 4. Why a cube?

Return to the inclusion in §3.

Denote all Ext groups including Hom by brackets. Write P
for the simple at t. The sequence 0→P→L→E→0 changes the
first extension x of M into a line in [L,P] of degree two.
Indeed [L,L] is just the scalar, and [L,E]=[E,E] consists
of the scalar and x. This is what the source and sink
accomplish.

In the first two coordinates we deleted P⊗P from L⊗L.
It receives the product of the two degree-two lines.
The long exact sequence now gives a new line c in degree
three. This is the join calculation S¹ ∗ S¹ = S³.

In the third coordinate the two copies of E agree at
the source. A scalar is recorded once, but the two first
extensions are independent. Acting on the diagonal map
into the pullback on one side gives (x,x). On the other
side it gives (x,0), since the second copy uses only
the source space and extensions of vector spaces split.

We have therefore obtained the following dimensions.

    degree           0   1   2   3   4   higher
    [N,N]            1   1   0   0   0     0
    [N,F(N)]         1   2   0   1   2     0

The difference of two in the syzygy indices moves degree
three to degree one. The common shift of six puts us past
the bounds for maps to projectives. The [proof that the
lists survive this shift](notes/2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#3-why-the-same-lists-apply-after-shifting)
is the technical step. It uses the reverse test of §2
on the third coordinate for the first list and on the
deleted square for the second.

Finally, to calculate self-extensions of an inclusion,
act on the extension class from the two ends and take the
difference. The scalar hits the line in degree one.
The only further comparison between nonzero spaces is

    k² → k²,          (a,b) ↦ (a−b,a).

The determinant is 1. This kills all the remaining
positive self-extensions. The same shift gives vanishing
against the regular module. Evaluation at the first vertex
of the arrow sees a module of infinite projective dimension,
so K is nonprojective. [Proof of the inclusion test and the conclusion](notes/2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#4-one-inclusion)

## 5. A version using maps of diagrams

Here is a second way to specify the final algebra in
the Kronecker case. In the first two directions keep
only the new sink. In the third keep only the new
source, attached at vertex 1. Write a,b for the two
Kronecker arrows and i:s→1 for the source arrow.
Call the resulting product algebra D₀. Take N₀ constant
on this entire cube with all the d's zero.

Representations of the final algebra are two such
diagrams Y,Z with a family of maps f from Y to Z.
The maps must be zero on the double sink and commute
with every arrow except i. At that square put

    δ = f₁ Y(i) − Z(i) f_s.

Require d₁δ=0 and Z(a)δ=Z(b)δ. Thus the difference
has to define a map from copies of the original M.

For the witness take Y=Ω⁶N₀, and let T(Y) receive the
universal such map from Y. Explicitly kill the double
sink in Y. In each third-coordinate slice with source
space V and old module W, keep V and use W ⊕ M⊗V
on the old part. The new source arrow has components
the old one and the identity into the new summand at
vertex 1. The universal map is identity on V and
inclusion on W, after the deletion. Follow this map
by the inclusion in any nonsplit extension

    0 → T(Y) → Z → Ω⁸N₀ → 0.

[The proof and the version for any cycle orientation](notes/2026-12-25-164307-maps-of-cubes-with-one-commutator-in-a-prescribed-submodule.md#4-a-cone-on-a-tree)
use the spanning tree to specify the source arrows
when a single vertex does not generate M.

## 6. Finding the hereditary calculation inside a poset

Take a finite partially ordered set P. Its diagrams
have one map for each comparison i≤j, and composing
two such maps gives the map for the composite.
Choose a subset H. Put a differential at each vertex
of H only. In H let each comparison commute with
the differential up to a scalar λᵢⱼ, as in §2.
Use λᵢₖ=λᵢⱼλⱼₖ for i≤j≤k.

Walk round a loop of comparisons in H. Multiply
the scalars, taking reciprocals on downward steps.
The algebra just defined violates generalized ARC
**exactly when some such product has infinite order**.
It always satisfies ordinary ARC. The construction
of §§3–4 over a further algebra applies whenever
the test succeeds.

Here is how to find the input. A shortest loop
passing the test has no chord, as otherwise it
would split into two shorter loops. Triangles have
product 1 by the composition rule. So this loop
alternates up and down, with no other comparisons.
It is the quiver of §1. Put lines on the loop
with the given edge scalars, take zero differential
and extend freely to P. At a vertex v this means
one generator for every loop vertex below or
equal to v, with the given identifications along
loop edges. The result is zero if the whole loop
is below v, since going round multiplies by a
scalar different from 1. For §3 put the source arrow
at any vertex of the loop. The sink data for an
R-module W and sink space V now mean one R-map
W→M⊗V. The injective L has old part M and takes
the identity at this map with V=k. Then the same
deletion, pullback and two syzygy indices apply.

For instance take the seven nonempty subsets of
{1,2,3} ordered by inclusion, and use H consisting
of the proper ones. Its six vertices form one
alternating cycle. Put q on one comparison and
1 elsewhere. Adding the differential also at the
maximum would force product 1 around that cycle.
[The proof and the classification of the generalized failures](../representation-at-infinity/notes/2026-12-25-165959-a-cycle-in-a-poset-detects-generalized-arc-for-a-twisted-differential.md#5-every-generalized-failure-on-one-crown)
explain this dependence on H.

## Other starting points

The [constant diagram construction](notes/2026-12-25-153807-a-constant-diagram-on-any-finite-category-with-the-cohomology-of-a-circle.md)
works on any finite poset with the cohomology of a circle,
even with relations. The choice of q and the common
syzygy index are specified there. One can also use a
[Kronecker subcategory of a hereditary algebra](ORDINARY-ARC.md#one-twisted-differential)
or [a graded self-injective algebra](ORDINARY-ARC.md#10-starting-from-a-graded-self-injective-algebra).
The [cube theorem](notes/2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#5-making-b-from-a-module-with-a-line)
gives the same final operations in each case with a line.

The starting orbit of §1 is unavailable over a finite
field or its algebraic closure. Over every field one
can use [the graphs of 1,z,z²,… on the projective line](notes/2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md).
For each n take the Kronecker preprojective

    k[X,Y]_{n−1} ⇉ k[X,Y]_n

with arrows multiplication by X and by Y, and the
dual preinjective. Here the subscript denotes degree
and negative degrees give the zero space. Their
[connecting arrows and equations](notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#2-the-presentation)
use multiplication of binary forms and the substitution
(X,Y) ↦ (X²,Y²). They give one first self-extension
and [no Ext from the first module to any later one](notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#5-an-ordinary-extension-proof-of-the-one-direction).
The last calculation uses only ordinary extensions.
The extra work over general fields is in the successor.
[Four evaluation cones](notes/2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md)
give its comparison on arbitrary targets. After duality
[one map of complexes](notes/2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules)
brings us to the same operations as in §3a.
[One integral choice](notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#8-the-double-mapping-cylinder-over-ℤ)
works in every characteristic with Betti numbers
of order j⁵.

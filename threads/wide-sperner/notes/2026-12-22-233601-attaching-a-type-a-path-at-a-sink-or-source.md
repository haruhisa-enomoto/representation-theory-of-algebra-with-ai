# Attaching a type A path at a sink or source

Date: 2026-12-22T23:36:01+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check

Work over C, with finite right modules. A symmetric Boolean decomposition
(SBD) means a partition into Boolean subposets whose minimum and maximum
ranks sum to the ambient rank, with ambient ranks increasing by one on
Boolean steps. Between different pieces there may be additional
comparabilities.

**Attachment theorem.** Let R be a representation-finite bound quiver
algebra and i a source in R. Take a hereditary quiver H of type A on
otherwise fresh vertices, with i a sink. Identify the copies of i and
kill all paths of length two from H through i into R. Keep the relations
of R. Denote the result by A and vertex deletion by a minus sign.
Then A is representation-finite. Strong Sperner for wide(R) and
wide(R−i) implies strong Sperner for wide(A). The assertion also holds
for SBD and with all arrows reversed.

In particular every radical-square-zero algebra on an oriented forest
with indegrees and outdegrees at most two has an SBD. The underlying
forest can branch.

## 1. Splitting a module at the common vertex

For any module M choose at i a complement to the sum L of the images
from H. The part on H using L at i and the part on R using the
complement are subrepresentations, since the arrows into R kill L.
They sum directly to M. Thus all indecomposables come from the two
given algebras, whose only common indecomposable is the simple S_i.
Here we use the usual finite representation type of hereditary type A.
Alternatively interval decomposition there follows by induction on
the path. On adding one endpoint, decompose the old representation
into intervals. Among the intervals reaching the old endpoint, any
two distinct types have a map nonzero at that endpoint in exactly
one direction, determined by the arrow where the shorter one starts.
Order them by inserting the shorter of the types before or after all
longer ones according to that direction. Automorphisms of the old
representation then induce all invertible block triangular matrices
in this order at the old endpoint, by adding maps between summands.
A basis change of that form makes the kernel of the outgoing map
to the new endpoint, or the image of the incoming map, a coordinate
space. Indeed one takes a basis adapted to the intersection with
each step of the block flag and extends step by step. Changing the
new basis now extends individual intervals, with any remaining new
coordinates giving simple summands. This starts with the one-point
path.

Write P_i(H) for the subposet of wide(H) whose semibrick uses vertex i
but does not include S_i. If an H-brick uses i it has S_i in its
socle. If an R-brick uses i it has S_i in its top. Composing through
S_i excludes simultaneous use on the two sides by distinct members of
one semibrick. Modules on opposite sides with disjoint support are
orthogonal. We obtain the disjoint partition

    wide(R)   × wide(H−i),
    wide(R−i) × P_i(H).                                           (1)

Assign S_i itself to R in the first line. Use the union of simple
lists to embed either product. Within each product, inclusion follows
from the filtrations on the two sides. Conversely the two supports
are disjoint within the product, so a filtration of a module on one
side cannot use a factor from the other. This proves order reflection.
Ranks add.

We will prove that P_i(H) has an SBD centered at half the number of
vertices of H. The two lines then have the same ambient center. A
product of an SBD with a strongly Sperner wide lattice can be handled
as follows. For each Boolean piece take the product of its Boolean
lattice with the other wide lattice. The latter has a raising map
satisfying hard Lefschetz by the endpoint and routing criterion of
Claims 32–33. The tensor sum with the Boolean raising map has the same
property by the usual tensor product for sl₂, as in the
[product argument](2026-09-26-103230-two-shadow-raising-operator.md).
All these products have symmetric unimodal rank sizes with the same
center, so summing their bounds for families with no chain of length
r+1 gives the bound from the r central ranks. Those ranks attain it.
For SBD one simply multiplies Boolean pieces.

## 2. An interval model for the marked path

Number the vertices of H by 1 through h in path order. Use the following
polygon on h+1 labels. The cyclic order starts with 1, then the labels
j in 2,...,h with arrow j−1 → j in increasing order, then h+1, then
the remaining internal labels in decreasing order. This is the
type A noncrossing model. We give the details needed to track the
marked vertex. For general background see
[Ingalls–Thomas](https://arxiv.org/abs/math/0612219v4).

The bricks are the thin interval modules [a,b) supported on vertices
a through b−1, with identity maps along that interval. This follows
from the endpoint argument above. Encode each by its chord a,b.
A semibrick gives disjoint increasing chains on the labels. Indeed
two different intervals with the same left or the same right endpoint
have a nonzero map in one direction. An endpoint of one chain edge can
be the start of the next, since the module supports are disjoint.

For four distinct endpoints, two intervals are Hom-orthogonal exactly
when their chords do not cross. In fact a map on a nonempty overlap
has one scalar there, and the arrows at its ends determine whether
it must vanish. With a<c<b<d for the pair [a,b), [c,d), a nonzero
map exists in one direction exactly when the arrows at the cuts c,b
point the same way. With a<c<d<b the corresponding test is opposite
directions at c,d. These are precisely the two crossing tests for
the stated cyclic order. For b<c both supports are disjoint and
the chords do not cross, since each numerical initial segment is a
cyclic interval. Thus the chains give noncrossing blocks. Indeed two
connected drawings joining alternating boundary points would have
to meet. One may perturb the intermediate vertices slightly into
the polygon to apply this observation. Conversely use consecutive
**numerical** labels within each noncrossing block to obtain the
chains.

Wide inclusion becomes refinement of partitions. For a refinement,
each smaller partition's interval is the concatenation of intervals
in a block of the coarser one. Cutting a thin interval at an edge
exhibits the two pieces as a submodule and quotient in the order
dictated by that arrow. Iterating gives the filtration. Conversely
dimension vectors in a filtration of a thin interval force just such
a tiling. Rank is the number of labels minus the number of blocks.

Split the labels into L={1,...,i} and R'={i+1,...,h+1}. Each part is
a cyclic interval. The marked labels a=i and b=i+1 are the last
points of their respective intervals in a suitable direction of
traversal. For an internal sink the arrows at the cuts i and i+1
have opposite orientations, which puts the two marks at opposite
ends as required. The statement is immediate also for an endpoint
sink, where one part is a singleton. The subposet P_i(H) becomes

    a block meets both parts, and a,b are in different blocks.      (2)

Indeed the first condition says the semibrick uses vertex i, and
the two consecutive numerical labels i,i+1 sharing a block means
that S_i itself is a member.

## 3. A two-part noncrossing recursion

Let N_m denote the usual noncrossing partition lattice on m≥1 cyclic
points, of rank m−1. It has an SBD by Simion–Ullman, whose recursion
is recalled in [Mühle](https://arxiv.org/abs/1509.06942v2), source
decompositions_r2.tex line 75. Briefly, mark one point. Pair the
singleton case with the case of membership in its predecessor's
block by adjoining it there. This gives N_(m−1) times a two-element
chain. Otherwise fix the nearest preceding point in its block. If
there are k≥1 intervening points they partition independently, and
contracting the two fixed points in the remaining polygon gives
N_k × N_(m−k−1) with rank shift one. Both types have the required
center, starting with N_1.

Now use cyclic order

    L_1,...,L_m=a, R_1,...,R_l=b,        m,l≥1,    N=m+l.

Denote the poset (2) by P(m,l). It has an SBD centered at (N−1)/2.
This is empty for m=l=1. Use induction on N.

* If a shares its block with another L-point, let L_x be the last
  such point before a. For x≤m−2 the intervening points partition
  independently. Contract a into L_x on the remaining polygon.
  This gives

      N_(m−x−1) × P(x,l),     rank shift one.

  The crossing between the parts must occur on that remaining
  polygon. Contraction preserves the separation from b.
* For x=m−1 the contraction gives P(m−1,l). Pair this case with
  the case that a is a singleton and L_(m−1) is separated from b.
  The two cases together contain a product of P(m−1,l) with a
  two-element chain, by inserting a as a singleton or into the
  adjacent block of L_(m−1).
* If a is a singleton and L_(m−1) belongs to the block of b,
  remove a and split at the chord L_(m−1),b. Each side has its
  two endpoints identified and the common blocks are joined at
  that point. This gives

      N_(m−1) × N_l,          rank shift one.

  Both cases using L_(m−1) require m≥2. If m=1 a singleton a is
  impossible.
* Otherwise a shares a block with points of the second part only.
  Let R_y be the last such point, so y<l. The arc from R_y to a
  through b has l−y+m−1 interior points. None belongs to the marked
  block. They partition independently, and on the other side identify
  a with R_y. The product is

      N_(l−y+m−1) × N_y,      rank shift one.

In each split the indicated chord separates the two polygons.
Insertion and combining partitions preserve refinement, and the
claimed shifts count the identification of the fixed pair. Every
displayed product has center (N−1)/2 after shifting. This completes
the induction and proves the attachment theorem.

## 4. Forests and the two-brick obstruction

For an oriented tree with indegrees and outdegrees at most two, group
arrows by the equivalence generated by sharing a head or sharing a
tail. Each nonempty group is an alternating path. Two groups meet
in at most one vertex, and there one has a source and the other a
sink. The adjacency graph of the groups is a tree. Indeed it is
connected, at most two groups meet at a vertex, and a cycle of
groups would yield a cycle by following their subpaths between
successive meeting vertices. Peel off a leaf group. In the
radical-square-zero algebra the only relations involving both
sides are exactly the paths through the attachment. Deleting the
joining vertex on the remaining side again gives an oriented forest
of the same kind. Induction, using products for components and
Boolean lattices for isolated vertices, proves the assertion.

For the seven-vertex example in
[Claim 49](2026-11-22-081902-two-brick-new-layer-gluing-obstruction.md)
take R on vertices 1 through 5, i=4 and H the fork 4←6→7.
The first line of (1) uses the entire two-vertex path 6→7. The
second line uses the two chains

    {467} < {46,7},        {46} < {46,67},

where a string of digits denotes the thin representation on those
vertices. These are all members of P_4(H), by the interval model.
The first inclusion uses the submodule at 7 and quotient on 46.
The first inclusion goes from a new to an old
semibrick and the second from an old to a new one. Both chains have
rank center 3/2. This resolves attachment of that fork for **any**
base R with the stated source and the two smaller positive inputs,
even when the new layer cannot be matched internally. It does not
give a transfer for an arbitrary two-brick ideal.

## Canonical implications

Record the pointed noncrossing decomposition and the attachment
theorem. They supply a cross-boundary construction for the
seven-vertex obstruction of Claim 49. The general campaign is open.

# Finite waist type for finite-dimensional path algebras

Date: 2026-09-06T07:19:48+09:00
Agent: codex
Evidence: proved/agent

## Classification theorem

Let Q be a finite acyclic quiver and k an infinite field. Then kQ has
finitely many isomorphism classes of finite-dimensional modules with
proper waists if and only if both conditions hold:

1. Between any ordered pair of vertices there is at most one directed
   path. Parallel arrows are distinct paths.
2. Q contains no four-arrow rectangle: four distinct vertices a,b,c,d
   with all four arrows a->c, a->d, b->c, b->d.

The rectangle is not required to be induced. The field need not be
algebraically closed.
For finite fields the negative directions fail: bounded dimension already
implies finite waist type for every finite-dimensional algebra.

When the two conditions hold, the waist modules admit the following
explicit classification. Choose a vertex subset S with at least two
vertices such that:

- the full subquiver Q[S] has an underlying undirected tree; and
- there is a vertex c in S such that, inside Q[S], every vertex can
  reach c or can be reached from c.

Put k at each vertex of S, zero elsewhere, and the identity on every
arrow of Q[S]. These are exactly the modules with proper waists, with
one isomorphism class for each qualifying S. In particular there are
at most 2^|Q_0|-|Q_0|-1 such classes.

This is a structural classification, with explicit representatives,
for all finite-dimensional path algebras over infinite fields. In
particular every orientation of every finite forest has finite waist
type. This includes connected wild hereditary algebras; Dynkin type
is not required.

We use representations with an arrow i->j acting as a linear map
M_i->M_j, equivalently left path-algebra modules with composition written
in function order. Reversing conventions reverses Q, preserving both
conditions and the support classification.

The proof is supplied below at proved/agent, without owner verification
or an assertion of publication novelty.

## 1. A waist separates whole vertex spaces

For every module M and submodule 0<N<M, N is a waist if and only if
every vector outside N generates a cyclic submodule containing N.
This follows by taking a vector outside N in any submodule not contained
in N, and conversely applying comparability to cyclic submodules.

If Q is acyclic, a proper waist N satisfies, at every vertex i,

```text
N_i=0 or N_i=M_i.
```

Indeed, if 0<N_i<M_i, choose v in M_i outside N_i. Comparability implies
N is contained in kQ v. But the i-space of kQ v is kv, because the only
path from i to itself is the trivial path. Since kv intersects N_i in
zero, this is impossible.

Let U be the support of M/N and W the support of N. These are nonempty
disjoint sets partitioning the support of M. For any u in U, w in W,
and nonzero v in M_u, the images of v under the paths u->w span M_w.

## 2. Unique paths force thinness

Assume condition 1. There is at most one path u->w in the assertion
just obtained. Thus its map F:M_u->M_w must send every nonzero vector
to a spanning vector of M_w. Consequently dim M_w=1 and F has zero
kernel, so dim M_u=1. As U and W are both nonempty, this proves

```text
dim M_i is 0 or 1 at every vertex i.
```

Let H have the support vertices of M and precisely the arrows whose
maps in M are nonzero. Every nonzero arrow map is a scalar. Its
submodules correspond to successor-closed vertex subsets of H. The
waist condition on W says exactly

```text
every u in U has a directed path in H to every w in W.
```

This is equivalent to the cyclic-vector criterion, since vertex
idempotents can select each nonzero component of a vector. There are
no arrows from W to U, by the submodule condition.

## 3. The graph of a waist module

Fix any w in W. Every vertex in U reaches w. No vertex of H[U] can
have two outgoing arrows in H[U], since following them to w would give
two distinct paths to w. Thus H[U] is a forest of trees oriented toward
their respective roots. Let U_0 be its set of roots, the vertices with
no outgoing arrow within U.

Dually, H[W] is a forest of trees oriented away from their roots W_0.
Each vertex in W has at most one incoming arrow from W.

Every arrow from U to W starts in U_0. Otherwise its source has an
outgoing arrow within U, and following that arrow to the cross-arrow's
target gives an alternative directed path. Likewise every such arrow
ends in W_0. For any a in U_0 and b in W_0, the required path a->b
must therefore be a single arrow: it cannot start within U or finish
with an arrow within W. Hence the arrows between the two forests are
exactly the complete bipartite graph U_0 -> W_0.

This describes H as inward trees attached to U_0, outward trees attached
to W_0, and all arrows from U_0 to W_0. In particular it is connected.
Writing a=|U_0| and b=|W_0|, its number of independent undirected cycles
is (a-1)(b-1).

Condition 2 implies a=1 or b=1. Therefore H is an undirected tree.
If U_0={c}, every vertex in U reaches c and every vertex in W is
reachable from c. If W_0={c}, the analogous statement holds. Thus H
has the central vertex specified in the theorem.

Moreover H is the full subquiver on its vertices. To verify this, an
additional arrow of Q with both endpoints in U would give an alternative
path from its source to a fixed vertex of W. An additional arrow within
W would give an alternative path from a fixed vertex of U to its target.
An additional arrow from U to W would compete with the existing path
between its endpoints. An arrow from W to U would create a directed
cycle. These four possibilities exhaust the omitted arrows, and all
are impossible.

On a tree, independent rescalings of the one-dimensional vertex spaces
normalize every nonzero arrow map to 1. Hence the vertex support
determines the isomorphism class. This proves necessity of the claimed
normal forms and finiteness.

## 4. Every displayed normal form has a proper waist

Let S qualify in the theorem and choose its vertex c. For the displayed
thin representation, take W to consist of c and all its descendants.
If there is a strict ancestor of c, W is nonempty and proper; every
vertex outside W reaches c, hence reaches every vertex of W. It gives
a proper waist by Section 2's criterion.

If c has no strict ancestors, every vertex of S is reachable from c.
Take U={c} and W=S minus {c}. As |S|>=2, W is a nonzero proper
successor-closed set, and again gives a waist.

Distinct vertex subsets give distinct dimension vectors, hence
nonisomorphic modules. This completes the positive classification.

## 5. Failure of either condition gives an infinite family

Suppose there are two directed paths with the same endpoints. Taking
a divergence and the next common vertex yields two internally disjoint
directed paths p,q from a to b; the two paths may simply be parallel
arrows. Put k at every vertex on their union and zero elsewhere. Give
all their arrows coefficient 1, except one arrow of q which has
coefficient lambda in k^*. Set every other arrow map to zero.

This representation has simple top at a. Its nonzero radical is
therefore a proper waist. The ratio of the two path maps M(q)/M(p)
is lambda and is invariant under every change of vertex bases. Thus
infinitely many lambda give pairwise nonisomorphic waist modules.
This construction uses the absence of relations in the path algebra.

Suppose instead that Q contains the four-arrow rectangle. Put k at
its four vertices, zero elsewhere, and give the four arrows coefficients

```text
1   1
1   lambda,       lambda in k^*.
```

Set all other arrow maps to zero. The submodule supported at the two
targets is a proper waist: either source generates both target spaces.
The cross-ratio of the four nonzero coefficients is invariant under
vertex rescalings and distinguishes lambda. This again gives infinitely
many classes. Both negative directions are proved.

## Examples and verification

Every forest satisfies both quiver conditions, for every orientation.
The module description still depends on the orientation. For example,
the linearly oriented A4 has six waist-module classes; the zigzag
1->2<-3->4 has five, since its full-support indecomposable has no waist.

Underlying undirected cycles do not by themselves obstruct finite waist
type. For example the acyclic quiver

```text
1 -> 2 <- 3 -> 4 <- 5 -> 6 <- 1
```

has exactly twelve waist-module classes. It has unique directed paths
and no rectangle. The diamond 1->2->4 and 1->3->4 fails unique paths,
while the four-arrow rectangle has unique paths but fails condition 2.
Thus neither condition can be omitted.

The [verification program](../../../experiments/finite-waist-type/path_algebra_waists.py)
checks the graph lemma on all 33,867 topologically ordered simple DAGs
on one through six vertices, retaining the 4,316 with unique paths.
It checks all 465 cuts satisfying the cross-reachability condition.
All 404 cuts in rectangle-free graphs have the asserted tree and
central-vertex form. This is a finite combinatorial check, not the proof.

For five selected quivers, QPA independently computes the complete
submodule lattices of all 155 nonempty-support representations with
one-dimensional vertex spaces and all induced arrow maps 1 over F_3.
All results agree with the support criterion. The
[computation record](../../../results/finite-waist-type/path-algebra-waists.md)
states the exact scope and reproduction command. The unrestricted
statement rests on the proof above, not on the finite calculation.

## Source boundary and canonical implications

The local waist-source catalog was checked first. Targeted public
searches for modules with waists in path and hereditary algebras supplied
no matching classification. The earlier source audit and its forward
citation boundary remain recorded in the P9 notes. No claim that this
elementary argument is new to the literature is made.

Add Claim 3 for the path-algebra criterion and module normal forms.
Claim 2 remains independently useful: its radical-square-zero class
allows quivers with oriented cycles, while the present theorem handles
arbitrarily long paths without relations. Claim 1 remains the general
decision procedure. The structural problem for arbitrary bound-quiver
algebras is not settled by these two classifications.

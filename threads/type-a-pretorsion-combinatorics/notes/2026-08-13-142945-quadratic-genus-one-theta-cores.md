# Quadratic theta cores in genus one

Date: 2026-08-13T14:29:45+09:00
Agent: codex
Type: proof, classification, and computation
Strand: QNEG

## Summary

The first positive-genus layer of the terrain/Genocchi filtration has a
small exact core.

First, the cycle defect of Claim 31 is additive over the graph-theoretic
blocks of a connected terrain graph.  Hence the terrain preimage of every
genus-one D-cycle consists of one bicyclic two-connected block with terrain
trees attached by bridges.  The block is necessarily a theta graph: two
degree-three branch vertices joined by three internally disjoint paths.

Second, the ordered terrain condition gives a complete path classification
of these theta blocks.  If `u_n` is the number whose Froese--Renken image is
one cycle, then

```text
u_4=4,   u_5=17,   u_n=2n^2-6n-2  for n>=6.         (1)
```

The complementary terrain theta blocks have three permutation cycles.  If
`p_n` counts them, then

```text
p_4=1,   p_5=6,   p_n=8n-34       for n>=6.         (2)
```

Consequently the total number of terrain theta graphs on `[n]` is

```text
5,23,  2n^2+2n-36 for n>=6.                         (3)
```

Thus the leafless genus-one coefficient of the first-kind Genocchi genus
polynomial is eventually an exact quadratic, with a branch-position
classification rather than an interpolation proof.  Equations (1)--(3)
and the structural assertions above are `proved/agent`.

## 1. Block additivity of the cut statistic

Recall from Claim 31 that

```text
delta(G)={|E(G)|-|V(G)|+cyc(Pi(G))}/2
```

is the number of cycle-splitting transpositions in the outer-to-inner
Froese--Renken product.

### Block-splice lemma

Let `G` be a connected terrain graph and let `B(G)` be its set of
graph-theoretic blocks, with a bridge regarded as a two-vertex block.  Then

```text
delta(G)=sum_(B in B(G)) delta(B),                   (4)
```

where every block is standardized in its inherited vertex order.

To prove this, first delete an articulation vertex `v`.  Distinct components
of `G-v` cannot have interlacing supports.  Otherwise paths inside two such
components joining alternating vertices contain crossing edges; the terrain
implication forces an edge joining the two components.  Thus the branches at
every articulation occur in noninterlacing, possibly nested, sectors.

Now remove a leaf block from the block tree.  In the outer-to-inner
transposition word, the factors from its sector form either a consecutive
word or a word nested inside one factor interval of the remaining graph.
Write the cycles of the partial permutations as cyclic words on the doubled
vertex labels.  Multiplying the leaf-block word splices its cyclic words at
the unique shared vertex pair.  It leaves one word attached to the old word
and contributes each of its other cycles as a new word.  Hence a one-point
gluing `G=G_1 vee G_2` along a noninterlacing terrain sector satisfies

```text
cyc(Pi(G))=cyc(Pi(G_1))+cyc(Pi(G_2))-1.             (5)
```

The same cyclic-word calculation applies in the nested case, with the leaf
word inserted instead of concatenated.  Since

```text
|E(G)|=|E(G_1)|+|E(G_2)|,
|V(G)|=|V(G_1)|+|V(G_2)|-1,
```

equation (5) gives additivity of `delta`.  Induction over the block tree
proves (4).  Equivalently, the split steps belonging to distinct terrain
blocks do not interact; the noninterlacing condition is essential here and
the assertion is false for arbitrary ordered graphs.

## 2. Why genus one has a theta core

Let `G` be the terrain preimage of a D-cycle of genus one.  If `n=|V(G)|`,
then Claim 31 gives

```text
|E(G)|=n+1,   cyc(Pi(G))=1,   delta(G)=1.            (6)
```

Every cyclic block has positive defect by Claim 31, because defect zero is
equivalent to being a forest.  Block additivity therefore says that `G` has
exactly one cyclic block `K`; all remaining blocks are bridges.  Bridges do
not change graph cycle rank, so (6) gives

```text
|E(K)|-|V(K)|+1=2.                                  (7)
```

The block `K` is two-connected.  In particular every vertex of `K` has
degree at least two within `K`, and (7) yields

```text
sum_(v in K)(deg_K(v)-2)=2.
```

Thus exactly two vertices have degree three and every other vertex has
degree two.  A two-connected graph with this degree sequence is a theta
graph.  This proves that the `2`-core of `G` is theta.  Conversely, a
one-cycle terrain theta graph has `n+1` edges and hence is a leafless
genus-one object.

This also explains why figure-eight and dumbbell bicyclic cores do not
occur.  They split into two cyclic blocks, so (4) gives defect at least two;
indeed their terrain instances have three Froese--Renken cycles.

## 3. The ordered theta-path classification

Fix a theta graph on `[n]={0,...,N}` with branch vertices `a<b`.  Orient its
three branch-to-branch paths from `a` to `b`, and put

```text
L=a,            M=b-a-1,            R=N-b.          (8)
```

The following elementary interval-run observation drives the classification.

### Interval-run lemma

In a terrain theta graph, the vertices from each of the three open intervals

```text
[0,a),   (a,b),   (b,N]
```

occur in monotone runs on the three theta paths.  If both exterior intervals
are nonempty, one path contains all exterior vertices, one contains all
middle vertices, and the third is the direct edge `{a,b}`.  The only extra
allocations occur when a branch is `0` or `N`.

For completeness, scan a path from `a` to `b` and consider the first place
where two vertices of one interval cease to form a monotone run.  The two
path edges at the first reversal interlace an edge entering or leaving that
interval.  The terrain rule forces their outer chord.  If neither endpoint
is a branch, this gives degree three to an internal theta vertex; if one is a
branch, the forced chord uses one of its three available path edges and
forces the remainder of the run monotonically.  Applying the same argument
to two paths that share vertices of one interval shows that the interval
cannot be split between them, except at `0` or `N`.  With both exterior
intervals present, their first and last transition edges similarly force
them onto one path and force the third path to be `{a,b}`.  At an order
boundary there is no edge on one side to perform this last forcing; the five
boundary templates below are exactly the surviving cases.  Reflection
handles the right boundary.

Here is the resulting explicit list.  A bracket denotes the path through
the displayed vertices, with an evident monotone range abbreviated by
ellipses.

### Interior branches

Suppose `0<a<b<N`.  There is no theta graph when `M=0`.  Otherwise the
paths are

```text
D =[a,b],
I+=[a,a+1,...,b],       or I-=[a,b-1,...,a+1,b],
E0=[a,a-1,...,0,N,N-1,...,b],
                         or
E1=[a,a-1,...,1,N,0,N-1,...,b].                     (9)
```

Thus there are two graphs when `M=1` and four when `M>=2`.

### One boundary branch

Suppose `a=0<b<N`; the other case is its reflection.  Put

```text
D =[0,b],
I+=[0,1,...,b],              I-=[0,b-1,...,1,b],
Q =[0,N,N-1,...,b],          Q'=[0,N-1,...,b],
S =[0,N,b],                  X =[0,N,1,...,b],
Q''=[0,N-2,...,b],           P =[0,N-1,b].          (10)
```

The five possible unordered path triples are

```text
(D,I+,Q),  (D,I-,Q),  (I+,Q',S),  (D,Q',X),  (Q'',P,X).  (11)
```

Degenerate or repeated paths are discarded.  Formula (11) consequently
gives

```text
M=0:                         2,
M=1:                         4,
M>=2 and R=1,2,or >=3:       2,4,or 5               (12)
```

graphs, respectively.

### Both boundary branches

For `(a,b)=(0,N)`, the two one-cycle triples are

```text
[0,N], [0,N-1,1,N], [0,2,3,...,N-2,N],
[0,N], [0,N-1,1,N], [0,N-2,N-3,...,2,N].           (13)
```

Equations (9)--(13) give every one-cycle template in the branch table.

The interval-run proof also leaves three-cycle templates only at the outer
boundary.  For branch pair `(0,N-1)`, take the direct path `[0,N-1]` and,
for a cut `s`, the two complementary paths

```text
[0,s,s+1,...,N-1],       [0,N,1,...,s-1,N-1],
```

or reverse the internal monotone run of the first path when it has at least
two vertices.  This gives

```text
(N-3)+(N-4)=2n-9                                      (14)
```

templates.  Reflection gives the same number for `(1,N)`.  For `(0,N)`,
split `[1,N-1]` into two nonempty consecutive intervals and orient each
interval independently, identifying the two orientations of a singleton.
The number is

```text
2+4(N-4)+2=4n-16.                                  (15)
```

No other branch pair has a three-cycle template.

Finally, an outer-to-inner cut/join trace on the displayed paths has one
split and one healing join for (9)--(13), and two splits for (14)--(15).
Since a connected theta graph has cycle rank two, its Froese--Renken image
can have only one or three cycles; this distinguishes the two displayed
families without any remaining case.

## 4. Summing the branch table

For one-cycle templates with both exterior intervals nonempty, there are
`n-4` branch pairs with `M=1` and

```text
binom(n-2,2)-(n-3)-(n-4)={(n-4)(n-5)}/2
```

pairs with `M>=2`.  Their contribution is `2(n-4)^2`.

On one boundary side, (12) sums to `5n-18`; reflection doubles this, and
the pair `(0,N)` contributes two.  Therefore, for `n>=6`,

```text
u_n=2(n-4)^2+2(5n-18)+2=2n^2-6n-2.
```

Equations (14)--(15) give

```text
p_n=2(2n-9)+(4n-16)=8n-34.
```

The direct small cases are `(u_4,p_4)=(4,1)` and
`(u_5,p_5)=(17,6)`.  This proves (1)--(3).

## 5. The first decoration reduction

The maximum-neighbor decomposition of terrain trees extends verbatim to
every connected terrain graph.  If `p` is the largest neighbor of the left
endpoint, no edge joins a vertex strictly between the endpoint and `p` to a
vertex after `p`: it would cross the edge to `p` and force a larger neighbor.
Connectedness then makes the graph a one-point gluing of an outer-edge
connected prefix and a connected suffix.  Iteration gives a unique sequence
of outer-edge connected pieces.

Block additivity makes genus additive across this sequence.  Let

```text
A_1(x)=sum_(n>=1)[t]J_n(t)x^(n-1)
```

count genus-one D-cycle terrain graphs, let `B_1(x)` count those which contain
their outer edge and are one outer piece, and let

```text
T(x)=sum_(n>=1)C(2,n-1)x^(n-1)
```

count terrain trees.  A genus-one sequence has a unique genus-one outer
piece, with an arbitrary sequence of tree pieces on either side.  Since
`T=1/(1-B_0)` for the tree outer-piece series `B_0`, this gives the positive
factorization

```text
A_1(x)=T(x)^2 B_1(x).                               (16)
```

The remaining enumeration is therefore genuinely local to an outer theta
piece.  If its outer edge is a bridge, deleting it reduces recursively to
tree pieces and one smaller genus-one piece.  If it lies in the theta block,
deleting it creates a boundary-suppressed unicyclic state.  This is the one
new state required beyond the two tree states of Claim 28.

## 6. Exact certificate and novelty boundary

The deterministic verifier enumerates every simple theta graph through
`n=9` from its unordered path triple.  For every branch pair and every
`6<=n<=9`, it checks graph-by-graph equality between the complete terrain
set and the templates (9)--(15), as well as the Froese--Renken cycle count.
The complete rows are

```text
n                 4    5    6     7      8       9
all theta          6   70  720  7560  84000  997920
terrain theta      5   23   48    76    108     144
one cycle          4   17   34    54     78     106
three cycles       1    6   14    22     30      38.
```

The command and complete scope are recorded in
[`terrain_theta_cores_v1.md`](../../../results/type-a-pretorsion-combinatorics/terrain_theta_cores_v1.md).

The local catalog and targeted arXiv search found the Froese--Renken terrain
bijection and the Deb--Sokal D-cycle continued fractions, but no theta-core,
leafless-genus, or quadratic branch refinement.  This is a novelty screen,
not a definitive priority claim.

## Canonical implications

- Add block additivity of the cycle defect and the genus-one theta-core
  theorem.
- Record the quadratic leafless genus-one coefficient and its branch
  classification as the next finite Genocchi layer after terrain trees.
- Replace the genus-one core-classification opportunity by the sharper
  problem of enumerating terrain-tree decorations of the theta core.

Date: 2026-07-13 09:10 JST
Agent: codex
Type: proof

# Three-branch sigma cores: the hereditary A4 triangle and the peeling obstruction

## 0. Outcome

For a finite acyclic exact multiplicity-free marked translation quiver, there
is a canonical directed interaction multigraph on its branching meshes: follow
the partial sigma bijection on arrow copies and join consecutive incoming
occurrences of branching meshes.  Its directed edges cannot form a directed
cycle.  After forgetting parallel edges and labels, a connected three-branch
core is therefore either a path (with an acyclic orientation) or a transitive
triangle.

The triangle case is not an artificial marked-TQ possibility.  The AR quiver
of the equioriented hereditary algebra `kA4` has exactly three branching
meshes, and its sigma interaction graph is the transitive triangle

```text
B_5  --->  B_4  --->  B_9
  \___________________>
```

The first two edges are reciprocal, and the long edge is adjacent serial.
Thus neither full Q/S coverage, A5, nor the arrow-level CBHR exclusion forces
a graph-theoretic leaf.  In particular, a proof by removing a leaf branch is
already unavailable for hereditary `A4`.

There is a second obstruction even when the reduced simple graph is a path.
The proved reciprocal two-branch polynomial is

```text
z_L^T M z_R,

M=[-tr   r^2],                 r=1+t,
  [ r^2  -r ]
```

and

```text
det(M)=-r^2(1+t+t^2) != 0.
```

Consequently a reciprocal leaf normally leaves a two-dimensional boundary
state at the central branch; equality of the closed two-branch scalar does
not compose with a third interaction.  The unique one-sided A5 vector is a
useful exceptional row: it is killed to the pure `B` channel.  This is a
rank-one boundary reduction, not yet a scalar peel of the remaining core.

Finally, a genuinely bare three-fan adjacent ladder with `h>=2` rails running
through all three fans cannot satisfy A5.  The proof below is an aggregate
mesh recurrence and does not assume equal values on parallel rails.  Hence a
three-branch adjacent core satisfying A5 must contain wall breaks, unmatched
arms, or a further branch on a rail, exactly as happens in hereditary `A4`.

The correct next object is therefore a **central two-interface tensor**, with
the hereditary `A4` triangle as a mandatory control.  The existing scalar
one- and two-branch identities do not by themselves give an induction.

## 1. The sigma interaction multigraph

Let `Gamma` be finite, acyclic, exact, and multiplicity-free.  For an arrow
copy `e=(u->v)` with `v` nonprojective, exactness supplies the arrow

```text
sigma(e)=(tau(v)->u).                                    (1.1)
```

This is a partial bijection on arrow copies.  Its orbits are finite chains.
For a branching mesh `B` ending at `b`, let

```text
E(B)={x->b : x in pred(b)}                               (1.2)
```

be its set of incoming branch incidences.

Define the **sigma interaction multigraph** `G_sigma` as follows.  Its
vertices are the branching meshes.  For every `e in E(B_i)`, follow positive
sigma iterates.  If `sigma^m(e) in E(B_j)` is the first subsequent incoming
branch incidence, put a directed edge

```text
B_i -> B_j                                                (1.3)
```

decorated by the distance `m` and the two incident arms.  Different sigma
chains may give parallel edges.  This definition deliberately retains those
edges; passing to the reduced simple graph loses packet data.

The two shortest labels recover the local two-branch motifs.

* If `m=1`, write `e=x->b_i`.  Since
  `sigma(e)=tau(b_i)->x` is incoming at `B_j`, one has

  ```text
  b_j=x,                         tau(b_i) in pred(b_j).   (1.4)
  ```

  Thus the earlier endpoint `b_j` is an arm of `B_i`, while the later
  source `tau(b_i)` is an arm of `B_j`.  This is the reciprocal overlap.

* If `m=2`, then

  ```text
  sigma(e)=tau(b_i)->x,
  sigma^2(e)=tau(x)->tau(b_i).                            (1.5)
  ```

  Hence `b_j=tau(b_i)`: the endpoint of `B_j` is the source of `B_i`.
  This is one matched rail at an adjacent serial interface.  Several arms
  may give parallel distance-two edges at the same adjacent interface.

Longer distances record remote interaction along an ordinary sigma string.
The full-coverage opposite-wall cut may make such an edge algebraically
scalar, but it remains useful to retain it in the geometric multigraph.

### Proposition 1.1: `G_sigma` is a directed acyclic multigraph

Suppose `(1.3)` comes from

```text
e_0 in E(B_i),       e_k=sigma^k(e_0),
e_m in E(B_j).                                           (1.6)
```

Write `e_k=(u_k->v_k)`.  Equation `(1.1)` gives

```text
v_(k+1)=u_k.                                             (1.7)
```

Thus the arrows in reverse sigma order concatenate in the original quiver:

```text
e_m, e_(m-1), ..., e_0.                                  (1.8)
```

Since `e_m` ends at `b_j` and `e_0` ends at `b_i`, the subchain after the
first arrow in `(1.8)` is a nonempty directed path

```text
b_j -> ... -> b_i.                                       (1.9)
```

A directed cycle of interaction edges would therefore concatenate to a
directed cycle through the corresponding branch endpoints in `Gamma`,
contrary to acyclicity.  There are also no loops, by the same argument.

It follows tautologically that if there are exactly three branch vertices
and the **reduced underlying simple graph** is connected, then it is either
a path or `K_3`; in the latter case Proposition 1.1 forces the transitive
orientation.  This statement is not a classification of parallel edges,
sigma distances, wall decorations, or the associated local tensors.

## 2. Hereditary A4 is the irreducible triangular control

Take the equioriented path algebra `k(1->2->3->4)`, in the convention whose
indecomposable interval modules are `[i,j]`.  Label its ten AR vertices by

```text
0=[1,1],  1=[1,2],  2=[1,3],  3=[1,4],
4=[2,4],  5=[3,4],  6=[4,4],
7=[2,2],  8=[3,3],  9=[2,3].                             (2.1)
```

The arrows are

```text
0->1, 1->2, 2->3,
1->7, 7->9, 2->9,
9->4, 3->4,
9->8, 8->5, 4->5,
5->6,                                                     (2.2)
```

and translation is

```text
tau(4)=2, tau(5)=9, tau(6)=8,
tau(7)=0, tau(8)=7, tau(9)=1.                            (2.3)
```

These lists directly verify exact translation incidence.  The branching
meshes are exactly

```text
B_4:  tau(4)=2,       pred(4)={9,3},
B_5:  tau(5)=9,       pred(5)={8,4},
B_9:  tau(9)=1,       pred(9)={7,2}.                     (2.4)
```

For a completely explicit A5 certificate, use interval length:

```text
(f(0),...,f(9))=(1,2,3,4,3,2,1,1,1,2).                 (2.5)
```

Every nonprojective mesh equality follows from `(2.2)`--`(2.3)`.  At the
projective chain `0,1,2,3`, the incoming sums are respectively
`0,1,2,3`, strictly below `1,2,3,4`.  Dually, at the injective chain
`3,4,5,6`, the outgoing sums are `3,2,1,0`, strictly below `4,3,2,1`.
Thus `(2.5)` proves A5.  Since this is the actual AR quiver of a
representation-finite algebra, it has the full Q/S ladder coverage used in
the campaign.  It also satisfies the arrow-level CBHR restriction; the
triangle below is a triangle of **branch packets**, not a transitive triangle
of irreducible arrows.

Three sigma-chain fragments contain all interactions:

```text
(4->5)[B_5] --sigma--> (9->4)[B_4]
             --sigma--> (2->9)[B_9] --sigma--> (1->2),  (2.6)

(8->5)[B_5] --sigma--> (9->8)
             --sigma--> (7->9)[B_9],                    (2.7)

(3->4)[B_4] --sigma--> (2->3).                           (2.8)
```

Consequently the reduced interaction graph has edges

```text
B_5 -> B_4,                  reciprocal, distance 1;
B_4 -> B_9,                  reciprocal, distance 1;
B_5 -> B_9,                  adjacent,   distance 2.     (2.9)
```

It is the transitive `K_3`.  In particular it has no vertex of undirected
degree one.  A scratch QPA audit of all eight orientations of `A4` found the
same reduced edge-type multiset (two reciprocal, one adjacent), but the
self-contained equioriented certificate `(2.1)`--`(2.9)` is already enough
for the obstruction.

The example also pinpoints why isolated two-branch pruning cannot be used
inside a three-branch core.  For the reciprocal pair `(B_4,B_5)`, the
central string is

```text
2 -> 9 -> 4 -> 5.                                        (2.10)
```

The connector `9` is itself the endpoint of the third branching mesh
`B_9`.  Several steps in the isolated reciprocal A5 classification use the
hypothesis that a certain nonprojective exclusive arm would create a
**third** branching mesh, and therefore cannot occur.  Here that third mesh
is present and is precisely the remaining interaction.  Indeed `4` is
injective in `(2.1)`, a connector status excluded by the isolated-pair
classification.

Likewise, the adjacent pair `(B_9,B_5)` has two matched rails, but one rail
contains the third branch endpoint `4`.  The isolated exactly-two-branch
theorem rules out its bare `h=2` boundary; it says nothing after the third
branch is inserted on a rail.  Therefore importing either isolated-pair A5
classification into a three-branch packet is circular.

## 3. A bare all-through triple fan is A5-impossible

There is nevertheless a useful adjacent bound.  Consider three adjacent
fans with `h>=2` rails and no wall break, unmatched arm, or extra branch on
a rail.  For `1<=j<=h` the displayed paths are

```text
p_j -> a -> x_(1j) -> b_1 -> x_(2j) -> b_2
     -> x_(3j) -> b_3,                                  (3.1)
```

with translations

```text
tau(x_(1j))=p_j,       tau(b_1)=a,
tau(x_(2j))=x_(1j),   tau(b_2)=b_1,
tau(x_(3j))=x_(2j),   tau(b_3)=b_2.                      (3.2)
```

Assume that `a` is projective with exactly the displayed predecessors
`p_j`, and every `x_(3j)` is injective with only the displayed successor
`b_3`.  This is the minimally wall-ended all-through packet.  We prove that
no positive A5 function exists.  Importantly, the rail values are not
assumed equal.

Write

```text
A=f(a),       B_i=f(b_i),
X_i=sum_j f(x_(ij)),       P=sum_j f(p_j).                (3.3)
```

The singleton meshes and the three branch meshes give

```text
P+X_1=hA,                 X_1=A+B_1,
X_2=hB_1-X_1,            X_2=B_1+B_2,
X_3=hB_2-X_2,            X_3=B_2+B_3.                   (3.4)
```

The projective wall at `a` says `P<A`.  Using the first row of `(3.4)`,

```text
B_1>(h-2)A.                                              (3.5)
```

Eliminating `X_1,X_2,X_3` gives the aggregate recurrence

```text
B_2=(h-2)B_1-A,
B_3=(h-2)B_2-B_1.                                       (3.6)
```

For `h=2`, `(3.6)` gives `B_2=-A`; for `h=3`, it gives
`B_3=-A`.  Both contradict positivity.

Let `h>=4` and put `q=B_1/A`.  The injective wall at each `x_(3j)` says

```text
f(x_(3j))>B_3.
```

After summing and using `X_3=B_2+B_3`, this becomes

```text
B_2>(h-1)B_3.                                           (3.7)
```

Equations `(3.6)`--`(3.7)` yield

```text
0 < [B_2-(h-1)B_3]/A
  = h^2-3h+1-(h^3-5h^2+6h-1)q.                          (3.8)
```

Set

```text
D=h^3-5h^2+6h-1,          N=h^2-3h+1.                   (3.9)
```

For `h>=4`, `D>0`: indeed `D(4)=7` and
`D(h+1)-D(h)=(3h-1)(h-2)>0`.  Thus `(3.8)` gives `q<N/D`.  On the other
hand `(3.5)` gives `q>h-2`, while

```text
(h-2)D-N=(h-1){h(h-3)^2-1}>0.                           (3.10)
```

Thus `N/D<h-2`, a contradiction.  This proves the claimed A5
impossibility for every `h>=2`.

The hypotheses of this lemma matter.  It does not rule out mixed rail wall
types, unmatched stubs, reciprocal chords, or a branching vertex located on
a rail.  Hereditary `A4` uses exactly those escape mechanisms.

## 4. Why a path leaf does not yet peel

The reciprocal wall-completed theorem of
`2026-07-13-0847-codex-a5-reciprocal-full-boundary.md` writes the closed
two-branch polynomial as

```text
F_R(c,v;d,w)=z(c,v)^T M z(d,w),

z(c,v)=[B(c,v),S(c,v)]^T,
M=[-tr   r^2],
  [ r^2  -r ].                                           (4.1)
```

The symmetry of `M` proves reversal invariance after both interfaces are
closed.  It does not say that either side contributes a scalar factor.  In
fact

```text
det(M)=t r^2-r^4
      =-r^2(1+t+t^2),                                   (4.2)
```

so the transfer has rank two over `Q(t)`.  For example, the pure one-PI-arm
state satisfies

```text
M z(1,0)
 =(1+t+t^2)[r^2, t^2r]^T,                               (4.3)
```

whose two coordinates are both nonzero.  If the neighboring branch also
meets a third packet, contracting the leaf replaces its interface by the
row `z(1,0)^T M`; it does not multiply the unchanged remaining tensor by a
polynomial.  A central tensor with both left and right interface indices is
needed.

There is one promising rank-one boundary state.  The one-sided vector in
the isolated reciprocal A5 classification is

```text
z(0,1)=B(0,1)[1,r]^T,
B(0,1)=r(1+t^2).                                        (4.4)
```

Since

```text
M[1,r]^T=[r(1+t+t^2),0]^T,                              (4.5)
```

such a leaf contracts to the pure `B` channel.  This may support a future
one-sided leaf lemma, but two gaps must not be hidden:

1. the isolated A5 classification producing `(4.4)` assumes that the pair
   contains the only branching meshes; Section 2 gives an actual `A4`
   failure of that assumption;
2. even `(4.5)` selects a boundary channel of the remaining two-interface
   tensor.  It is not an equality for that tensor under reversal.

The adjacent `h=1` factorization has the same compositional limitation.  Its
closed formula factors into two wall-star polynomials because the two sets
of choices are disjoint after the entire two-branch packet is closed.  If a
third branch uses an arm or connector of the central fan, those choices are
no longer disjoint, as the `A4` rail containing vertex `4` demonstrates.

Normalized sigma endpoint completion does remain available after a local
tensor identity has been proved: promoted free wall coordinates may be
peeled and external singleton strings paired.  It does not turn a rank-two
internal interface into a scalar, and therefore cannot supply the missing
three-branch composition law.

## 5. Handoff: the smallest honest next calculation

The three-branch frontier now has two distinct minimal cores.

* **Path core.**  Keep the middle branch open on two sides and compute a
  two-interface tensor.  Test whether the one-sided reciprocal vector
  `(4.4)` or the adjacent one-through boundary gives an invariant rank-one
  slice.  Do not substitute the isolated-pair A5 classification until its
  proof has been redone allowing the third branch.

* **Transitive triangular core.**  Use `(2.1)`--`(2.9)` as the mandatory
  hereditary control.  Any proposed CBHR, leaf, or wall-cut reduction which
  deletes this core is false.  A local tensor identity should reproduce OP
  for this `A4` packet before being generalized.

The bare all-through contradiction of Section 3 prunes one large adjacent
family, so the first tensor census only needs mixed wall flags, unmatched
arms, and branch-on-rail/reciprocal decorations.  This is a finite and more
faithful next target than an unsupported induction on the number of
branching meshes.

## Proposed ledger changes

None without owner instruction.  If later recorded, Proposition 1.1, the
hereditary `A4` triangular certificate, the bare all-through A5
impossibility, and the rank-two peeling obstruction are `proved/agent`.
General three-branch OP and any scalar leaf theorem remain open.

Date: 2026-07-15T13:56:57+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-Morse-cancellation, Nakayama-anchor-relay, Schur-gradient-paths

# The multiplicity-aware branching operator is a cubical chain map

## Outcome

The local branching gate in row 70 has a universal chain-level solution.
For one projective boundary vertex `P`, the operator

```text
B_P(C)=sum_y m(y,P)[(hat_tau^-1(C)-{P}) union {y}]
```

is the degree-zero part of a canonical map of normalized Boolean-cube chain
complexes.  Here `y` runs through the indecomposable summands of `rad P`, with
their actual AR multiplicities.  A branch which collides with a varying cube
coordinate simply gives a degenerate cube and maps to zero.  Consequently:

1. every coordinate Morse contraction of the source current transports
   canonically through `B_P`;
2. every alternating gradient-path primitive transports through `B_P`;
3. different local greedy reductions give chain-homotopic branch corrections
   on the full cube, even when their literal unmatched vertex sets differ;
4. the reversed-lollipop chain map and all three global-coordinate
   contractions of the loop cube are instances of one formula, including the
   loop's multiplicity collisions.

Thus a single branching boundary creates no new cubical homology obstruction.
The arbitrary-greedy failure in the loop is a failure of literal residual
normal form, not a failure of coherent Schur/Morse reduction.

Anchor reservation is a genuine additional layer.  On an allowed cubical
subcomplex obtained after reserving anchors, an anchor-avoiding primitive
exists exactly when its zero-chain has augmentation zero on every connected
component.  Choice independence up to higher homotopy is then controlled by
the first homology of that allowed subcomplex.  This gives an exact new
universal gate: prove the relative component/H1 conditions and a coherent
allocation when several projective boundaries or anchors overlap.

This note does not prove terminal wall-charge reversal.  The branch map lands
in the ambient correction cube, whose intermediate masks need not themselves
be terminal packets, and no universal multi-anchor allocation or critical
Nakayama relay is constructed here.

## 1. Normalized cubical chains

Let `V` be a finite ordered coordinate set.  Write `Cub_k(V)` for the
normalized cellular `k`-chains of the Boolean cube `2^V` over `Z`.  An oriented
cell is written

```text
[S;x_1,...,x_k],
```

where `S subset V`, the directions `x_i` are distinct and disjoint from `S`,
and permuting the directions changes the cell by the sign of the permutation.
Its boundary is

```text
partial[S;x_1,...,x_k]
 =sum_j (-1)^(j-1)
    ([S union {x_j};x_1,...,hat{x_j},...,x_k]
     -[S;x_1,...,hat{x_j},...,x_k]).                 (1.1)
```

For a coordinate `y`, let

```text
u_y:2^V -> 2^V,             u_y(S)=S union {y}.       (1.2)
```

The induced normalized cubical chain map is

```text
(u_y)_#[S;x_1,...,x_k]
 = 0                                      if y is a direction,
 = [S union {y};x_1,...,x_k]              otherwise.  (1.3)
```

If `y in S`, the second line simply fixes the cell.

### Lemma 1.1

Formula (1.3) commutes with the boundary.

### Proof

If `y` is not a direction, adjoining it to every base in (1.1) visibly
commutes with the boundary.  Suppose `y=x_j` is a direction.  Every boundary
face in a different direction still has `y` as a direction and maps to zero.
The two faces in the `y` direction both map to the same cell with `y` in its
base, and occur with opposite signs.  Their images cancel.  Thus both
`partial (u_y)_#` and `(u_y)_# partial` vanish on this cell.  QED

A coordinate bijection `sigma:V->W` induces the usual cubical chain
isomorphism, carrying the ordered direction list along `sigma`.  If `P` is
fixed to one, the face-deletion map

```text
d_P:[S;x_1,...,x_k] |-> [S-{P};x_1,...,x_k]           (1.4)
```

is a chain isomorphism from the upper `P` face to `Cub_*(V-{P})`.

## 2. The actual branching operator in every degree

Let `B` be a representation-finite algebra and retain the right-module
conventions of row 70.  Complete AR translation by the genuine Nakayama
bijection:

```text
hat_tau=tau union nu.
```

Fix an indecomposable projective `P`.  Write the actual minimal
right-almost-split boundary row as

```text
rad P = direct_sum_y y^[m(y,P)].                        (2.1)
```

Equivalently, `m(y,P)` is the multiplicity of the irreducible arrow `y->P`.
The reverse source packets for this boundary lie in the upper `nu(P)` face.
After applying `hat_tau^-1`, they lie in the upper `P` face.

### Theorem 2.1 (cubical branching-chain theorem)

The maps

```text
mathbb B_P
 =sum_y m(y,P) (u_y)_# d_P (hat_tau^-1)_#             (2.2)
```

define a chain map from the reverse upper `nu(P)` face to the ambient
Boolean-cube chain complex on the original coordinates.  On vertices,
`mathbb B_P` is exactly the multiplicity-aware operator `B_P` above.

### Proof

The coordinate permutation `(hat_tau^-1)_#`, the upper-face deletion `d_P`,
and every normalized upper-face map `(u_y)_#` are chain maps.  Their composite
is a chain map, and an integral linear combination of chain maps is a chain
map.  On a vertex `[C]`, no normalization is involved, so (2.2) gives

```text
sum_y m(y,P)[(hat_tau^-1(C)-{P}) union {y}],
```

as required.  QED

This proof uses the actual AR multiplicities but no unvalued or binary
assumption.  It also explains why set-union collisions must be aggregated
before matching: they are ordinary additions of the images of cubical maps.

### Corollary 2.2 (transported coordinate contraction)

Let `e` be an oriented source edge in coordinate `x`, contained in the upper
`nu(P)` face.  Put

```text
q=hat_tau^-1(x).
```

Then `q != P`, and

```text
mathbb B_P(e)
 =sum_(y != q)m(y,P)
    [((hat_tau^-1(base)-{P}) union {y});q].             (2.3)
```

The `y=q` summand collapses the `q` direction and is zero in normalized
chains.  In particular,

```text
partial mathbb B_P(e)=mathbb B_P partial(e).            (2.4)
```

No hypothesis that `q` avoid the radical branches is needed.

### Proof

The source edge cannot vary in its fixed coordinate `nu(P)`, so `q != P`.
After inverse total translation and deletion of `P`, its direction is `q`.
Formula (1.3) kills precisely the `y=q` summand and preserves the direction
for every other `y`.  Theorem 2.1 gives (2.4).  QED

The same statement holds for every higher cube: a radical branch lying among
its directions degenerates that summand, while all other branches preserve
the cube with its transported directions.

## 3. Morse and Schur consequences

### Theorem 3.1 (single-boundary Morse transport)

Let `z` be a source zero-chain and suppose a same-shore Morse or gradient-path
reduction has the chain identity

```text
z=z_crit+partial h.                                     (3.1)
```

Then

```text
mathbb B_P(z)
 =mathbb B_P(z_crit)+partial mathbb B_P(h).             (3.2)
```

Thus the whole noncritical source current remains noncritical after applying
the branching correction.  If two primitives `h,h'` give the same reduction,
their transported corrections differ by a cycle.  On the full Boolean cube
that cycle bounds a two-chain, so the two branch corrections are chain
homotopic.

### Proof

Equation (3.2) is Theorem 2.1 applied to (3.1).  If `h,h'` have the same
boundary, then `h-h'` is a one-cycle.  The full Boolean cube is contractible,
so `h-h'=partial k` for a two-chain `k`.  Applying `mathbb B_P` gives

```text
mathbb B_P(h)-mathbb B_P(h')=partial mathbb B_P(k).
```

QED

This is the chain-level confluence which literal greedy matching lacks.  If a
collection of unit vertex-edge pairs is eliminated in another order, ordinary
Gaussian cancellation produces a Schur-complement differential given by
alternating gradient paths.  Unit elimination is a chain homotopy
equivalence, so (3.2) survives every such elimination.  A nonempty unmatched
vertex set is therefore not a critical homology class unless it survives the
induced gradient-path differential.

The eight incomplete loop matchings in the row-70 artifact illustrate this
point: each literal antipodal residual pair acquires a unit length-three
gradient-path differential.  Theorem 3.1 shows why retaining that differential,
rather than demanding one canonical greedy residual set, is the stable rule.

## 4. The two exact controls are forced by the theorem

### Reversed lollipop

The reserved reverse source edge is

```text
123(-) -> 107(+),
```

which varies in coordinate `x=4`.  Since `hat_tau^-1(4)=2`, its transported
direction is `q=2`.  For the original projective `P=1`,

```text
rad P=0 direct-sum 5.
```

Neither branch equals `q`, so (2.3) gives exactly the two edges

```text
124(-)->120(+),       125(-)->121(+),                   (4.1)
```

recorded in the permanent artifact.  The augmented lollipop chain-map
identity is therefore an instance of Theorem 2.1, not a control-specific
coincidence.

### Loop with two exits

The eight reverse source packets form a cube in coordinates `{4,5,6}`.
Inverse total translation sends these directions to

```text
4->1,       5->2,       6->10.                          (4.2)
```

For `P=0`, the actual boundary is

```text
rad P=1 direct-sum 2 direct-sum 6.                      (4.3)
```

Thus source contraction in coordinate `4` transports to coordinate `1`; the
branch `y=1` degenerates, while the other two branches transport the edge.
Likewise coordinate `5` transports to coordinate `2` with the `y=2` summand
degenerate.  Coordinate `6` transports to coordinate `10`, and no branch
degenerates.  After the already-required incidence aggregation these are
exactly the three complete global-coordinate matchings `{1,2,10}` in the
artifact.

Hence the loop's collisions do not obstruct coordinate transport.  They are
the normalized-degeneracy terms predicted by (1.3).  The `9/8` split among
literal maximal greedy matchings remains a valid no-go for unique unmatched
sets, but it is not a no-go for a coherent chain reduction.

## 5. Exact anchor-relative obstruction

Anchor priority forbids using some vertices and cells in the complementary
contraction.  Let `K` be the allowed cubical subcomplex after this reservation
and let `w` be a zero-chain in `K`.

### Proposition 5.1 (relative zero-chain criterion)

The chain `w` is the boundary of an anchor-avoiding one-chain in `K` if and
only if the sum of its coefficients is zero on every connected component of
the one-skeleton of `K`.

### Proof

A graph boundary has coefficient sum zero on each connected component, which
proves necessity.  Conversely, choose a rooted spanning tree in every
component.  Send the total coefficient of each rooted subtree along its edge
toward the root.  The resulting integral edge-chain has boundary `w`; the
root coefficient is correct because the total component sum is zero.  QED

The construction becomes canonical after fixing the global coordinate order,
using the lexicographically first spanning forest.  If two anchor-avoiding
primitives exist, their difference is a one-cycle in `K`; they are homotopic
through allowed two-cells exactly when that class vanishes in `H_1(K)`.
Therefore the precise anchor-compatible gates are

```text
relative H_0: componentwise augmentation zero,
relative H_1: path-choice/critical-pair confluence.       (5.1)
```

The smallest abstract `H_0` obstruction is a square with two opposite anchor
vertices reserved.  The two remaining vertices are isolated, so the current
`[10]-[01]` has total augmentation zero but no anchor-avoiding primitive.
This is only a Boolean mechanism witness; no AR or algebra realization is
claimed.

For the reversed lollipop, the existing certificate proves the required
component balance more strongly: after reserving the handed interval, the
full complement has two maximal matchings and both are complete.  For the loop
there is no reserved residue and the full cube is contractible.  Neither
control tests a nontrivial relative `H_0` or `H_1` obstruction.

## 6. What remains universal

Theorem 2.1 closes the single-projective **formal branching-confluence** gate.
It does not close O10.  Four independent requirements remain.

1. The ambient cube contains nonterminal intermediate masks.  A terminal
   reversal proof must construct an augmented complex in which these formal
   correction chains have the claimed terminal boundary; terminality cannot
   simply be transported along every cube edge.
2. Reserved Nakayama anchors and their handed relays must form compatible
   source/target subcomplexes.  The relative component and `H_1` conditions in
   (5.1) are not proved for actual AR quivers.
3. A packet can meet several projective boundary faces.  The local operators
   `mathbb B_P` are individually chain maps, but no canonical owner/allocation
   or inclusion-exclusion rule prevents multiple counting on overlapping
   domains.
4. The critical anchor map itself remains representation-theoretic.  The
   cubical theorem transports a supplied source homotopy; it does not create
   the Nakayama/second-step relay or prove reversal of the remaining critical
   charge.

Thus the next discriminator should not enumerate further greedy matchings.
It should test the first actual multi-anchor packet for the relative `H_0/H_1`
conditions and for coherent ownership of the overlapping `mathbb B_P` terms.

## Status

- `proved/agent`: Theorem 2.1, Corollary 2.2, Theorem 3.1, and Proposition 5.1.
- derived from the existing exact artifact: the lollipop and loop
  global-coordinate contractions are the displayed specializations of the
  cubical theorem.
- abstract obstruction only: the opposite-anchor square; no realizability
  claim.
- `open`: actual multi-anchor relative balance/confluence, ownership of
  overlapping boundary operators, a terminal augmented complex, critical
  Nakayama transport, cyclic terminal wall-charge reversal, weak OP, and OP.

## Proposed ledger changes

1. Extend row 70 by the cubical branching-chain theorem: `B_P` is a chain map
   in every degree, with radical-coordinate collisions represented by
   normalized degenerate cubes.
2. Reclassify the loop's `9/8` greedy split narrowly: it refutes unique literal
   residual normal forms, while single-boundary Schur/Morse confluence up to
   chain homotopy is now proved.
3. Sharpen O10 from local branch matching to construction of the terminal
   augmented complex, actual multi-anchor relative `H_0/H_1`, and coherent
   ownership/allocation on overlaps.
4. Add an adversarial warning that a zero total branch current need not admit
   an anchor-avoiding primitive; componentwise augmentation after anchor
   removal is necessary and sufficient, and path-choice confluence is a
   relative `H_1` question.

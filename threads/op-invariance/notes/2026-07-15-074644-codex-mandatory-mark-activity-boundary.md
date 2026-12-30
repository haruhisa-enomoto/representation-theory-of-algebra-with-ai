Date: 2026-07-15T07:46:44+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: marked-ideal-factors, auslander-coordinates, nakayama-characteristics

# Mandatory-mark activity cells: a component theorem and exact obstructions

## Outcome

The canonical mandatory packet from
`2026-07-15-070746-codex-cumulative-mandatory-wall-mobius-theorem.md`, read
through its independent audit
`2026-07-15-072136-codex-cumulative-mandatory-wall-independent-audit.md`, does
support an exact activity-cell construction, but not a greedoid,
antimatroid, delta-matroid, or universal Boolean interval partition.

For a plus- or minus-admissible killed packet `B`, put

```text
I_B^+ = [B minus sigma_B^+, B],
I_B^- = [B minus sigma_B^-, B].                         (0.1)
```

There are three logically distinct statements.

1. The two interval families are disjoint partitions of a common domain.
2. If `I_B^+` meets `I_C^-`, then `|B|=|C|`.
3. The plus/minus cells can be matched while preserving both ambient rank and
   mark size.

The first statement is false already for the six-object cyclic Nakayama
algebra.  The second survives every exact stored control with `n<=13`.
When the first two statements do hold, the third follows from an elementary
componentwise binomial-inversion theorem proved below; the matching need not
use literal intersection edges.  Indeed an edgewise mark-preserving matching
fails already on hereditary `A2`.

The common admissible locus itself and its complement fail the standard
greedoid and delta-matroid axioms on the inward hereditary `A3` fork.  Hence
the existing activity literature for those exact axioms is not applicable;
no analogy-based literature claim is made.

The permanent package is

```text
experiments/op-invariance/cumulative_marked_activity_probe.py
data/op-invariance/cumulative_marked_activity_probe.json
results/op-invariance/cumulative_marked_activity_probe.md
```

with exact command

```text
uv run python experiments/op-invariance/cumulative_marked_activity_probe.py
```

All indices below are the zero-based indecomposable indices of the stored
exact AR meshes.

## 1. Componentwise triangular-inversion theorem

Let `E` be a finite ground set.  Suppose two families of Boolean intervals

```text
I_a^+ = [L_a^+, U_a^+],       I_b^- = [L_b^-, U_b^-]
```

are each disjoint partitions of the same domain `D subset 2^E`.  Form the
bipartite intersection graph: a plus cell is adjacent to a minus cell exactly
when their intervals meet.  Assume every edge is **rank-pure**:

```text
I_a^+ intersects I_b^-  implies  |U_a^+|=|U_b^-|.       (1.1)
```

### Theorem 1.1

In every connected component `K`, the multisets

```text
{|U_a^+ minus L_a^+| : a in K}
and
{|U_b^- minus L_b^-| : b in K}
```

are equal.  Consequently the two shores admit a componentwise bijection
preserving both top rank and interval dimension.

### Proof

By (1.1), all interval tops in `K` have one common rank `r`.  Because the two
families are partitions, the union `D_K` of the plus cells in `K` equals the
union of the minus cells in `K`: every member of one union lies in a unique
opposite-side cell, and that intersection is an edge in the same component.

For one shore, let `a_s` be the number of its cells of dimension `s`.  Let
`N_d` count the members of `D_K` having cardinality `r-d`.  A dimension-`s`
cell with top rank `r` has exactly `binomial(s,d)` members of rank `r-d`.
Therefore

```text
N_d = sum_(s>=d) a_s binomial(s,d).                      (1.2)
```

The matrix `binomial(s,d)` is unitriangular, so the rank numbers `N_d`
determine every `a_s`.  Both shores have the same `D_K`, hence the same
`N_d`, and thus the same dimension multiset.  Pair cells of equal dimension
inside `K`.  Their top ranks are already equal to `r`.  QED.

Applied to (0.1), the interval dimension is exactly `|sigma_B^+|` or
`|sigma_B^-|`.  Thus common-domain disjointness plus rank-pure intersection
would prove the stronger bivariate identity

```text
M_Q(A;q,t)=M_S(A;q,t)                                      (1.3)
```

component by component.  This is a genuinely different context for the
OP-equivalent target: it replaces a global coefficient comparison by a local
rank-purity theorem for intersections of canonical cells.  It does not solve
OP because the partition hypothesis fails in realizable examples.

## 2. Minimal exact obstruction to an interval partition

Take the cyclic Nakayama algebra

```text
1 -a-> 2 -b-> 1,              aba=bab=0.                  (2.1)
```

It has six indecomposables.  Its exact stored AR mesh has projective-injective
vertices `{0,1}`, translation pairs `2<->3` and `4<->5`, middles

```text
2 <- 4 <- 3,0,       3 <- 5 <- 1,2
```

in the repository's target-indexed mesh convention, and radical-projective
arrows `5->0`, `4->1`.

The plus family contains the two admissible cells

```text
B_4={0,1,2,3,4},     sigma_(B_4)^+={4},
B_5={0,1,2,3,5},     sigma_(B_5)^+={5}.                    (2.2)
```

Both have the same lower endpoint `{0,1,2,3}`, so

```text
I_(B_4)^+ intersects I_(B_5)^+ = {{0,1,2,3}}.             (2.3)
```

The same two cells occur on the minus side.  Exhaustively, each side has 42
admissible packets, 68 interval incidences on a 63-element union, five
distinct overlap members, and one uncovered Boolean-cube member `{0,1}`.
Thus neither side is a partition, even though their unions agree.

Importantly, the aggregate marked-polynomial identity still holds:

```text
rank 0: 1
rank 1: 2
rank 2: 3 + 4t
rank 3: 4 + 8t
rank 4: 3 + 10t
rank 5: 2 + 4t
rank 6: 1.                                                (2.4)
```

Hence interval overlap is an obstruction to this particular activity proof,
not a counterexample to the marked equality or OP.  The 11-object
`loop_two_exits` control gives a second obstruction, with 24 overlap members
on each side.

## 3. Exact greedoid, antimatroid, and delta-matroid obstructions

On the inward hereditary `A3` fork, the common admissible packet locus
contains

```text
Y={0,2,4}                                                   (3.1)
```

but contains none of its one-element deletions.  It is therefore not
accessible, hence neither a greedoid nor an antimatroid.  The augmentation
axiom also fails directly with larger set `Y` and smaller set `empty`: the
only admissible singleton extensions of `empty` are `{1}`, `{3}`, and `{5}`,
all disjoint from `Y`.

For the standard delta-matroid symmetric-exchange axiom, take

```text
X=empty,       Y={0,2,4},       u=0.                         (3.2)
```

Allowing the partner `v` to equal `u`, the only candidates are

```text
{0},        {0,2},        {0,4};                            (3.3)
```

none is admissible.  Thus the locus is not a delta-matroid.

Taking complements does not repair the route.  For example, greedoid
augmentation fails for larger `{1,2,4}` and smaller `{1,3}`: the addable
elements from the smaller state are `{0,5}`, disjoint from the larger-set
difference.  Symmetric exchange fails for

```text
X={0,1},       Y={0,4,5},       u=5,                         (3.4)
```

because the candidates `{0,5}`, `{0,1,4,5}`, and `{0,1,5}` are all absent.

These are exact axiom failures, not failures of a proposed representation
theorem.  They close the direct greedoid/antimatroid/delta-matroid activity
interpretation of the common admissible locus.

## 4. A2 Hall deficit for literal intersection matching

For the hand mesh

```text
0 -> 1 -> 2,       tau(2)=0,                                (4.1)
```

the sole nontrivial plus cell is

```text
I_{01}^+=[{1},{0,1}],      sigma_{01}^+={0},                (4.2)
```

while the sole nontrivial minus cell is

```text
I_{12}^-=[{1},{1,2}],      sigma_{12}^-={2}.                (4.3)
```

All other cells are singletons.  In bidegree `(top rank,mark size)=(2,0)`,
the plus vertices are the singleton cells with tops `{0,2}` and `{1,2}`;
the minus vertices have tops `{0,1}` and `{0,2}`.  Only the two `{0,2}` cells
intersect.  Hence that bidegree has a `2`-by-`2` bipartite graph of maximum
matching size `1`, and the whole direct mark-preserving intersection graph
has maximum matching size `6<7`.

The nontrivial full intersection component is nevertheless an alternating
path with mark-size multiset `{0,1}` on both shores.  Theorem 1.1 explains
why a componentwise matching exists although an edgewise one does not.

## 5. Exact computational scope

The permanent verifier reconstructed every killed packet on the hand `A2`
mesh and every stored exact AR mesh with at most 13 indecomposables:

```text
A2, A3_fork, A3_line, A3_rad2, A4_line, A4_mixed,
D4_star, comm_square, crossing, kx4, kx5,
lollipop_dual, loop_two_exits, nak2c3.                       (5.1)
```

On all fourteen controls:

1. plus/minus admissible loci agree packetwise;
2. plus/minus interval unions are the same domain;
3. every plus/minus cell intersection is rank-pure;
4. every full intersection component has equal mark-size histograms on its
   two shores;
5. the aggregate marked polynomials agree.

The original five `n<=13` controls from the marked-Mobius verifier—`A2`,
`A3_fork`, `D4_star`, `lollipop_dual`, and `crossing`—do have disjoint
interval families.  Among the expanded exact controls, `nak2c3` and
`loop_two_exits` supply the overlap obstruction.  The full table, every
exchange witness, all matching sizes, and the exact Nakayama presentation are
recorded in the JSON.

## 6. Route assessment

The naive activity routes are now sharply separated.

- **Closed:** a universal greedoid, antimatroid, or delta-matroid structure on
  the admissible locus or its complement.
- **Closed:** a universal disjoint activity partition by the literal cells
  (0.1).
- **Closed:** a mark-preserving matching required to follow single
  plus/minus cell intersections.
- **Still live:** the rank-purity of the full intersection graph and its
  componentwise mark balance.  These survive every exact tested control,
  including the overlap cases.  Any universal theorem must treat overlaps by
  multiplicity, a signed Cech/incidence complex, or another replacement for a
  disjoint partition.

Theorem 1.1 is not OP progress by itself: after the Nakayama obstruction, its
universal common-partition hypothesis is false.  Its value is diagnostic: it
identifies rank purity as the exact positive mechanism and isolates overlap
resolution, rather than generic exchange axioms, as the missing categorical
input.

Correctness status:

- Theorem 1.1: `proved/agent`.
- Fourteen-control reconstruction and all displayed witnesses/counts:
  `verified-computationally` in the exact unvalued scopes of (5.1).
- Universal rank purity and component mark balance: open.
- Graded OP and weak OP: open.

## Proposed ledger changes

- Add the proved conditional component theorem: two common-domain disjoint
  Boolean interval decompositions with rank-pure cross-intersections have
  equal interval-dimension multisets componentwise, by the triangular system
  (1.2), hence admit a componentwise rank/mark matching.
- Record the certified cyclic-Nakayama obstruction (2.2)--(2.3): canonical
  mandatory-mark cells need not be disjoint, even though `M_Q=M_S` still
  holds on that control.
- Record the exact inward-`A3` failures of greedoid accessibility/augmentation
  and delta symmetric exchange for both the admissible locus and its
  complement.
- Record the hereditary-`A2` Hall deficit: literal intersection edges cannot
  support a mark-preserving matching, although componentwise mark balance
  survives.
- Keep rank-pure intersection components as a live reformulation only with an
  explicit overlap-resolution mechanism; do not call the cells a greedoid or
  activity partition in general.

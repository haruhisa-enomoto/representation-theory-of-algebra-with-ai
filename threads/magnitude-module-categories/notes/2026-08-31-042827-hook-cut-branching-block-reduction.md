# Hook-cut branching-block reduction

Date: 2026-08-31T04:28:27+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note refines Claim 67's arrow-orbit subset curvature.  It defines
canonical hook-cut branching blocks and proves the exact curvature formula
for a union of those blocks.  This reduction is `proved/agent`.

The positivity of an arbitrary branching block and the reduction of a
minimal nonpositive orbit family to a union of blocks remain open.  The
positivity and boundary patterns reported for the established 748-state QPA
corpus are `verified-computationally` only in that finite scope.

## 1. Mixed two-mesh hooks

At a two-arm mesh Claim 30 gives `p=q`.  In the mixed case `p=q=1`,
Claim 62's cross-polarity exclusion forces the index sets to be complementary.
Thus one middle-summand arm has

```text
upper monic, lower epic,                              (high arm)
```

and the other has

```text
upper epic, lower monic.                              (low arm)
```

The terminology is justified by composition length.  If the middle modules
are `B_h,B_l` and the almost-split endpoints are `tau X,X`, then

```text
length(B_h)>length(tau X),length(X)>length(B_l).
```

For a selected orbit family, choosing only the high arm has local curvature
zero, while choosing only the low arm has curvature two.  Choosing both or
neither has curvature zero.

## 2. Hook-cut branching blocks

Start with the arrow-translation orbits as vertices and impose the following
equivalences:

- identify all orbits incident with one three-arm mesh;
- at a two-arm mesh which is not mixed, identify its two incident orbits.

Take the transitive closure.  Its classes are the **hook-cut branching
blocks**.  A mixed two-mesh whose two arms lie in distinct blocks gives a
directed edge

```text
high block -> low block.
```

Edges are counted with mesh multiplicity.  Mixed meshes whose two arms
already belong to one arrow orbit or one block are internal and give no
edge.

For a block `C`, put

```text
w(C)=sum_(three-mesh X incident with C)(q_X-p_X-1).     (1)
```

Every three-mesh belongs to exactly one block by construction.

## 3. Exact curvature of a block union

Let `U` be a union of hook-cut branching blocks and select all arrow orbits
in those blocks.  Then every three-mesh and every nonmixed two-mesh is either
fully selected or not met.  A one-mesh is either fully selected or not met
and contributes zero.  At a mixed two-mesh, the four possibilities have
curvatures

```text
neither  0,       both  0,       high only  0,       low only  2.
```

Consequently Claim 67's subset curvature becomes

```text
delta(U)=sum_(C in U) w(C)+2 e_in(U),                  (2)
```

where `e_in(U)` counts, with multiplicity, the directed mixed-hook edges
whose high block lies outside `U` and low block lies inside `U`.

In particular, if every branching block containing a three-mesh has
positive weight, then every block union containing a three-mesh has strictly
positive curvature.  The direction graph need not be a forest and no
acyclicity is required for this implication.

Formula `(2)` does not handle a general orbit family.  Such a family may cut
a three-mesh or a nonmixed two-mesh.  The separate **boundary-reduction
lemma** still needed is:

> If an orbit family fully occupies a three-mesh and has nonpositive
> curvature, then there is such a family which is a union of hook-cut
> branching blocks.

Together with universal block positivity, this lemma would prove Claim 67's
strong strict target and hence the terminal inequality and terminal equality
criterion.

## 4. Exact finite diagnostics

The durable verifier

```text
experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py
```

constructs these blocks in all 748 established terminal states.  It finds
622 blocks containing three-meshes, with weight profile

```text
weight       1   2   3   4    5   6   10   21
blocks      32  65  64  78  186   1   68  128
```

and length profile

```text
three-meshes  2   3   4    5    6   7   8   14
blocks       30  53  80  128  135   2  66  128.
```

There is no nonpositive block.  The quotient has 66 distinct directed
block-pairs represented by 200 mixed two-mesh occurrences.

The actual mesh partition agrees exactly, in every one of the 748 states,
with Claim 45's maximal consecutive three-mesh tau blocks.  The comparison
uses only actual mesh targets; a projective vertex with three incoming arrows
is not a three-mesh.  This corrects an intermediate diagnostic which had
mistakenly counted such projective vertices and reported 83 false
mismatches.

The finite identification is not a universal proof.  A hook-cut block could
in principle pass through a chain of nonmixed two-meshes and join two
separated three-mesh tau runs.  Excluding exactly such a second fork is the
open no-second-fork problem of Claim 61.  Until that is proved, block
positivity and tau-block positivity remain distinct universal targets even
though their exact-corpus objects coincide.

The forced maximum closures of Claim 67 further support the boundary lemma:
all 719 partial boundary occurrences in their 182 proper cases are high-only
cuts at mixed two-meshes.  The computation does not prove that every minimal
nonpositive family has this form.

Machine output:
`data/magnitude-module-categories/arrow-orbit-mesh-hall.json`.
Human-readable computation record:
[`results/magnitude-module-categories/arrow-orbit-mesh-hall.md`](../../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md).

## Canonical implications

- Split the universal strict Hall target into boundary reduction and positive
  hook-cut branching-block weight.
- Count mixed-hook edges with mesh multiplicity in `(2)`.
- The two block partitions coincide in the exact corpus, but a universal
  identification still requires the no-second-fork lemma; do not infer it
  from the census.
- Use Liu--Brenner propagation first on one branching block and on the
  forbidden partial boundaries, rather than on an arbitrary Hall tree.

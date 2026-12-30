Date: 2026-08-24T21:48:49+09:00
Agent: codex
Type: theory and correction

# The reduced target is a signed dependency matrix

## Correction to the one-sided port application

Fix a maximal residue ray `mu:x -> y` and an elementary correction which
replaces an arrow `alpha:u -> v` by a lower parallel term `delta:u -> v`.
Every incidence at this correction column has the form

```text
mu = L delta R,        L:x -> u,        R:v -> y.             (1)
```

Consequently all left labels incident with this column belong to the one Hom
set `P(x,u)`, and all right labels belong to `P(v,y)`.  Both sets are linearly
ordered by factorization.  Thus a correction column of degree at least two is
necessarily nested or folded on each side.  In particular, the antichain
hypothesis of the one-sided port-cycle lemma is never satisfied at such a
column.

The one-sided lemma remains correct as an abstract statement, but it does not
settle the long-cycle part of the fixed-residue correction problem.  The
passage from the nested flags in (1) to a reduced incidence system is the
substantive missing step, not a preliminary cleanup.

Evidence status: **proved/agent**.

## Signed-incidence Smith lemma

Let `Sigma` be a finite signed multigraph.  Its integral incidence matrix
`B_Sigma` has one row for each vertex and one column of one of the following
forms for each edge:

- a signed link joining distinct vertices `u,v`, with entries `1` at `u` and
  `-epsilon` at `v`, where `epsilon` is `+1` or `-1`;
- a half-edge at `u`, with its only entry equal to `1`;
- a negative loop at `u`, with its only entry equal to `2`.

Signs of rows and columns are immaterial.  A link-only component is *balanced*
if switching signs at vertices changes all its columns to ordinary differences
`e_u-e_v`; equivalently, the product of the edge signs around every cycle is
positive.

### Lemma

For each connected component `T` of `Sigma`, the cokernel of its incidence
matrix is

```text
Z                 if T is link-only and balanced;
Z/2               if T has no half-edge and is unbalanced;
0                 if T has a half-edge.
```

Here a negative loop makes a component unbalanced.  Therefore every torsion
in `coker B_Sigma` has exponent two.  Over any field of characteristic
different from two, `B_Sigma` is surjective precisely when no component is
link-only and balanced.

### Proof

The cokernel has a generator `z_u` for every vertex.  A link imposes the
relation

```text
z_u = epsilon z_v.                                          (2)
```

In a connected component, a spanning tree uses (2) to express every generator
as `+z` or `-z` for one chosen generator `z`.  If all cycle products are
positive, every remaining link relation is redundant, so the quotient is
`Z`.  If some cycle product is negative, a remaining relation is `z=-z`, and
all other relations reduce to it; the quotient is `Z/2`.  A negative loop is
already the relation `2z=0`.  Finally, a half-edge gives `z=0` and hence kills
the whole connected component.  This proves all assertions.

Evidence status: **proved/agent**.

## Why this is the correct normal form

The forest-matrix lemma supplies unit pivots on an acyclic support.  For the
standardness campaign, however, demanding an acyclic support asks for too
much: a signed cycle need not be eliminated if it is unbalanced, because its
only integral obstruction is two-torsion and hence disappears when `2` is
invertible.

The proposed dictionary matches the known local correction blocks exactly.

- A unit-pivot tree edge is an ordinary signed link.
- A scalar normalization or boundary correction is an anchoring half-edge.
- The Riedtmann penny block has Smith form `diag(1,2)` and contracts to a
  negative loop.
- An order-`q` bicycle has Smith form `diag(1,q)`.  For `q >= 3` it is not a
  signed-graph incidence: it is a degree-`q` folded loop.  The higher-bicycle
  exclusion already proves that such a local residue is representation-
  infinite.

Thus the desired characteristic-free combinatorial statement is not
unimodularity.  It is that, after unit contractions, every representation-
finite correction block is signed-graphic, with balanced unanchored components
removed by the scalar normalization complex.  The characteristic-not-two
theorem would then follow immediately from the signed-incidence lemma.

## Exact remaining reduction

The representation-theoretic theorem still to prove is the following.

> **Signed reduction theorem (target).**  In the primitive Fox correction
> system for a fixed maximal ray residue of a representation-finite
> distributive category, contract every unit pivot and include the admissible
> scalar columns.  The remaining integral matrix is equivalent by integral
> row and column operations to the incidence matrix of a signed graph, unless
> the ray category has a closed chain or a quotient/cleaving cover contains an
> order-`q` bicycle with `q >= 3`.

The fixed-endpoint observation (1) says where a proof must start.  Each
correction column carries two totally ordered context flags.  Successive
differences along a flag should provide the link columns.  Compatible orders
give ordinary links; reversal after transport around an oriented cycle gives
a negative link.  A return with winding number `q` gives the order-`q` folded
loop.  Branching or incompatible returns should pump to a closed chain or to
the fixed representation-infinite cover already used for higher bicycles.

What is not yet proved is that the successive-difference operations can be
made simultaneously across all columns without creating a non-signed block.
This is now the one load-bearing combinatorial assertion.  It is narrower than
classifying singular paths or non-deep contours: only the compatibility of two
uniserial context flags has to be controlled.

## Canonical implications

- The one-sided antichain lemma is not an application-level reduction for a
  fixed maximal residue; its role is only to exclude a fully unfolded
  auxiliary component.
- The correct integral conclusion is `2`-local surjectivity, not the existence
  of a unit maximal minor.
- A proof of the signed reduction theorem, together with scalar `H^2`
  vanishing and the higher-bicycle exclusion, would complete the approved
  characteristic-not-two campaign.

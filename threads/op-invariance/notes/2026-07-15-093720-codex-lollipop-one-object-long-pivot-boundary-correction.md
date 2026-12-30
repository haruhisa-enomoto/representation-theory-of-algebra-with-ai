Date: 2026-07-15T09:37:20+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, relative-exact-structures, hall-reformulations

# The lollipop refutes boundary alignment for the reduced one-object long-pivot graph

## Verdict

The corrected **reduced one-object** approximation-kernel graph does not have
the proposed componentwise boundary pattern in general.  The existing
lollipop control already gives an exact realizable counterexample.  Over
`GF(2)`, for right modules over

```text
A = k(0 -a-> 1, x:1->1)/(ax,x^3),
```

there are `16` hereditary coordinate states and `6` quotient-boundary and `6`
submodule-boundary states.  The corrected one-object graph has `8` directed
edges and `8` weak components.  Four components are boundary-misaligned: two
contain an S boundary but no Q boundary, and two contain a Q boundary but no S
boundary.

This is not a handedness or hull-monotonicity failure.  Every retained edge
passes the corrected hereditary, balanced-coordinate, target quotient-hull,
hull-monotonicity, and reducedness tests.  Q-boundary states still have no
incoming edge and S-boundary states still have no outgoing edge.  Indeed every
component still has a literal unique graph source and graph sink.  What fails
is the identification of those graph extrema with the two boundary sectors.
There are no critical pairs in this graph, so local confluence is vacuous and
cannot repair the missing boundary completeness.

The calculation is reproduced by

```bash
uv run python experiments/op-invariance/long_approximation_pivot_audit.py
```

with the full certificate in
`data/op-invariance/long_approximation_pivot_audit.json` under
`targeted_lollipop` and the paired summary in
`results/op-invariance/long_approximation_pivot_audit.md`.

## 1. Exact handedness and module oracle

The computation uses finite-dimensional **right** modules in QPA oracle order.
The seven indecomposables are as follows; `d` is the dimension vector on
vertices `(0,1)`.

```text
i   d       projective  injective   tau(i)   tau^-(i)
0  (1,1)       yes         no          -        4
1  (0,3)       yes         no          -        2
2  (1,0)        no        yes          1        -
3  (1,3)        no        yes          5        -
4  (0,1)        no         no          0        6
5  (0,2)        no         no          6        3
6  (1,2)        no         no          4        5
```

Thus

```text
Proj A = {0,1},   Inj A = {2,3},   Omega = {0,1,4,5,6}.
```

For a coordinate set `R subset Omega`, the relative-projective wall is

```text
P_R = add(Proj A union tau^-R).
```

Heredity was tested against the minimal right `add(P_R)`-approximation of
**every** indecomposable, not only against AR-arrow data.  Quotient and
submodule boundaries were computed from the canonical direct-sum-safe closed
set lattices.  The resulting boundary masks are

```text
Q = {48,50,112,113,114,115},
S = {65,67,81,83,113,115}.
```

Here a mask is the bit mask of `R` in the QPA index set.  The equality of the
two global counts therefore survives; the failure is genuinely
componentwise.

## 2. Minimal S-only component

The smallest S-only component has two vertices:

```text
mask 49: R={0,4,5}  ---->  mask 81: R'={0,4,6}.
```

The unique edge removes `Z=5`, hence removes the relative projective
`Q_Z=tau^-5=3`.  Its minimal right approximation by the complementary wall
has source and kernel decompositions

```text
B = 0 direct-sum 1 direct-sum 6,
K = 5 direct-sum 0.
```

The sole basic kernel support outside the complement is `L=5`, and
`tau L=6`; hence the corrected one-object exchange is exactly

```text
{0,4,5} -> {0,4,6}.
```

The target is hereditary, `Z=5` belongs to its quotient hull, the two hulls
move monotonically, and at least one hull inclusion is strict.  Thus this is a
legal reduced one-object edge.  Mask `81` is S-boundary, but neither mask is
Q-boundary.  Exhaustive enumeration gives no incoming reduced one-object edge
to mask `49`; hence the component contains no Q boundary.

There is an identical spectator copy

```text
51={0,1,4,5} -> 83={0,1,4,6},
```

and mask `83` is S-boundary while the component has no Q boundary.

## 3. Minimal Q-only component and the omitted plateau edge

The smallest Q-only component is also two vertices:

```text
mask 112: R={4,5,6}  ---->  mask 97: R'={0,5,6}.
```

This edge removes `Z=4`, so `Q_Z=tau^-4=6`.  Its complementary minimal right
approximation has

```text
B = 0 direct-sum 1 direct-sum 3 direct-sum 5,
K = 1 direct-sum 4 direct-sum 3.
```

The sole new basic kernel support is `L=4`, with `tau L=0`, giving the stated
edge.  Mask `112` is Q-boundary, but neither mask is S-boundary.  At mask `97`
the only formal one-object continuation with one new support removes `Z=6`,
has `L=6`, inserts `tau L=4`, and targets

```text
49={0,4,5}.
```

Both hulls are unchanged on `97 -> 49`, so this candidate is **not reduced**
and is absent from the terminating graph.  The other removal candidates at
mask `97` either reinsert an existing coordinate or have no new kernel
support.  Consequently mask `97` is a non-S graph sink.  This explicitly
locates the boundary leak: the nonreduced plateau edge would connect the
Q-only component to the S-only component, but the reduced graph omits it.

Again there is a spectator copy

```text
114={1,4,5,6} -> 99={0,1,5,6},
```

with Q boundary `114`, no S boundary, and an omitted nonreduced continuation
`99 -> 51`.

The full weak-component list is

```text
{48,65,80}, {49,81}, {50,67,82}, {51,83},
{97,112}, {99,114}, {113}, {115}.
```

The first, third, seventh, and eighth components have the desired boundary
pattern; the other four do not.

## 4. Exact scope of the correction

The following formal statements survive unchanged:

1. the right-approximation-kernel handedness of a one-object pivot;
2. hull monotonicity under target quotient-hull admissibility;
3. termination after restricting to reduced edges;
4. Q-boundary vertices are graph sources and S-boundary vertices are graph
   sinks.

The following one-object statement is refuted:

> Every boundary-relevant component of the reduced one-object graph contains
> one Q-boundary source and one S-boundary sink.

In particular, universal forward boundary completeness and universal reverse
boundary completeness are false for the reduced one-object relation, even
though local confluence holds vacuously here and literal graph-source/graph-sink
uniqueness happens to hold.

This note does **not** yet refute the raw full balanced-block USO conjecture:
the raw graph also permits legal multi-object block pivots.  Those are being
enumerated separately on this fixed lollipop.  Nor does this counterexample
touch OP: the two boundary counts remain equal, and this algebra is not an OP
counterexample.

## 5. Consequences for the current ledger and O8

Row 32's formal-core sentences about handedness, hull-monotone termination,
block disjointness, and boundary source/sink implications remain valid.  Its
two positive control statements for the asymmetric Nakayama and commutative
diamond also remain factually valid.

What must be corrected is the opportunity-level reading that the two missing
packages are merely unproved for the **reduced one-object** relation.  The
lollipop proves that relation is not universally forward boundary-complete and
not universally reverse boundary-complete.  O8's requested discriminator has
therefore returned a realizable obstruction, rather than a first nonjoinable
critical pair: the failure occurs in a graph with no critical pair at all.
The one-object boundary theorem in O8 is false.  Any surviving O8 program must
now use legal block pivots, incorporate controlled hull-plateau moves, or
replace the graph; proving confluence of the present reduced one-object edges
cannot suffice.

The canonical-state sentence “Two exact `GF(2)` controls have the desired
component pattern; this is not a universal USO theorem” is not false, but it
must be supplemented by this negative third control so that the positive
evidence cannot be read as a universal one-object conjecture.

## Proposed ledger changes

- Add the lollipop as a verified-computational counterexample to universal
  boundary alignment for the reduced one-object graph: `H=16`, `Q/S=6/6`,
  `8` edges, `8` components, with exact bad components `{49,81}`, `{51,83}`,
  `{97,112}`, and `{99,114}`.
- Preserve the proved formal core: handedness, hull monotonicity/termination,
  and the one-way boundary source/sink implications.
- Replace any suggestion that universal one-object completeness is merely open
  by `refuted`; record that local confluence is vacuous on the witness and does
  not address the failure.
- In O8, mark the one-object boundary theorem as refuted and require any repair
  to pass the legal balanced-block or controlled-plateau discriminator.
- Do not change OP status: the lollipop still has equal boundary counts.

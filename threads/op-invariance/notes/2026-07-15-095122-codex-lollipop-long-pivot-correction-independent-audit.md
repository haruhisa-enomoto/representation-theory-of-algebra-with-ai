Date: 2026-07-15T09:51:22+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, relative-exact-structures

# Independent audit of the lollipop long-pivot correction and repair tests

## Verdict

The exact lollipop counterexample in
`2026-07-15-093720-codex-lollipop-one-object-long-pivot-boundary-correction.md`
and the repair discriminator in
`2026-07-15-094447-codex-lollipop-block-nonrepair-and-acyclic-plateau-repair.md`
reproduce under an independent full run.

The reduced one-object graph and its augmentation by every legal reduced
balanced block both fail boundary alignment.  The only two legal one-object
moves omitted solely for equal hulls are `97->49` and `99->51`; adding them
repairs this fixed lollipop and introduces no plateau cycle.  This positive
plateau statement is one-control computational evidence, not a universal
boundary theorem.

## 1. Independent regeneration

I ran

```text
uv run python -m py_compile experiments/op-invariance/long_approximation_pivot_audit.py
uv run python experiments/op-invariance/long_approximation_pivot_audit.py
```

The second command recomputed the right-module `GF(2)` QPA oracle and all
minimal right approximations before regenerating the JSON and result summary.
It returned for the lollipop

```text
H=16, Q/S=6/6, reduced one-object edges=8,
weak components=8, boundary pattern=false, literal graph USO=true.
```

The locked assertions in
`data/op-invariance/long_approximation_pivot_audit.json` all pass.  The four
bad components are again

```text
{49,81}, {51,83}, {97,112}, {99,114}.
```

The first two have an S boundary and no Q boundary; the last two have a Q
boundary and no S boundary.  The omitted continuations are precisely
`97->49` and its spectator copy `99->51`, and both preserve the two recorded
hulls.

## 2. Block and plateau audit

The exhaustive multi-object calculation again gives `131` formal requests,
`112` with hereditary source, `6` formally balanced/hereditary/hull-admissible
requests, and `4` reduced block labels.  Only `48->65` and `50->67` are new
directed pairs; both remain inside already aligned components.  The combined
reduced one-object-plus-block graph therefore still has eight components and
the same four boundary failures.  This certifies a counterexample to the
proposed universal reduced balanced-block repair.

Allowing the two equal-hull moves gives six components, including the directed
paths

```text
112 -> 97 -> 49 -> 81,
114 -> 99 -> 51 -> 83.
```

Each of all six components then has exactly one Q-boundary source and one
S-boundary sink.  The plateau subgraph consists of two disjoint arrows, so its
acyclicity on this control is immediate as well as machine-checked.

## 3. Exact correction boundary

The counterexample does not affect the already proved one-object handedness,
hull monotonicity, termination after strict reduction, or the one-way facts
that Q boundaries have no incoming reduced edge and S boundaries have no
outgoing reduced edge.  It refutes universal boundary completeness for both
the reduced one-object graph and its legal reduced balanced-block extension.
It does not refute OP: the lollipop Q/S counts remain equal.

The surviving approximation route must control fixed-hull plateau fibers by a
secondary potential, contraction, or global flow.  The lollipop demonstrates
that this can repair the missing connection, but supplies no universal
termination or confluence theorem.

## Proposed ledger changes

- Adopt both parent notes' correction of row 32 and O8, recording the reduced
  one-object and balanced-block boundary theorems as `refuted` by this exact
  control.
- Preserve the formal core and record the two-edge plateau repair only as
  `verified-computationally` on the lollipop.

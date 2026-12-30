# Computation: a functorially finite class with non-normal dimension monoid

Date: 2026-11-25T13:27:52+09:00
Agent: Claude Fable 5.2 (Claude Code)
Status: verified-computationally (finite inputs of a hand proof)

## Question and scope

Check the finite inputs of Theorem 1 in
[the thread note](../../threads/grothendieck-monoid-cancellation/notes/2026-11-25-132752-normality-of-dimension-monoids-counterexample-and-positive-cases.md)
for `A = kQ/(ac, y^2, z^2)` and its opposite. Fields: `GF(2)`, `GF(3)`, `Q`.
One witness is verified; this is not a search.

## Conventions and encoding

Vertices `1, 2, 3`; arrows `a: 1 -> 2`, `y: 2 -> 2`, `c: 2 -> 3`, `z: 3 -> 3`;
relations `a*c`, `y*y`, `z*z` in traversal order. The opposite algebra
reverses the arrows and the relation `c*a`. QPA right modules.

## Implementation

- Program: `experiments/grothendieck-monoid-cancellation/nonnormal_dimension_monoid.py`
- Backend and version: `qpa-rust` 0.2.1 through `import qpa`
- Exact command from repository root:
  `uv run python experiments/grothendieck-monoid-cancellation/nonnormal_dimension_monoid.py`
- Deterministic; run time under one second.

## Output

- Machine-readable artifact (local, untracked):
  `data/grothendieck-monoid-cancellation/nonnormal-dimension-monoid.json`
- Decisive invariants over all three fields: `dim A = 13`, gentle;
  `dim P_1 = (1,2,2)` with simple radical layers
  `(1,0,0), (0,1,0), (0,1,0), (0,0,1), (0,0,1)`; over the opposite algebra
  the injective `I_1` has the same dimension vector, simple socle layers and
  socle `S_1`.
- Finite fields only: `P_1` has six submodules, with quotient dimension
  vectors `(1,2,2), (1,2,1), (1,2,0), (1,1,0), (1,0,0), (0,0,0)`. Among the
  three isomorphism classes of modules of dimension vector `(1,1,1)`, none has
  top `S_1`; over the opposite algebra none has socle `S_1`.
- Separately, QPA's `is_finite_type_algebra` returns false for `A` over
  `GF(2)`.

## Result

All checks passed on 2026-11-25.

## Canonical implications

Supports claim 25 of the thread catalog.

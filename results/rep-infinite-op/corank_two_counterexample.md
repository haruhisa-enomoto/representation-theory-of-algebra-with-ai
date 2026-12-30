# Computation: representation-infinite corank-two OP counterexample

Date: 2026-07-29T23:35:49+09:00
Agent: Codex
Status: verified-computationally

## Question and scope

Verify the AR-boundary data for the algebra

```text
A = k(1 -a-> 2 -b,c-> 3)/(ac)
```

over `F_2`, `F_3`, and `F_5`.  The computation checks the projective
radicals, injective co-socles, direct irreducible boundary adjacencies, and
the resulting corank-two counts.  The extension from these three fields to
an arbitrary field is mathematical and is proved in the associated thread
note; it is not inferred from this finite computation.

## Conventions and encoding

Modules are right modules.  Paths multiply in traversal order, so `a*c`
means first `a` and then `c`.  Boundary counts use adjacent isomorphism-class
pairs: multiple irreducible maps between the same two indecomposables count
once.

## Implementation

- Program: `experiments/rep-infinite-op/verify_corank_two_counterexample.py`
- Backend: source-faithful Rust QPA port through its Python `qpa` binding
- QPA-port checkout: `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Exact command from repository root:

  ```text
  uv run python experiments/rep-infinite-op/verify_corank_two_counterexample.py
  ```

- The computation is deterministic and uses no seed.
- The repository QPA preflight passed its import and exact smoke computation;
  its editable-project path check reported only the existing
  `<local-path>` versus `<local-path>` WSL casing mismatch.

## Output

- Certificate:
  `data/rep-infinite-op/corank_two_counterexample.json`
- Verifier:
  `experiments/rep-infinite-op/verify_corank_two_counterexample.py`
- Decisive invariants on each of the three fields:

  ```text
  dim A = 7
  beta_Q = 2, beta_S = 3
  qbar_2 = 5, sbar_2 = 6
  ```

## Result

The certificate is verified over all three stated prime fields.  In
particular, the direct irreducible-morphism computation agrees with the
separate projective-radical/injective-co-socle boundary calculation.

## Canonical implications

Together with the field-independent mathematical proof, this certifies a
representation-infinite counterexample to corank-two quotient/submodule OP
symmetry.

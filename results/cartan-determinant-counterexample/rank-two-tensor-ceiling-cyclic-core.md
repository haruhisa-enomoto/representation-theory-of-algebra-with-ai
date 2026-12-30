# Computation: tensor-ceiling cyclic-core impact

Date: 2026-07-30T00:23:13+09:00

Agent: codex

Status: verified-computationally

## Question and exact scope

This replay measures the characteristic-free tensor-ceiling cyclic-core
theorem on the exact post-cyclic-defect D29/G6 Profile/Route-1 residual:

```text
field label                  GF(2)
rank                         2
Cartan determinant           -1
algebra dimension            29
global-dimension bound       6
profile cover                every one/two-arrow profile
input residual               exact 92 profiles
```

The calculation evaluates radical-layer dimensions and the finite transition
table only. It does not use QPA, a presentation, or a solver.

## Program and command

Verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_tensor_ceiling_cyclic_core.py
```

Run from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_tensor_ceiling_cyclic_core.py
```

The verifier independently identifies every applicable source orientation,
propagates any full `(2,2)` core, applies the proper-child transition table,
and compares its result with the maintained
`rank_two_tensor_ceiling_cyclic_core_certificate`.

## Inputs and local output

Input:

```text
data/cartan-determinant-counterexample/
  backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json
```

The verifier checks that this is the exact 101-profile residual, removes the
nine established odd/even line cyclic-defect closures, and verifies that the
input to the new screen is exactly 92 distinct profiles.

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  tensor-ceiling-cyclic-core-d29-g6.json
```

The successful run used Python `3.12.11`. It is deterministic and has no
random seed.

## Exact result

Exactly four profiles meet the theorem's oriented prefix hypotheses:

```text
D29-S043-(4,2)-P211
D29-S047-(5,2)-P161
D29-S047-(5,2)-P388
D29-S051-(6,2)-P233
```

The transition table closes P211, P161, and P233. It retains P388 as the
sharp feasible relay

```text
(2,1)->(1,1)->(1,0).
```

Thus

```text
input residual        92
new closures           3
remaining             89
```

The arbitrary-field proof is
[`2026-07-30-002313-tensor-ceiling-cyclic-core.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-002313-tensor-ceiling-cyclic-core.md).

# Finite checks of the singular operation signs

Date: 2026-09-16
Agent: Codex (GPT-6)

The explicit differential--brace and cup--brace identities in the September 16
mathematical audit pass 5,440 exact finite checks. This is sign corroboration;
the general proof is in the proof thread's operation-compatibility audit.

## Reproduce

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/keller-singular-hochschild-proof/operation_identity_audit.py
```

The algebra engine is qpa-rust 0.1.0 via its Python binding. It constructs the
quotients and supplies each basis multiplication. Python evaluates finite
tensor words and the displayed cochain formulas using rational coefficients.
QPA path multiplication is in traversal order. The formulas use right forms,
with the distinguished algebra coefficient on the right, cochain degree equal
to arity minus form stage, and graded tensor evaluation signs.

## Exact scope and expected output

Each cochain has shape (1,0), (1,1), (2,0), or (2,1).

- In Q[x]/(x²), all basis-cochain tuples for the unary differential--brace
  identity with 1, 2, or 3 inserted arguments: 64, 512, and 4,096 tuples.
  Multilinearity extends these checks to all cochains in these particular
  finite shape combinations.
- Four additional models: the two-loop radical-square-zero algebra,
  Q[x]/(x³), and the path algebra of e --a--> f with each of two complements
  of Q.1. The first complement is span(e,a); the second is the nonideal
  span(a,e-f). For each model and each brace length 1,2,3, check 32
  fixed-seed cochain tuples for each of the unary and cup--brace identities.
  Seed: 20260916. This contributes 768 sampled checks.

Expected: zero failures, with per-case counts in
`data/keller-singular-hochschild-proof/2026-09-16-operation-identity-audit.json`.
That JSON is local and untracked. The script raises an assertion on any
failure before writing a successful output. It imports no other experiment.
No assertion about arbitrary brace length, all algebras, other fields, or
formal Lean coverage follows from these finite checks alone.

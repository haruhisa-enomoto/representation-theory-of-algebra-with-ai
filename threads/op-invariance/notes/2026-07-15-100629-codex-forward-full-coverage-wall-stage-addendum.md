Date: 2026-07-15T10:06:29+09:00
Agent: codex
Type: computation
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-morse-matching, translation-quiver-realizability

# Addendum: forward full coverage kills the bounded projective-wall residue

## Exact statement

This addendum strengthens only the bounded discriminator in
`2026-07-15-095542-codex-wall-priority-perfectness-refuted-on-exact-translation-incidence.md`.

For a displayed exact translation-incidence presentation `Gamma`, define
**forward full coverage** by

```text
Dead_Gamma(V)=empty,                                       (1)
```

where death is computed by the same positive-part factor ladders and the
displayed projective wall as in the terminal-charge verifier.  This condition
does **not** include full coverage for `Gamma^op`, the no-transitive-triangle
condition, positive additivity, or AR realizability.

Among every connected acyclic binary exact translation-incidence presentation
with topological labelling through six vertices, the permanent verifier gives:

| `n` | forward-full-coverage presentations | with terminal wall terms | nonempty projective-stage residue | with nonzero wall-fiber `kappa` |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 0 |
| 3 | 5 | 0 | 0 | 0 |
| 4 | 48 | 0 | 0 | 0 |
| 5 | 917 | 7 | 0 | 0 |
| 6 | 32703 | 129 | 0 | 0 |
| total | **33674** | **136** | **0** | **0** |

Thus all `33674` forward-full-coverage presentations in this exact scope
cancel already during the projective-coordinate stages.  Nonprojective
tau-characteristic continuation is unnecessary on those presentations, and
every projective-wall Euler coefficient

```text
kappa_(X,eta)=sum_(W in W_(X,eta))(-1)^|W|                 (2)
```

vanishes.

This is `verified-computationally` only for the stated finite presentation
scope.  It is not an unbounded full-coverage theorem and not a realizability
claim.  In particular, the four-vertex exact-incidence counterexample in the
parent note is excluded because its full packet has dead vertices `{0,3}`.

## Permanent evidence

The counts and zero-residue/zero-`kappa` assertions are now in both paired
outputs of

```text
experiments/op-invariance/terminal_wall_priority_counterexample.py
data/op-invariance/terminal_wall_priority_counterexample.json
results/op-invariance/terminal_wall_priority_counterexample.md
```

and reproduce under

```bash
uv run python experiments/op-invariance/terminal_wall_priority_counterexample.py --max-n 6
```

## Proposed ledger changes

- Add the `33674/136/0/0` forward-full-coverage discriminator to row 70 or
  O10 at `verified-computationally`.
- Do not promote it to a theorem.  Record forward full coverage as a candidate
  structural input for projective-wall `kappa` cancellation, distinct from
  reverse coverage, A0--A4, positive additivity, and actual AR realizability.

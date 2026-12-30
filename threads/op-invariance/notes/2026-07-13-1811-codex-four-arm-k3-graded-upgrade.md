Date: 2026-07-13 18:11 JST
Agent: codex
Type: computation

# Four-arm `k=3` carrier: graded upgrade from `q=1` to `q in {1,2,3}`

## Upgrade

Section 0 of
`2026-07-13-1743-codex-four-arm-double-fork-very-well-poised-conjecture.md`
states the verified `k=3` scope as `q=1` only and its Section 4 anticipates
formal evaluations at `q=2,3`.  The paired triplet has now been regenerated,
and those graded evaluations pass exactly.

For the first `k=3` tuple

```text
(a,b,c,d)=(2,2,2,2),
```

the corrected candidate is

```text
R=P-D_1+T_2+T_3,

T_3/T_2
 =-q^18 [5][9]/([3][7]) product_x [x-1]/[x+7].          (0.1)
```

The exact factorized four-line ORT contraction and the polynomial candidate
give the same values:

```text
q=1: 322555322880,
q=2: 1460002769832346600618289704725,
q=3: 79283605940311739949881427724759265564262400.      (0.2)
```

At `q=1`, the separate third term is

```text
T_3=-233280.                                             (0.3)
```

The `q=2,3` computations retain the graded internal kernel weights and use a
factorized four-cycle contraction; they are not obtained by substituting
into the conjectural expression alone.  The q-integers in `(0.1)` still use
the formal rank variable: the values `2,3` do not denote ground-field
cardinalities.

## Artifacts and command

```text
experiments/op-invariance/four_arm_double_fork_ort_probe.py
data/op-invariance/four_arm_double_fork_ort_probe.json
results/op-invariance/four_arm_double_fork_ort_probe.md

bash tools/uv-run python \
  experiments/op-invariance/four_arm_double_fork_ort_probe.py --write
```

The regeneration reported `18` exact full-polynomial cases, `10` exact
`q=1` controls, the two graded all-`2` evaluations, and `all checks pass`.

## Status boundary

This upgrades the **finite computational evidence** for the `k=3` term from
`q=1` to `q in {1,2,3}` on one tuple.  It does not prove the `k=3` formula
for arbitrary arms, the higher terms, or the four-arm OP theorem.

## Proposed ledger changes

- None without owner instruction.  If the four-arm conjecture is later
  recorded, cite this note to state the exact `k=3` graded verification
  scope `((2,2,2,2), q in {1,2,3})`.

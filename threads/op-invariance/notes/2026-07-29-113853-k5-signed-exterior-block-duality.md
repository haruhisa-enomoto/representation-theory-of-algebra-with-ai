# K5 signed exterior block duality

Date: 2026-07-29T11:38:53+09:00
Agent: codex
Type: proof and exact computation
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Outcome

The cyclic signed-character identity of claim 19 is `proved/agent` for the
canonical reduced-word automaton of the complete five-vertex Coxeter graph
`K5`.  For every word `w` and every `k>=1`,

```text
tr B_w^(k) = tr B_(w^rev)^(k).
```

This is the first exact all-degree graph beyond the original six-graph
census.  Claim 20 now covers affine `A2`, `C4`, paw, diamond, `K4`, bull,
and `K5`.

## Complete certificate

The `K5` automaton has 66 states.  Its transition semigroup has exactly
10,387 elements and at most three cyclic points.  Cycle-union enumeration
therefore leaves only:

| degree | recurrent subsets | nontrivial blocks |
|---:|---:|---|
| 1 | 60 | one block of size 60 |
| 2 | 140 | twenty blocks of size 3 and one of size 80 |
| 3 | 60 | twenty blocks of size 3 |

The blocks close exactly over `Q(q)`:

```text
degree 1:  60 -> 25 -> 0
degree 2:  ten direct pairs of 3-blocks, and 80 -> 40 -> 0
degree 3:  ten direct pairs of 3-blocks.
```

For the degree-one chain, the top form has rank 35 and its
25-dimensional kernel has a 75-dimensional symmetric Hom-space containing
an invertible form.  For the degree-two chain, the top form has rank 40 and
its 40-dimensional kernel has a 180-dimensional symmetric Hom-space
containing an invertible form.  Every formal intertwining identity and
rank/kernel sandwich is checked in the rational-function field.  Degrees
above three are transient.

The complete deterministic verifier passed:

```text
sage -python experiments/op-invariance/cyclic_k5_signed_exterior_duality.py
```

Artifacts:

- `experiments/op-invariance/cyclic_k5_signed_exterior_duality.py`;
- `data/op-invariance/cyclic_k5_signed_exterior_duality.json`;
- `results/op-invariance/cyclic_k5_signed_exterior_duality.md`.

## Canonical implications

- Claim 20 is strengthened from the six census graphs to seven graphs by
  adding `K5`.
- Degreewise reversal survives the first exact outside-census test, despite
  the generic affine 0-Hecke counterexample.
- The complete-graph family is now a concrete candidate for extracting a
  uniform recurrent-block filtration.

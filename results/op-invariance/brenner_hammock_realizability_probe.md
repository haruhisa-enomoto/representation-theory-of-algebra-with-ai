# Brenner hammock-realizability and principal-compression probe

Date: `2026-07-13`

Command:

```bash
bash tools/uv-run python experiments/op-invariance/brenner_hammock_realizability_probe.py
```

Conventions: unvalued translation quivers; `Phi=I-Theta+Tau` with
columns indexed by mesh targets; `H=Phi^{-1}`.  H1 is exact equality
of every projective row of `H` with its paired injective column, and
H2 is nonempty projective-hammock coverage of every vertex.  The
lollipop is a cyclic hostile control and is outside Brenner's acyclic
realizability theorem.

## Fixed AR-mesh controls

| mesh | n | acyclic | subsets | endpoint-balanced verdict failures | saturated failures | Schur failures |
|---|---:|:---:|---:|---:|---:|---:|
| `A3_fork` | 6 | yes | 64 | 2 | 0 | 0 |
| `D4_star` | 12 | yes | 4096 | 6 | 0 | 0 |
| `lollipop_dual` | 7 | no | 128 | 3 | 0 | 0 |

All controls have the expected ambient projective/injective hammock
pairing.  It is not inherited by principal compression.  In A3,
`D=[0, 1, 3, 4]` contains the matched endpoint pairs `(0,3)` and `(1,4)`,
but its nonnegative principal Green matrix is `[[1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 1, 1]]`; the
old-wall vectors are `Q=[2, 1, 1, 1]` and `S=[2, 0, 1, 2]`.
Thus this endpoint-balanced state is Q-only.  Even swapping paired
wall endpoints is not a Q/S map; the first failures are recorded in
the JSON for every control.

The exact principal inverse/Schur identity held on every nonsingular
subset.  The zero-outside-support sufficient condition had no failures,
but on these connected controls its nontrivial instances collapse to
the full vertex set; it is not an OP mechanism.

## Corrected genuine-translation-quiver sweep

Seed `20260713`, `30000` trials, vertex cap
`10`.  Every generated object satisfies the full
translation-incidence equality by construction and assertion.

| n | distinct labelled TQ | all TQ profiled | H1/H2 | H1/H2 profiled | asymmetries |
|---:|---:|---:|---:|---:|---:|
| 4 | 40 | 40 | 5 | 5 | 0 |
| 5 | 153 | 153 | 12 | 12 | 0 |
| 6 | 362 | 362 | 28 | 28 | 0 |
| 7 | 592 | 592 | 57 | 57 | 0 |
| 8 | 627 | 627 | 56 | 56 | 0 |
| 9 | 600 | 0 | 27 | 27 | 0 |
| 10 | 3317 | 0 | 48 | 48 | 0 |

There were `5691` distinct labelled generated
translation quivers with `n>=4`.  All `1774`
with `n<=8` were profiled, and all
`233` H1/H2 cases through `n=10` were
profiled.  No reversal asymmetry occurred in this fixed scope.
This is bounded positive evidence only.  It is not a proof of OP for
translation quivers or for Brenner-realizable quivers.

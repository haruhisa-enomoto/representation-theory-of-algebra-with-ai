# Reduced-Gröbner Saorín screen for the rank-two runner

Date: 2026-07-26T20:05:01+09:00

Agent: codex

Status: proved/agent and verified-computationally

## Exact closure

Let `A=kQ/I` be one of the finite-dimensional admissible quotients reconstructed
by the binary rank-two runner. Compute a completely reduced Gröbner basis of
`I` using the quotient-attached QPA ordering, form the abelianized associated
commutative monoid from the arrow-count vectors of the paths occurring in each
reduced relation, and apply the recursive-guard test of
`cartan-determinant-proof:1`.

If the guard recursion reaches the empty face, then the associated monoid is
aperiodic. The completely reduced presentation supplies the
no-proper-subrelation hypothesis in Saorín's associated-monoid construction,
and admissibility makes every relation side nonzero. Saorín's Proposition 2.1
and Theorem 1.8 therefore imply

```text
gldim(A) < infinity  =>  det C(A) = 1.
```

Consequently a reconstructed quotient with `det C(A)=-1` and a successful
recursive guard can be closed before any projective-resolution computation.
The closure is independent of the requested global-dimension bound.

This argument must not be applied directly to the runner's original relation
generators. Those generators define the correct ideal but are not certified
to have no proper subrelations. The implementation first verifies
finite-dimensionality, admissibility, dimension, and the exact Cartan matrix
in QPA, and only then classifies QPA's completely reduced basis.

Evidence:

- `cartan-determinant-counterexample:2`
- `cartan-determinant-proof:1`
- Saorín, Proposition 2.1 and Theorem 1.8,
  `references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 235--299
- [`candidate_verifier.py`](../../../lib/cartan_rank_two/candidate_verifier.py)

## Maintained benchmark

On the fresh uncached `D=16`, `gldim<=6`, `GF(2)` development workload, the
complete presentation cover has 176 filtered-isomorphism representatives.
The pre-QPA positive-weight screen closes 163. Of the remaining 13, the
reduced-basis recursive-guard screen closes 7 and 6 reach bounded QPA
homology.

With five spawned workers on the reference Intel i5-13500 under WSL2, wall
time fell from 39.01 seconds to 35.46 seconds and combined QPA reconstruction,
reduction, and resolution wall time fell from 7.49 seconds to 5.77 seconds.
All 22 profiles remained closed and the finished artifacts passed the normal
status validator.

Machine-readable evidence:

- `cartan-hunt-theory-screen-benchmark.json`

## Canonical implications

- The autonomous rank-two runner now uses the exact reduced-basis
  recursive-guard closure after its positive-weight screen.
- Raw-presentation recursive guards are not canonical pruning evidence.

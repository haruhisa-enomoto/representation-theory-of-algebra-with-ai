# Exact arithmetic for the balanced evaluation construction

Date: 2026-10-24T19:08:49+09:00
Agent: /root
Status: verified-computationally for the six supplied integer matrices and
nullvector/cofactor identities below. The module constructions and Hom
formulas remain `proved/agent`, without independent audit or owner check.

The inputs are the explicit source-row Hom matrices over Q derived in
[the ordinary Hom calculation](../../threads/cartan-determinant-counterexample/notes/2026-10-24-190733-the-balanced-source-and-its-source-constituent-completions-have-nonunit-determinants.md),
[the source-and-target completion](../../threads/cartan-determinant-counterexample/notes/2026-10-24-190733-completing-the-balanced-source-and-image-quotients-gives-a-singular-cartan-matrix.md),
and [the arrow-quotient repair](../../threads/cartan-determinant-counterexample/notes/2026-10-24-190733-an-arrow-quotient-detects-the-cartan-kernel-and-its-socle-quotient-gives-positive-determinant-one.md).
The computation performs integer matrix arithmetic only. It does not
construct an algebra, compute any module Hom space, prove basicness,
or certify finite global dimension. No independent proof audit is claimed.

## Reproduction

From the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/balanced_source_cartan_arithmetic.py
```

Program: [`balanced_source_cartan_arithmetic.py`](../../experiments/cartan-determinant-counterexample/balanced_source_cartan_arithmetic.py).
Backend: SymPy 1.14.0, exact integer/rational arithmetic;
Python 3.12.11. Inputs are fixed in the program; no search
or random seed is used. The script does not replace a QPA module operation.

Local output, deliberately untracked:
`data/cartan-determinant-counterexample/2026-10-24-balanced-source-cartan-arithmetic.json`.
It contains the six complete matrices, dimensions, determinants, runtime
versions and date, and the checked certificate vectors. The date changes
on regeneration; the mathematical inputs and expected invariants do not.

## Exact finite scope

| Matrix | Order | Entry sum | Determinant |
|---|---:|---:|---:|
| H9 | 9 | 7417 | 142 |
| H12 | 12 | 8159 | -8 |
| H13 | 13 | 8432 | 0 |
| H16 | 16 | 9097 | 0 |
| H17 | 17 | 9429 | 2 |
| H18 | 18 | 9760 | 1 |

The run also checks the displayed H13 right nullvector, both primitive
H16 nullvectors, the P0 diagonal cofactor 1, and the exact defect pairs
(2,-1) for Y_b and (1,-1) for Q_b. All checks passed.

The algebra interpretation is supplied by the linked constructing proofs.
Their final eighteen-object algebra has positive Cartan determinant one;
its global dimension is not established and it is not a CDC counterexample.

# Result: dimension-thirteen irreducible three-simple frontier

Date: 2026-07-23T07:00:44+09:00
Last updated: 2026-07-23T07:36:20+09:00
Agent: codex
Status: proved/agent (structural exclusions); verified-computationally (exact frontier)

Subsequent exact normal-language analysis closes all 15 residual irreducible
patterns over arbitrary fields.  See the
[`dimension-thirteen closure`](three-simple-dimension-thirteen-closure.md).
The sections below retain the earlier 148-to-15 frontier reduction.

## Outcome

For split basic exactly-three-simple algebras of dimension 13, every
finite-global-dimension determinant-`-1` candidate has one of two forms:

1. a reducible algebra `B x k`, where `B` is an inherited dimension-12
   two-simple determinant-`-1` candidate; or
2. one of 15 residual strongly connected `(C,R)` pair orbits.

Thus the genuinely new irreducible frontier has only 15 pair patterns.

## Exact enumeration

After looplessness, strong connectivity, nonnegative left/right second
syzygies, and `J^3` radical-corner capacity, the labeled pipeline is

```text
43,758 -> 1,362 -> 20,370 -> 5,802 -> 1,764.
```

The last set has exactly 148 pair orbits and 31 Cartan orbits under vertex
relabeling and opposite algebra.  The orbit checksum is
`146*12+2*6=1,764`.  The canonical pair set agrees exactly with the separately
maintained `stratum(13)` computation.

## Field-independent pruning

The 148 orbits split disjointly as follows:

| Mechanism | Pair orbits |
|---|---:|
| Pure self second syzygy | 49 |
| Additional claim-19 radical-support contradiction | 24 |
| Additional support-forced positive grading | 60 |
| Residual | 15 |

For the third row, `dim J=10` implies `J^11=0`.  Exact positive weights on
directed arrow types make every potentially nonzero path of lengths 2 through
10 in a fixed endpoint corner homogeneous.  Unsupported paths already vanish
individually, so every admissible relation ideal is homogeneous for those
weights over every field.  Wilson therefore excludes determinant `-1` at
finite global dimension.

The 15 residual zero-based indices are

```text
24,26,27,32,33,43,48,61,62,75,76,79,88,143,144.
```

Failure of this sufficient weight test is not evidence that a residual row
has no other positive grading.

## Reducible boundary

At total dimension 13, a reducible determinant-`-1` case must have a
determinant-`-1` two-simple diagonal block.  Claim 15 makes that block at
least 12-dimensional, leaving exactly one dimension for the singleton block
and none for inter-component corners.  Hence the algebra is `B x k`.  This is
the live rank-two dimension-12 problem, not a new three-simple irreducible
case.

## Artifacts

- [Verifier](../../experiments/cartan-determinant-counterexample/three-simple-dimension13-structural-exclusion.py).
- JSON certificate.
- [Proof and audit note](../../threads/cartan-determinant-counterexample/notes/2026-07-23-070044-dimension-thirteen-and-c15-frontiers.md).

An independent exact implementation reproduced the enumeration, all filter
counts, the precise 15 survivors, and all 129 stored positive-weight
certificates.

## Boundary

The 15 residual irreducible patterns are now closed by the subsequent result.
The inherited dimension-12 rank-two block remains open.  Neither result is a
counterexample or a proof of the Cartan determinant conjecture.

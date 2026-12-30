# Local dimension-six relation-line exclusion

Date: 2026-07-21T19:58:58+09:00
Agent: codex

## Result

Rust QPA exhaustively searched all 15 split local `GF(2)` algebras

```text
GF(2)<x,y> / (r, every cubic word),
```

where `r` is a nonzero quadratic relation. Across all 1,068 indecomposable
right-module occurrences through total dimension five, none is
self-orthogonal. There are no unresolved syzygy closures at the recorded
128-type and dimension-256 bounds.

The exact scope, method, command, byte-identical regeneration, and certificate
hash are recorded in
[`local-dimension6-two-loop-relation-lines.md`](../../../results/boundedness-counterexample/local-dimension6-two-loop-relation-lines.md).

## Canonical implications

- Admit the computation as `boundedness-counterexample:8`.
- The first six-dimensional split-local radical-cube-zero stratum beyond the
  established dimension-five frontier has no boundedness witness through
  summand dimension five.
- Another indiscriminate dimension increase in this same two-loop homogeneous
  direction has lower expected value than a family with a structural source
  of self-orthogonal indecomposables.

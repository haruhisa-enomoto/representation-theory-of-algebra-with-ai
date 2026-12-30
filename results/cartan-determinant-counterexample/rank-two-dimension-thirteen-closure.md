# Result: rank-two dimension-thirteen arbitrary-field closure

Date: 2026-07-23T10:11:03+09:00
Agent: codex
Status: proved/agent (arbitrary-field exclusion); verified-computationally
(exact language, support, and unit-minor census)

## Outcome

No split basic algebra over any field with exactly two simple modules,
dimension 13, and Cartan determinant `-1` has finite global dimension.  Thus
a split-basic two-simple counterexample has dimension at least 16.

Up to opposite algebra and vertex interchange, the target Cartan matrix is
`[[3,2],[5,3]]`, the arrow pairs are `(1,2)`, `(1,3)`, and `(1,4)`, and
`J^6=0`.  Orient each pair with 2, 3, or 4 arrows `0->1` and a unique arrow
`1->0`.

## Exact closure

The exhaustive factorial census has 267 fixed-label normal languages and
348,544 Boolean coefficient supports:

| Arrows | Languages | Supports | Positive/guard | Unit overlap/`J^6` | Residual |
|---|---:|---:|---:|---:|---:|
| `(2,1)` | 8 | 5,664 | 105 | 5,559 | 0 |
| `(3,1)` | 87 | 117,202 | 4,804 | 112,171 | 227 |
| `(4,1)` | 172 | 225,678 | 33,982 | 189,605 | 2,091 |

Positive arrow weights and recursive guards force determinant one at finite
global dimension.  Unit-coefficient monomial equations make the next class
impossible over every field.

Every one of the 227 `(3,1)` residual supports has a unit-monomial `2 x 2`
minor in a quadratic self-relation matrix.  For `(4,1)`, the four quadratic
self paths at the unique-outgoing vertex map into a two-dimensional radical
corner, giving at least two independent quadratic minimal relations in every
presentation.

For the right simple `T` at that vertex, `dim Omega^2(T)=(1,3)`.  The two
independent self-relation classes inject into its top, while multiplication
by the unique outgoing arrow maps their two-space to the one-dimensional
other vertex component.  A nonzero top vector is therefore killed by the
radical and splits off a copy of `T` from `Omega^2(T)`.  Hence `pd(T)` is
infinite.  Opposite algebra and vertex interchange handle a witness at the
other vertex.

## Evidence

The compact exact certificate is
`rank-two-dimension13-arbitrary-field-closure.json`,
with its self-contained
[`generator`](../../experiments/cartan-determinant-counterexample/rank-two-dimension13-arbitrary-field-closure.py),
[`compact builder`](../../experiments/cartan-determinant-counterexample/rank-two-dimension13-compact-certificate.py),
and
[`verifier`](../../experiments/cartan-determinant-counterexample/verify-rank-two-dimension13-arbitrary-field-closure.py).

The verifier reconstructs every normal language, all `(2,1)` and `(3,1)`
support categories, the exact 227 residual set and its minors, and the
universal `(4,1)` quadratic-tip distribution.  The detailed proof,
reproduction commands, hashes, and audit boundary are in the
[`canonical note`](../../threads/cartan-determinant-counterexample/notes/2026-07-23-101103-rank-two-dimension-thirteen-closure.md).

## Boundary

This closes dimension 13, not the Cartan determinant conjecture.  The next
rank-two target has dimension 16, Cartan matrix `[[3,4],[4,5]]`, and corrected
arrow pairs `(2,2)`, `(2,3)`, and `(3,3)`.

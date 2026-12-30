# Result: dimension-twelve three-simple closure

Date: 2026-07-23T06:41:05+09:00
Agent: codex
Status: proved/agent (arbitrary-field theorem); verified-computationally (finite enumerations)

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field,
with exactly three simple modules.  If `A` has finite global dimension and
`det C(A)=-1`, then

```text
dim_k A >= 13.
```

This closes dimension 12 completely, not merely a selected collection of
coefficient charts.

## Exact frontier and exclusions

The necessary dimension-12 frontier consists of 28 `(C,R)` pair orbits and
six Cartan orbits, up to vertex relabeling and opposite algebra.  The first
structural pass excludes 22:

| Mechanism | Pair orbits |
|---|---:|
| Pure self second syzygy for `A` or `A^op` | 12 |
| Radical-power support contradicts claim 19 | 4 |
| Positive radical grading | 6 |

The six remaining pair orbits have exactly 28 all-length factorial
normal-language cells.  The cutoff is rigorous: if `B=dim J^2` and a normal
word has length `L`, its distinct normal contiguous subwords of lengths
`2,...,L` give `L-1<=B`.

These cells have 107 zero/nonzero coefficient-support patterns.  Exactly 104
admit explicit positive integral arrow weights.  The other three are
impossible over every field:

- row 5 requires `x0=0` by a unit-coefficient overlap;
- row 8 requires `x0*x1=0` by a unit-coefficient overlap;
- in row 0 the exceptional relation is `u^2=x0*u` for a nonzero normal path
  `u`, so `x0!=0` puts a nonzero idempotent in the arrow ideal and contradicts
  admissibility.

Wilson's theorem excludes determinant `-1` at finite global dimension for
every remaining weighted presentation.

## GF(2) audit

A QPA check corroborated the 107 binary assignments:

```text
105 fixed-tip points,
  1 of them nonadmissible,
  2 changed-tip points,
104 admissible fixed-tip points, all positively weight-graded,
 63 path-length homogeneous and 41 path-length inhomogeneous.
```

The unrestricted theorem uses the integer overlap equations and support
weights; the binary QPA computation is corroboration rather than its field of
validity.

## Artifacts

- [Structural verifier](../../experiments/cartan-determinant-counterexample/three-simple-dimension12-structural-exclusion.py)
  and JSON.
- [Complete cell verifier](../../experiments/cartan-determinant-counterexample/three-simple-dimension12-complete-gf2-python-qpa.py)
  and JSON.
- [Full proof and audit note](../../threads/cartan-determinant-counterexample/notes/2026-07-23-064105-dimension-twelve-and-c14-closures.md).

The QPA audit used the `qpa-rust` Python binding 0.1.0 over `GF(2)`, with
left-to-right path products.  QPA preflight passed, and the 28-pair frontier
was independently matched against the maintained `stratum(12)` enumerator.

## Boundary

This proves no assertion for four or more simples, nonsplit algebras, or the
new dimension-13 frontier.  It does not produce a Cartan-determinant
counterexample.

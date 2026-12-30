# The bounded preprojective-A4 rigid lattice closes at the sextuples

Date: 2026-07-21T21:21:14+09:00
Agent: codex

## Result

The QPA `Ext^1` compatibility relation on the 30 nonprojective indecomposable
right modules of length at most five over preprojective `A4` over `GF(2)` has
the following rigid-subset counts:

| cardinality | count |
|---:|---:|
| 1 | 30 |
| 2 | 254 |
| 3 | 910 |
| 4 | 1,562 |
| 5 | 1,266 |
| 6 | 388 |

Bron--Kerbosch enumeration finds exactly 388 inclusion-maximal rigid subsets,
all of cardinality six. Exhaustive testing of every subset of sizes one
through six reproduces both the counts and the maximal list, while the prior
sextuple audit rules out size seven. Consequently every rigid subset in the
bounded list extends to one of the already classified sextuples, and all its
inclusion-maximal rigid endomorphism algebras are Auslander--Gorenstein.

The machine-readable JSON summary, exact command, conventions, and hash are
recorded in
[`gendo-preprojective-a4-rigid-sextuples-gf2.md`](../../../results/ar-map-counterexample/gendo-preprojective-a4-rigid-sextuples-gf2.md).

## Canonical implications

- Strengthen claim 25 from largest-cardinality rigid subsets to every
  inclusion-maximal rigid subset in the bounded list.
- There is no smaller maximal-rigid stratum to classify. A further bounded
  `A4` search must use nonrigid subsets or modules beyond length five.

# Automatic line recurrence and compact checkpoints

Status: verified-computationally and tested

Field: `GF(2)`

Module convention: right modules, paths multiply left-to-right

The presentation runner now has a completion-safe generic Claim-57/58 screen:
it constructs one exact Boolean flat-family quotient, tests affordable line
modules from both vertices, and closes the complete family only when the exact
coordinate-rank lower bound is positive. A miss continues to the prior exact
pipeline.

The positive regression is P9666 homogeneous orbit 35:

| Raw tails | Flat tails | Selected line | Source | Rank lower bound |
|---:|---:|---|---:|---:|
| `2^46` | `2^22` | `[0,1]` | `0` | `1` |

Verification program:
[`verify.py`](../../experiments/cartan-determinant-counterexample/automatic-line-recurrence-regression/verify.py)

Machine-readable output:
`data/cartan-determinant-counterexample/automatic-line-recurrence-regression/certificate.json`

Two companion exact/QPA regressions add P9666 orbits 33 and 34, each with
`2^21` flat tails among `2^43` raw tails and recurrence multiplicity one:
[`verify.py`](../../experiments/cartan-determinant-counterexample/p9666-orbits33-34-line-recurrence/verify.py).

New profile artifacts omit explicit terminal-tail integer lists while retaining
the exact staged census and count. Deep audit reconstructs those tails and now
checkpoints after every homogeneous orbit and after the exact
homogeneous-prefix cover audit. The observed old P9666 artifact was
`7,571,275,004` bytes for `278,921,216` recorded flat-tail integers.

Full interpretation and validation:
[`2026-07-30-222952-automatic-line-recurrence-and-checkpointing.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-222952-automatic-line-recurrence-and-checkpointing.md)

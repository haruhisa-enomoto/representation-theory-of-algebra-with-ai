# Cubic doubled-triangle census

Date: 2026-09-13T20:05:17+09:00
Agent: /root

Scope: the quiver a,b:0→1, c,d:1→2, e,f:2→0, with exactly one
zero rotation of each of the eight directed triangles and no other
defining relations. The [note](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-200517-cubic-triangle-and-syzygy-obstructions.md)
proves the presentation filter and the two infinity criteria.

| Global dimension | Symmetry classes | Labelled presentations |
|---|---:|---:|
| 2 | 1 | 3 |
| 3 | 8 | 72 |
| 4 | 20 | 384 |
| 5 | 33 | 768 |
| 6 | 9 | 216 |
| 7 | 3 | 72 |
| Finite total | 74 | 1515 |

Of 6561 presentations, 3063 are finite dimensional, with 140 symmetry
classes. The other 66 finite-dimensional classes have infinite global
dimension: 64 fail the graded Euler determinant condition, and two have
explicit principal-ideal syzygy cycles. The maximum dimension among the
finite-global-dimension algebras is 149; their maximum Loewy length is 14.
The enumeration does not address the possible longer-relation quotients
of the 3498 infinite-dimensional presentations.

Run from the repository root:

```text
uv run python experiments/fd-atlas-problem-resolution/cubic_triangle.py --output data/fd-atlas-problem-resolution/cubic-triangle.json
```

The engine is qpa-rust 0.1.0 through its Python binding, over Q, with
right modules and traversal-order path products. QPA supplies every
quotient basis and simple-module resolution. SymPy computes the formal
determinant from the QPA basis; its runtime version is in the JSON.
The qpa preflight passed before this session's computations.

The output contains all 140 representatives, their labelled multiplicities,
dimensions, Loewy lengths, graded determinants, exact global dimensions
and the reason for each infinity conclusion. It also contains QPA product
checks for both explicit syzygy cycles. This small deterministic output is
local and ignored by Git. The command regenerates it if missing and resumes
completed exact presentations if interrupted. A completed run has the
summary counts displayed above and no unknown or exceeded-bound cases.

Exploratory runs used bounded resolutions and were interrupted on an
infinite case before the cycle proofs were found. The final program
completed all 140 cases using those proofs and exact finite resolutions.
No finite-resolution cutoff is interpreted as a proof of infinity.

## Focused longer-relation verification

On the same quiver, the relations

    ace, acf, ade, adfbce, bde, ceb, cfb, fad, fbd

give dimension 209, global dimension 6 and Loewy length 17 over Q.
Run the focused verifier with the same software and conventions:

```text
uv run python experiments/fd-atlas-problem-resolution/cubic_triangle.py --verify-extension --output data/fd-atlas-problem-resolution/cubic-triangle-extension.json
```

This output certifies one algebra only. It is separate from the cubic
census and makes no completeness assertion about algebras with additional
longer relations. The note explains why powers of the length-six relation
cannot produce an unbounded finite-global-dimension family.

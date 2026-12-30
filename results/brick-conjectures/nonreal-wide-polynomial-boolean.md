# Boolean decomposition of the nonreal-polynomial example

Date: 2026-09-11T17:46:51+09:00
Agent: /root
Status: verified finite decomposition; scalar extension to C proved/agent

The 2,884-element wide lattice of the eight-vertex D4–D5 algebra admits a
symmetric Boolean decomposition with block dimensions and multiplicities

| Dimension | Multiplicity |
|---|---:|
| 8 | 1 |
| 6 | 23 |
| 4 | 65 |
| 2 | 28 |
| 0 | 4 |

Its rank polynomial nevertheless has four nonreal roots. The
[proof and scope](../../threads/brick-conjectures/notes/2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md)
include the finite-lattice join lemma used to enumerate candidate blocks.
This result does not settle the general Boolean-decomposition conjecture.

## Inputs and conventions

The algebra has arrows 0→1, 0→2, 0→3, 4→0, 4→5, 4→6 and 7→6, with
every path of length two zero. The input is the previously certified complete
31-module Hom table in `data/brick-conjectures/nonreal-wide-polynomial.json`.
Its [original manifest](nonreal-wide-polynomial.md) records QPA-rust 0.1.0,
right modules with row-vector arrow maps, and exact verification over Q,
F2 and F5. The session's qpa preflight passed. This continuation reuses that
completed input; it does not claim another independent algebra computation.

The maintained finite torsion reconstruction gives 2,884 torsion classes and
their brick-labelled covers. The maintained wide-heart reconstruction gives
the wide subcategories, ordered by inclusion of their indecomposable-module
sets. Sorting by `(rank, mask)` fixes certificate indices. Rank is the number
of simple objects in the wide subcategory.

## Commands and local outputs

From the repository root, with the original Hom certificate present:

```bash
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_nonreal_wide_boolean.py --generate
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_nonreal_wide_boolean.py
```

The generator uses Z3 5.0.0, QF_FD, without a timeout. The actual discovery
used the same block enumeration and solver with a 60-second diagnostic
limit, returning SAT. The certificate was transferred to its durable path
and checked without rerunning the search. The verifier uses no solver.
Python is 3.12.11. The code calls the repository's maintained combinatorial
reconstruction and certificate-checking functions; no module operations are
reimplemented.

The local, untracked outputs are:

- `data/brick-conjectures/nonreal-wide-polynomial.boolean.json`: all wide
  subcategories in certificate order and the 121 Boolean blocks, with each
  block indexed by subsets of its generators.
- `data/brick-conjectures/nonreal-wide-polynomial.boolean.verification.json`:
  the verified lattice size, rank, block distribution and solver-free status.

The verifier rebuilds the wide lattice from the original Hom table, compares
it with the certificate, and invokes `check_decomposition`. That check proves
that every wide subcategory appears exactly once, each block has the required
shifted ranks, and every Boolean cover is a strict inclusion with consecutive
ranks. It also checks that strict inclusions increase rank throughout the
finite lattice. The resulting block counts are exactly those displayed above.

The proof's scalar-extension argument transports the complete Hom table and
its reconstructed lattice from Q to C. Agreement over F2 and F5 supplies the
same finite certificate there; arbitrary positive characteristic is not claimed.
The result remains at proved/agent status, pending owner review.

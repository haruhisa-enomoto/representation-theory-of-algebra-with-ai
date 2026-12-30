# Verification of the trace-obstruction family

Date: 2026-09-13T20:48:01+09:00
Agent: /root
Status: verified-computationally over Q for N=1,2,3

The [proof](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-204815-unbounded-monomial-algebras-with-trivial-positive-trace.md)
constructs a family on a fixed five-vertex ten-arrow quiver with unbounded
dimension and A/[A,A]≅k^5, and proves that every member has infinite global
dimension. Its infinite-word input is Badkobeh–Ochem, arXiv:1811.08231v1.
This record verifies the finite patterns used in the proof.

From the repository root run:

```bash
uv run python experiments/fd-atlas-problem-resolution/verify_trace_obstruction.py \
  --output data/fd-atlas-problem-resolution/trace-obstruction.json
```

The deterministic verifier uses Python 3.12.11 and the QPA Rust port through
its Python bindings, package `qpa-rust` 0.1.0. The QPA preflight passed in
this campaign. Coefficients are rational, modules are right modules, and
paths multiply in traversal order. A vertex word encodes the consecutive
arrows between its letters; it has one fewer arrows than letters.

The JSON contains the quiver, the exact factor language through vertex
length five, three complete monomial presentations, and all products and
minimal-annihilator edges in the cycles. Its expected dimensions are
15,29,47 and Loewy lengths 2,3,4. Each cycle checks nonzero ideals, zero
products and every proper prefix. The proof uses the last cycle for all
N≥3 and establishes field independence by monomial path identities.

Data output: `data/fd-atlas-problem-resolution/trace-obstruction.json`.
No broad search or bounded-resolution inference is part of this verification.

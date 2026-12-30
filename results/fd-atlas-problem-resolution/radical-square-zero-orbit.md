# Two-loop AR-orbit verification

Date: 2026-09-13T21:49:13+09:00
Agent: /root

The computation constructs the three-dimensional algebra with one vertex,
two loops, and all quadratic paths zero. It computes τⁿS, τ^(−n)S and
ΩⁿS for n=0,…,4 over Q. Their lengths are respectively
`1,5,9,13,17`, `1,5,9,13,17`, and `1,2,4,8,16`.

The engine is qpa-rust 0.1.0 through its Python binding, using right
modules and traversal-order path products. The session's qpa preflight
passed before depending on the engine. Every term uses QPA's DTr, TrD
or first-syzygy implementation.

Run from the repository root:

```text
uv run python experiments/fd-atlas-problem-resolution/verify_radical_square_zero_orbit.py --output data/fd-atlas-problem-resolution/radical-square-zero-orbit.json
```

The output records the presentation, runtime package version and the five
exact rows. Its scope is finite and rational. The
[separate proof](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-214913-ar-growth-and-the-two-loop-test.md)
establishes the recurrence over arbitrary fields for all n.

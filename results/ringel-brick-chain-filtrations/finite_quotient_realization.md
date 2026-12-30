# Exact finite-quotient realization check

Date: 2026-10-02T20:57:37+09:00
Status: verified-computationally for linearly oriented A3 over GF(5).
This is a constructing-agent check, not an independent audit.

Run from the repository root:

`uv run python experiments/ringel-brick-chain-filtrations/finite_quotient_realization.py`

The program reads the stored QPA certificate, SHA-256
59c6982f0ea17aaaf4f6134962756d586e9b7cdd477dbf30b962537f7f64d012.
All new calculations are finite set and lattice operations.

Coverage: all 64 brick-label contraction choices, their congruence
closures (14 distinct congruences), and all 64 indecomposable supports.
For each quotient, its retained-brick sum has the exact quotient kernel
and actual-inclusion order. Every retained brick is compatible with
every fiber. Order checks cover 196 ordered pairs per quotient.
Multiplicities do not change torsion-part evaluation kernels.

Output: `data/ringel-brick-chain-filtrations/finite_quotient_realization.json`
SHA-256: 7bafa78378835d3049bacc1e2d207d1b091a249af70cded9d4ddab5b1a79b2fe.

[General finite criterion and unresolved boundary](../../threads/ringel-brick-chain-filtrations/notes/2026-10-02-205737-finite-quotient-realization-criterion.md).
The example does not prove universal exact realization.

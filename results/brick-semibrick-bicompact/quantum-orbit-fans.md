# Quantum-orbit endomorphism fans: exact verification

Date: 2026-11-11T01:35:11+09:00
Agent: OpenAI Codex
Status: verified-computationally for the three rational inputs below

The [mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-11-11-013511-finite-fans-for-small-quantum-orbit-endomorphism-algebras.md)
defines the algebras, proves the completeness criterion and explains the
extension to every characteristic-zero field.

The finite question is whether the prescribed rays give complete actual
two-term silting fans for End_R(R plus sum M_a), with
R=Q<x,y>/(x^2,y^2,yx+2xy), mx=-a n, my=n, nx=ny=0, and the three
parameter lists below. Modules are right modules, matrices act on row
vectors and paths compose in traversal order. QPA constructs the
endomorphism algebra and certifies that its defining relations are complete.

| Parameters | Algebra dimension | Rays | Maximal cones | Orthants checked |
|---|---:|---:|---:|---:|
| 1,3 | 18 | 14 | 24 | 8 |
| 1,2 | 18 | 16 | 28 | 8 |
| 1,2,4 | 28 | 50 | 212 | 16 |

Every orthant has exact normalized volume one. Every cone has determinant
of absolute value one and mutually compatible indecomposable presilting
witnesses. Every nonzero module witness has endomorphism algebra with
one-dimensional semisimple quotient, proving absolute indecomposability.

Program: [verify_quantum_orbit_fans.py](../../experiments/brick-semibrick-bicompact/verify_quantum_orbit_fans.py).
Backend: qpa-rust 0.2.1 through Python; exact rational coefficients.
SymPy is used only for integer determinants; Fraction handles volumes.
The deterministic seed for choosing maps on the fixed ray lists is
20261111. The program does not search additional g-vectors or assume
completeness from a search bound.

From the repository root, regenerate the local certificate with:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_quantum_orbit_fans.py
```

Check the saved rational differential matrices without choosing new maps:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_quantum_orbit_fans.py --verify data/brick-semibrick-bicompact/quantum-orbit-fans.json
```

Both commands completed successfully. Generation and replay are checks of
certificate construction and serialization using the same engine; they are
not independent mathematical verification.

Local data: `data/brick-semibrick-bicompact/quantum-orbit-fans.json`.
It contains the field and engine metadata, rays, differential vertex
matrices, cokernel dimensions, endomorphism and radical dimensions, all
cones and all orthant volume sums. The file remains ignored by Git; the
program and this manifest suffice to regenerate it. The timestamp changes
on regeneration.

SHA256 of this run's data:
`f01abbede300092da2a07807a695867bcc06c97114a9b59ebf099e3f930b15f0`.

This is a complete finite certificate for these inputs, not a classification
for arbitrary parameter lists or positive characteristic. No full network
conjecture is resolved by the computation.

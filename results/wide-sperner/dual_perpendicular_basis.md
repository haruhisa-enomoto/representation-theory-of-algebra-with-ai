Date: 2026-09-26T10:54:52+09:00
Agent: codex
Status: verified-computationally for the two specified F_2 algebras and rational fan rings

# Exact support constraints in the perpendicular-labelled dual basis

This calculation tests multiplication in the natural g-fan Chow ring
using the Poincare-dual basis to the gen-minimal monomials `x_G(W)`,
labelled by `W=J(G(W))`. The
[mathematical note](../../threads/wide-sperner/notes/2026-09-26-105452-dual-perpendicular-basis-obstruction.md)
defines the basis, explains the transpose rule and proves the resulting
nef and product obstructions.

| Algebra | Module rays | Maximal cones | Rank of support constraints | Space of supported linear classes |
|---|---:|---:|---:|---:|
| outfork | 8 | 32 | 2 | 6 |
| preproj_a4 | 26 | 120 | 26 | 0 |

The outfork has a non-nef supported class with opposite-rank determinant
`-40` and top self-intersection `10`. The whole five-dimensional span
containing every supported nef class satisfies `ell^2 x_2=0`, where
`x_2` is nonzero. For `preproj_a4`, 26 forbidden coefficients have a
26-by-26 coefficient matrix of determinant one. Its inverse certifies
that every supported linear multiplier is zero.

These facts concern the specified basis and multiplication construction.
They are not counterexamples to wide-Sperner or to the raising operator
of claim 43. No generic-basis assertion follows from them.

## Inputs, fields and module provenance

The categorical parent input is `data/wide-sperner/two_shadow_probe.json`,
SHA-256 `f823a53085c247f0e1630d7fde5dcaca97e22f0215ffe5cfc329adecb0c3e080`.
Its [manifest](two_shadow_probe.md) gives the presentations and complete
wide, semibrick and generator encodings. Only `outfork` and `preproj_a4`
are used here. Both are over `F_2`, with right modules and traversal-order
path products.

Python QPA (`qpa-rust` 0.1.0) computes the g-fans using the maintained
`finite_type_g_fan_qpa` library. AR knitting has no cap and exhausts at
8 and 40 indecomposables. The g-vector is the difference between the top
dimension vectors of a module and its first syzygy, calculated by QPA.
The serialized record includes all module arrow matrices, g-vectors,
Hom-to-tau tables, rigid-module indices, rays and maximal cones.

The saved modules' dimension vectors, full Hom tables and Hom-to-tau
tables agree with the parent indexing. Fan verification checks module
indecomposability, pairwise nonisomorphism, projective/simple seeds,
closure under irreducible neighbors, and the QPA g-vector and compatibility
calculations. It reconstructs the maximal cones. Replay through the same
QPA engine is a provenance and consistency check, not an independent
implementation of its module algorithms.

## Rational certificates

The Chow-ring coefficient field is `Q`; module field extension is not
asserted. SymPy 1.14.0 performs exact rational linear algebra.

The localization formula is sourced in Katz--Payne,
arXiv:math/0703672v2, with exact locators in the note. It computes
complementary-degree pairings and all required linear multiplication maps.
All pairings are nonsingular, certifying the proposed monomial bases.
Recomputing at the evaluation vectors `(1,1,1,1)` and `(1,2,3,4)` gives
identical pairings and multiplication matrices.

Each selected constraint records the old monomial degree and the two
zero-based wide indices. The verifier checks that the corresponding
containment fails, reconstructs the coefficient row, and checks both
products of the selected minor and its supplied inverse. No rank estimate
or random sample establishes the obstruction.

For the outfork the verifier additionally checks a six-column basis of
the full support kernel, the supplied inverse of the positive example's
opposite-rank matrix, its top power, and all diagonal and mixed
coefficients of the polynomial annihilator identity.

## Reproduction

Program: [dual_perpendicular_basis.py](../../experiments/wide-sperner/dual_perpendicular_basis.py).
After reproducing the parent input if needed, run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/wide-sperner/dual_perpendicular_basis.py
uv run python experiments/wide-sperner/dual_perpendicular_basis.py --verify
```

Generation and standalone verification passed. The computation is
deterministic apart from the recorded timestamp.

Output: `data/wide-sperner/dual_perpendicular_basis.json`, local and
untracked, 20522 bytes. SHA-256:
`530186581be373f0656e08639da66c02360d7592b2b3df9c9e61382c14851053`.

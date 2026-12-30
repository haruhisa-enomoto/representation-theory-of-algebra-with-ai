# Proper-waist incidence sets and finite-orbit checks

Date: 2026-09-06T06:54:28+09:00
Agent: codex
Status: verified-computationally at the stated scope

This record supports the
[P9 criterion](../../threads/finite-waist-type/notes/2026-09-06-064825-proper-waist-finiteness-criterion.md).
The unrestricted assertion is proved in that note.

## Reproduction

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python -m pytest -q tests/test_constructible_sets.py
uv run python experiments/finite-waist-type/proper_waist_finiteness.py --output data/finite-waist-type/proper-waist-finiteness.json
```

The QPA preflight and all eight library tests passed. The successful complete
example run finished at 2026-09-06T06:43:38+09:00.

Software: QPA's source-faithful Rust port through Python,
`qpa-rust 0.1.0`; SymPy 1.14.0. Polynomial calculations use QQ, with
constructible-set semantics over C. QPA module checks use F_3; the
projective and injective dimension bounds are also computed over QQ.
Modules are QPA right modules, equivalently left modules over the opposite
algebra. Paths are in traversal order and matrices act on row vectors.

Code:
- [constructible_sets.py](../../lib/constructible_sets.py)
- library tests
- [P9 experiment](../../experiments/finite-waist-type/proper_waist_finiteness.py)

Output:
`data/finite-waist-type/proper-waist-finiteness.json`.

## Symbolic results over C

For the quiver with m arrows from s to t, take a dimension-(1,1) module
with arrow coefficients a_0,...,a_(m-1). A framed simple candidate waist
has basis coefficient u!=0 at its chosen vertex. The program translates
failure of comparability with cyclic submodules into rank conditions,
projects the witnessing vector exactly, and takes the complement.

| Quiver | Source-waist locus | Sink-waist locus | Locus dimension | Orbit dimension |
|---|---|---|---:|---:|
| One arrow | Empty | a_0*u!=0 | 2 | 2 |
| Two arrows | Empty | u!=0 and (a_0,a_1)!=(0,0) | 3 | 2 |

The framed change-of-basis group has dimension 3. On the nonempty waist
locus the module endomorphism space has dimension 1, giving orbit
dimension 2.

For the one-arrow algebra, the projective and injective maxima are both
2, so the proper-waist dimension bound is 2. The other dimension vectors
of total dimension 2 are semisimple and have no proper waist. This is a
complete positive example of P9's finiteness property.

For the two-arrow Kronecker algebra, the dimension excess already proves
infinitely many module classes with proper waists in dimension (1,1).
The experiment does not enumerate all modules through its bound 4;
the infinite-family witness resolves this negative instance.

## Independent module checks over F_3

QPA checks all 3 one-arrow and all 9 two-arrow coefficient assignments.
For each module it computes its complete submodule lattice, tests
comparability by factorization of the submodule inclusions, and computes
the endomorphism space. It also checks the semisimple dimension vectors
(2,0) and (0,2) for each algebra. All 16 module checks agree with the
symbolic predicates.

The finite-field checks do not establish the C-valued orbit statements.
Those follow from the symbolic loci and the general proof's dimension
criterion.

The library tests separately cover actual projection versus its closure,
vanishing leading coefficients, multiple roots, algebraic-closure roots,
empty localizations with nilpotent equations, Boolean operations, and
Gröbner initial-ideal dimension.

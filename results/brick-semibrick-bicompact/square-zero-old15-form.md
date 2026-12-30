# Restriction form for the generic fifteen-dimensional square-zero-old family

Date: 2026-10-17T16:03:46+09:00
Agent: OpenAI coding assistant
Status: verified-computationally at the finite scope below

## Scope and mathematical dependency

The [constructing proof](../../threads/brick-semibrick-bicompact/notes/2026-10-17-160346-fifteen-dimensional-family-and-the-generation-cone.md)
normalizes the dimension-15 row to

    C_lambda=k[x,y]/(x^2,y^5,xy^2-(1+lambda)y^4),
    B=k[y]/y^5,       R=span(1,x,xy-y^3),       lambda!=0.

For lambda!=-1 it proves the old restriction list add(S,E,M,DR) and the
B-module types of Hom_R(C_lambda,N). The verifier checks the resulting
finite corner Hom tables and quadratic form, not that classification or
the parameter-uniform proof. It does not settle lambda=-1.

## Regeneration

```bash
uv run python experiments/brick-semibrick-bicompact/verify_square_zero_old15_form.py
```

- Program: `experiments/brick-semibrick-bicompact/verify_square_zero_old15_form.py`.
- Output: `data/brick-semibrick-bicompact/square-zero-old15-form.json`.
- Backend: qpa-rust 0.2.1 over exact QQ; Python 3.12.11.
- SymPy performs exact rational linear algebra only; its runtime version is
  stored in the JSON.
- All module Hom spaces are computed by QPA.
- Right row-action modules over commutative corners, hence equivalent to
  the proof's left-module corner conventions.
- Fixed matrices, no random seed, parameter sampling or search.

## Inputs and invariants

R=k[x,z]/(x,z)^2. The old modules are S, E (X=id, Z=0 on one-dimensional
top and socle), M (X=id, Z=J2 on two-dimensional top and socle), and DR.
Their source-row Hom table is

```
1 1 2 1
1 2 3 2
2 3 6 4
2 2 4 3
```

The source modules have lengths 1,...,5 over B=k[y]/y^5. The four B-modules
representing Hom_R(C,N), supplied by the symbolic proof, are

    C3, C4+C1, C5+C3+C2, C5+C2.

The checked framing table is

```
1 2  3 2
2 3  6 4
3 4  8 5
3 5  9 6
3 5 10 7
```

After eliminating the positive-definite source matrix min(i,j), the Schur
complement is 1/4 times

```
1 0 0 1
0 1 0 0
0 0 0 0
1 0 0 1
```

Its unique nonnegative null ray has old multiplicities (0,0,m,0), source
multiplicities (0,m/2,m/2,0,m/2), and dimensions (5m,4m). The checked
source-generation defect is -m/2, so this ray is outside the actual lower
branch's closed multiplicity cone. Strict positivity on that cone and
brick-finiteness are deductions in the note, not additional brute-force
calculations.

The JSON records the tables, Schur complement, null vector, defect,
versions and `all_checks_passed: true`.

## Characteristic boundary

All finite corner modules used here have partial-permutation arrow matrices.
Their intertwiner equations identify coordinates or set them to zero, so
these QQ Hom dimensions are characteristic-independent. The identification
of the four B-module types is separately proved for every lambda!=0;
the covering old restriction list requires lambda!=-1. Independent
mathematical audits remain deferred.

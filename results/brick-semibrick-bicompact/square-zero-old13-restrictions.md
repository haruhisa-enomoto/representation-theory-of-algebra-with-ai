# Corner restriction forms for the thirteen-dimensional square-zero-old models

Date: 2026-10-17T15:49:20+09:00
Agent: OpenAI coding assistant
Status: verified-computationally for the exact corner tables and forms below

## Question and exact scope

Check the finite corner Hom tables and the positive-definite multiplicity
forms used to close the dimension-13 family in
[the constructing proof](../../threads/brick-semibrick-bicompact/notes/2026-10-17-154920-six-source-types-and-the-thirteen-dimensional-models.md).
The proof concerns the two algebras with input

    C_e=k[x,y]/(x^2,y^3-e*x*y^2),       e=0,1,

old corner span(1,x,xy), and source span(1,y,y^2,xy^2).
Both full triangular algebras have dimension 13.

The verifier computes only the stated corner Hom spaces and real dimension
forms. It does not enumerate all modules, prove the source restriction
normal form, or independently audit the resulting brick-finiteness theorem.

## Regeneration and output

From the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_square_zero_old13_restrictions.py
```

- Program: `experiments/brick-semibrick-bicompact/verify_square_zero_old13_restrictions.py`.
- Output: `data/brick-semibrick-bicompact/square-zero-old13-restrictions.json`.
- Engine used: qpa-rust 0.2.1, imported as `qpa`.
- Python: 3.12.11.
- Coefficient field: exact QQ.
- Conventions: right row-action modules over commutative corner algebras;
  these agree with the left-module corner calculations after taking opposites.
- Deterministic module matrices; no sampling, retry policy or random seed.

## Inputs and checked invariants

The nonmonogenic source is B=k[y,z]/(y^3,yz,zy,z^2). Its six modules are
C1,C2,C3,D4,D5,C6. The first three have a single y-chain and z=0. The last
three have y-chain lengths (3,1),(3,2),(3,3), and z sends the first top to
the second socle. Their source-row Hom table is

```
1 1 1 2 2  2
1 2 2 3 4  4
1 2 3 3 4  5
1 2 3 4 5  6
2 3 4 5 7  8
2 4 5 6 8 10
```

The old corner is k[u,v]/(u,v)^2, with the modules DR,S. Their Hom table is
`[[3,2],[1,1]]`. Framing coefficients for the six source types are
`[[2,1],[4,2],[5,3],[6,3],[8,4],[10,5]]`.
The symmetric form on the six source multiplicities and the two old
multiplicities has positive LDL pivots

    1,1,1,1/2,3/8,1/3,1/2,1/8.

For the monogenic source k[y]/y^4, the four source modules have lengths
1,2,3,4. Their Hom table is min(i,j), and the framing coefficients are
`[[2,1],[4,2],[5,3],[6,3]]`. The full form has positive pivots

    1,1,1,1,1/2,1/8.

The JSON stores both complete symmetric matrices, all tables, the pivots,
runtime metadata and `all_checks_passed: true`.

## Characteristic and proof boundary

All input arrow actions are partial permutation matrices with entries zero
or one. Intertwiner equations therefore only identify coordinates or set
coordinates to zero; their ranks do not depend on the characteristic.
This is the symbolic justification for the all-characteristic use of the
rational tables. Positive pivots are real rational numbers, not divisions
inside the coefficient field.

Completeness of the finite restriction lists, normalization of all
coefficients, and finiteness of the upper branch are constructing-agent
arguments in the note. No independent mathematical audit was performed.

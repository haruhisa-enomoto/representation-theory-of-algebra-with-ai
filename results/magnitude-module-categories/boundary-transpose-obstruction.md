# Terminal boundary-transpose obstruction from preprojective A4

Status: verified-computationally

## Scope and conventions

Let `Pi` be the preprojective algebra of Dynkin type `A4`.  The computation
uses the quotient

```text
B=Pi/soc(Pi)
```

in QPA's right-module and path-composition conventions.  Its doubled quiver
is

```text
1 <--> 2 <--> 3 <--> 4
```

with forward arrows `a1,a2,a3`, reverse arrows `b1,b2,b3`, preprojective
relations

```text
a1 b1=0,
b3 a3=0,
b1 a1=a2 b2,
b2 a2=a3 b3,
```

and the four additional socle relations

```text
a1 a2 a3=0,
b1 a1 a2=0,
b2 b1 a1=0,
b3 b2 b1=0.
```

The same uncapped computation is run over `GF(2)`, `GF(4)`, `GF(8)`,
`GF(3)`, `GF(9)`, `GF(5)`, and `GF(25)`.
Before forming `B`, the verifier checks that each displayed length-three path
is nonzero, is annihilated on the right by every arrow, and spans the
one-dimensional socle of the corresponding indecomposable projective of
`Pi`.

For an irreducible monomorphism `M->P` ending at an indecomposable
projective, its projective-boundary label is `coker(M->P)`.  For an
irreducible epimorphism `I->N` starting at an indecomposable injective, its
normalized injective-boundary label is `tau^(-1)ker(I->N)`.

## Exact finite-field result

In every listed field, `B` has dimension 16, Loewy length 3, exactly 36
indecomposable modules, 60 irreducible-arrow occurrences, and no
projective--injective indecomposable.

There are four labels in each boundary family.  The projective-boundary
labels are the four simple modules, with dimension vectors

```text
(1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1).
```

The normalized injective-boundary labels have dimension vectors

```text
(1,1,1,0), (1,2,1,1), (1,1,2,1), (0,1,1,1).
```

The two sets are disjoint.  Among the four projective-boundary arrows, the
projective cover of the source is indecomposable in two cases and has two
indecomposable summands in two cases.

Thus boundary-label equality fails after all nonsimple
projective--injectives have been rejected at each exact finite-field scope.
The complex characteristic-zero proof, using the published AR quiver of
`Pi(A4)`, is recorded in
[`2026-08-29-213648-terminal-boundary-transpose-counterexample.md`](../../threads/magnitude-module-categories/notes/2026-08-29-213648-terminal-boundary-transpose-counterexample.md).

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_boundary_transpose_obstruction.py \
  --output data/magnitude-module-categories/boundary-transpose-obstruction.json
```

The run used the source-faithful Rust QPA port through its Python bindings at
commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The preflight's `GF(5)`
smoke computation passed before the exact runs.

Program:
[`verify_boundary_transpose_obstruction.py`](../../experiments/magnitude-module-categories/verify_boundary_transpose_obstruction.py)

The local machine-readable output is
`data/magnitude-module-categories/boundary-transpose-obstruction.json`.

# Split-local dimension-six long-Loewy exclusion over GF(2)

Date: 2026-07-22T00:53:43+09:00
Agent: codex

## Question and scope

The computation covers a normalized presentation list surjecting onto every
split local six-dimensional `GF(2)`-algebra of Loewy length at least four and
embedding dimension at least two.  The three possible radical-layer vectors
and the searched module bounds are:

| Radical layers | Presentations | Module bound | Indecomposable occurrences |
| --- | ---: | ---: | ---: |
| `(1,2,2,1)` | 252 | 5 | 8,646 |
| `(1,3,1,1)` | 64 | 4 | 8,842 |
| `(1,2,1,1,1)` | 16 | 5 | 396 |

There are 332 presentation rows and 17,884 indecomposable right-module
occurrences in total.  Every presentation has algebra dimension six.

## Result

None of the 17,884 bounded indecomposable modules is nonzero and
self-orthogonal.  Every positive self-Ext assertion was decided by finite
indecomposable syzygy closure, with no unresolved row at the 256-type and
dimension-1,024 bounds.  Thus no boundedness witness can have a summand in the
recorded module ranges.

The separate regular/injective test covers all 332 presentations without a
module-dimension cutoff.  For `P=A_A` and `I=D({}_A A)`:

- 104 presentations have `P isomorphic to I`, so `P+I` is not basic with two
  summands;
- 216 have `dim Ext^1_A(I,P)>0`;
- the remaining 12 have `Ext^1_A(I,P)=0` but
  `dim Ext^2_A(I,P)=4`.

Consequently none has a basic self-orthogonal regular/injective pair.

## Commands

From the repository root:

```bash
uv run python experiments/boundedness-counterexample/local-dimension6-layer-221-python-qpa.py \
  --bound 5 \
  --output data/boundedness-counterexample/local-dimension6-layer-221-graded-gf2.json

uv run python experiments/boundedness-counterexample/local-dimension6-layer-221-python-qpa.py \
  --nontrivial-deformations --bound 5 \
  --output data/boundedness-counterexample/local-dimension6-layer-221-filtered-gf2.json

uv run python experiments/boundedness-counterexample/local-dimension6-layer-311-python-qpa.py \
  --bound 4 \
  --output data/boundedness-counterexample/local-dimension6-layer-311-gf2.json

uv run python experiments/boundedness-counterexample/local-dimension6-layer-2111-python-qpa.py \
  --bound 5 \
  --output data/boundedness-counterexample/local-dimension6-layer-2111-gf2.json

uv run python experiments/boundedness-counterexample/local-dimension6-regular-injective-python-qpa.py \
  --output data/boundedness-counterexample/local-dimension6-regular-injective-gf2.json
```

## Conventions and software

- Engine: source-faithful Rust QPA port through the Python `qpa` binding,
  workspace API version `0.1.0`; the repository `qpa` preflight passed before
  the computation.
- Python 3.12.11; Rust 1.88.0.
- Coefficient field: `GF(2)`.
- Modules: finitely generated right modules; total vector-space dimension is
  the composition length because the algebras are split local.
- The presentation programs assert dimension six and their expected case
  counts before or during the search.  The machine artifacts contain every
  row and the exact aggregate counts.

This is a finite exclusion only.  It does not assert boundedness for arbitrary
module dimensions over these algebras.

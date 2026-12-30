# Computation: first exact pure-coresolution strata

Date: 2026-08-05T17:26:06+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Result

Two exact `GF(2)` boundaries contain no counterexample to

```text
finite global dimension + pure minimal injective coresolution
    => Auslander regular.
```

The first boundary consists of all 190 presentation strata obtained from
connected simple acyclic quivers on at most four vertices and arbitrary
admissible ideals. Among them, 143 fail simple perfection, 43 have a regular
coresolution term of the wrong grade, 2 have an indecomposable injective
summand of the wrong grade, and 2 are Auslander regular. There is no
non-Auslander purity candidate and no dimension-cap exit.

The second boundary consists of the 70 non-Auslander cases retained past the
one-Gorenstein gate in the previous exact 356,751-presentation sparse acyclic
AR-map census. All 70 fail purity inside one indecomposable injective summand
of `I^1`: 60 summands themselves have grade other than one, while the other 10
contain a proper grade-two submodule. No mixed submodule is needed.

## Scope and generation

All calculations use finitely generated right modules over `GF(2)`.

For the four-vertex boundary, vertices are placed in a fixed topological
order and every forward-arrow subset is generated. This represents every
connected simple acyclic quiver, with possible duplication from different
topological labelings. For each quiver, the program enumerates every `GF(2)`
subspace of the paths of length at least two in reduced row echelon form and
retains exactly those stable under primitive-idempotent projection and left
and right arrow multiplication. These are precisely the admissible ideals.
The count is therefore a count of labeled presentation strata, not asserted
algebra-isomorphism classes.

The gate first computes the projective dimension and grade of every simple.
For a non-Auslander case passing simple perfection, it computes the complete
minimal injective coresolution of the regular right module, decomposes every
term into indecomposable summands, and tests grades. Full submodule enumeration
is invoked only if these cheaper exact obstructions do not decide the case.
The configured term-dimension cap is 18; no four-vertex case reached it.

For the inherited boundary, the inputs are the exact survivor rows under
`data/ar-map-counterexample/*acyclic*.tsv`. Each presentation is reconstructed
from its recorded quiver and relations. Every indecomposable injective
summand's full submodule lattice is enumerated when its dimension is at most
18, followed if necessary by pair and full-term submodule lattices. Every
case is decided at the single-summand stage.

## Software and conventions

- Backend: source-faithful Rust QPA port through the Python `qpa` binding
- Port commit: `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Field: `GF(2)`
- Module side: right
- Presentations: zero-based vertices and arrow indices in stored records
- Grade computation: degree-zero `Hom(-,A)` followed by exact dimension
  shifting `Ext^i(M,A)=Ext^1(Omega^{i-1}M,A)` through the finite global
  dimension
- Compatibility gate:
  `UV_CACHE_DIR=/tmp/pure-campaign-uv-cache uv run python tools/research_preflight.py --profile qpa`
  passed, including the `GF(5)` smoke computation

## Commands

```bash
UV_CACHE_DIR=/tmp/pure-campaign-uv-cache uv run python \
  experiments/pure-coresolution-auslander-regularity/all-relations-n4-sweep.py \
  --vertices 4 --dimension-cap 18 \
  --output data/pure-coresolution-auslander-regularity/all-relations-n4-gf2.json

UV_CACHE_DIR=/tmp/pure-campaign-uv-cache uv run python \
  experiments/pure-coresolution-auslander-regularity/acyclic-survivor-purity.py \
  data/ar-map-counterexample/*acyclic*.tsv --dimension-cap 18 \
  --output data/pure-coresolution-auslander-regularity/acyclic-terminal-survivor-purity.json
```

The maintained verification programs are:

- `experiments/pure-coresolution-auslander-regularity/all-relations-n4-sweep.py`
- `experiments/pure-coresolution-auslander-regularity/monomial-n4-sweep.py`
- `experiments/pure-coresolution-auslander-regularity/acyclic-survivor-purity.py`

## Machine-readable outputs

The session produced the following ignored data files:

- `data/pure-coresolution-auslander-regularity/all-relations-n4-gf2.json`
- `data/pure-coresolution-auslander-regularity/acyclic-terminal-survivor-purity.json`

Each file records the exact command, QPA commit, field, module side, aggregate
counts, and per-presentation results. The earlier survivor TSV files remain
the presentation certificates for the second boundary.

## Limits

This is finite evidence only. It does not cover parallel arrows in the
four-vertex boundary, larger quivers, oriented cycles with finite global
dimension, other fields, or the 356,645 earlier acyclic presentations rejected
before the one-Gorenstein gate. The two Auslander cases in the four-vertex
boundary were not subjected to the full purity test because they cannot be
counterexamples to the implication under study.

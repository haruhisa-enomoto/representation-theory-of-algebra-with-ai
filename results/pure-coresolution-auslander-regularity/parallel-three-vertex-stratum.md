# Computation: three-vertex parallel-arrow stratum

Date: 2026-08-05T17:45:29+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Result

Over `GF(2)`, none of the 245 admissible-ideal presentations on connected
three-vertex forward quivers with at most two parallel arrows per vertex pair
is a non-Auslander algebra with a pure minimal injective coresolution. The
outcomes are 210 failures of simple perfection, 34 wrong-grade regular
coresolution terms, and one Auslander-regular algebra. There were no
counterexample candidates, errors, or dimension-cap exits.

## Exact scope

Vertices are labeled `0<1<2`. For each of the pairs `(0,1)`, `(0,2)`, and
`(1,2)`, the arrow multiplicity ranges independently over `0,1,2`; only
connected underlying quivers are retained. For each quiver the program
enumerates every reduced-row-echelon `GF(2)` subspace of its paths of length
at least two and retains exactly those stable under primitive-idempotent
projection and left and right arrow multiplication. This enumerates every
admissible ideal. The count is of labeled presentation strata, not asserted
algebra-isomorphism classes.

The classifier first computes every simple's projective dimension and grade.
It discards simple-perfection failures, and discards algebras satisfying the
simple/injective Auslander-regularity criterion. For the remainder it computes
the full minimal injective coresolution of the regular right module and tests
the grades of all terms and indecomposable summands before applying a
submodule-dimension cap. Submodules of individual summands, pairs, and then
whole terms are enumerated as necessary.

The six cases that would otherwise hit the cap at a 16-dimensional degree-zero
term are decided by a later term: their `I^1` has grade two instead of one.
Thus no submodule lattice was omitted in an undecided case.

## Software and conventions

- Backend: source-faithful Rust QPA port through the Python `qpa` binding
- Port commit: `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Field: `GF(2)`
- Module side: right
- Dimension cap: 10, applied only after all term and summand grade tests
- Presentation convention: zero-based vertices and arrow indices
- Compatibility gate:
  `UV_CACHE_DIR=/tmp/pure-campaign-uv-cache uv run python tools/research_preflight.py --profile qpa`
  passed, including the `GF(5)` smoke computation

## Command

```bash
UV_CACHE_DIR=/tmp/pure-campaign-uv-cache uv run python \
  experiments/pure-coresolution-auslander-regularity/parallel-n3-sweep.py \
  --max-parallel 2 --dimension-cap 10 \
  --output data/pure-coresolution-auslander-regularity/parallel-n3-gf2.json
```

The maintained verification programs are:

- `experiments/pure-coresolution-auslander-regularity/parallel-n3-sweep.py`
- `experiments/pure-coresolution-auslander-regularity/all-relations-n4-sweep.py`
- `experiments/pure-coresolution-auslander-regularity/monomial-n4-sweep.py`
- `experiments/pure-coresolution-auslander-regularity/acyclic-survivor-purity.py`

## Machine-readable output

The ignored file
`data/pure-coresolution-auslander-regularity/parallel-n3-gf2.json` records the
exact command, QPA commit, field, module side, cap, aggregate counts, and all
245 presentation records.

## Limits

This finite result does not cover three or more parallel arrows, four-vertex
parallel quivers, oriented cycles, other fields, or ideals outside the stated
three-vertex admissible-ideal scope.

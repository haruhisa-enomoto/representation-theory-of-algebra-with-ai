# The 395 convex rank-four g-fans

Date: 2026-09-06T11:39:47.189428+09:00
Agent: Codex
Mathematical status: proved/agent; not yet owner-checked
Computational status: verified-computationally at the scopes below

The canonical manuscript
contains the classification paper and its mathematical repair record.

The [standalone HTML explorer](rank-four-explorer.html) presents the argument,
all 395 classes, rotatable corner fans, mutation graphs, and module witnesses.
Its [artifact record](rank-four-explorer.md) gives regeneration instructions.

For every field k there are exactly **395** convex g-fan classes of
basic finite-dimensional k-algebras with four simple modules, under
integral fan isomorphisms preserving the unordered projective cone pair.
The same integral fans occur over every field. Every class has an explicit
elementary realizing algebra, and its four labelled rank-three corner
fans determine it. The sharp bound on primitive g-vector coordinates is two.

The audience is assumed to know two-term silting and its g-vectors.
We use right modules and `g(T)=[T⁰]−[T⁻¹]` in the ordered projective
basis. Equivalence is by coordinate permutation and simultaneous sign
reversal; the full fan, including maximal cones, is the object classified.
The [shorter proof](../../threads/g-fan-classification/notes/2026-09-06-125954-shorter-rank-four-proof.md)
uses finite silting certificates and transfer of individual string witnesses.
The [detailed proof](../../threads/g-fan-classification/notes/2026-09-06-113456-classification-of-convex-rank-four-g-fans.md)
retains the full source and algebra-expression transport evidence.

| Block ranks | Classes |
|---|---:|
| 4 | 307 |
| 3+1 | 54 |
| 2+2 | 27 |
| 2+1+1 | 6 |
| 1+1+1+1 | 1 |
| Total | 395 |

## Representatives and realizing algebras

The standalone catalog is
`data/g-fan-classification/rank-four-classification.json`.
Its 395 consecutively numbered entries contain all primitive rays,
maximal cones as zero-based ray indices, block sizes, an explicit algebra
expression, and its coordinate map to the representative. Representatives
have 8–80 rays and at most 384 maximal cones.

The catalog's `examples` dictionary supplies literal bound-quiver
presentations `B=kQ/I`. Vertices are zero-based integers. Arrows are
ordered endpoint pairs, and `zero_paths` are vertex sequences multiplied
left to right. The algebra expressions have the following meanings:

| Expression | Meaning |
|---|---|
| `example` alone | The displayed bound-quiver algebra B |
| `example` with `ordered_idempotents` | The corner eBe, where e is their sum; the list orders its projective basis |
| `opposite: true` | Take the opposite of that corner |
| `field: k` | The coefficient field as a rank-one algebra |
| `direct_product` | The product of the two displayed factor algebras |

For `algebra_to_representative`, the stored permutation p and sign s send
an algebra-coordinate ray v to the representative ray w with
`w_i=s v_(p_i)`. The verifier evaluates every expression using the corner
and product fan theorems and checks that map against the stored fan.

All 307 connected examples have QPA module certificates and the proved
string field transfer. The product expressions also use seven explicit
rank-three literature presentations. Those entries are marked
`proved/literature` and carry source identifiers and locators. In
particular, two of them are not string algebras; their arbitrary-field
premise is Paper III's realization theorem. The final proof separates
these premises from the GF(5) coordinate checks.

## Exhaustiveness and certificate scope

The preliminary bound gives 3,786 possible primitive rays. Compatible
rank-three corners have 12,419 orbits; facet lifts and necessary algebraic
conditions leave 1,169 connected collections. Every whole collection is
exhausted by the exact completion algorithm. Necessary reduction and wall
conditions leave 307 unique fans and 862 impossibilities. Every survivor
is realized. The independently exhausted product case contributes 88.

The geometry evidence is in the
[complete corner manifest](rank-four-completion-frontier.md), with its
links to the initial ray bound and corner join. Its finite impossibility
conclusions rely on the recorded exhaustive solver runs. Geometric
verifiers check emitted fans and case coverage; they do not independently
prove the solver's UNSAT answers.

The algebra evidence is in the
[quadratic-string family manifest](rank-four-finite-quadratic-string.md),
[additional string manifest](rank-four-additional-string-realizations.md),
and [higher-relation manifest](rank-four-higher-string-realizations.md).
Every positive certificate proves a complete fan from actual τ-rigid
module witnesses and exact full-space coverage. No bounded exchange-graph
sample is used as a completeness premise.

The [finite silting certificate check](rank-four-silting-certificates.md)
also proves completeness from two-cone incidence at every wall. It decodes
the connected examples' specific string witnesses, so realization can use
their individual field transfer without the full field-independence theorem
for arbitrary string g-fans. The original volume checks remain valid.

## Final commands and local outputs

Follow the linked geometry and algebra manifests to regenerate their
inputs. The final matching and assembly commands, from repository root, are:

```sh
uv run python experiments/g-fan-classification/match_realized_fans.py --certificates data/g-fan-classification/rank-four-quadratic-string-0-20-gf5.json data/g-fan-classification/rank-four-quadratic-string-21-40-gf5.json data/g-fan-classification/rank-four-quadratic-string-41-80-gf5.json data/g-fan-classification/rank-four-quadratic-string-81-300-gf5.json data/g-fan-classification/rank-four-additional-string-gf5.json data/g-fan-classification/rank-four-higher-string-gf5.json --out data/g-fan-classification/rank-four-realization-matches.json
uv run python experiments/g-fan-classification/assemble_rank_four_classification.py generate data/g-fan-classification/rank-four-classification.json
uv run python experiments/g-fan-classification/assemble_rank_four_classification.py verify data/g-fan-classification/rank-four-classification.json
```

The outputs are:

- `data/g-fan-classification/rank-four-realization-matches.json`: all
  307 connected matches, 65 directly computed decomposable matches, and
  no unresolved connected candidate;
- `data/g-fan-classification/rank-four-classification.json`: all 395
  representatives and explicit realizing algebra expressions;
- `data/g-fan-classification/rank-four-classification-verification.json`:
  exact assembly, coordinate, and expression checks for all 395 classes.

Other new algebra outputs used by this record are the four
`data/g-fan-classification/rank-four-quadratic-string-INTERVAL-gf5.json`
files, with INTERVAL equal to `0-20`, `21-40`, `41-80`, and `81-300`, and
their `-verification.json` companions;
`data/g-fan-classification/rank-four-finite-quadratic-string-matches.json`;
`data/g-fan-classification/rank-four-additional-string-gf5.json` and its
`-verification.json`; and
`data/g-fan-classification/rank-four-higher-string-gf5.json` and its
`-verification.json`. The last geometry stratum adds
`data/g-fan-classification/rank-four-corner-completions-101-150.json`,
`data/g-fan-classification/rank-four-corner-completions-101-150-verification.json`,
`data/g-fan-classification/rank-four-reductions-101-150.json`, and
`data/g-fan-classification/rank-four-reductions-101-150-verification.json`;
its aggregate is `data/g-fan-classification/rank-four-frontier.json`.

Backend: Python 3.12.11, QPA Rust through Python (`qpa-rust` 0.1.0),
SymPy 1.14.0, NumPy 2.5.1, and Z3 5.0.0. Algebra computations use GF(5),
right modules, and left-to-right paths; lattice, volume, and solver
calculations are exact. Arbitrary-field conclusions use the proofs
specified above. The final catalog checks 16 labelled rank-two and
486 labelled rank-three corner fans and has coordinate bound two.
Data outputs are local and ignored by Git; the tracked programs and
manifests provide their reconstruction.

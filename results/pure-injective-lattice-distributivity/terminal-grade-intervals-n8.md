# Computation: terminal-grade interval witnesses through eight vertices

Date: 2026-08-06T10:30:19+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Result

Over `GF(2)`, every bounded poset `P` with at most eight elements whose
incidence algebra `A=KP` has all simple right modules perfect satisfies the
following local terminal-grade property:

```text
for every x in P, some interval submodule J[a,x] inside I(x) has
grade J[a,x] = pd I(x).
```

The exact stratum consists of 407 bounded posets. Of these, 304 have all
simples perfect. The computation checked 2,308 indecomposable injectives and
8,120 interval submodules over those 304 algebras, with no failure of the
displayed property.

Together with thread claims 1 and 4, and the characterization
`grade S = pd I(S)` of Auslander regularity at finite global dimension, this
implies: over `GF(2)`, if the incidence algebra of any poset with at most eight
elements has a pure minimal injective coresolution, then it is Auslander
regular. This is a finite computational implication, not a proof for all
posets or all fields.

## Method and conventions

- Engine: `qpa-rust` Python binding version `0.1.0`, after the repository QPA
  preflight passed.
- Field: `GF(2)`.
- Modules: finitely generated right modules.
- Presentation: the Hasse quiver with all parallel-path commutativity
  relations.
- Posets: all bounded isomorphism classes through eight elements, generated
  as arbitrary posets on `n-2` elements with a new minimum and maximum.
- For every simple-perfect algebra, QPA computed the projective dimension of
  each `I(x)` and the grade of every principal interval submodule `J[a,x]`.
  The record retains every interval grade and every witnessing `a`.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/pure-injective-lattice-distributivity/poset-purity-census.py \
  terminal-intervals --nmax 8 \
  --out data/pure-injective-lattice-distributivity/terminal-grade-intervals-n8.json
```

Machine-readable data:
`data/pure-injective-lattice-distributivity/terminal-grade-intervals-n8.json`
(ignored by Git; 407 rows, schema version 3).

## Scope boundary

The earlier full `n <= 8` purity-classification run was stopped because broad
submodule enumeration concentrated excessive work in a few module lattices.
The terminal-grade calculation avoids that enumeration and exactly decides
the implication `pure => Auslander regular` in the stated finite `GF(2)`
scope. It does not classify all pure eight-element posets.

The local terminal-grade property first fails at nine vertices. The surviving
global higher-grade obstruction and the two boundary examples are recorded in
[`higher-grade-interval-obstructions-n9.md`](higher-grade-interval-obstructions-n9.md).

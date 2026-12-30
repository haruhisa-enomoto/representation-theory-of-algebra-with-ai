# Paired relation-plane Loewy-four boundary over GF(2)

## Scope

Let `Q` have arrows

```text
a,b:v0->v1,    c,d:v1->v0.
```

Choose two-dimensional subspaces

```text
R0 <= span{ac,ad,bc,bd},
R1 <= span{ca,cb,da,db},
```

and quotient `GF(2)Q` by `R0`, `R1`, and every path of length four.  Each
four-dimensional path space has 35 planes, so this stratum contains
`35^2=1,225` presentations.

The computation classifies the coupled action of arrow changes
`GL(2,2) x GL(2,2)`.  It then searches every finite-global-dimension orbit
representative through total module dimension five.  Each module list is
completed by all indecomposable projectives, all indecomposable injectives,
and the nonzero first Auslander--Reiten translates `tau(S_i)` and
`tau^(-1)(S_i)`.

## Classification

There are 58 coupled arrow-change orbits.  Their Cartan determinants have
distribution

```text
-15: 2,  -7: 15,  -3: 4,  0: 8,  1: 16,  3: 4,  5: 9.
```

Finite global dimension forces the Cartan matrix to be unimodular.  Hence
the 42 representatives with determinant different from `1` cannot have
finite global dimension.  For each of the remaining 16 representatives,
QPA computes the two simple projective dimensions as `(3,2)` or `(2,3)`.
Thus exactly 16 orbits, containing 216 of the 1,225 labeled presentations,
have finite global dimension, always equal to three.

## Module search

Across the 16 orbit representatives, the completed module lists contain
1,196 indecomposable occurrences.  Every representative has exactly six
self-orthogonal types: the four projective/injective types and two first
Auslander--Reiten translates.  Every positive self- and cross-Ext assertion
is checked in degrees one through three.

Each compatibility graph has exactly four edges and maximum clique two.
Consequently this complete orbit-reduced scope contains no rank-two
boundedness counterexample.  There were no unresolved Ext decisions.

This is an arbitrary-module exclusion only through total dimension five,
with the stated projective/injective/first-translate completion.  It does
not classify modules of larger dimension.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py \
  --module-bound 5 \
  --output data/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-gf2-d5.json
```

The run used `qpa-rust` 0.1.0, Rust 1.88.0, `GF(2)`, and right modules.  The
machine-readable output records every orbit representative, orbit size,
Cartan matrix, determinant, and every searched compatibility graph.


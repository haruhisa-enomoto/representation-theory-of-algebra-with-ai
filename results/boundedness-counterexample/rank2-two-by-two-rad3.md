# Computation: two-by-two rank-two radical-cube-zero family

Date: 2026-07-21T23:38:10+09:00
Agent: codex
Status: verified-computationally

## Scope

Let `Q` have parallel arrows `a,b:1->2` and `c,d:2->1`. In the quadratic
path order

```text
ac, ad, bc, bd, ca, cb, da, db,
```

let `S` be any subset, and put

```text
A_S = GF(2)Q/(S, every cubic path).
```

All 256 labeled monomial presentations are searched through indecomposable
right modules of total dimension four. Every algebra is representation-infinite:
its radical-square-zero quotient has two Kronecker components in its separated
quiver. No general representation-type test is used.

The mask `77`, whose surviving quadratic paths are `bd` and `db`, is also
searched through indecomposable modules of total dimension six.

## Method

Python enumerates the relation masks and QPA performs quotient-algebra,
indecomposable-module, syzygy, decomposition, isomorphism, and Ext
computations. Positive self- and cross-Ext vanish only when certified by a
finite indecomposable syzygy closure. The recorded bounds are 128 syzygy types
and total syzygy dimension 512.

## Implementation and reproduction

- Program:
  `experiments/boundedness-counterexample/rank2-two-by-two-rad3-python-qpa.py`
- Reusable closure code: `lib/boundedness_qpa.py`
- Backend: `qpa-rust` Python binding version `0.1.0`
- Python: `3.12.11`
- Field and side: `GF(2)`, finitely generated right modules
- Certificate:
  `data/boundedness-counterexample/rank2-two-by-two-rad3-gf2.json`

Run from the repository root:

```bash
uv run python \
  experiments/boundedness-counterexample/rank2-two-by-two-rad3-python-qpa.py
```

Two complete runs produced byte-identical certificates with SHA-256

```text
9185f0e019a1a77fd9086ab8644ca9c0f13c4ffacce59031c5470be3c000911b
```

## Result

The complete dimension-four sweep gives:

```text
presentations                       256
indecomposable occurrences      10,912
self-orthogonal occurrences         322
all-degree compatible pairs          50
maximum clique 0 / 1 / 2       121 / 110 / 25
oversized cliques                      0
unresolved closures                    0
```

For mask `77`, the dimension-six search finds 57 indecomposables, four
self-orthogonal types, two compatible pairs, and maximum clique size two. The
two vertices in a maximum clique both have dimension vector `[2,2]`. No
closure is unresolved.

Thus no row contains the required clique of size three. The claim is limited
to the stated module-dimension bounds.

## Canonical implications

Even with two Kronecker directions and every monomial choice of surviving
quadratic paths, the small all-degree compatibility graph remains triangle
free. This fills the natural gap between the earlier one-return-arrow family
and a general multiple-arrow search; further indiscriminate dimension growth
in this family has lower expected value than a construction designed around
finite projective dimension or another structural source of Ext vanishing.

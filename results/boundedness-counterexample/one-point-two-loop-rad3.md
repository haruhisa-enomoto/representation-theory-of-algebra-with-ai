# Computation: one-point two-loop radical-cube-zero family

Date: 2026-07-21T22:41:22+09:00
Agent: codex
Status: verified-computationally

## Scope

Let `Q` have an arrow `a:1->2` and loops `x,y:2->2`. In the quadratic path
order

```text
ax, ay, xx, xy, yx, yy,
```

let `S` be any subset, and put

```text
A_S = GF(2)Q/(S, every cubic path).
```

All 64 labeled monomial presentations are searched through indecomposable
right modules of total dimension four. Each algebra is representation-infinite:
its quotient obtained by killing vertex 1 and all quadratic paths is the
two-loop radical-square-zero local algebra. No general representation-type
test is used.

Three presentations receive larger targeted searches:

- mask `00`, no quadratic relations, through dimension five;
- mask `3d`, where only `ay` survives quadratically, through dimension six;
- mask `3f`, where every quadratic path is zero, through dimension six.

## Method

Python enumerates relation masks and QPA performs quotient-algebra,
indecomposable-module, syzygy, decomposition, isomorphism, and Ext
computations. Positive self- and cross-Ext vanish only when certified by a
finite indecomposable syzygy closure. The recorded bounds are 128 syzygy types
and total syzygy dimension 512.

## Implementation and reproduction

- Program:
  `experiments/boundedness-counterexample/one-point-two-loop-rad3-python-qpa.py`
- Reusable closure code: `lib/boundedness_qpa.py`
- Backend: `qpa-rust` Python binding version `0.1.0`
- Python: `3.12.11`
- Field and side: `GF(2)`, finitely generated right modules
- Certificate:
  `data/boundedness-counterexample/one-point-two-loop-rad3-gf2.json`

Run from the repository root:

```bash
uv run python \
  experiments/boundedness-counterexample/one-point-two-loop-rad3-python-qpa.py
```

Two complete runs produced byte-identical certificates with SHA-256

```text
643386d51783c4980670c940f84453230874f1f28b6d8ac6348494a437709249
```

## Result

The complete dimension-four sweep gives:

```text
presentations                       64
indecomposable occurrences       2,778
self-orthogonal occurrences        171
all-degree compatible pairs         24
oversized cliques                    0
unresolved closures                  0
```

The targeted rows are:

| Mask | Bound | Indecomposables | Self-orthogonal | Pairs | Maximum clique |
|---|---:|---:|---:|---:|---:|
| `00` | 5 | 502 | 2 | 0 | 1 |
| `3d` | 6 | 64 | 6 | 4 | 2 |
| `3f` | 6 | 54 | 5 | 3 | 2 |

No row contains a clique of size three, and no closure is unresolved. The
claim is limited to the stated module-dimension bounds.

## Canonical implications

Adding a source vertex to a two-loop local core does not create the required
three-way compatibility in this complete small monomial Loewy-length-three
scope. The `3d` case gives the richest small compatibility graph, but its
larger search still has clique number two. Another Loewy-layer enlargement of
the same construction is less attractive than a different all-degree Ext
mechanism.

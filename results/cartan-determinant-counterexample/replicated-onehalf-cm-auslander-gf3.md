# Four-layer replicated one-half-CY boundary over `GF(3)`

## Status

Verified-computationally for replication indices `m=0,1,2,3`.  The
four-layer host (`m=3`) is genuinely `5`-Gorenstein and CM-finite, but its
CM-Auslander algebra has Cartan determinant `1`, not `-1`.  This is an
obstruction result, not a Cartan counterexample.

## Presentation

The base algebra is

```text
A = k(u --y--> v, x:u->u)/(x^2).
```

For `m>=0`, its `m`-replicated algebra has vertices `u_i,v_i` for
`0<=i<=m`, loops `x_i` at `u_i`, arrows `y_i:u_i->v_i`, and connecting
arrows `z_i:v_i->u_(i+1)`.  In QPA's left-to-right path convention the
relations are

```text
x_i^2 = 0,
z_i y_(i+1) = 0,
y_i z_i x_(i+1) = x_i y_i z_i,
z_i x_(i+1) y_(i+1) z_(i+1) = 0.
```

The last family is imposed whenever both connecting arrows exist.  These are
the quiver relations obtained from the lower-triangular replicated matrix
algebra with `A` on the diagonal and `DA` on the first subdiagonal.

## Exact results

| Replication `m` | Host dimension | `det C(host)` | Gorenstein dimension | Nonprojective CM indecomposables | `det C(CM-Aus)` |
|---:|---:|---:|---:|---:|---:|
| 0 | 5 | 2 | 1 | 1 | 1 |
| 1 | 15 | 4 | 2 | 3 | 1 |
| 2 | 25 | 8 | 4 | 6 | 1 |
| 3 | 35 | 16 | 5 | 10 | 1 |

For `m=3`, the ten nonprojective CM modules occur in the interval order

```text
[0,3], [1,3], [2,3], [3,3], [0,0],
[0,1], [0,2], [1,1], [1,2], [2,2].
```

Their dimension vectors in the vertex order
`u_0,v_0,u_1,v_1,u_2,v_2,u_3,v_3` are

```text
(1,1,2,1,2,1,2,1)  (0,0,1,1,2,1,2,1)
(0,0,0,0,1,1,2,1)  (0,0,0,0,0,0,1,1)
(1,1,1,0,0,0,0,0)  (1,1,2,1,1,0,0,0)
(1,1,2,1,2,1,1,0)  (0,0,1,1,1,0,0,0)
(0,0,1,1,2,1,1,0)  (0,0,0,0,1,1,1,0).
```

Each is indecomposable, is a fifth syzygy, and is `Omega`-periodic of period
one.  Closing the four layer-seed syzygies under every one-dimensional
`Ext^1` class produces exactly these ten modules; a second pass certifies
closure.  Their stable Hom matrix equals their `Ext^1`-dimension matrix and
has only zero-one entries.  Together with the eight indecomposable
projectives they give an `18` by `18` Hom matrix of determinant `1`.

The projective dimensions of the eighteen CM-Auslander simples, in the same
generator order, are

```text
5, 5, 4, 3, 2, 2, 2, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2.
```

Thus the CM-Auslander algebra has global dimension `5` and Cartan
determinant `1`.

## Command and environment

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa --json

UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/replicated-onehalf-cm-auslander/verify.py \
  --output data/cartan-determinant-counterexample/replicated-onehalf-cm-auslander-gf3.json
```

The QPA preflight passed.  The verifier used right modules over `GF(3)` and
the QPA Python binding to the Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The complete machine-readable
output is
`data/cartan-determinant-counterexample/replicated-onehalf-cm-auslander-gf3.json`.

## Reproducibility boundary

The verifier asserts the presentations, dimensions, Cartan determinants,
Gorenstein dimensions, periodic CM modules, extension closure, exact Hom and
stable-Hom matrices, CM-Auslander determinant, and all simple projective
dimensions.  It does not enumerate the ambient module category.

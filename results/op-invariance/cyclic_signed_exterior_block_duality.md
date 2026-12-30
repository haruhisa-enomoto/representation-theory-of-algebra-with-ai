# Signed exterior block duality on four canonical automata

Exact arithmetic proves reversal invariance of

```text
tr product_i (Lambda^k E_(s_i) + q Lambda^k U_(s_i))
```

for every word and every `k>=1` on the canonical automata of affine `A2`,
paw, diamond, and `K4`.

The new positive-degree scopes are:

| graph | states | transition semigroup | recurrent degrees |
|---|---:|---:|---:|
| affine `A2` | 16 | 77 | `k<=3` |
| `K4` | 35 | 2,358 | `k<=3` |
| diamond | 56 | 8,361 | `k<=4` |
| paw | 60 | 9,030 | `k<=4` |

Every recurrent SCC block either has an invertible Laurent transport pairing
with its reversed dual or belongs to one of these exact symmetric kernel
chains:

```text
K4 degree 2:       36 -> 12 -> 0
diamond degree 2:  74 -> 8  -> 0
paw degree 2:      77 -> 10 -> 4 -> 0
```

The verifier reconstructs the automata from the small-root recursion,
enumerates the finite transition semigroups and exterior SCCs, verifies all
formal transport equations over `Q(q)`, and checks the determinant
certificates:

```text
uv run python experiments/op-invariance/cyclic_signed_exterior_block_duality.py
```

Machine-readable expected output:
`data/op-invariance/cyclic_signed_exterior_block_duality.json`.

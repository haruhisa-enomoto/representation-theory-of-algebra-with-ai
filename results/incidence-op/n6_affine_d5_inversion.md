# Six-point incidence roots as an affine-D5 inversion set

Date: 2026-07-12T11:05:27+09:00

Command: `bash tools/uv-run python experiments/incidence-op/n6_affine_d5_inversion.py`

Conventions: `q(x)=x^T C x/2`; vertex coordinates are
`(e0,e1,e2,e3,e4,e5)`; simple-reflection indices in the word are
zero-based.

The columns of the unimodular basis matrix are

```text
alpha0=e0-2e1-e2-e3-3e4-e5
alpha1=e4, alpha2=e1, alpha3=e2, alpha4=e3, alpha5=e5.
```

Its determinant is `-1`. The transformed Gram graph has edges
`0-2, 1-2, 1-3, 1-4, 2-5`, hence is affine `D5`.

The exact finite-D5 reduction gives 20 positive roots, distributed by
the coefficient `s=x0+x4` as `5,12,3` for `s=0,1,2`. Splitting `s`
between `x0,x4` gives `5+2*12+3*3=38` vertex-basis roots.

The following affine-D5 word has length 38:

```text
1 2 1 3 1 2 4 1 2 3 1 4 5 2 0 1 2 3 1 4 1 2 0 3 1 5 2 0 1 2 3 1 4 1 2 0 3 1
```

Its 38 root-sequence entries are positive and pairwise distinct, so the
word is reduced. Their set equals exactly the 38 transformed incidence
roots. Thus the indecomposable-root set is `Inv(w)`.

Exact subword dynamic programming, deduplicating integral 6-by-6 Weyl
matrices, gives

```text
|[e,w]| = 172800
Bruhat length histogram = reverse(n6 quotient-closed size profile).
```

The equality holds in all 39 coefficients. Equivalently, for this case

```text
R_Q(q) = sum_(u <= w) q^(38-length(u)).
```

The independently computed profile is read from
`data/incidence-op/canonical_matrix_transpose_battery.json` (SHA-256 `32b11b0c6e7bbdabff21e8cb99274034629b33c8d9622ca5e02e37b5dccc9988`).

## Exact checks

- `change_of_basis_is_unimodular`: `True`
- `gram_is_affine_D5`: `True`
- `finite_D5_has_40_roots`: `True`
- `finite_D5_has_20_positive_roots`: `True`
- `vertex_root_count_is_38`: `True`
- `all_vertex_roots_positive_in_affine_basis`: `True`
- `word_length_is_38`: `True`
- `root_sequence_is_positive`: `True`
- `root_sequence_is_distinct`: `True`
- `module_roots_equal_inversion_set`: `True`
- `bruhat_interval_cardinality_is_172800`: `True`
- `bruhat_length_histogram_reverses_Q_profile`: `True`

## Why representation-directedness alone is insufficient

For `k(1->2->3)/(length-two path)`, the natural A3-coordinate module
roots are the three simples together with `(1,1,0)` and `(0,1,1)`.
There is no sincere root. The set is not an A3 inversion set: it contains
`(1,1,0)` and `(0,0,1)` but omits their root sum `(1,1,1)`, whereas a
finite Weyl inversion set is closed under root addition. Therefore the
sincere/directing (equivalently here, tilted) hypothesis is genuinely doing
work in the six-point phenomenon.

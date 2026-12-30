# Pretorsion-incidence obstruction to OP

Date: `2026-07-11T20:11:20+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/pretorsion_incidence_obstruction.py`

Rows are quotient-closed classes, columns are submodule-closed classes,
and an entry is one exactly for a pretorsion pair.  Already for `A2`
the `6 x 6` matrix has rational rank `5`.  Its determinant remains zero
after weighting a pair by `q^|T cap F|`, by the product of variables in
`T cap F`, or even by an independent variable for the full middle
subcategory `T cap F`.

The quotient by equal partner neighbourhoods does not repair the route:
the multisets of rank-generating polynomials of its fibers already differ
for the hereditary `A3` fork, the lollipop, and outward `D4`.

| case | size | pairs | incidence ranks mod 2/3/5/1000003 | distinct Q/S neighbourhoods | fiber profiles match | filtered ranks match |
|---|---:|---:|---|---|---|---|
| `A2_hereditary` | 6 | 17 | 5/5/5/5 | 5/5 | yes | yes |
| `A3_linear_hereditary` | 24 | 155 | 15/15/15/15 | 16/16 | yes | yes |
| `A3_linear_rad2` | 18 | 91 | 13/13/13/13 | 14/14 | yes | yes |
| `A3_fork_hereditary` | 24 | 163 | 14/14/14/14 | 14/14 | **no** | **no** |
| `lollipop_rad3` | 20 | 91 | 9/9/9/9 | 12/11 | **no** | **no** |
| `A4_linear_hereditary` | 120 | 2073 | 53/53/53/53 | 63/63 | yes | yes |
| `A4_alternating_hereditary` | 120 | 2441 | 43/43/43/43 | 44/44 | yes | yes |
| `A4_one_flip_hereditary` | 120 | 2297 | 46/46/46/46 | 49/50 | **no** | **no** |
| `commutative_square` | 168 | 3325 | 62/62/62/62 | 78/78 | yes | yes |
| `A5_linear_hereditary` | 720 | 38227 | 214/214/214/214 | 294/294 | yes | yes |
| `D4_0in_hereditary` | 192 | 6305 | 50/50/50/50 | 50/50 | **no** | **no** |
| `D4_1in_hereditary` | 192 | 5353 | 58/58/58/58 | 63/70 | **no** | **no** |
| `D4_2in_hereditary` | 192 | 5353 | 58/58/58/58 | 70/63 | **no** | **no** |
| `D4_3in_hereditary` | 192 | 6305 | 50/50/50/50 | 50/50 | **no** | **no** |

Thus the unweighted incidence, its middle-weighted versions, and the
canonical equal-neighbourhood/degree-filtration repairs do not yield a
nondegenerate Q/S pairing.  Any pretorsion-based continuation must retain
strictly more trace/reject data than the pair relation and its middle.

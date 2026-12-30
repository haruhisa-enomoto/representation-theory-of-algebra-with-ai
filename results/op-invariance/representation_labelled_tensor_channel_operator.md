# Representation-labelled tensor-channel operator

Date: 2026-07-16T06:06:53+09:00
Command: `bash tools/uv-run python experiments/op-invariance/representation_labelled_tensor_channel_operator.py`
Conventions: right modules over GF(2); zero-based QPA indecomposable indices; stable Hom blocks use the oracle source-to-target convention modulo maps through injectives; L_A=U J_A and R_B=J_B V; the external filtered operator is linearized over F_1000003 and graded by kept-set rank; modular full rank certifies nonzero determinant over Q
Scope: the exact hard cores crossing `7961`, loop `1991`, mixed hereditary D5 `519186`, and the first `n=11` three-branch commutative-square core `1934`. This is a mechanism discriminator, not a census.

## Exact filtered ranks

| case/core | relative dimension | prefix/suffix profiles | linear tensor rank | all-fork rank | partial inverses |
|---|---:|---:|---:|---:|---|
| `crossing`/7961 | 19 | 20/20 | 18 | 19 | yes |
| `loop_two_exits`/1991 | 7 | 8/8 | 7 | 7 | yes |
| `D5_hereditary`/519186 | 41 | 42/42 | 41 | 41 | yes |
| `comm_square`/1934 | 13 | 14/14 | 13 | 13 | yes |

For each kept rank, the linear operator is the generic weighted block-dimension matrix of the unreduced domains

    (L_A J_x)(s,m) tensor (J_y R_B)(m,t).

The displayed generic ranks are exact: the Q/S feature ranks give upper bounds over `Q`, and the recorded deterministic specialization over `F_1000003` attains them. Whenever the final block is square and full, the script constructs its modular inverse and checks both products are identity. In the relative projector bases these are exactly `XY=p` and `YX=q` on the named finite core.

Loop, mixed D5, and the `n=11` three-branch commutative square are already full for the linear tensor domains. Crossing has exactly one missing dimension, at kept rank five. Its Q relation is `[1, -1, 0, 0, -1, 1]` on states `[6424, 6920, 6928, 7432, 7440, 7936]`; its S relation is `[1, 0, -1, -1, 0, 1]` on states `[1561, 2585, 3097, 4633, 5145, 6169]`.

The quadratic correction can now be chosen without inspecting the crossing control. For every prefix channel `x` and middle vertex `m`, sum the products of the dimensions of all unordered pairs of source blocks `(s_1,m),(s_2,m)`; dually sum all unordered pairs of target blocks `(m,t_1),(m,t_2)` for every suffix channel. Subtract the value at the common top on each shore. This is the second elementary symmetric function of each block-dimension vector, summed with coefficient one over all labels.

On the crossing rank-five block, the resulting total Q and S vectors are `[-6, -6, -6, -6, -6, -5]` and `[-5, -6, -6, -6, -6, -6]`. Each pairs to `1` with its displayed rectangle relation. Their outer product raises the block rank from `5` to `6`; all ranks together are `19/19`, and the exact modular inverse passes both composition checks. The JSON records every individual fork label with nonzero pairing.

For every named fibre, the script also verifies coordinatewise that each prefix/suffix block embeds in the corresponding common-top block. Hence each top-centered fork vector is the Euler characteristic of the induced two-term second-cross-effect complex.

## Direct hammock-boundary pairing no-go

On the representation-directed controls the script reconstructs, for every original quiver vertex, Scheuer's canonical isomorphism from the projective boundary of its hammock poset to the injective boundary. It uses the exact component-nonzero orders and the characterizing zero component-Hom condition; every reconstruction is unique. The resulting direct coefficient candidates have the following total filtered ranks.

| case | relative dimension | fixed middle, all labels paired | transported middle, all labels paired | transported middle only |
|---|---:|---:|---:|---:|
| `crossing` | 19 | 0 | 0 | 5 |
| `D5_hereditary` | 41 | 0 | 0 | 20 |
| `comm_square` | 13 | 0 | 0 | 7 |

Thus the object-level hammock isomorphism is far too sparse to be the missing linear cross-shore operator. Pairing all three labels gives the zero operator; transporting only the intermediate label still has ranks `5/19`, `20/41`, and `7/13`. A successful hammock construction must retain the full vector-space functor and its adjunction maps, not decategorify first to Scheuer's boundary permutation.

## Coordinate-word saturation no-go

On crossing the nonempty coordinate-word semigroup has exactly `22` stable ideals, and every element has a representative of length at most `2`. Nevertheless all full-sandwich profiles `L M R`, simultaneously over the entire semigroup and the empty-word identity, have only `5` Q types and the same number of S types, in the recorded four-state groups. Therefore no deeper word in coordinate ideals can repair crossing after both sandwiches have been multiplied.

## Status boundary

This construction is exact finite-control interpolation, not a conservation theorem. The quadratic fork *feature and its coefficient one normalization* are now uniform and relabeling-invariant, and the verified inclusions realize it as a relative exterior-cross-effect complex. Thus the former crossing-specific fork-selection gap is removed on the tested controls. The independent coefficients of the linear tensor channel are still chosen by finite interpolation, and no theorem proves that the all-fork update has full rank on every common core. The exact next gate is to identify the relative cross-effect complex with the *vector-space-category* hammock adjunction maps and construct a universal cross-shore pairing satisfying the filtered partial-inverse equations. The canonical boundary-object permutation alone is now refuted for this purpose.

# Representation-directed n=14: five-simple cyclic controls

Date: 2026-07-16T08:06:52+09:00

Command: `bash tools/uv-run python experiments/op-invariance/representation_directed_n14_five_cyclic.py`

Conventions: right modules; bound-quiver paths are written left-to-right; profiles use kept-set cardinality; quotient closure uses traces from arbitrary direct sums and submodule closure uses joint kernels; symbolic thin modules have identity maps on their listed active arrows.

| presentation | indecomposables | Hom graph | Q/S profile | GF(2)/GF(3) |
|---|---:|---|---|---|
| `five_cycle_1_plus_4` | 14 | contains a cycle | `[3]_q^2 [4]_q^2 [5]_q` | exact match |
| `five_cycle_2_plus_3` | 14 | acyclic | `[3]_q^2 [4]_q^2 [5]_q` | exact match |
| `pendant_square_long` | 14 | contains a cycle | `[3]_q^2 [4]_q^2 [5]_q` | exact match |
| `commutative_diamond_one_pendant` | 14 | acyclic | `[1, 5, 15, 33, 57, 82, 100, 105, 96, 76, 52, 30, 14, 5, 1]` | exact match |

The three monomial cases have coefficient profile `[1, 5, 15, 33, 58, 85, 106, 114, 106, 85, 58, 33, 15, 5, 1]`.

The commutative-diamond extension has coefficient profile `[1, 5, 15, 33, 57, 82, 100, 105, 96, 76, 52, 30, 14, 5, 1]`.

The symbolic proof does not choose a field. For the monomial cases the signed-letter transition graph is acyclic, so its paths enumerate all strings and certify the absence of bands. For the diamond case the eleven standard commutative-diamond modules plus the new simple, arrow module, and surviving pendant-path module give all fourteen indecomposables. Every module is thin. Naturality imposes only scalar equalities and zero constraints, so morphism-image supports, trace coverage, joint-kernel detection, and the Hom-cycle audit are field-independent. Exhausting all `2^14` kept sets includes arbitrary direct sums. The `five_cycle_1_plus_4` and `pendant_square_long` presentations each contain a two-cycle of nonzero maps and are not representation-directed. The QPA calculations over GF(2) and GF(3) independently reproduce all counts, profiles, and directedness verdicts.

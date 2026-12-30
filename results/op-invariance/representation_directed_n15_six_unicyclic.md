# Representation-directed n=15: six-simple unicyclic controls

Date: 2026-07-16T09:07:35+09:00

Command: `bash tools/uv-run python experiments/op-invariance/representation_directed_n15_six_unicyclic.py`

Conventions: right modules; paths are written left-to-right; binomial relations are normalized to equality of their two paths; profiles use kept-set cardinality; quotient closure uses arbitrary direct-sum traces and submodule closure uses joint kernels.

## Orientation and radical-square-zero screen

The four connected triangle-free seven-edge graph shapes have minimum wedge counts `5,4,4,4`, so the size bound excludes every graph with at least seven edges.

The six unicyclic graph shapes have respectively `0,1,1,2,2,3` wedge-count-two orientation classes. Wedge-count-three cases are radical-square-zero equality cases. Of the nine wedge-count-two classes, four radical-square-zero quotients contain field-independent Hom cycles (one of those already has fifteen thin indecomposables), and one further acyclic fourteen-object quotient has no possible projective-injective endpoint pair. The remaining four quotient orientations yield twelve raw endpoint placements and eight presentations modulo graph automorphism and opposite.

## Fifteen-object profiles

| presentation | relation type | common Q/S profile | GF(2)/GF(3) |
|---|---|---|---|
| `six_cycle_internal` | monomial single path | `[3]_q^3 [4]_q^3` | exact match |
| `pentagon_pendant_from_2` | monomial single path | `[3]_q^3 [4]_q^3` | exact match |
| `pentagon_pendant_from_0` | monomial single path | `[3]_q^3 [4]_q^3` | exact match |
| `opposite_pendants_outer` | monomial single path | `[3]_q^3 [4]_q^3` | exact match |
| `opposite_pendants_diamond` | binomial diamond | `[2]_q [3]_q^3 [4]_q (q^5+q^4+q^3+2q^2+q+1)` | exact match |
| `square_tail_pendant` | monomial single path | `[3]_q^3 [4]_q^3` | exact match |
| `square_tail_diamond` | binomial diamond | `[2]_q [3]_q^3 [4]_q (q^5+q^4+q^3+2q^2+q+1)` | exact match |
| `square_tail_outer` | monomial single path | `[3]_q^3 [4]_q^3` | exact match |

The six monomial cases have coefficient profile `[1, 6, 21, 53, 105, 171, 234, 273, 273, 234, 171, 105, 53, 21, 6, 1]`.

The two binomial-diamond cases have coefficient profile `[1, 6, 21, 52, 100, 157, 207, 234, 229, 195, 144, 91, 48, 20, 6, 1]`.

Each survivor consists of the fourteen thin modules of its radical-square-zero quotient plus one thin projective-injective outsider. In a binomial case the outsider is the commutative diamond; in a monomial case it is the sole live length-two path. Naturality imposes only scalar equality and zero constraints, so the Hom-cycle and arbitrary-direct-sum trace/joint-kernel calculations are field-independent. Exhausting all `2^15` kept sets gives the displayed identities. QPA over GF(2) and GF(3) independently reproduces all module counts, distinct dimension vectors, and profiles.

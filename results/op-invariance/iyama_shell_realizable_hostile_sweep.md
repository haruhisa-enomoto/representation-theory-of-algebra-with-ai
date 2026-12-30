# Realizable hostile sweep for Iyama one-shell compression

Date: `2026-07-13T11:09:58+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/iyama_shell_realizable_hostile_sweep.py`

Conventions: right modules over `GF(2)`; Fac is the full Hom-image
Horn closure for quotients of arbitrary finite direct sums; Sub is the
independent joint-kernel Horn closure. The AR shell is extracted from
actual QPA almost-split sequences and projective radical decompositions.

- Concrete algebras: `75`.
- Connected presentations: `75`;
  presentation-isomorphism classes: `50`.
- Packet/side systems: `7098`.
- Exact packet/base/side fibers: `8534300`.
- One-shell Green collisions: `0`.
- Repeated one-shell signature groups: `811748`
  (`7365696` excess base occurrences
  beyond one representative per group, aggregated over packet/side systems).
- Support-only shell collisions: `172`.

| group | cases/classes | packet sides | exact fibers | Green collisions | support-only collisions |
|---|---:|---:|---:|---:|---:|
| `A5_monomial_quotients` | 54/30 | 2848 | 240688 | 0 | 128 |
| `branched_Dynkin_quotients` | 8/7 | 494 | 163604 | 0 | 20 |
| `chiral_binomial_meshes` | 3/3 | 2816 | 7937112 | 0 | 0 |
| `one_point_extensions` | 6/6 | 630 | 144186 | 0 | 24 |
| `rejection_insertions` | 4/4 | 310 | 48710 | 0 | 0 |

The zero-extended scalar Green vector on the closed undirected one-AR-arrow
neighborhood determines the entire exact restoration fiber in this scope.
This is finite verification, not a locality theorem: the scalar values are
global principal solves and already contain remote residual information.

Support alone is insufficient. The first stored support-only collision is
included in the JSON certificate; its two bases have the same selected
vertices on the shell but different positive Green heights and different
exact restoration fibers.

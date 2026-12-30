# Rank-one socle-bridge boundary probe

Date: `2026-07-11T18:31:58+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/bridge_boundary_fiber_probe.py`

Conventions: right modules over `GF(2)`; path words are written left-to-right.
Fac uses all Hom-image spans, including generation by direct sums.  Sub uses
the independent joint-kernel criterion.  This is a fixed killer battery, not
a census.

For `I=k omega`, a module is bridge-active when multiplication by `omega` is
nonzero.  Every unrefined boundary polynomial

`H_Q^I(A;q) = sum_{C in L_Q(A), CI != 0} q^|C|`

agrees with its Sub analogue in this battery, and the zero-action closed sets
reproduce the independently known profile of `A/I`.  The stronger fiber
statistics do not survive.

| algebra | ideal | active indecs | boundary sets | exact active-set fibers | total action-rank refinement | bivariate defect `Q-S` |
|---|---|---:|---:|---|---|---|
| `A2` | `a` | 1 | 2 | yes | yes | `0` |
| `A3_out` | `a` | 2 | 12 | **no** | yes | `0` |
| `A3_out` | `b` | 2 | 12 | **no** | yes | `0` |
| `D4_out` | `a` | 5 | 144 | **no** | **no** | `-q^6 z (q + 1) (z - 1) (q^3 z^2 + q^2 z^2 - q^2 z + q z + z + 1)` |
| `D4_out` | `b` | 5 | 144 | **no** | **no** | `-q^6 z (q + 1) (z - 1) (q^3 z^2 + q^2 z^2 - q^2 z + q z + z + 1)` |
| `D4_out` | `c` | 5 | 144 | **no** | **no** | `-q^6 z (q + 1) (z - 1) (q^3 z^2 + q^2 z^2 - q^2 z + q z + z + 1)` |
| `lollipop` | `x2` | 2 | 8 | **no** | **no** | `q^5 z (z - 1)` |
| `lollipop` | `a` | 3 | 12 | **no** | yes | `0` |
| `crossing` | `ac` | 1 | 120 | yes | yes | `0` |
| `crossing` | `bd` | 1 | 120 | yes | yes | `0` |
| `bowtie` | `a1a3` | 1 | 30 | yes | yes | `0` |
| `bowtie` | `a2a4` | 1 | 30 | yes | yes | `0` |

The first exact-set failure is the outward `A3` control.  For the ideal `a`,
the bridge-active modules are the projective of dimension vector `(1,1,1)`
and the arm module `(1,1,0)`.  Their exact selected-set fiber defects are
`-q^3(1+q)^2` and `+q^3(1+q)^2`; the common two-module fiber is unchanged.
Thus the aggregate equality moves one whole block between two bridge labels.

The first failure after forgetting labels and retaining only total bridge
action rank occurs for the seven-indecomposable lollipop and `I=k*x^2`:

`H_Q(q,z)-H_S(q,z) = q^5 z(z-1)`.

Both active modules have action rank one.  Exactly one `q^5` block moves from
the one-active-module layer on the Sub side to the two-active-module layer on
the Fac side.  Setting `z=1` is the entire cancellation.  Outward `D4` gives
the larger symmetric defect

`-q^6 z(q+1)(z-1)(q^3 z^2+q^2 z^2-q^2 z+q z+z+1)`

for each arm ideal.  Hence Nakayama duality's pointwise preservation of bridge
rank cannot lift to a boundary-class bijection preserving the selected active
rank.

Crossing and bowtie have one active indecomposable for each displayed ideal,
so their exact fibers agree; they are controls, not evidence for a general
fiber theorem.  For every algebra in the battery, the collective pattern of
which displayed minimal ideals are hit agrees Q/S.  This is exactly the
annihilator-cell refinement: when all quotient profiles are already known to
match, its equality follows by Boolean inclusion-exclusion and is not an
inductive proof of the remaining all-hit faithful cell.

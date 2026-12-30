# Canonical Nakayama plus second-step boundary relay

Date: 2026-07-15T12:41:56+09:00
Command: `uv run python experiments/op-invariance/terminal_nakayama_boundary_relay.py`
Scope: the exact stored `nak2c3`, reversed-lollipop, and `loop_two_exits` terminal controls only; this is not an unbounded cyclic theorem.
Conventions: right modules; terminal charge is `(-1)^(|C|+s(C))`; `tau` maps a nonprojective mesh endpoint to its AR translate; `hat_tau=tau union nu`, where `nu` is the genuine module Nakayama bijection on projectives.

## Rule fixed before the killer

For a positive Q-terminal anchor `C+` with positive S-terminal image `D+=hat_tau(C+)`, and an adjacent negative packet differing at `x`, the relay replaces the raw coordinate `hat_tau(x)` by `rho(x)=tau(hat_tau(x))`. Unique relay endpoints are reserved first; only their complement is then removed by free projective-wall toggles.

| control | Q/S terms | relays | residual Q -> S | free internal Q wall | free internal S wall |
|---|---:|---:|---|---|---|
| `nak2c3` | 4/4 | 2 | `[53, 58, 61, 62] -> [53, 58, 61, 62]` | `[]` | `[]` |
| `lollipop_dual` | 6/2 | 1 | `[122, 123] -> [107, 123]` | `[0]` | `[]` |
| `loop_two_exits` | 192/8 | 0 | `[] -> []` | `[1, 2]` | `[4, 5]` |

## Exact relay rows

| control | source `C- -> C+` | coordinate `x` | raw coordinate | relay coordinate | mechanism | target `D- -> D+` |
|---|---|---:|---:|---:|---|---|
| `nak2c3` | `53 -> 61` | 3 | 2 | 3 | `internal_tau_second_step` | `53 -> 61` |
| `nak2c3` | `58 -> 62` | 2 | 3 | 2 | `internal_tau_second_step` | `58 -> 62` |
| `lollipop_dual` | `123 -> 122` | 0 | 2 | 4 | `unique_injective_socle_boundary` | `123 -> 107` |

The raw negative images in all three displayed rows are nonterminal; the second step repairs them. Every positive anchor has exactly one valid adjacent relay under the stated rule. In the lollipop row, `2->4` is the unique injective-socle boundary arrow and becomes the unique projective-top boundary arrow after reversal; the two strict defects are both one. The Nakayama rows use an internal tau second step instead.

## Hall and boundary diagnostics

| control | reachability matchings | minimum-distance matchings | Nakayama is one | boundary defects |
|---|---:|---:|---|---|
| `nak2c3` | 2 | 1 | yes | `[1, 1, 1, 1]` |
| `lollipop_dual` | 2 | 2 | yes | `[1, 1, 1, 1]` |
| `loop_two_exits` | 6 | 6 | yes | `[1, 1, 1, 1, 1, 1]` |

All top/socle defects are strictly positive (in fact one), and the canonical Nakayama bijection is a directed-reachability perfect matching. Hall plus distance and defect data do not by themselves select it: lollipop has two equal-distance matchings and the loop has six. The module Nakayama datum is therefore essential.

This verifier reads the Nakayama labels from its input certificate; it checks their combinatorial consequences but does not derive them from module tops and injective socles. That module-theoretic provenance was checked separately in QPA.

The two-cycle Nakayama has exactly two accidental TQ anti-isomorphisms and lollipop has none. The canonical total translation is not a TQ anti-isomorphism in either control; the certificate uses the edge-dependent second-step formula instead.

The priority qualification is essential on lollipop. Coordinate `0` freely pairs the entire Q terminal family, including the reserved interval `123(-) <-> 122(+)`. A literal free-first contraction would erase that relay. The certificate proves the anchor-priority decomposition, not confluence among all terminal matchings.

## Loop killer

The loop control has no charge-preserving positive raw anchor, hence no relay row. Its full Q family is freely toggled by either projective 1 or 2, and its full S family by either projective 4 or 5. The Nakayama-compatible choices are `(1,4)` and `(2,5)`. Thus both terminal currents contract before transport; the reduced map is the unique zero map. No label-based choice is asserted.

All assertions above are exact integer/set checks against the input artifact identified by SHA-256 in the JSON certificate.

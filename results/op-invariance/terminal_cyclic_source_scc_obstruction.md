# Cyclic source-SCC terminal obstruction

Command: `uv run python experiments/op-invariance/terminal_cyclic_source_scc_obstruction.py`

Conventions: binary loop-free exact translation incidence; projective wall `V-dom(tau)`; kept-set profile; terminal sign `(-1)^(|C|+#sinkSCC(C))`.

The fixed presentation has one source SCC, namely all four vertices, projective wall `{2}`, forward and reverse full coverage, and positive additive vector `h=(1,2,1,2)`.

| side | profile | wall packets | charges | wall charge | legal wall toggles |
|---|---|---|---|---:|---|
| Q | `[1, 1, 2, 1, 1]` | `[13, 14]` | `[1, 1]` | 2 | `[]` |
| S | `[1, 1, 2, 1, 1]` | `[11, 13]` | `[1, 1]` | 2 | `[]` |

Every wall-fiber kappa is nonzero on the Q side, so neither the source projective nor any later single coordinate gives an Euler cylinder. The involution `0<->2, 1->1, 3->3` identifies the presentation with its reversal, so reversal balance and the equal profile survive.

This is an abstract exact-TQ/positive-additive obstruction only.  It has transitive triangles and a forbidden two-cycle under the current A0--A4 realizability filters; no algebra or AR realization is claimed.

Date: 2026-07-15T13:06:33+09:00
Agent: codex
Type: proof
Strand: terminal wall-charge and Nakayama relay
Related strands: signed Morse cancellation

# Addendum: full-complement confluence on the first branching boundary

The main note
`2026-07-15-130305-codex-linear-branching-boundary-morse-and-confluence-obstruction.md`
proved commutation for the fixed branch and ordinary-complement contractions.
This addendum records the stronger exhaustive matching check on their entire
one-toggle graph after anchor reservation.

On reversed lollipop, reserve the handed interval masks `{122,123}`.  The
remaining signed current is

```text
-[114]+[115]+[118]-[119]+[120]+[121]-[124]-[125].
```

Its Hamming-one sign graph has exactly six edges:

```text
114(-)->115(+)  at coordinate 0,
114(-)->118(+)  at coordinate 2,
119(-)->115(+)  at coordinate 2,
119(-)->118(+)  at coordinate 0,
124(-)->120(+)  at coordinate 2,
125(-)->121(+)  at coordinate 2.
```

The branch four-set has no sign edge to the ordinary-complement four-set.  The
first four displayed edges form `K_{2,2}`, while the last two are isolated
edges.  Hence there are exactly two maximal matchings, both complete:

```text
{114/115, 119/118, 124/120, 125/121},
{114/118, 119/115, 124/120, 125/121}.
```

The second is the global coordinate-`2` matching.  Therefore **every** maximal
greedy matching after reserving the anchor has the same empty complementary
residual, not merely the two preselected contraction orders.

The reservation is essential.  Before removing `{122,123}`, there are three
anchor-to-complement sign edges

```text
114(-)->122(+)  at coordinate 3,
123(-)->115(+)  at coordinate 3,
123(-)->121(+)  at coordinate 1,
```

in addition to the handed edge `123(-)->122(+)`.  Thus the first branching
control gives a genuine anchor-priority confluence result: the priority removes
actual critical overlap, and the entire remaining graph then has unique empty
residue.

The regenerated exact certificate is in
`data/op-invariance/terminal_branching_boundary_morse.json` under
`controls.lollipop_dual.anchor_priority_chain_map`.  It is reproduced by

```bash
uv run python experiments/op-invariance/terminal_branching_boundary_morse.py
```

## Proposed ledger changes

1. When adding the reversed-lollipop result to row 70, state the strong form:
   after anchor reservation the full complement has exactly two maximal
   matchings, both complete, so its residual is uniquely empty.
2. Record the three explicit anchor-to-complement edges as the reason the
   priority is mathematical rather than merely procedural.
3. Keep the loop obstruction from the main note separate: the lollipop full
   complement is confluent, whereas the next three-exit cube is not confluent
   under arbitrary greedy matching.

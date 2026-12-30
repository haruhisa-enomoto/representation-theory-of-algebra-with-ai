# Terminal wall-charge same-shore matching probe

Date: 2026-07-15

Command:

```bash
uv run python experiments/op-invariance/terminal_wall_charge_scc_probe.py
```

The probe exhausts all killed packets only on the seven targeted exact
controls named below, in both orientations.  The defining cone-cover
coefficient agrees with the sink-SCC formula on every packet.

| control | side | wall terms | charge | projective first: involution / no-toggle | raw tau first: involution / failures | wall-first residual: pairs / critical |
|---|---:|---:|---:|---:|---:|---:|
| A2 | Q | 0 | 0 | yes / 0 | yes / 0 | 0 / 0 |
| A2 | S | 0 | 0 | yes / 0 | yes / 0 | 0 / 0 |
| inward_A3 | Q | 0 | 0 | yes / 0 | yes / 0 | 0 / 0 |
| inward_A3 | S | 8 | 0 | yes / 0 | yes / 0 | 4 / 0 |
| D4_star | Q | 96 | 0 | yes / 0 | yes / 0 | 48 / 0 |
| D4_star | S | 0 | 0 | yes / 0 | yes / 0 | 0 / 0 |
| lollipop_dual | Q | 6 | 0 | yes / 0 | yes / 0 | 3 / 0 |
| lollipop_dual | S | 2 | 0 | yes / 2 | yes / 0 | 1 / 0 |
| kx4 | Q | 0 | 0 | yes / 0 | yes / 0 | 0 / 0 |
| kx4 | S | 0 | 0 | yes / 0 | yes / 0 | 0 / 0 |
| nak2c3 | Q | 4 | 0 | yes / 4 | yes / 0 | 2 / 0 |
| nak2c3 | S | 4 | 0 | yes / 4 | yes / 0 | 2 / 0 |
| loop_two_exits | Q | 192 | 0 | yes / 0 | no / 4 | 96 / 0 |
| loop_two_exits | S | 8 | 0 | yes / 0 | yes / 0 | 4 / 0 |

For inward A3, the Q side has no terminal wall-containing lethal term.
The S side has eight.  They form four sign-reversing pairs under the
single toggle of vertex `3`; `mu=-1` is preserved in every pair.  Thus
both wall charges are zero even though no termwise cross-shore pairing is
possible.

Projective toggles alone leave two critical packets on the reversed
lollipop and four on each side of the 2-cycle Nakayama control.  Continuing
along the full tau characteristics cancels them all.  Deleting their wall
contacts does not uniformly produce a wall-free terminal term, so the
existing wall-free reversal theorem does not already pair this residue.

The raw pointwise first-toggle rule along tau strings is not an involution
on the Q side of loop-with-two-exits.  For
`B_E={0,4,5,6,7,8,9} union E`, `E subset {1,2}`, vertex `10` is first
legal, while for `C_E=B_E union {3}` vertex `3` is first legal and returns
to `B_E`.  The packet `C_E union {10}` has full zone and wall contact but
no dead vertex, so legality of the earlier toggle changed through the full
ladder hammock.  Giving all projective coordinates priority repairs this
fixed control; it is not asserted as a universal pointwise theorem.

The kept-size grading check is
`LP(-1)=(-1)^n*(total full-zone charge)` on every displayed side.

For each wall-terminal family the output also tests the naive pointwise
first legal toggle and the residual-coordinate matching, first on the
projective wall and then along all tau strings.  The latter matchings are
checked directly for sign reversal and for acyclicity in both the legal
toggle graph and the full induced Boolean Hasse graph.  Legal-graph
acyclicity is the lexicographic lemma; full-Hasse acyclicity and absence of
wall-first critical packets are only verified on this fixed battery.
Critical packets, wall/SCC contexts, and wall-free-core reversal tests are
recorded in the JSON certificate.

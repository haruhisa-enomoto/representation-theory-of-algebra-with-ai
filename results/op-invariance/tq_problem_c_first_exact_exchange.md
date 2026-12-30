# First exact aggregate Problem-C exchange

Core shape `(2,3)|()`, coupled b-masks `3` and `5`.
All `48` source/occupancy trajectories per orientation and cell were
resolved exactly: every run exits, dies, or reaches an exact
period-two state. There is no iteration cutoff.

| b-mask | forward outcomes | reverse outcomes | max step | exchange |
|---:|---|---|---:|---|
| 3 | `{'cycle': 10, 'death': 20, 'exit': 18}` | `{'cycle': 8, 'death': 20, 'exit': 20}` | 5 | `(f_3-f_2)(1-f_5)=0` |
| 5 | `{'cycle': 8, 'death': 20, 'exit': 20}` | `{'cycle': 10, 'death': 20, 'exit': 18}` | 5 | `(f_4-f_5)(1-f_3)=0` |

For each cell the profile counters agree at occupancies
`s=0,1,2,5`. At each of `s=3,4`, their signed difference is the
displayed exchange. Exhaustive evaluation at all eight doors gives
zero in every case.

Verdict: **EXACT DOOR IDENTITIES VERIFIED FOR BOTH CELLS**.

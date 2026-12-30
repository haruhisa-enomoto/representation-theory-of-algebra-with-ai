# All inter-block orbits on `(2,L)|()`

The exact profile classification and closed door polynomial were
verified for every `3<=L<=10`. There is no iteration cap.

| L | occupancies | trajectories | statuses | max step | formula checks |
|---:|---:|---:|---|---:|---:|
| 3 | 32 | 48 | `{'complete': 9, 'cycle': 4, 'death': 7, 'exit': 28}` | 4 | 48 |
| 4 | 64 | 128 | `{'complete': 21, 'cycle': 6, 'death': 22, 'exit': 79}` | 4 | 112 |
| 5 | 128 | 320 | `{'complete': 49, 'cycle': 8, 'death': 61, 'exit': 202}` | 4 | 256 |
| 6 | 256 | 768 | `{'complete': 113, 'cycle': 10, 'death': 156, 'exit': 489}` | 4 | 576 |
| 7 | 512 | 1792 | `{'complete': 257, 'cycle': 12, 'death': 379, 'exit': 1144}` | 4 | 1280 |
| 8 | 1024 | 4096 | `{'complete': 577, 'cycle': 14, 'death': 890, 'exit': 2615}` | 4 | 2816 |
| 9 | 2048 | 9216 | `{'complete': 1281, 'cycle': 16, 'death': 2041, 'exit': 5878}` | 4 | 6144 |
| 10 | 4096 | 20480 | `{'complete': 2817, 'cycle': 18, 'death': 4600, 'exit': 13045}` | 4 | 13312 |

Every closed polynomial is invariant under reversal of the long-chain
door word. Together with the exact formula proved in the note, this
gives Problem C for this family at every `L>=3`.

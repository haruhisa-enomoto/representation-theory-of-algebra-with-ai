# Terminal wall-priority perfectness counterexample

Date: 2026-07-15

Command:

```bash
uv run python experiments/op-invariance/terminal_wall_priority_counterexample.py --max-n 6
```

The connected acyclic binary exact translation-incidence presentation

```text
0 -> 1 -> 2 -> 3,
tau(0)=3, tau(2)=0, tau(3)=1
```

has projective wall `{1}` and exactly one terminal wall packet
`C={1,2,3}`.  It has `Dead(C)={3}`, one sink SCC `{3}`, and signed
charge `+1`.  The wall-priority characteristic order is `1,3,0,2`,
but no one-coordinate toggle of `C` is another terminal wall packet.
The staged matching therefore has the singleton critical residue `{C}`.

The exact projective-fiber coefficient is `kappa=-1` for nonwall core
`{2,3}` and sink-SCC parity one; after the universal sign factor its
fiber charge is `+1`.  Reversal is isomorphic under `i -> 3-i`, so this
residue is reversal-paired rather than internally cancellable.

The witness is not asserted to be an AR quiver: the full packet has
dead vertices `{0,3}`, so it fails the A0-A4 full-coverage tier.  It is
also incompatible with positive additivity: the empty mesh at `0` with
`tau(0)=3` would force `h(0)+h(3)=0`.  It is therefore
an exact translation-incidence counterexample to universal matching
perfectness, not an algebra or OP counterexample.

## Exhaustive topologically labelled sector

| n | exact connected | wall terms occur | projective residue | full residue | nonzero wall charge | A0-A4 | A0-A4 wall terms | A0-A4 full residue |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 3 | 12 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| 4 | 156 | 2 | 1 | 1 | 1 | 26 | 0 | 0 |
| 5 | 3942 | 24 | 8 | 8 | 7 | 296 | 4 | 0 |
| 6 | 180498 | 417 | 93 | 93 | 75 | 5193 | 38 | 0 |

The first failure has four vertices.  Every A0-A4 presentation through
six vertices still has a perfect wall-priority full-characteristic
matching; that bounded fact is evidence only, not a theorem.

## Forward-full-coverage discriminator

Forward full coverage means exactly that the full packet has no dead
vertex on the displayed orientation.  It imposes neither reverse full
coverage nor the no-transitive-triangle condition.

| n | forward full coverage | wall terms occur | projective residue | nonzero wall-fiber kappa |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 0 |
| 3 | 5 | 0 | 0 | 0 |
| 4 | 48 | 0 | 0 | 0 |
| 5 | 917 | 7 | 0 | 0 |
| 6 | 32703 | 129 | 0 | 0 |

All `33,674` forward-full-coverage presentations in
the displayed scope cancel
already at the projective stage; all their wall-fiber kappa coefficients
vanish.  This is a bounded exact discriminator, not an unbounded theorem
and not a realizability claim.

# Cyclic Nakayama OP sweep

Date: 2026-07-07
Time: 15:03 JST

Script: `scripts/python/cyclic_nakayama_op_sweep.py`

Machine-readable outputs:

- `data/cyclic_nakayama_op_sweep_2026-07-07.json`
- `data/cyclic_nakayama_op_sweep_2026-07-07-large_low_loewy.json`

## Scope

Algebras are oriented cyclic Nakayama algebras:

```text
1 -> 2 -> ... -> n -> 1,    rad^L = 0
```

with `L >= 3`.  Therefore every case is non-radical-square-zero and has a
non-Dynkin quiver.  These algebras are representation-finite for a clean
structural reason: they are Nakayama algebras.

All computations are over `GF(2)` using the QPA AR-knitting backend.

## Results

Successful matched cases: 35/35.

For every row:

```text
profile_Q(A) = profile_Q(A^op) = profile_S(A).
```

Every row also passed the expected total-count check:

```text
sum profile = (L + 1)^n.
```

Largest successful case by indecomposables: 40 indecomposables
(`cyclic_nakayama_n4_L10`).

Largest successful profile sum: 78125 (`cyclic_nakayama_n7_L4`).

## Completed range

The first run completed all rows through:

- `n=2..4`, `L=3..10`;
- `n=5`, `L=3..7`.

The supplemental low-Loewy run completed:

- `n=6`, `L=3..5`;
- `n=7`, `L=3..4`;
- `n=8`, `L=3`.

The attempted `n=5,L=8` row was too slow for the naive closure enumerator and
was interrupted without negative evidence.

## Takeaway

Together with the previous non-rad2 loop/exit sweep, the evidence is no longer
concentrated in radical-square-zero algebras.  Cyclic Nakayama gives a clean,
infinite, non-Dynkin, non-rad2 family where OP holds across all tested finite
instances.

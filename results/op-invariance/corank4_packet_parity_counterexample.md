# Counterexample to packet formula (2)

Date: `2026-07-12T23:46:26+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/corank4_packet_parity_counterexample.py`

The algebra is the representation-finite gentle algebra
`general_m4_00018` from the old census, used here only as a hostile test:

```text
3 -a1-> 2,   3 -a2-> 4 -a3-> 1,   4 -a4-> 3,
a2 a4 = a4 a1 = 0.
```

The no-band string certificate is field-independent and gives exactly
16 indecomposables.
QPA over `GF(2)` reconstructs the full AR mesh.

Its folded chain sigma-orbit has occurrence word

```text
[8, 5, 12, 9, 15, 14, 8, 11, 12, 2, 15]
```

and the exact values are

```text
Q packet = 4,   S packet = 4,
foreign crossings = 1,
self crossings = 4,
old formula RHS = 3.0.
```

Thus formula (2) predicts `3` but the genuine packet is `4=4`.
The missing unit is the self-exit excess:

```text
q5_diag(Q) = 2,
q5_diag(S) = 2,
corrected RHS = foreign + self/2 + q5_diag - 1 = 4.
```

The complete signed ordered-pair E1 matrices nevertheless agree entrywise
(`0` mismatches).  On the bad orbit the
diagonal entry is `3=3` and its one off-diagonal entry is `1=1`, whose row
sum is the correct packet value `4`.  Therefore the refutation kills only
the uncorrected crossing formula, not the ordered-pair matrix route or
`W4tot` balance.

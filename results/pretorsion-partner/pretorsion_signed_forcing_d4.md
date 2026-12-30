# Signed forcing for hereditary `D4`

Generated: 2026-07-20T17:51:01+09:00

Exact command: `bash tools/uv-run python experiments/pretorsion-partner/pretorsion_signed_forcing_probe.py`

All computations use the retained complete `GF(2)` pretorsion censuses.
A forcing arrow means inclusion of principal cover congruences; the
listed cover arrows are the transitive reductions.

| case | `|PT|` | covers `+/-` | signed congruences | strict forcing relations | `|Con PT|` | collisions | strict length monotonicity |
|---|---:|---:|---:|---:|---:|---:|---|
| D4_0in_hereditary | 6305 | 16452/15872 | 24 | 103 | 5792 | 0 | yes |
| D4_1in_hereditary | 5353 | 12964/12764 | 24 | 109 | 4632 | 0 | yes |
| D4_2in_hereditary | 5353 | 12764/12964 | 24 | 109 | 4632 | 0 | yes |
| D4_3in_hereditary | 6305 | 15872/16452 | 24 | 103 | 5792 | 0 | yes |

In every orientation all 24 signed labels are distinct, no `+M` and
`-M` are comparable, and every strict forcing relation increases the
composition length. Opposite orientations agree under module duality
and sign exchange (including the arm relabeling in the mixed pair).

For the hub-source orientation the only distinct equal-annihilator
modules are the faithful roots `M11[1111]` and `M12[1112]`.
Their principal quotient class counts give an explicit separator:

| label | quotient classes |
|---|---:|
| `+M11[1111]` | 5473 |
| `-M11[1111]` | 6049 |
| `+M12[1112]` | 5793 |
| `-M12[1112]` | 5297 |

## Hub-source forcing covers

Here the hub is vertex 4 and the arrows are `4 -> 1,2,3`.
The full relations and all other orientation tables are in the JSON artifact.

| source | covers |
|---|---|
| `+M1[0001]` | +M3[0011], +M5[0101], +M8[1001], -M3[0011], -M5[0101], -M8[1001] |
| `+M2[0010]` | — |
| `+M3[0011]` | +M6[0111], +M9[1011], -M6[0111], -M9[1011] |
| `+M4[0100]` | — |
| `+M5[0101]` | +M6[0111], +M10[1101], -M6[0111], -M10[1101] |
| `+M6[0111]` | +M11[1111], +M12[1112], -M11[1111] |
| `+M7[1000]` | — |
| `+M8[1001]` | +M9[1011], +M10[1101], -M9[1011], -M10[1101] |
| `+M9[1011]` | +M11[1111], +M12[1112], -M11[1111] |
| `+M10[1101]` | +M11[1111], +M12[1112], -M11[1111] |
| `+M11[1111]` | — |
| `+M12[1112]` | — |
| `-M1[0001]` | — |
| `-M2[0010]` | +M3[0011], -M3[0011] |
| `-M3[0011]` | -M6[0111], -M9[1011] |
| `-M4[0100]` | +M5[0101], -M5[0101] |
| `-M5[0101]` | -M6[0111], -M10[1101] |
| `-M6[0111]` | +M12[1112], -M11[1111], -M12[1112] |
| `-M7[1000]` | +M8[1001], -M8[1001] |
| `-M8[1001]` | -M9[1011], -M10[1101] |
| `-M9[1011]` | +M12[1112], -M11[1111], -M12[1112] |
| `-M10[1101]` | +M12[1112], -M11[1111], -M12[1112] |
| `-M11[1111]` | — |
| `-M12[1112]` | — |

## Verification

- The cover list is reconstructed from all fixed-half rank-one middle changes.
- Every cover label is propagated through every meet and join image interval;
  transitive closure then gives the exact signed forcing preorder.
- The stored `A2` and equioriented `A3` forcing tables are exact controls.
- The `0/3`-in and `1/2`-in tables satisfy opposite-algebra duality exactly.

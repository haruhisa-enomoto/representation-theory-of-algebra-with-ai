# Ordered E1 on exhaustive acyclic translation-incidence quivers

- Date: 2026-07-13
- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`
- Data: `data/op-invariance/acyclic_tq_ordered_e1_audit.json`
- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py --ordered-e1-audit-only`
- Convention: valuation one; `E=-M2-M3+M5+M6`; S arrows are transposed back into the original ordered sigma-orbit coordinates.

The equality-orbit generator exhausts connected acyclic binary translation-incidence presentations through the stated vertex bound. Counts retain labeled topological-order duplication. `A5_positive_additive` is the exact rational-witness-positive subfamily of `A0_A4`; negative LP verdicts are not symbolic certificates.

## Matrix audit by structural tier

| tier | structures | defined | equal | mismatching structures | undefined | ordered entries | mismatching entries |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A0_A4` | 5520 | 5520 | 5520 | 0 | 0 | 163357 | 0 |
| `A5_positive_additive` | 8 | 8 | 8 | 0 | 0 | 29 | 0 |
| `CBHR_no_transitive_triangle` | 48947 | 48947 | 48947 | 0 | 0 | 1462464 | 0 |
| `H1_H2` | 8 | 8 | 8 | 0 | 0 | 29 | 0 |
| `brenner_nonempty` | 33838 | 33837 | 33837 | 0 | 1 | 2023964 | 0 |
| `translation_incidence` | 184610 | 184608 | 184608 | 0 | 2 | 9677781 | 0 |

## Hook/satellite sectors

| tier | sector | ordered pairs | nonzero on at least one side | mismatches |
|---|---|---:|---:|---:|
| `A0_A4` | `chain_L0_1_diagonal` | 26997 | 0 | 0 |
| `A0_A4` | `chain_L0_1_foreign_chain` | 126204 | 0 | 0 |
| `A0_A4` | `chain_L0_1_foreign_cyclic` | 0 | 0 | 0 |
| `A0_A4` | `chain_L2_diagonal` | 2302 | 0 | 0 |
| `A0_A4` | `chain_L2_foreign_chain` | 7567 | 0 | 0 |
| `A0_A4` | `chain_L2_foreign_cyclic` | 0 | 0 | 0 |
| `A0_A4` | `chain_L3_diagonal` | 92 | 92 | 0 |
| `A0_A4` | `chain_L3_foreign_chain` | 191 | 100 | 0 |
| `A0_A4` | `chain_L3_foreign_cyclic` | 0 | 0 | 0 |
| `A0_A4` | `chain_L4_diagonal` | 2 | 2 | 0 |
| `A0_A4` | `chain_L4_foreign_chain` | 2 | 2 | 0 |
| `A0_A4` | `chain_L4_foreign_cyclic` | 0 | 0 | 0 |
| `A0_A4` | `chain_Lge5_diagonal` | 0 | 0 | 0 |
| `A0_A4` | `chain_Lge5_foreign_chain` | 0 | 0 | 0 |
| `A0_A4` | `chain_Lge5_foreign_cyclic` | 0 | 0 | 0 |
| `A0_A4` | `cyclic_hook_diagonal` | 0 | 0 | 0 |
| `A0_A4` | `cyclic_hook_foreign_chain` | 0 | 0 | 0 |
| `A0_A4` | `cyclic_hook_foreign_cyclic` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_L0_1_diagonal` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_L0_1_foreign_chain` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_L0_1_foreign_cyclic` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_L2_diagonal` | 5 | 0 | 0 |
| `A5_positive_additive` | `chain_L2_foreign_chain` | 4 | 0 | 0 |
| `A5_positive_additive` | `chain_L2_foreign_cyclic` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_L3_diagonal` | 8 | 8 | 0 |
| `A5_positive_additive` | `chain_L3_foreign_chain` | 8 | 0 | 0 |
| `A5_positive_additive` | `chain_L3_foreign_cyclic` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_L4_diagonal` | 2 | 2 | 0 |
| `A5_positive_additive` | `chain_L4_foreign_chain` | 2 | 2 | 0 |
| `A5_positive_additive` | `chain_L4_foreign_cyclic` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_Lge5_diagonal` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_Lge5_foreign_chain` | 0 | 0 | 0 |
| `A5_positive_additive` | `chain_Lge5_foreign_cyclic` | 0 | 0 | 0 |
| `A5_positive_additive` | `cyclic_hook_diagonal` | 0 | 0 | 0 |
| `A5_positive_additive` | `cyclic_hook_foreign_chain` | 0 | 0 | 0 |
| `A5_positive_additive` | `cyclic_hook_foreign_cyclic` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L0_1_diagonal` | 250500 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L0_1_foreign_chain` | 1160116 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L0_1_foreign_cyclic` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L2_diagonal` | 11898 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L2_foreign_chain` | 38072 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L2_foreign_cyclic` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L3_diagonal` | 594 | 594 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L3_foreign_chain` | 1224 | 250 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L3_foreign_cyclic` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L4_diagonal` | 30 | 30 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L4_foreign_chain` | 28 | 4 | 0 |
| `CBHR_no_transitive_triangle` | `chain_L4_foreign_cyclic` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_Lge5_diagonal` | 2 | 2 | 0 |
| `CBHR_no_transitive_triangle` | `chain_Lge5_foreign_chain` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `chain_Lge5_foreign_cyclic` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `cyclic_hook_diagonal` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `cyclic_hook_foreign_chain` | 0 | 0 | 0 |
| `CBHR_no_transitive_triangle` | `cyclic_hook_foreign_cyclic` | 0 | 0 | 0 |
| `H1_H2` | `chain_L0_1_diagonal` | 0 | 0 | 0 |
| `H1_H2` | `chain_L0_1_foreign_chain` | 0 | 0 | 0 |
| `H1_H2` | `chain_L0_1_foreign_cyclic` | 0 | 0 | 0 |
| `H1_H2` | `chain_L2_diagonal` | 5 | 0 | 0 |
| `H1_H2` | `chain_L2_foreign_chain` | 4 | 0 | 0 |
| `H1_H2` | `chain_L2_foreign_cyclic` | 0 | 0 | 0 |
| `H1_H2` | `chain_L3_diagonal` | 8 | 8 | 0 |
| `H1_H2` | `chain_L3_foreign_chain` | 8 | 0 | 0 |
| `H1_H2` | `chain_L3_foreign_cyclic` | 0 | 0 | 0 |
| `H1_H2` | `chain_L4_diagonal` | 2 | 2 | 0 |
| `H1_H2` | `chain_L4_foreign_chain` | 2 | 2 | 0 |
| `H1_H2` | `chain_L4_foreign_cyclic` | 0 | 0 | 0 |
| `H1_H2` | `chain_Lge5_diagonal` | 0 | 0 | 0 |
| `H1_H2` | `chain_Lge5_foreign_chain` | 0 | 0 | 0 |
| `H1_H2` | `chain_Lge5_foreign_cyclic` | 0 | 0 | 0 |
| `H1_H2` | `cyclic_hook_diagonal` | 0 | 0 | 0 |
| `H1_H2` | `cyclic_hook_foreign_chain` | 0 | 0 | 0 |
| `H1_H2` | `cyclic_hook_foreign_cyclic` | 0 | 0 | 0 |
| `brenner_nonempty` | `chain_L0_1_diagonal` | 244159 | 0 | 0 |
| `brenner_nonempty` | `chain_L0_1_foreign_chain` | 1724927 | 0 | 0 |
| `brenner_nonempty` | `chain_L0_1_foreign_cyclic` | 0 | 0 | 0 |
| `brenner_nonempty` | `chain_L2_diagonal` | 9329 | 0 | 0 |
| `brenner_nonempty` | `chain_L2_foreign_chain` | 44004 | 0 | 0 |
| `brenner_nonempty` | `chain_L2_foreign_cyclic` | 0 | 0 | 0 |
| `brenner_nonempty` | `chain_L3_diagonal` | 394 | 394 | 0 |
| `brenner_nonempty` | `chain_L3_foreign_chain` | 1107 | 344 | 0 |
| `brenner_nonempty` | `chain_L3_foreign_cyclic` | 0 | 0 | 0 |
| `brenner_nonempty` | `chain_L4_diagonal` | 19 | 19 | 0 |
| `brenner_nonempty` | `chain_L4_foreign_chain` | 24 | 4 | 0 |
| `brenner_nonempty` | `chain_L4_foreign_cyclic` | 0 | 0 | 0 |
| `brenner_nonempty` | `chain_Lge5_diagonal` | 1 | 1 | 0 |
| `brenner_nonempty` | `chain_Lge5_foreign_chain` | 0 | 0 | 0 |
| `brenner_nonempty` | `chain_Lge5_foreign_cyclic` | 0 | 0 | 0 |
| `brenner_nonempty` | `cyclic_hook_diagonal` | 0 | 0 | 0 |
| `brenner_nonempty` | `cyclic_hook_foreign_chain` | 0 | 0 | 0 |
| `brenner_nonempty` | `cyclic_hook_foreign_cyclic` | 0 | 0 | 0 |
| `translation_incidence` | `chain_L0_1_diagonal` | 1261631 | 0 | 0 |
| `translation_incidence` | `chain_L0_1_foreign_chain` | 8218852 | 0 | 0 |
| `translation_incidence` | `chain_L0_1_foreign_cyclic` | 0 | 0 | 0 |
| `translation_incidence` | `chain_L2_diagonal` | 35780 | 0 | 0 |
| `translation_incidence` | `chain_L2_foreign_chain` | 157322 | 0 | 0 |
| `translation_incidence` | `chain_L2_foreign_cyclic` | 0 | 0 | 0 |
| `translation_incidence` | `chain_L3_diagonal` | 1112 | 1112 | 0 |
| `translation_incidence` | `chain_L3_foreign_chain` | 2988 | 804 | 0 |
| `translation_incidence` | `chain_L3_foreign_cyclic` | 0 | 0 | 0 |
| `translation_incidence` | `chain_L4_diagonal` | 42 | 42 | 0 |
| `translation_incidence` | `chain_L4_foreign_chain` | 52 | 8 | 0 |
| `translation_incidence` | `chain_L4_foreign_cyclic` | 0 | 0 | 0 |
| `translation_incidence` | `chain_Lge5_diagonal` | 2 | 2 | 0 |
| `translation_incidence` | `chain_Lge5_foreign_chain` | 0 | 0 | 0 |
| `translation_incidence` | `chain_Lge5_foreign_cyclic` | 0 | 0 | 0 |
| `translation_incidence` | `cyclic_hook_diagonal` | 0 | 0 | 0 |
| `translation_incidence` | `cyclic_hook_foreign_chain` | 0 | 0 | 0 |
| `translation_incidence` | `cyclic_hook_foreign_cyclic` | 0 | 0 | 0 |

## Per-vertex exhaustive scope

| n | connected | CBHR | A0-A4 | A5 positive | H1-H2 | undefined | mismatching |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |
| 3 | 12 | 10 | 4 | 1 | 1 | 0 | 0 |
| 4 | 156 | 100 | 26 | 0 | 0 | 0 | 0 |
| 5 | 3942 | 1718 | 296 | 1 | 1 | 0 | 0 |
| 6 | 180498 | 47117 | 5193 | 6 | 6 | 2 | 0 |

**Verdict:** Every defined ordered E1 matrix agrees with its reversal in all 184610 exhaustive acyclic translation-incidence presentations. Undefined fed-set cases number 2 in the raw tier and 0 after CBHR; no CBHR, A0-A4, positive-additive, or H1-H2 mismatch occurs.

This is an adversarial computation, not proof of the AR ordered-E1 theorem. The complete smallest undefined/mismatch certificates, if any, are stored in the paired JSON.

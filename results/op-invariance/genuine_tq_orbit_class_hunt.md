# Genuine translation-quiver orbit-class hunt

- Date: 2026-07-13
- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`
- Data: `data/op-invariance/genuine_tq_orbit_class_hunt.json`
- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py`

The generator assigns multiplicities to equality-orbits of ordered pairs under `mult(y->x)=mult(tau(x)->y)`. Thus every generated object and its reversal satisfy the translation-incidence axiom by construction. Brenner's convention additionally requires every nonprojective mesh to be nonempty; that strengthened subfamily is counted separately. Exhaustive counts are labeled topological presentations, not isomorphism classes.

## Exhaustive multiplicity-free scope

| n | connected incidence TQs | Brenner nonempty TQs | A0-A4 | A5 | H1-H2 | asymmetric |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 1 | 0 | 0 | 0 |
| 3 | 12 | 5 | 4 | 1 | 1 | 0 |
| 4 | 156 | 49 | 26 | 0 | 0 | 0 |
| 5 | 3942 | 926 | 296 | 1 | 1 | 0 |
| 6 | 180498 | 32857 | 5193 | 6 | 6 | 0 |

## Exhaustive multiplicity-at-most-two scope

| n | connected incidence multiquivers | nonempty meshes | unvalued Brenner TQs | with a multiple arrow | asymmetric |
|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 2 | 1 | 2 | 0 |
| 3 | 52 | 22 | 5 | 40 | 0 |
| 4 | 1972 | 678 | 49 | 1816 | 0 |
| 5 | 197780 | 58486 | 926 | 193838 | 0 |

## Constrained random scope

| scope | trials | connected incidence structures | nonempty meshes | unvalued Brenner TQs | A0-A4 | A5 | H1-H2 | asymmetric |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| multiplicity-free | 200000 | 1967 | 21 | 21 | 3 | 0 | 0 | 0 |
| multiplicity <= 2 | 150000 | 3162 | 195 | 30 | 7 | 0 | 0 | 0 |

## Diagonal q5 self-exit parity rails

`actual` is the full `op_packet` fed-set count. `rail` ignores only incoming blockers belonging to foreign sigma-orbits; all wall, fold, same-orbit, and uniqueness exclusions remain. Thus the last two columns isolate genuinely ambient suppression from rail-intrinsic rejection.

| scope | tier | structures | L>=5 chain orbits | undefined | actual mismatches | rail mismatches | Q/S actual totals | Q/S ambient suppressed |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| exhaustive | `A0_A4` | 5520 | 0 | 0 | 0 | 0 | 0/0 | 0/0 |
| exhaustive | `A5` | 8 | 0 | 0 | 0 | 0 | 0/0 | 0/0 |
| exhaustive | `H1_H2` | 8 | 0 | 0 | 0 | 0 | 0/0 | 0/0 |
| exhaustive | `brenner_nonempty` | 33838 | 1 | 0 | 0 | 0 | 1/1 | 0/0 |
| exhaustive | `translation_incidence` | 184610 | 2 | 0 | 0 | 0 | 2/2 | 0/0 |
| random | `A0_A4` | 3 | 0 | 0 | 0 | 0 | 0/0 | 0/0 |
| random | `brenner_nonempty` | 21 | 0 | 0 | 0 | 0 | 0/0 | 0/0 |
| random | `translation_incidence` | 1967 | 8 | 0 | 0 | 0 | 8/8 | 0/0 |
| fixed AR | `fixed_AR_corpus` | 16 | 23 | 0 | 0 | 0 | 23/23 | 0/0 |
| hostile AR | `certified_hostile_AR` | 2 | 4 | 0 | 0 | 0 | 5/5 | 0/0 |
| cyclic TQ CE | `certified_cyclic_TQ_counterexample` | 1 | 1 | 0 | 1 | 0 | 0/1 | 1/0 |

The two certified hostile AR controls are retained separately:

| case | L>=5 chain orbits | Q/S actual totals | Q/S rail totals | Q/S ambient suppressed | mismatches |
|---|---:|---:|---:|---:|---:|
| `general_m4_00018_packet_fold` | 2 | 3/3 | 3/3 | 0/0 | 0 |
| `general_m4_00197_periodic_feeder` | 2 | 2/2 | 2/2 | 0/0 | 0 |

The actual self-exit theorem fails in the recorded scope. The smallest stored witness is scope `certified_cyclic_TQ_counterexample`, tier `certified_cyclic_TQ_counterexample`, case `q5_self_exit_tq_counterexample`, `n=6`, orbit `0`, with `Q/S=0/1`. The complete certificate is in the paired JSON.

The independent malformed-witness audit found `0` valid TQs among the `68` old asymmetric records. All real controls satisfy TQ, reversed TQ, A5, H1, and H2.

**Verdict:** No ladder-profile asymmetry found among the genuine connected acyclic translation quivers in the recorded scopes.

No theorem is inferred beyond these exact exhaustive/random scopes.

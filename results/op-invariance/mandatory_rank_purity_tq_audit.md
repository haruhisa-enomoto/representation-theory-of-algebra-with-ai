# Mandatory-cell rank-purity translation-quiver audit

Date: `2026-07-15T08:47:51+0900`

Command: `uv run python experiments/op-invariance/mandatory_rank_purity_tq_audit.py`

Runtime: `304.5` seconds.

## Exhaustive exact translation-incidence sector

Binary acyclic equality-orbit presentations are counted with labelled/
topological duplication. Every connected presentation is reconstructed on
both marked sides for every final packet.

| n | connected | principal | incidence equal | rank pure | A0-A4 | A5 |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 2 | 2 | 1 | 0 |
| 3 | 12 | 12 | 12 | 12 | 4 | 1 |
| 4 | 156 | 156 | 156 | 156 | 26 | 0 |
| 5 | 3942 | 3942 | 3942 | 3942 | 296 | 1 |
| 6 | 180498 | 180498 | 180498 | 180498 | 5193 | 6 |

There is no rank-purity failure through `n=6`. In particular every
A0-A4 and every A5-positive presentation in this bounded sector passes.
This is computational evidence, not a theorem for translation quivers or
AR quivers.

## Stored asymmetric ladder corpus

The six sources contain `122` stored
profile-asymmetric records. Exact revalidation gives
`0` valid translation
quivers. All marked hypergraphs are principal and all pointwise incidence
multiplicities agree, but none of the records is cross-rank-pure.
Accordingly this corpus is malformed ladder data, not a synthetic
translation-quiver tier; its stored A0-A4 booleans do not repair the
missing defining incidence axiom.

The smallest recorded rank failure has `n=7`: at member `{4}`, the plus
owner `{3,4}` has rank two while the minus owner `{4}` has rank one. Its
exact translation defect is stored in the JSON.

## Checks

- `exact_counts_match_existing_orbit_audit`: `True`
- `all_exact_marked_hypergraphs_principal`: `True`
- `all_exact_pointwise_incidence_equal`: `True`
- `all_exact_cross_rank_pure`: `True`
- `A0_A4_counts_match_existing_orbit_audit`: `True`
- `A5_counts_match_existing_orbit_audit`: `True`
- `all_A0_A4_cross_rank_pure`: `True`
- `all_A5_cross_rank_pure`: `True`
- `malformed_corpus_122_records`: `True`
- `malformed_corpus_has_no_valid_TQ`: `True`
- `malformed_corpus_all_principal`: `True`
- `malformed_corpus_all_incidence_equal`: `True`
- `malformed_corpus_none_rank_pure`: `True`

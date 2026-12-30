# C_4-free theta lock witnesses: Lemma-X exchange feasibility

- Date: 2026-07-13  Agent: claude  Thread: wide-sperner
- Script: `experiments/wide-sperner/cfree_lock_exchange_test.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/cfree_lock_exchange_test.py`
- Data: `data/wide-sperner/cfree_lock_exchange_test_v1.json`
- Witness source: `data/wide-sperner/general_lock_shape_census_v1.json`

## Verdict

- C_4-free theta witnesses tested: 1005
- Lemma-X exchange feasible: 1005
- WITHOUT feasible exchange: **0**
- adjacent-pair directions checked: 1006; of these, 18 violate uniform avoidance (a z-candidate inside N(S)) — Conjecture U is false as a law, but the exchange search always succeeded elsewhere whenever no_exchange = 0.

## Scope

Witness-level verification (candidate minimal locks as recorded by
the shape census); not a proof for unseen shapes or occupancies.

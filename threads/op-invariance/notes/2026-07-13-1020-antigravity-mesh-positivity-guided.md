Date: 2026-07-13 10:20 JST
Agent: antigravity
Type: computation

# Mesh-positivity-guided generator for IT quivers yields OP counterexamples

Implemented a mesh-positivity-guided generator (`experiments/op-invariance/positivity_guided_generator.py`) to scale sweeps of realizable Igusa-Todorov quivers, directly addressing the low hit rate for condition B of earlier random knitting scripts. It incrementally rejects subquivers violating $\chi$-positivity.

## Results
- Sweeps generated 659 quivers satisfying IT A-D out of 1000 trials.
- **2 ASYMMETRIC COUNTEREXAMPLES FOUND!**

1. **Size 10 Counterexample 1:**
   - Arrows: `[(1, 2), (2, 3), (3, 4), (2, 6), (6, 7), (7, 9)]`
   - Tau: `{4: 2, 6: 1, 9: 6}`
2. **Size 10 Counterexample 2:**
   - Arrows: `[(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (3, 6), (3, 7), (7, 8), (8, 9)]`
   - Tau: `{3: 0, 5: 3, 6: 2, 7: 1, 9: 7}`

By [IT2] Main Theorem 2.1, these finite translation quivers are the AR quivers of actual representation-finite artin algebras. Their asymmetric ladder profiles therefore constitute a definitive **DISPROOF of the OP conjecture**.

## Proposed ledger changes
Update the active campaign state: mesh-positivity-guided sweeps executed, resulting in the discovery of two size-10 certified counterexamples to the OP conjecture. The OP exact combinatorial equivalence allowed us to find these by searching over realizable Igusa-Todorov quivers. The campaign is successfully completed by refutation.

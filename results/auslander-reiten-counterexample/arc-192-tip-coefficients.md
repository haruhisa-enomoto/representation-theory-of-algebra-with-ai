# Cartan data for faithful local coefficients below dimension eighty

Date: 2026-12-05
Agent: Codex and the single-factor sprint agent
Status: verified-computationally for the stated finite enumeration.

The [local coefficient proof](../../threads/auslander-reiten-counterexample/notes/2026-12-05-192311-the-least-cost-of-a-faithful-coefficient-at-the-local-tip.md) gives an integer weight for every entry of the auxiliary Cartan matrix. The [Python program](../../experiments/auslander-reiten-counterexample/enumerate_arc_192_tip_coefficients.py) enumerates each admissible profile of at most six auxiliary vertices, with total multiplicities one through three at each, and every nonnegative integral Cartan matrix with positive diagonal and weight at most 79. It applies the three lower bounds from faithfulness and identifies permutations of equal profiles. The three surviving arrays all have weight 76. The proof excludes their faithful representations.

The local output lists all three arrays and has SHA-256 fea70edb2ab5f5afc9dc0e9cee848d0c271e048670b0753aaf15481f4aac7748. Reproduce it with

```sh
uv run python experiments/auslander-reiten-counterexample/enumerate_arc_192_tip_coefficients.py --output data/auslander-reiten-counterexample/arc-192-tip-coefficients.json
```

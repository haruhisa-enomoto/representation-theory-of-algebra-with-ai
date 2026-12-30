# Counterexample Results

This directory stores explicit standalone pipeline outputs for small counterexamples found by automated census.

Current rank-symmetry / Peck failures:

- `bowtie_cycle_rank_fail.md`
- `bowtie_cross_rank_fail.md`

Both use the quiver

```text
2 <-> 1 <-> 3
```

with arrows `a1: 1 -> 2`, `a2: 1 -> 3`, `a3: 2 -> 1`, `a4: 3 -> 1`.

Both are certified representation-finite by the monomial string/no-band check and have rank polynomial

```text
[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]
```

This is not palindromic, so the quotient-closed trace-top lattice is not Peck.

For the implication/component explanation of this rank polynomial, see `results/bowtie_structural_analysis.md`.

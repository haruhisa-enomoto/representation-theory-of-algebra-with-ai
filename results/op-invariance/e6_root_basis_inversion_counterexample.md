# E6 root-basis cone inversion counterexample

Date: `2026-07-17`

Scope: all 51,840 E6 Weyl chambers for the displayed six-root lattice basis; exact counterexample certificate, not an OP census.

Conventions: roots use the stored standard E6 simple-root coordinates; for every Weyl chamber whose positive system contains the cone roots, test closure of the complement under root sums.

Script: `experiments/op-invariance/e6_root_basis_inversion_counterexample.py`

Command:

```text
SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/e6_root_basis_inversion_counterexample.py
```

The six displayed positive E6 roots form a lattice basis (determinant -1). Their nonnegative cone contains exactly 7 roots. Exactly 2578 of the 51,840 Weyl chambers make all seven cone roots positive, and for every one of those positive systems the complement is not closed under root addition. Hence the cone-root set is not an inversion set relative to any positive system.

This refutes the unrestricted root-basis-cone lemma; it is not a counterexample to OP or to an algebra-realizable version of the lemma.

# Integral Cartan comparisons at an omitted vertex

The inputs are the two 41 by 41 integral matrices in the [fivefold-cover certificate](schurian-hosts.md). For 84 choices of return multiplicity and number of auxiliary vertices the computation certifies unequal column lattices over ℤ/5 or ℤ/8. It checks the dimensions 168,542 and 173,334, the residual matrix of determinant one in the latter example, and the modulus-64 obstruction for the single-marker truncation. All congruences use exact integer arithmetic. The affirmative equality of lattices in dimension 168,542 is proved in the [two-layer construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md).

[Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_outer_pairing_cartans.py) · Local certificate

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_outer_pairing_cartans.py > data/gorenstein-symmetry-counterexample/outer-pairing-cartans.json
```

On 2026-12-02 Codex also checked the parity of the two 40-row regular blocks and their marked columns, and the entries at vertices 16 and 40 used in the [prescribed-dimension construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-075342-prescribing-finite-dimension-at-the-satellite.md). The five upper U3 residues sum to zero modulo two in every row and every column of both regular blocks. Their marked-column entries are (1,0,0,0,0) modulo two. These finite checks give the inputs for the [cyclic cover argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-075342-one-mark-in-a-cyclic-frobenius-cover.md).

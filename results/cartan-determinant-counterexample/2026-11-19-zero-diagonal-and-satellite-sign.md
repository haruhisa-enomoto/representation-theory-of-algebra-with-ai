# Negative units with no diagonal projective–injective copies and one signed satellite

Date: 2026-11-19T17:30:17+09:00
Agent: /root, using the integral profiles of /root/endomorphism
Status: verified-computationally for the four integral inputs and their signed variants.

**Correction to the Euler interpretation.** This record reproduces the historical matrix with the wrong sixth-leaf row. The [corrected physical determinants](2026-11-19-ordered-euler-corrections.md) supersede its Euler evaluations.

The [five-site reduction](../../threads/cartan-determinant-counterexample/notes/2026-11-19-173017-two-negative-units-without-diagonal-projective-injective-outputs.md) and [single-satellite grading](../../threads/cartan-determinant-counterexample/notes/2026-11-19-173017-a-signed-euler-determinant-at-one-kronecker-component.md) specify the matrices. The verifier forms the 30-by-30 matrix directly by taking the product of the old multiplicity and pairing matrices, and evaluates the separate order-15 reduction and all its leading minors. At H=0 it also evaluates the order-five determinant formula. For each distinguished full satellite on the decreasing edge 2→1 with label 6 pure only, it computes the signed determinant both by a scalar contraction and by a direct rank-one update.

| Old profile | Ordinary determinant | Split satellite, brick ends | Split satellite, projective and source ends |
|---|---:|---:|---:|
| Original, tr H=13 | −1 | −1409174739 | −2276260227 |
| H=0, swap on 4→2 | −1 | −43556722233 | −191659465911 |
| H=0, swaps on 4→2 and 4→3 | −1 | −59642592197 | −95162962277 |
| H=0, swaps on 4→1, 4→2, 4→3 | −1 | 5236897759 | 329250725905 |

At the single-swap input, making the unused source-to-sink summand on 4→5 odd gives determinant 79788775869. At the double-swap input, doing this on 5→3 gives 831940871. The strict three-swap witness has no off-diagonal excess in this test. Its final three order-15 leading minors are 192931556, 1423225348 and −1. The [split-quotient proof](../../threads/cartan-determinant-counterexample/notes/2026-11-19-174008-splitting-off-unused-injective-outputs-on-an-old-edge.md) explains both signed updates.

Every off-diagonal J multiplicity fits the available middle sites. The signed columns apply to the indicated split leaf at the marked satellite. The combined extension at label 6 in the [new source](../../threads/cartan-determinant-counterexample/notes/2026-11-19-173017-a-negative-source-without-diagonal-projective-injective-outputs.md) has no such single-site parity.

Run from the repository root with Python 3.12.11 and SymPy 1.14.0. The calculation uses exact integer and rational arithmetic.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_zero_diagonal_and_satellite_sign.py > data/cartan-determinant-counterexample/2026-11-19-zero-diagonal-and-satellite-sign.json
```

The JSON output includes all four J matrices, their leaf swaps, diagonal H entries, fifteen leading minors per input, eight marked-satellite values, and the two signed values for unused source-to-sink copies. The [verifier](../../experiments/cartan-determinant-counterexample/verify_zero_diagonal_and_satellite_sign.py) asserts the determinant identities.

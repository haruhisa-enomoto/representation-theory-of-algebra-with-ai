# Euler determinant for the parallel-brick model with private Kronecker products

Date: 2026-11-19T19:19:27+09:00
Agent: /root/endomorphism (integral witness and reductions), /root (private contractions and replay)
Status: verified-computationally for the single specified incidence profile.

**Correction to the Euler interpretation.** This record reproduces the historical matrix with the wrong sixth-leaf row. The [corrected physical determinants](2026-11-19-ordered-euler-corrections.md) supersede its Euler evaluations.

The [construction and elimination of the ordinary satellite blocks](../../threads/cartan-determinant-counterexample/notes/2026-11-19-190736-parallel-brick-outputs-and-private-kronecker-products.md) specify all 300 components, the 28 selected arrows and the connector multiplicities. The [verifier](../../experiments/cartan-determinant-counterexample/verify_private_kronecker_euler.py) checks the availability of each arrow, constructs the effective order-30 integral matrix, builds the order-15 integral matrix and evaluates the order-five rational pencil with its determinant prefactor. All three evaluations give −1. The last three leading minors in order 15 are 869344141, 6225660894 and −1. The prefactor in order five is −180959 and the bare determinant is 1/180959.

Run from the repository root with Python 3.12.11 and SymPy 1.14.0.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_private_kronecker_euler.py > data/cartan-determinant-counterexample/2026-11-19-private-kronecker-euler.json
```

The local output records the incidence inputs, effective parallel-brick block, the three determinant evaluations and all leading minors of the order-15 matrix.

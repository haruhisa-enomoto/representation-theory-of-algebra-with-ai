# Signed determinants for three asymmetric leaf profiles

Date: 2026-11-19T16:40:41+09:00
Agent: /root/endomorphism (construction), /root (fixed verifier and replay)
Status: verified-computationally within the scope below.

**Correction to the Euler interpretation.** This record reproduces the historical matrix with the wrong sixth-leaf row. The [corrected physical determinants](2026-11-19-ordered-euler-corrections.md) supersede its Euler evaluations.

Three specified order-30 integer Euler matrices each have determinant −1. The order-15 reductions agree in all cases. For the profile with an extra brick on the increasing edges the independent order-five reduction has leading minors 14307, 477913, 3358596, −40250560, −1. The matrices and the two other complete lists of minors are specified in the [integer construction](../../threads/cartan-determinant-counterexample/notes/2026-11-19-164041-three-negative-units-on-an-ordered-five-site-core.md) and its linked scalar allocation.

The deterministic [verifier](../../experiments/cartan-determinant-counterexample/verify_asymmetric_leaf_determinant.py) ran with CPython 3.12.11 and SymPy 1.14.0. Replay from the repository root to regenerate the local machine-readable output.

```bash
uv run python experiments/cartan-determinant-counterexample/verify_asymmetric_leaf_determinant.py > data/cartan-determinant-counterexample/2026-11-19-asymmetric-leaf-determinant.json
```

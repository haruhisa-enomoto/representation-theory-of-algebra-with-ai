# The negative determinant of the nonregular two-sided leaf model

Date: 2026-11-19T15:54:46+09:00
Constructing agent: /root/endomorphism. The fixed-matrix verifier and record are by /root.
Status: verified-computationally for this single integral matrix.

For diagonal multiplicities (0,1,1,1,3) and the nonregular connector matrix in the [arithmetic note](../../threads/cartan-determinant-counterexample/notes/2026-11-19-155446-a-negative-unit-for-the-nonregular-leaf-outputs.md), the order-25 matrix of the Euler determinant lemma has determinant −1. The checker assembles the integer matrix from the local contractions and the edge multiplicities, verifies the multiplicity bounds and evaluates its determinant by exact elimination. The note also derives a five-by-five determinant with integer pivots. The calculation certifies the signed determinant only.

From the repository root, regenerate the local machine-readable record with

```bash
uv run python experiments/cartan-determinant-counterexample/verify_two_sided_leaf_determinant.py > data/cartan-determinant-counterexample/2026-11-19-two-sided-leaf-determinant.json
```

The recorded run used CPython 3.12.11 and SymPy 1.14.0. The [verifier](../../experiments/cartan-determinant-counterexample/verify_two_sided_leaf_determinant.py) contains the fixed input and uses no random choices. Its output gives both multiplicity matrices, the matrix order, the determinant and the software versions. The computed scope is this witness over the integers; no enumeration or algebra-resolution computation is part of the certificate.

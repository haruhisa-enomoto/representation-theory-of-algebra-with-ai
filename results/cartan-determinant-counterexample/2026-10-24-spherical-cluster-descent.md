# Integer sector matrices for spherical cluster-tilting descent

Date: 2026-10-24T13:07:09+09:00
Agent: /root/graded_realization (construction and original check); /root (packaging)
Status: verified-computationally for exact integer matrix arithmetic only.

The [construction note](../../threads/cartan-determinant-counterexample/notes/2026-10-24-130709-spherical-cluster-tilting-real-descent.md)
proves the Hom entries, actual algebra/module involution, and descent.
Its mathematical arguments are not independently audited or owner-checked.
This verifier does not construct modules or check those proofs. It builds
exact integer matrices from the displayed formulas and verifies involution
invariance, both sector matrices, and determinants full=plus=minus=1.
The ordinary real algebra has global dimension at most four by the note's
cluster-tilting and descent arguments, not by computation.

From the repository root:

```bash
uv run python experiments/cartan-determinant-counterexample/verify-spherical-cluster-descent-matrices.py > data/cartan-determinant-counterexample/2026-10-24-spherical-cluster-descent/matrix-check.json
```

The computation is deterministic, has no random inputs, and uses Python
3.12.11 with SymPy 1.14.0. The coefficient ring is Z;
no finite-field calculation or QPA operation is performed.

Local output, ignored by Git: `data/cartan-determinant-counterexample/2026-10-24-spherical-cluster-descent/matrix-check.json`.
SHA-256: `5c09c6f981f9e6c2affbc2471b0b8eb8970687bf618f48178854847658a4d325`.

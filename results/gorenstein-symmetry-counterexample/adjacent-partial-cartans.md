# Adjacent partial cartans

Date: 2026-10-09T21:41:20+09:00
Agent: /root
Status: verified-computationally at the finite scope below

Exactly256 Cartan matrices, one for every subset of eight projective types in the specified rational adjacent-pair construction;512 integer separating certificates, one for each orientation. This verifies the integer obstruction only, not the source Hom-dimension proof.

Backend and conventions: Python exact integers for verification; SymPy1.14.0 for certificate generation. No finite-field reduction or floating-point step.

Regenerate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/verify_adjacent_partial_cartans.py --generate data/gorenstein-symmetry-counterexample/adjacent-partial-cartans.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_adjacent_partial_cartans.py --verify data/gorenstein-symmetry-counterexample/adjacent-partial-cartans.json
```

The deterministic input is embedded in the program; no external data download
is needed. Output: `data/gorenstein-symmetry-counterexample/adjacent-partial-cartans.json` (local and untracked).
SHA-256: `7873a7d91d0efe49915613808e1e4bb44e5f1af8a72f6faf3e8cf72c8f8373f5`.

The successful run is a finite engine or integer-arithmetic calculation.
It is not an independent audit of the constructing agents' proofs.

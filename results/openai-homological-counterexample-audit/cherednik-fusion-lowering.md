# Strict Cherednik coefficient lowering

The exact rational computation verifies a strict linear target action,
the cubic identity B(B-2h)(B+2c-h)=0, and a nonzero universal kernel
matrix K=(B-2h)(B+2c-h). It also verifies the explicit kernel embeddings
for m=0,...,6. This is not a finite-dimensional FDC counterexample.

- Run: 2026-10-19, agent /root.
- Engine: qpa-rust 0.2.1, coefficient field Q.
- Convention: QPA traversal products for the encoded algebra; ordinary
  matrix multiplication over that algebra. Finite vector spaces are
  right modules over Q and map matrices use row coordinates.
- Deterministic input: the homogeneous two-parity Cherednik presentation,
  the displayed three-by-three matrices, and integers m=0,...,6; all
  inputs are defined in the checker, with no external data dependency.
- Output: `data/openai-homological-counterexample-audit/cherednik-fusion-lowering.json`.
- Regenerate from the repository root:

```bash
uv run python experiments/openai-homological-counterexample-audit/check_cherednik_fusion_lowering.py
```

The homogeneous truncation has dimension 70 and kills paths of length
four; the identities checked have degree at most three. Kernel and
cokernel dimensions on the seven finite modules are
0,1,3,5,7,9,11. The six nonzero kernels are identified with the previous
family member by explicit injective maps intertwining all four target
operators. At m=0, B is an isomorphism.

The [proof note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-164006-strict-cherednik-fusion-lowering.md)
proves the all-m result and explains why the universal cokernel does
not have the proposed length-one free presentation. The JSON records
the runtime engine version, checker hash, nonzero K entries, and finite
check results. It remains local and untracked.

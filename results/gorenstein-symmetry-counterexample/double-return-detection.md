# Kernels of the three lowering tests on the full double return

Date: 2026-12-04T20:09:50+09:00
Agent: Codex and Codex subagent engineered_asymmetry
Status: verified-computationally for the rational matrices below

In the five-vertex algebra Γ⋉J of dimension 336 the ordinary bimodule J⊗_ΓJ has dimension 768. The three-sheet presentation of the double return has dimension 1,520. In the right socle column at vertex zero the Hom spaces into the two dual modules DN₂ and DN₃ have dimensions one and two. Their common kernel has dimension vector (1,5,10,7,1), zero final s-map and maximal submodule of dimension vector (0,1,4,3,0) after removing the final fibre. At vertex one the right socle column has vector (0,0,1,4,3), and the three higher right socle columns vanish. In both remaining pairs of fibres the coefficient differential has rank eight, cokernel dimension one, and its dual cokernel functional has zero annihilator in the three-dimensional final coefficient space. The proof derives detection of **all** nonzero kernels from these two finite matrices. [Proof and algebra conventions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-04-200950-three-lowering-tests-detect-every-kernel-in-the-full-double-return.md)

The project starts from the [original rational presentation](../openai-homological-counterexample-audit/gamma336-verification.md). Products are in traversal order. The three-sheet path quotient, its normal products, the opposite old algebra and its module Hom spaces use qpa-rust 0.2.1 through its Python API. The coefficient ranks and kernels use exact SymPy 1.14.0 rational arithmetic on Python 3.12.11. The calculation is deterministic. If the original local presentation is absent, the second command regenerates it.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py --max-m 2 --output data/openai-homological-counterexample-audit/gamma336-verification.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_double_return_detection.py > data/gorenstein-symmetry-counterexample/double-return-detection.json
```

The input SHA-256 is `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. The output `data/gorenstein-symmetry-counterexample/double-return-detection.json` records the full five-by-five matrix, both common-kernel vectors, the three vanishing ranks and the two cokernel calculations. Its SHA-256 is `309b1b6f57c7aac9873e5605b79a74c70b06a019aac70b3f8ecc8ad8b92518c7`.

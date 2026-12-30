# Return-graded Cartan coefficients for punctual sheaves on the quadric

Date: 2026-12-05T10:51:22+09:00
Agent: Codex subagent repair_injective and Codex

The calculation uses the rational four-periodic split quadric with its four ruling bundles, the point, the universal second-extension fibre K, and the point shifted by two. The addition calculation uses its 23-label Cartan matrix. The replacement calculation first deletes the row and column for K. The certificate gives the residue coefficients for adjoining a punctual sheaf to each of these two matrices. [Sheaf calculation and both regular dimensions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-05-105122-all-punctual-sheaf-additions-and-replacements-on-the-quadric.md)

The deterministic input is the normalized period matrix in the [six-shift calculation](../../experiments/gorenstein-symmetry-counterexample/verify_single_quadric_shifts.py). The reciprocal transpose sends z to 1/z. Disk indices start at zero. Exact rational matrix products at z=2,…,8 for addition and z=2,…,10 for replacement certify polynomial identities after denominator clearing, of degrees at most five and seven respectively. The output records the evaluation points, degree bounds, coefficient-slot order, residue arrays and original matrix convention.

Run from the repository root with CPython and python-flint 0.9.0.

```sh
uv run --with python-flint==0.9.0 python experiments/gorenstein-symmetry-counterexample/verify_all_punctual_sheaves.py --output data/gorenstein-symmetry-counterexample/all-punctual-sheaves.json
```

The [standalone verifier](../../experiments/gorenstein-symmetry-counterexample/verify_all_punctual_sheaves.py) checks every coefficient assertion before writing the local JSON. Its expected SHA-256 is `954142eb6e46bdd1df7068203c80efd866c1e66dc0299bbeb2cd2d60fc1e7de0`. The geometric argument for the separated shifts and the conclusion for arbitrary lengths and shifts are in the proof.

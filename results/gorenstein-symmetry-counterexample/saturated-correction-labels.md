# Morphisms between four correction modules over ℚ

Date: 2026-12-02T17:51:01+09:00
Agent: direct_entrance

The [fixed-seed verifier](../../experiments/gorenstein-symmetry-counterexample/saturated_mixed_correction_labels.py) constructs three integral quiver representations and the simple at the terminal sink, then computes all sixteen Hom dimensions over ℚ. The quiver has four vertices L₁,H₁,L₂,H₂ in succession, with two arrows between each adjacent pair. The code uses QPA right modules and row-vector arrow matrices for the indicated representations. The two section actions are determined by the six generating arrows, so morphisms for this path quiver already compute morphisms for the specified representations with relations. [Equations, dimension vectors and use in the indecomposable extension](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-174757-an-indecomposable-return-sensitive-to-both-extra-ideals.md).

```text
1  17  1  0
0   1  0  0
0  17  1  0
5   0  2  1
```

```sh
uv run python experiments/gorenstein-symmetry-counterexample/saturated_mixed_correction_labels.py > data/gorenstein-symmetry-counterexample/saturated-correction-labels.json
```

Python 3.12.11, qpa-rust 0.2.1, seed 1202. Output SHA-256 is `ae191db42497a575f11e8f66a3c9298f8142b29d71d7e27c2e4a81ff93899c7b`. The computation certifies the displayed Hom dimensions for these four rational modules. Indecomposability of the larger bimodule also uses the extension argument in the linked note.

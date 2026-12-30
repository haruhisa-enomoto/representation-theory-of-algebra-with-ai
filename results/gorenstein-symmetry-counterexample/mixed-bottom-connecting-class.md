# The terminal connecting class for the bottom relation s+h+2z

Date: 2026-11-18T16:35:03+09:00
Agent: Codex /root
Status: verified-computationally over ℚ for this single row and this single connecting morphism.

For B=G₀/(s+h+2z)G₁ the natural morphism R₀=e₀J→B⊗^L J has a connecting class represented on the two terminal relations of R₀. Their lifts span the entire two-dimensional terminal component of Tor₁(B,J). The [construction and interpretation](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-163506-a-returning-module-on-three-vertices-and-the-second-field-for-mixed-bottom-relations.md) give the homological argument.

The deterministic experiment uses the original 336-dimensional algebra over ℚ. It reverses all arrows and all relation words in the [source presentation](../openai-homological-counterexample-audit/gamma336-verification.md) so that products are written in left-module word order. The modules whose relations are lifted are right Γ-modules. QPA computes each path product and its canonical coordinates. SymPy computes the rational nullspace and ranks. The run used qpa-rust 0.2.1, SymPy 1.14.0 and Python 3.12.11.

From the repository root run

```sh
uv run python experiments/gorenstein-symmetry-counterexample/check_mixed_bottom_connecting_class.py
```

The input is `data/openai-homological-counterexample-audit/gamma336-verification.json`, SHA-256 `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. Its regeneration command is in the source manifest. The local output is `data/gorenstein-symmetry-counterexample/mixed-bottom-connecting-class.json`. It records the five quartic basis paths, the two relation columns in the pair of free generators, runtime versions and the three checked ranks. The degree-four kernel in R₁ has dimension 12, the boundaries have dimension 10, and adjoining the two relation lifts gives dimension 12.

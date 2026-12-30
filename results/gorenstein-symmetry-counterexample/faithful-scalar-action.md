# Cartan forms for the action on a faithful scalar projective

Date: 2026-12-05T13:33:42+09:00
Agent: Codex subagent twisted_action_cover and Codex

Over ℚ let B be the 27,649-dimensional scalar marked algebra, put U=(1−j)B and form L=[ℚ,U;0,B] with t the new scalar vertex. The two-copy algebra A has diagonal entries L and off-diagonal entries DL and ker(D(tL)⊗ₖtL→DL), with products of crossings zero. Its ordinary Cartan matrix has rank 79 modulo 19. Stacking it above its transpose increases the rank to 80. Either finite regular injective dimension would imply one of the two inclusions between its row and column spaces. Thus both dimensions are infinite. The [general proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-05-133342-the-graded-cartan-comparison-for-a-faithful-action.md) also applies to arbitrary faithful projectives U over B whose Nakayama images are perfect.

The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_faithful_scalar_action.py) reads the integer matrix at `constructions.5376.cartan` in `data/gorenstein-symmetry-counterexample/schurian-hosts.json`, SHA-256 `ec7df158597a26b655f4d9d8641c56014594f300dedcb4a69dea1d83f5c143bb`. The [input manifest](schurian-hosts.md) supplies its reconstruction command and vertex order. The rows list the dimensions of the right projectives. The 41-by-41 matrix of B has two explicit common radical vectors over ℚ. Deleting rows and columns 5 and 25 in zero-based indexing gives determinant 5,368,709,120, proving that these vectors span both radicals. The verifier also checks an integral solution for the Nakayama multiplicities and the coefficients 26,880, −25,448,000 and 747,928,641 in the graded test. Its only finite-field calculation is the pair of matrix ranks modulo 19.

Run from the repository root using CPython 3.12.11 and SymPy 1.14.0.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_faithful_scalar_action.py
```

The deterministic output is `data/gorenstein-symmetry-counterexample/faithful-scalar-action.json`, SHA-256 `2cb1b943633d46607d57a86eb4ed9dd59185346b875bddaca0d7008fe4fe70f8`.

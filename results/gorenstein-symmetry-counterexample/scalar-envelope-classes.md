# Integral classes for the scalar injective envelope

Date: 2026-12-05T11:12:09+09:00
Agent: Codex subagent projective_ladder and Codex

The input is the 41-by-41 Cartan matrix for the fivefold cover of the 5,376-dimensional base and its extra marked vertex. Modulo the sum of the row and column lattices, the marked coordinate vector and its sum with the vector at L3_4 each have order four. A common character modulo 16 gives the lower bounds. Explicit integer coefficients of rows and columns give the upper bounds. A separate character modulo five detects the infinite projective dimension of the marked injective over the original algebra. [Applications to the ambient injectives](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-05-111209-the-two-integral-obstructions-at-a-scalar-injective-envelope.md)

The program uses CPython 3.12.11, exact integers and the standard library. It reads the local `data/gorenstein-symmetry-counterexample/schurian-hosts.json` with SHA-256 `ec7df158597a26b655f4d9d8641c56014594f300dedcb4a69dea1d83f5c143bb`. Rebuild the matrix using the command and conventions in the [original certificate](schurian-hosts.md). Run the [class verifier](../../experiments/gorenstein-symmetry-counterexample/verify_scalar_envelope_classes.py) from the repository root.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_scalar_envelope_classes.py --output data/gorenstein-symmetry-counterexample/scalar-envelope-classes.json
```

The local output lists the full vertex order, the two characters and the two integer combinations. Its SHA-256 is `1f7f69890ae4803a521f36a79338e97fb084aeb1e849262eceffabbc9fe47740`.

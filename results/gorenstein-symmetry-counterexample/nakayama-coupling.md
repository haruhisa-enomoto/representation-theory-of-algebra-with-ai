# A nonsplit return with equal integral Cartan lattices

For the rational cyclic Nakayama algebras on 3, 4 and 5 vertices, the native QPA calculation checks the map of projectives, its kernel and cokernel, nonzero composition with the second arrow, the relevant Hom and syzygy, and the Cartan inputs from the 82-vertex algebra. The resulting algebras have dimensions 1,459,294, 2,581,514 and 4,021,630. The argument for all cycle lengths at least three and the infinite projective dimension of the primitive satellite injective are in the [proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-075313-nonsplit-nakayama-return.md).

[Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_nakayama_coupling.py) · Local certificate

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_nakayama_coupling.py --verify data/gorenstein-symmetry-counterexample/nakayama-coupling.json
```

Run on 2026-12-02 by finite_gluing and Codex with qpa-rust 0.2.1 over ℚ. The calculation is deterministic. The certificate records the SHA-256 digest of the old Cartan input. To regenerate it, replace `--verify` by `--output` in the command above.

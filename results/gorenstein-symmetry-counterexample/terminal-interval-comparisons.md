# Rational checks for the terminal interval extensions

On 2026-12-02 Codex computed the syzygies and interval extensions of the 336-dimensional algebra R using qpa-rust 0.2.1 over ℚ. The source manifest uses travel order for mathematical left modules. Field duality gives right modules on the opposite presentation. Ranks and the determinant formulas use exact rational or symbolic arithmetic in SymPy. [Proofs and scope](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-034609-regular-dimensions-for-all-lines-of-terminal-interval-extensions.md).

The terminal-resolution part of the socle certificate gives the precomposition ranks (5,1) on both contributing basis maps, the Hom dimension 36 between two distinct lines, and the rational Cartan formulas for any finite number of distinct lines. The universal group orbit yields the assertion for every line. [Socle and terminal-resolution calculation](socle-probes.md).

The degree-two certificate reduces arbitrary two-layer interval targets to four pullback kernels of dimensions 20,20,32,32. Every one of their 104 basis classes reduces to one of 44 normalized nonsplit parts. The verifier checks that every ordinary map into each normalized part annihilates the chosen second syzygy map. [Degree-two verifier](../../experiments/gorenstein-symmetry-counterexample/verify_degree_two_interval_trace.py).

Adding the universal middle term to the line family gives a 1821-dimensional example for one line, with a projective of injective dimension two and both regular dimensions infinite. The same certificate checks the new mixed Hom entries and the determinant and integrality conditions for arbitrary numbers of lines. [Mixed Cartan proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-035042-adding-the-universal-projective-extension-to-the-terminal-interval-family.md).

The universal projective-extension certificate records the four Ext rows, the basis indices in the top of the Ext functor, and the evaluation into the old projectives. For the last interval the torsionless middle term has dimension 162 and the socle dimensions in the short exact sequence are 32,32,1. [Projective-extension verifier](../../experiments/gorenstein-symmetry-counterexample/verify_projective_interval_extensions.py).

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_socle_probes.py --verify data/gorenstein-symmetry-counterexample/socle-probes.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_degree_two_interval_trace.py --verify data/gorenstein-symmetry-counterexample/degree-two-interval-trace.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_projective_interval_extensions.py --verify data/gorenstein-symmetry-counterexample/projective-interval-extensions.json
```

Using `--output` in place of `--verify` regenerates each certificate from the source presentation.

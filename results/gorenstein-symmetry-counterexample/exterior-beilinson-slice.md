# Regular dimensions at a three-layer exterior slice

On 2026-12-02, Codex computed the following finite data over ℚ using Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. The verifier constructs the rational exterior cover, the two shifted marked modules and an almost-split middle. It checks the degree-two extensions of the slice and the dimensions and primitive tests for the ordinary algebras of dimensions 57, 162, 172, 192 and 388. Finite entries follow from the indicated relative covers, while a nonintegral specialization of the graded Cartan transition certifies each stated infinite entry. [Construction and proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-052300-isolated-infinite-injectives-at-an-exterior-beilinson-slice.md).

Run the deterministic [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_exterior_beilinson_slice.py) from the repository root.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_beilinson_slice.py --output data/gorenstein-symmetry-counterexample/exterior-beilinson-slice.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_beilinson_slice.py --verify data/gorenstein-symmetry-counterexample/exterior-beilinson-slice.json
```

The same program tests every subset of the nine middle terms over the length-nine cover. Of the 512 algebras, 361 have two infinite regular dimensions and 151 have both finite. The finite cases use native exact relative approximations. Each infinite side has an explicit graded Cartan entry. The output gives the individual decisions in binary subset order.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_beilinson_slice.py --partial --output data/gorenstein-symmetry-counterexample/exterior-slice-partial-repairs.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_beilinson_slice.py --partial --verify data/gorenstein-symmetry-counterexample/exterior-slice-partial-repairs.json
```

For the 172- and 192-dimensional examples, 46 further generators test parity-odd point modules and extensions. Each has an infinite primitive in both orientations.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_beilinson_slice.py --odd --output data/gorenstein-symmetry-counterexample/exterior-slice-odd-additions.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_beilinson_slice.py --odd --verify data/gorenstein-symmetry-counterexample/exterior-slice-odd-additions.json
```

# Small generator-cogenerators over preprojective A4

New runs use the Python-QPA driver
[`../gendo-preprojective-a4-python-qpa.py`](../gendo-preprojective-a4-python-qpa.py).
The Rust program in this directory remains the reproducer for completed strata
and for the interrupted rigid-sextuple chunks produced before the Python
boundary became the project default.

This experiment constructs the preprojective algebra of Dynkin type `A4` over
`GF(2)`. Rust QPA enumerates its 30 nonprojective indecomposable right modules
of length at most five. For every singleton or pair `S` in that list, the
experiment constructs the basic endomorphism algebra

```text
End(B ⊕ ⊕_{M in S} M),
```

where `B` is the sum of the four indecomposable projective `B`-modules, and
classifies its right Auslander--Reiten map. The finite stratum has
`30 + binomial(30,2) = 465` cases. It is not an enumeration of all
generator-cogenerators over preprojective `A4`.

From the repository root, run the complete stratum with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/gendo-preprojective-a4-rust-qpa/Cargo.toml -- \
  --output data/ar-map-counterexample/gendo-preprojective-a4-single-pairs-gf2.tsv
```

Use `--start-index` and `--end-index` for a half-open subinterval of the 465
cases. The default bounds are eight path-length layers for endomorphism-algebra
conversion, two resolution steps, two whole-syzygy periodicity steps, and 64
indecomposable syzygy-summand classes. The conversion result must certify that
its relation search is complete; otherwise the program exits with an error.

Use `--subset-size 3` to enumerate the 4,060 triples instead. In this mode the
indices are the lexicographically ordered triples in the half-open interval
`[0,4060)`, and the default output basename changes to
`gendo-preprojective-a4-triples-gf2.tsv`. Other fixed subset sizes are accepted
for controlled follow-up strata.

Rust handles case enumeration and certificate output. Rust QPA performs the
algebra, module, endomorphism-algebra, resolution, decomposition, and
isomorphism computations. Its crate API is treated as stable: routine runs do
not pin or record a sibling-repository commit.

The Python driver accepts the same subset, interval, and homological bounds.
For example, a rigid sextuple interval is run from the repository root with:

```bash
uv run python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 6 --rigid-only --start-index 0 --end-index 1 \
  --output .research-scratch/ar-map-counterexample/a4-python-parity.tsv
```

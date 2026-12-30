# Generator-cogenerators over preprojective A3

This experiment constructs the preprojective algebra of Dynkin type `A3` over
`GF(2)`, enumerates the nine nonprojective indecomposable modules of length at
most five, and examines all 511 nonempty subsets. For a subset `S`, the
candidate is the basic
endomorphism algebra

```text
End(B ⊕ ⊕_{M in S} M),
```

where `B` is the sum of the three indecomposable projective `B`-modules.
Ordinary Rust handles only subset enumeration and certificate output. Rust QPA
computes the indecomposable modules, endomorphism algebras, projective covers,
minimal resolutions, module isomorphisms, and periodicity witnesses.

From the repository root, run the full stratum with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/gendo-preprojective-rust-qpa/Cargo.toml -- \
  --output data/ar-map-counterexample/gendo-preprojective-a3-gf2.tsv
```

Use `--start-mask`, `--end-mask`, `--resolution-bound`,
`--periodicity-bound`, and `--summand-class-bound` to run a smaller interval or
change the certified search depth. Masks lie in the half-open range
`[1, 512)`.

The Rust-QPA crate API is treated as stable. Routine runs do not pin or record
a sibling-repository commit.

The complete `GF(2)` run classifies 184 algebras as Auslander--Gorenstein, 135
as having an indecomposable injective of certified infinite projective
dimension, 174 as having a nonbijective terminal map, and 18 as having no
well-defined terminal map. There are no unresolved cases and no
counterexamples.

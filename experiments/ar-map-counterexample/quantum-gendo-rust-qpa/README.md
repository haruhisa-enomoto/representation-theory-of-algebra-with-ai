# Quantum-complete-intersection generator-cogenerators

For each `p` in `{3,5,7,11}` and every `q` in `GF(p)^*`, this experiment
constructs the selfinjective quantum complete intersection

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA computes the simple right module `S`, its first three syzygies, and
the four basic endomorphism algebras

```text
End_{B_q}(B_q ⊕ Omega^n S),  0 <= n <= 3.
```

Thus the exact finite stratum has 88 parameter-and-syzygy cases. Parameter
values are retained individually; the experiment does not claim they are
pairwise nonisomorphic.

From the repository root, run:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml -- \
  --output data/ar-map-counterexample/quantum-gendo-small-primes-gf.tsv
```

The endomorphism conversion searches six path-length layers and exits with an
error unless QPA certifies the relation presentation complete. The classifier
uses one preliminary resolution step and then an exact graph of up to 32
indecomposable syzygy-summand classes. Rust only orchestrates the finite
parameter and syzygy ranges and writes the certificate. The Rust-QPA crate API
is treated as stable; routine runs do not pin a sibling-repository commit.

The second binary exhausts every QPA-enumerated nonprojective indecomposable
of length at most three over the same bases:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin bounded_length_three -- \
  --output data/ar-map-counterexample/quantum-gendo-bounded-length-three-gf.tsv
```

The third binary examines every unordered pair of distinct two-dimensional
indecomposables in those bounded lists:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin two_dimensional_pairs -- \
  --output data/ar-map-counterexample/quantum-gendo-two-dimensional-pairs-gf.tsv
```

The fourth binary examines every mixed pair consisting of one two-dimensional
and one three-dimensional indecomposable in those bounded lists:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin mixed_two_three_pairs -- \
  --output data/ar-map-counterexample/quantum-gendo-mixed-two-three-pairs-gf.tsv
```

The fifth binary combines the two three-dimensional indecomposables in each
bounded list:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin three_dimensional_pair -- \
  --output data/ar-map-counterexample/quantum-gendo-three-dimensional-pair-gf.tsv
```

The sixth binary pairs the one-dimensional simple with every two- or
three-dimensional indecomposable in each bounded list:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin simple_pairs -- \
  --output data/ar-map-counterexample/quantum-gendo-simple-pairs-gf.tsv
```

The seventh binary examines every unordered triple of distinct
two-dimensional indecomposables in those bounded lists:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin two_dimensional_triples -- \
  --output data/ar-map-counterexample/quantum-gendo-two-dimensional-triples-gf.tsv
```

The eighth binary examines the complementary triples in the length-three
lists: every unordered triple containing the simple or at least one
three-dimensional indecomposable.

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin remaining_triples -- \
  --output data/ar-map-counterexample/quantum-gendo-remaining-triples-gf.tsv
```

The ninth binary tests the repair-boundary quadruples containing two distinct
two-dimensional modules and both three-dimensional modules:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin two_two_three_three_quadruples -- \
  --output data/ar-map-counterexample/quantum-gendo-two-two-three-three-quadruples-gf.tsv
```

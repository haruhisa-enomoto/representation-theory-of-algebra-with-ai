# Small acyclic relation-family AR-map search

This experiment enumerates connected simple acyclic quivers in a fixed
topological order and removes quiver and relation isomorphisms. Its
`one-binomial` family places one binomial relation `p+q` between distinct
parallel paths of length at least two. Its `binomial-plus-monomial` family adds
one independent zero-path relation which does not divide either binomial term.
The `two-binomials`, `two-binomials-plus-monomial`, and `three-binomials`
families enlarge the relation space and canonicalize the full generated linear
subspace, so changing the entered binomial basis does not create a new case.
The resulting quotients are nonmonomial at the presentation level. Ordinary
Rust handles only enumeration and certificates; the shared
`lib/ar-map-rust-qpa` classifier delegates all algebra and module computations
to Rust QPA.

Run tests from the repository root with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 test --release --offline \
  --manifest-path experiments/ar-map-counterexample/one-binomial-acyclic-rust-qpa/Cargo.toml
```

Run a complete one-binomial six-vertex stratum with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/one-binomial-acyclic-rust-qpa/Cargo.toml -- \
  --family one-binomial --vertices 6 --threads 3 --batch-size 200 \
  --record-survivors-only \
  --output data/ar-map-counterexample/one-binomial-acyclic-size-6.tsv
```

The output encodes zero-based arrow endpoints and zero-based arrow indices;
the header records this convention. A finite-field search remains discovery
evidence unless a separate argument controls scalar extension.

Use `--field gf2`, `--field gf3`, `--field gf5`, or `--field q` to select an
exact coefficient field; `gf2` is the default. The one-binomial and
binomial-plus-monomial generators are field-independent. Multi-binomial
canonicalization currently uses the full `GF(2)` relation subspace and is
therefore deliberately rejected over the other fields rather than silently
deduplicating the wrong objects.

For a large stratum, `--record-survivors-only` writes every case passing the
necessary 1-Gorenstein gate plus aggregate counts, while omitting the usually
dominant `NOT_ONE_GORENSTEIN` rows. Enumeration and classification remain
exhaustive.

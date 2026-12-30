# Rank-three monomial projective–injective rectangle search

This experiment searches a finite family of connected rank-three quivers over
`GF(2)`.  There is at most one arrow for each ordered pair of vertices,
including loops.  The separated quiver is required to be non-Dynkin, so the
radical-square-zero quotient, and therefore the original algebra, is
representation-infinite.  Quivers with more than eleven composable quadratic
paths are outside the recorded scope.

For each retained quiver `Q`, the program constructs every algebra `kQ/I` for
which `I` contains all cubic paths and an arbitrary subset, but not all, of the
quadratic paths.  Thus all presentations are monomial, radical-cube-zero, and
genuinely outside the radical-square-zero stratum.

For indecomposable projectives `P_s` and injectives `I_r`, the only potentially
nonzero positive Ext groups among their direct sum are

```text
Ext_A^d(I_r,P_s),  d>0.
```

The program tests every selection whose union, after removing
projective-injective isomorphism overlaps, has more than three summands.  An
`Ext^1`-zero rectangle is only a gate.  Each source injective is then closed
under indecomposable syzygy types, and `Ext^1` from the source and every type
in that closure to the target projectives is tested.  Dimension shifting and
additivity certify every positive degree whenever the closure terminates.  A
case is reported as unresolved if a closure exceeds 32 types or total syzygy
dimension 64.

Candidate generation and the separated-quiver filter are implemented in
Rust.  Quotient algebras, projectives, injectives, syzygies, module
decompositions, isomorphism tests, and Ext groups use the source-faithful Rust
QPA port, `qpa-core=0.1.0` and `qpa-gbnp=0.1.0`.  The computation is
deterministic and uses finitely generated right modules.

From the repository root, run the compatibility gate and tests with:

```bash
uv run python tools/research_preflight.py --profile qpa

CARGO_TARGET_DIR=/tmp/boundedness-pi-rad3-target \
  cargo +1.89.0 test --offline \
  --manifest-path experiments/boundedness-counterexample/projective-injective-rad3-monomial-rust-qpa/Cargo.toml
```

Regenerate the certificate with:

```bash
CARGO_TARGET_DIR=/tmp/boundedness-pi-rad3-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/projective-injective-rad3-monomial-rust-qpa/Cargo.toml -- \
  --output data/boundedness-counterexample/projective-injective-rad3-monomial-gf2.json
```

Expected SHA-256:

```text
06b06f3030d3d1425c608d230af7735a78633145727487c112d3dc21f1384b65  projective-injective-rad3-monomial-gf2.json
```

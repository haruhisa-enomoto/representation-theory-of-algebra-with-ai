# Small local boundedness searches

This experiment searches exhaustive presentation lists for split local
algebras over GF(2). It contains the three five-dimensional strata below and
the first six-dimensional radical-cube-zero stratum.

## Families

The family two-loop-relation-lines consists of

~~~text
A_r = GF(2)<x,y> / (r, every word of length three),
~~~

where `r` ranges over the 15 nonzero vectors in the quadratic word space with
ordered basis x^2, xy, yx, y^2. These are exactly the labeled split local
six-dimensional radical-cube-zero algebras with radical-layer dimensions
(2,3).

The default family, two-loop-relation-planes, consists of

~~~text
A_R = GF(2)<x,y> / (R, every word of length three),
~~~

where R ranges over the 35 two-dimensional subspaces of the quadratic word
space with ordered basis x^2, xy, yx, y^2. These are exactly the
radical-cube-zero algebras with radical-layer dimensions (2,2).

The family three-loop-form-orbits covers radical-layer dimensions (3,1).
Multiplication is a nonzero bilinear form on a three-dimensional space. The
511 nonzero 3-by-3 binary matrices form 11 congruence orbits under GL(3,2);
the program generates the group and orbits and searches their least binary
representatives.

The family two-loop-loewy-four-deformations covers radical-layer dimensions
(2,1,1). Choose lifts x,y of J/J^2, w of J^2/J^3, and z of J^3. Associativity
reduces the leading multiplication data to one GL(2,2)-orbit:

~~~text
x^2 = w modulo J^3,   xw = wx = z.
~~~

Writing the possible socle corrections to x^2, xy, yx, y^2 as a four-bit
mask, changing the lift w normalizes the x^2 bit to zero. The program searches
all eight remaining masks. Its unit test pins the direct associativity
enumeration: the three nonzero leading triples are one GL(2,2)-orbit.

Every algebra in every family is representation-infinite without a general
representation-type classifier. Its radical-square-zero quotient has one
vertex and at least two loops.

## Ext certification

For each algebra, the program exhaustively enumerates the indecomposable right
modules up to the requested total dimension. A boundedness counterexample in
rank one requires two non-isomorphic indecomposable summands. The program
first tests self-orthogonality and then every pair.

Positive Ext degrees are certified by closing each first syzygy under
indecomposable syzygy types and applying dimension shifting. A module is
reported as unresolved if this closure exceeds either explicit safety bound.

Candidate generation and result handling are implemented in Rust. Quotient
algebras, module enumeration, syzygies, decompositions, isomorphism tests, and
Ext groups use the source-faithful Rust QPA port, qpa-core=0.1.0 and
qpa-gbnp=0.1.0. Computation is deterministic.

## Commands

From the repository root, run the compatibility gate and tests with:

~~~bash
uv run python tools/research_preflight.py --profile qpa

CARGO_TARGET_DIR=/tmp/boundedness-local5-target \
  cargo +1.89.0 test --offline \
  --manifest-path experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa/Cargo.toml
~~~

Regenerate the two-loop relation-plane certificate with:

~~~bash
CARGO_TARGET_DIR=/tmp/boundedness-local5-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --max-module-dimension 5 \
  --syzygy-type-bound 128 \
  --syzygy-dimension-bound 256 \
  --output data/boundedness-counterexample/local-dimension5-radical-cube-zero-gf2.tsv
~~~

Regenerate the six-dimensional relation-line certificate with:

~~~bash
CARGO_TARGET_DIR=/tmp/boundedness-local5-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --family two-loop-relation-lines \
  --max-module-dimension 5 \
  --syzygy-type-bound 128 \
  --syzygy-dimension-bound 256 \
  --output data/boundedness-counterexample/local-dimension6-two-loop-relation-lines-gf2.tsv
~~~

Regenerate the three-loop orbit certificate with:

~~~bash
CARGO_TARGET_DIR=/tmp/boundedness-local5-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --family three-loop-form-orbits \
  --max-module-dimension 4 \
  --syzygy-type-bound 128 \
  --syzygy-dimension-bound 256 \
  --output data/boundedness-counterexample/local-dimension5-three-loop-form-orbits-gf2.tsv
~~~

Regenerate the Loewy-length-four certificate with:

~~~bash
CARGO_TARGET_DIR=/tmp/boundedness-local5-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --family two-loop-loewy-four-deformations \
  --max-module-dimension 5 \
  --syzygy-type-bound 128 \
  --syzygy-dimension-bound 256 \
  --output data/boundedness-counterexample/local-dimension5-two-loop-loewy-four-gf2.tsv
~~~

Expected SHA-256 values after byte-identical regenerations:

~~~text
9fa65ff0d91ca4099c5312a052e7494e54f70821676675661e450725fc18aa6d  local-dimension6-two-loop-relation-lines-gf2.tsv
2fa8051695cc959f82213cdc7880df0f658c41df2007dfbd55b7fb9dead4426d  local-dimension5-radical-cube-zero-gf2.tsv
44d2992a29239a35b4b566a95c1ad3a3f0cadca36b2500a96fd183ca7b32a29f  local-dimension5-three-loop-form-orbits-gf2.tsv
45bb0be22f555937427306ff531a87e6ebe2bf650ca8d8eccfd56c2eb463b92e  local-dimension5-two-loop-loewy-four-gf2.tsv
~~~

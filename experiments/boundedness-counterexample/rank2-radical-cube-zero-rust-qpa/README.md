# Rank-two radical-cube-zero boundedness search

This experiment searches a fixed representation-infinite two-vertex quiver
over `GF(2)`.  The arrows are loops `u:1->1`, `v:2->2` and cross arrows
`a:1->2`, `b:2->1`.  Every cubic path is zero.  In each of the four uniform
quadratic path spaces

```text
(uu,ab), (ua,av), (vb,bu), (vv,ba)
```

the program enumerates all five subspaces over `GF(2)`: the full relation
space, either coordinate line, the binomial line, and the zero relation
space.  Thus the four base-five digits in the output encode all `5^4=625`
uniform quadratic relation systems.  A digit has the following meaning:

```text
0: both paths are relations       (quadratic quotient dimension 0)
1: the first path is a relation   (quadratic quotient dimension 1)
2: the second path is a relation  (quadratic quotient dimension 1)
3: their sum is a relation        (quadratic quotient dimension 1)
4: neither path is a relation     (quadratic quotient dimension 2)
```

Candidate generation is ordinary Rust.  Quotient construction, complete
indecomposable-module enumeration through the requested total vector-space
dimension, syzygies, deterministic module decomposition, module-isomorphism
tests, and Ext computations use the source-faithful `qpa-core` and
`qpa-gbnp` crates.

For a source module `M`, the all-degree certificate begins with `Omega(M)`,
decomposes it into indecomposables, and recursively closes the set of
indecomposable types under first syzygy.  If the closure terminates, then
additivity and dimension shifting reduce `Ext_A^i(M,N)=0` for every `i>0` to
the finitely many QPA `Ext^1` tests recorded by that closure.  A module whose
type closure exceeds the explicit bound is reported as unresolved and is
never accepted as a candidate.

From the repository root, run the compatibility gate and tests with:

```bash
UV_CACHE_DIR=/tmp/boundedness-uv-cache \
  uv run python tools/research_preflight.py --profile qpa --qpa-timeout 300

CARGO_TARGET_DIR=/tmp/homological-conjectures-boundedness-qpa \
  cargo +1.89.0 test --release --offline \
  --manifest-path experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa/Cargo.toml
```

Regenerate the two durable strata with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-boundedness-qpa \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --minimum-quadratic-dimension 1 --maximum-quadratic-dimension 8 \
  --max-module-dimension 4 --syzygy-type-bound 32 --verbose 0 \
  --output data/boundedness-counterexample/rank2-rad3-through-dimension-4.tsv

CARGO_TARGET_DIR=/tmp/homological-conjectures-boundedness-qpa \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --minimum-quadratic-dimension 1 --maximum-quadratic-dimension 3 \
  --max-module-dimension 5 --syzygy-type-bound 32 --verbose 0 \
  --output data/boundedness-counterexample/rank2-rad3-through-dimension-5.tsv
```

The omitted all-zero quadratic quotient is the radical-square-zero algebra
already covered by the separate scratch calibration.  The finite-field scope
is exactly `GF(2)`.

## Kronecker-return monomial family

The optional family kronecker-return-monomial uses two parallel arrows
a,b:1->2 and one return arrow c:2->1. It kills every cubic path and an
arbitrary subset of the four quadratic paths

~~~text
ac, bc, ca, cb.
~~~

All 16 relation masks are searched. Every algebra is representation-infinite
because its radical-square-zero quotient has a Kronecker component in the
separated quiver. Regenerate the dimension-six certificate with:

~~~bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-boundedness-qpa \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --family kronecker-return-monomial \
  --max-module-dimension 6 --syzygy-type-bound 128 --verbose 0 \
  --output data/boundedness-counterexample/rank2-kronecker-return-rad3-through-dimension-6.tsv
~~~

Expected hash after two byte-identical runs:

~~~text
840a2276c40c1103b8a1ead3cfe1e2cd24b53814ea81685b528c082382203e43  rank2-kronecker-return-rad3-through-dimension-6.tsv
~~~

The Python-boundary migration fixture reproduces the mask `f` row of this
certificate through `import qpa`:

~~~bash
uv run python \
  experiments/boundedness-counterexample/kronecker-return-mask-f-python-qpa.py
~~~

It is a same-engine regression check, not an independent verification of the
Rust computation.  New boundedness experiments should normally use the Python
boundary described in the [experiment-thread README](../README.md); this Rust
program remains the durable generator for the strata recorded here.

The subsequent Python-native restriction stratum tests the 69 self-orthogonal
source-module occurrences over the local subalgebras `GF(2)·1+J(A)`; none
remains self-orthogonal.  Its exact scope is recorded in the
[result summary](../../../results/boundedness-counterexample/kronecker-return-local-restrictions.md).

For focused diagnostics in the original family, --only-choices selects one
four-digit base-five presentation and --verbose 2 prints self-orthogonal
module signatures and compatible pairs.

### Three-arrow Kronecker-return orbit representatives

With `--forward-arrows 3`, the Kronecker-return family has parallel arrows
`a,b,d:1->2`, the return arrow `c:2->1`, and quadratic-path order

~~~text
ac, bc, dc, ca, cb, cd.
~~~

The first three paths and the last three paths are two copies of the
three-dimensional forward-arrow space `V`. An arbitrary uniform quadratic
relation system is therefore a pair of subspaces `(R1,R2)` of `V`. A change
of basis of `a,b,d` acts diagonally on this pair, so its orbit is determined
by

~~~text
(dim R1, dim R2, dim(R1 intersection R2)).
~~~

There are 20 possible triples. Every triple has a coordinate-subspace
representative, so `--orbit-representatives` searches all isomorphism types,
not merely a sample of monomial relation systems. The mask filters
`--only-mask` and `--only-masks` accept one hexadecimal mask or a
comma-separated list.

Regenerate the complete dimension-four orbit output and the dimension-five
stratum in which at least one relation subspace is all of `V` with:

~~~bash
cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --family kronecker-return-monomial --forward-arrows 3 \
  --orbit-representatives --max-module-dimension 4 \
  --syzygy-type-bound 128 --verbose 0 \
  --output data/boundedness-counterexample/rank2-three-arrow-kronecker-return-through-dimension-4.tsv

cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --family kronecker-return-monomial --forward-arrows 3 \
  --only-masks 7,f,1f,38,39,3b,3f --max-module-dimension 5 \
  --syzygy-type-bound 128 --verbose 0 \
  --output data/boundedness-counterexample/rank2-three-arrow-kronecker-return-full-side-through-dimension-5.tsv
~~~

Expected hashes, checked against independent earlier runs:

~~~text
4b574defa5728adf1c8142fa097fe7a630cd4ed35fd9c4432df26e9cd809e2ae  rank2-three-arrow-kronecker-return-through-dimension-4.tsv
94bc2c3dfcabe39dc182d24f8c59a174a53899dfee0b5814ed23dec590a14f78  rank2-three-arrow-kronecker-return-full-side-through-dimension-5.tsv
~~~

The expected output hashes for the original family are:

```text
20b4e6d46b04f1c5a4712a4518c9a5647b1bd5c14ea8eac34d605fa4a30d4738  rank2-rad3-through-dimension-4.tsv
3ef6a14c023f0ff05e0dbe2081adb62394204e35b041908e59b830bbe7f9f160  rank2-rad3-through-dimension-5.tsv
```

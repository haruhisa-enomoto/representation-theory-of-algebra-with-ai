# Computation: three-arrow Kronecker-return relation orbits

Date: 2026-07-21T18:32:12+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Over `GF(2)`, let `Q` have three parallel arrows `a,b,d:1->2` and one return
arrow `c:2->1`.  Every cubic path is killed.  The computation covers every
pair of quadratic relation subspaces

~~~text
R1 <= span{ac,bc,dc},       R2 <= span{ca,cb,cd}
~~~

through indecomposable-module dimension four.  It also covers dimension five
when `R1` or `R2` is the full three-dimensional space.

## Conventions and encoding

Modules are finitely generated right modules.  Quadratic-mask bits are ordered

~~~text
0:ac, 1:bc, 2:dc, 3:ca, 4:cb, 5:cd.
~~~

Changing the basis of `a,b,d` acts diagonally on the two relation subspaces.
Their orbit is determined by `(dim R1,dim R2,dim(R1 intersection R2))`, giving
20 orbit types.  Coordinate subspaces represent every type.  The seven
dimension-five masks are `7,f,1f,38,39,3b,3f`.

## Implementation

- Program: `experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa`
- Backend: source-faithful Rust QPA port, stable crate API; exact preflight
  fixtures passed on 2026-07-21.
- Relevant versions: `qpa-core 0.1.0`, `qpa-gbnp 0.1.0`,
  `rustc 1.89.0 (29483883e 2025-08-04)`.
- Field and side: `GF(2)`, right modules.
- Nondeterminism: none.

Commands from the repository root:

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

## Output

- `data/boundedness-counterexample/rank2-three-arrow-kronecker-return-through-dimension-4.tsv`
- `data/boundedness-counterexample/rank2-three-arrow-kronecker-return-full-side-through-dimension-5.tsv`
- Hashes:

~~~text
4b574defa5728adf1c8142fa097fe7a630cd4ed35fd9c4432df26e9cd809e2ae  rank2-three-arrow-kronecker-return-through-dimension-4.tsv
94bc2c3dfcabe39dc182d24f8c59a174a53899dfee0b5814ed23dec590a14f78  rank2-three-arrow-kronecker-return-full-side-through-dimension-5.tsv
~~~

The all-degree certificate is finite closure of indecomposable syzygy types,
with an explicit 128-type bound.  No closure reached the bound.

## Result

The complete dimension-four orbit scope contains 2,964 indecomposable-module
occurrences, 41 self-orthogonal occurrences, and six compatible pairs, with no
compatible triple.  The seven dimension-five representatives contain 4,562
indecomposable occurrences, 25 self-orthogonal occurrences, and 12 compatible
pairs, again with no triple.  No case was unresolved.

## Canonical implications

No boundedness counterexample exists in the exact finite scope above.  The
calculation gives no conclusion for larger summands or other algebra families.

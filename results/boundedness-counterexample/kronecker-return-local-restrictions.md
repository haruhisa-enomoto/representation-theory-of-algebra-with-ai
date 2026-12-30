# Computation: local restrictions of Kronecker-return self-orthogonal modules

Date: 2026-07-21T21:14:56+09:00
Agent: codex
Status: verified-computationally

## Scope

For a subset `S` of `ac,bc,ca,cb`, let

```text
A_S = GF(2)Q / (S, every cubic path),
```

where `Q` has parallel arrows `a,b:1->2` and a return arrow `c:2->1`.  Inside
`A_S`, put

```text
B_S = GF(2)·1 + J(A_S).
```

Thus `B_S` is a split local algebra whose radical is spanned by the three
arrows and the surviving quadratic paths.  Its dimension is
`8-|S|`, ranging from four to eight.

The source modules are exactly the 69 self-orthogonal indecomposable right
`A_S`-module occurrences through total dimension six certified in
`boundedness-counterexample:6`.  This computation restricts each source along
the unital inclusion `B_S -> A_S`.  It does not cover restrictions of source
modules which are not self-orthogonal, or all indecomposable `B_S`-modules in
the same dimension range.

## Method

The Python QPA binding constructs both quotient algebras and the algebra
homomorphism `B_S -> A_S`.  QPA's scalar-restriction operation constructs the
restricted modules.  For every mask the program:

1. regenerates all indecomposable `A_S`-modules through dimension six;
2. reproduces the indecomposable, self-orthogonal, and unresolved counts in the
   durable Rust certificate for `boundedness-counterexample:6`;
3. restricts the certified source modules, decomposes them, and deduplicates
   the resulting `B_S`-modules by QPA isomorphism;
4. tests self-orthogonality by finite indecomposable syzygy closure; and
5. tests all positive cross-Ext groups between any surviving types.

Deduplication is load-bearing: distinct `A_S`-modules need not remain distinct
after scalar restriction.  In this finite stratum they do remain distinct, but
the program verifies rather than assumes it.

## Implementation and reproduction

- Program:
  `experiments/boundedness-counterexample/kronecker-return-local-restrictions-python-qpa.py`
- Reusable closure code: `lib/boundedness_qpa.py`
- Backend: `qpa-rust` Python binding version `0.1.0`
- Field and side: `GF(2)`, finitely generated right modules
- Syzygy bounds: 128 isomorphism types and total dimension 256
- Source certificate: `rank2-kronecker-return-rad3-through-dimension-6.tsv`,
  SHA-256 `840a2276c40c1103b8a1ead3cfe1e2cd24b53814ea81685b528c082382203e43`

Run from the repository root:

```bash
uv run python \
  experiments/boundedness-counterexample/kronecker-return-local-restrictions-python-qpa.py \
  --output data/boundedness-counterexample/kronecker-return-local-restrictions-gf2.json
```

Two complete runs produced byte-identical certificates with SHA-256

```text
409592ef39281f6555ea8bb4dc9447905443af1dbffebe44b9a54f8ba5633dcb
```

The worst-size mask-`0` pilot took about 24 seconds.  The two complete runs
took about 177 and 180 seconds respectively.

## Result

All 16 source rows agree with the durable Rust computation.  Across the 69
source modules:

```text
restricted occurrences                 69
restrictions remaining indecomposable  69
distinct restricted isomorphism types  69
restricted self-orthogonal types         0
unresolved restricted types              0
compatible pairs                          0
```

Therefore none of the 69 known self-orthogonal Kronecker-return modules
remains self-orthogonal after restriction to `GF(2)·1+J(A_S)`.  In particular,
this rank-reduction mechanism produces no boundedness counterexample in the
recorded source-module range.

## Canonical implications

Identifying the two vertex idempotents through the local subalgebra preserves
indecomposability in every tested case but destroys self-orthogonality in every
case.  Further work should not repeat this restriction on larger modules in the
same 16 presentations without a structural reason that changes the Ext
behaviour.  This is not an exclusion of the local algebras themselves.

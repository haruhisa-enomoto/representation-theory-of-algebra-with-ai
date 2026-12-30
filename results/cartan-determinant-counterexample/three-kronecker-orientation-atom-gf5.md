# Three-Kronecker orientation atom over `GF(5)`

Date: 2026-08-10T03:50:56+09:00

## Result

Let `H` be the path algebra of the three-arrow Kronecker quiver and
`T=T(H)` its trivial extension.  For right `T`-modules, let `P2` be the
inflated sink projective, let `X` be the `(1,1)` brick on which the first
Kronecker arrow is the identity and the other two vanish, and put

```text
M=T direct_sum P2 direct_sum X direct_sum Omega_T(X).
```

After basicizing `T` into its two indecomposable projectives, QPA computes

```text
C(End_T(M))=
[2 3 0 1 1]
[3 2 1 1 2]
[0 1 1 1 0]
[1 1 0 1 1]
[1 2 2 2 1],

det C(End_T(M))=-1.
```

The endomorphism algebra has dimension `31`, five simples, twelve ordinary
quiver arrows, and a complete QPA presentation with 21 minimal relations.
It is not a counterexample.  For its first right simple `S`, QPA gives the
exact nonzero recurrence

```text
Omega^4(S) isomorphic_to (Omega^2(S))^2,
dimvec Omega^2(S)=(6,2,2,2,4).
```

Thus `pd(S)=infinity`.

## Reproduction

From the repository root:

```text
UV_CACHE_DIR=/tmp/uv-cache-cartan uv run python \
  experiments/cartan-determinant-counterexample/three-kronecker-orientation-atom-qpa.py \
  --prime 5 \
  --output data/cartan-determinant-counterexample/three-kronecker-orientation-atom-gf5.json
```

The machine-readable output is ignored at
`data/cartan-determinant-counterexample/three-kronecker-orientation-atom-gf5.json`.

## Provenance and conventions

- Engine: `qpa` Python binding, source-faithful Rust QPA port.
- Port commit reported by the binding:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Coefficient field: `GF(5)`.
- Module side: right.
- Path convention: QPA left-to-right path multiplication.
- Trivial-extension presentation: three arrows in each direction; mixed
  length-two paths vanish, while the three same-index two-cycles at each
  vertex are identified.
- The endomorphism conversion reported a complete relation presentation.

The exact recurrence is a machine-checkable infinite-projective-dimension
certificate, not merely a bounded failure to terminate.

# Computation: Liu--Schulz singleton endomorphism algebras

Date: 2026-07-21T18:10:05+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `r in GF(p)^*`, put

```text
A_{p,r} = GF(p)<x,y,z>/(
    x^2, y^2, z^2,
    yx+rxy, zy+ryz, xz+rzx
)
```

and let `M_1=A_{p,r}/(x+y)A_{p,r}` be the four-dimensional right module.
Rust QPA constructs and classifies all 22 algebras

```text
E_{p,r}=End_{A_{p,r}}(A_{p,r} ⊕ M_1).
```

The computation retains every parameter separately and does not assert that
the resulting algebras are pairwise nonisomorphic.

For completeness, nonzero `c` does not produce a further singleton stratum.
The automorphism `x mapsto x`, `y mapsto c*y`, `z mapsto z` preserves
`A_{p,r}` and takes `(x+y)A_{p,r}` to `(x+c*y)A_{p,r}`. Consequently
`End(A_{p,r} ⊕ M_1)` and `End(A_{p,r} ⊕ M_c)` are isomorphic. This
elementary argument extends the 22 computed representatives to all 156
nonzero `(r,c)` pairs in the four prime fields; it does not add parameters
from extension fields.

## Computation

All quotient-algebra, module, endomorphism-algebra, injective, syzygy,
decomposition, projectivity, and isomorphism computations use Rust QPA with
right modules. The host code only enumerates prime-field parameters, computes
the elementary multiplicative order of `r`, and writes the certificate.

Every endomorphism presentation is certified complete at relation-search
bound eight, with final search length five. Classification uses one preliminary
resolution and periodicity step followed by an exact graph of at most 64
indecomposable syzygy-summand classes.

The result is a sharp dichotomy:

- In the eight cases `r^2=1`, `E_{p,r}` has dimension 20 and is
  Auslander--Gorenstein, with terminal permutation `[1,2]`.
- In the other fourteen cases, `E_{p,r}` has dimension 19 and injective 2 has
  certified infinite projective dimension. Its certificate is a directed
  cycle in an indecomposable syzygy-summand graph containing exactly
  `ord(r)+3` classes.

There is no unresolved case and no counterexample. Combining the scaling
isomorphism with the computation gives 44 Auslander--Gorenstein and 112
infinite-projective-dimension parameter pairs among all nonzero `(r,c)` in
the recorded fields.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `liu_schulz_singletons`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: exact prime-field backend
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable

The repository `qpa` preflight passed the exact projective- and
injective-resolution fixtures before the durable run.

Exact invocation:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin liu_schulz_singletons -- \
  --output data/ar-map-counterexample/liu-schulz-singletons-small-primes.tsv
```

The machine-readable certificate is
`liu-schulz-singletons-small-primes.tsv`,
with SHA-256 hash

```text
3961de1053a3c7bc69a4cddb1a1d04a8de1c3031015a4da68dc0b7ffd6810f82  liu-schulz-singletons-small-primes.tsv
```

The `elapsed_ms` column is intentionally nondeterministic. Two complete runs
had identical presentation and classification columns; only timings changed.

## Result

No algebra in this 22-representative singleton family is a counterexample.
The computation nevertheless demonstrates genuine parameter-order dependence:
the family jumps from Auslander--Gorenstein at orders one and two to a
certified infinite-pd injective at every recorded larger order.

## Canonical implications

Singleton Liu--Schulz modules do not occupy the desired intermediate window.
The next construction-driven test should combine distinct modules from one
`r`-orbit, asking whether adding orbit neighbors repairs finite projective
dimension without forcing the Auslander condition.

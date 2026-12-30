# Computation: order-four Liu--Schulz orbit subsets over GF(5)

Date: 2026-07-21T19:01:13+09:00
Agent: codex
Status: verified-computationally

## Scope

Over `GF(5)`, put

```text
A_2 = GF(5)<x,y,z>/(
    x^2, y^2, z^2,
    yx+2xy, zy+2yz, xz+2zx
),
M_c = A_2/(x+c*y)A_2.
```

The multiplicative orbit of `1` under `c mapsto 2c` is
`[1,2,4,3]`. For every nonempty subset `S` of this orbit, Rust QPA
constructs and classifies

```text
E_S = End_{A_2}(A_2 direct-sum (direct-sum_{c in S} M_c)).
```

There are 15 subset-indexed algebras. The computation does not assert that
they are pairwise nonisomorphic.

## Computation

All quotient-algebra, module, endomorphism-algebra, injective, syzygy,
decomposition, projectivity, and module-isomorphism computations use Rust QPA
with right modules. Host Rust code only enumerates subsets, checks closure
under `c mapsto 4c`, and writes the certificate.

Every endomorphism presentation is certified complete at relation-search
bound eight; the final search lengths are between four and six.
Classification uses one preliminary resolution and periodicity step followed
by an exact graph of at most 32 indecomposable syzygy-summand classes.

Exactly three subsets are stable under `c mapsto 4c`, the parameter action
induced by `Omega^2(M_c) isomorphic to M_{4c}`:

```text
{1,4}, {2,3}, {1,2,4,3}.
```

All three give Auslander--Gorenstein endomorphism algebras. The two
two-element cases have terminal permutation `[1,3,2]`; the full-orbit case
has terminal permutation `[1,4,5,2,3]`.

Each of the other twelve subsets gives an algebra with a certified
infinite-projective-dimension indecomposable injective. Every certificate is
a directed cycle in a graph of seven indecomposable syzygy-summand classes.
There is no unresolved case and no counterexample.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`,
  binary `liu_schulz_orbit_subsets`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp`
  0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: exact `GF(5)` prime-field backend
- Module side: right
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable

The repository `qpa` preflight passed the exact projective- and
injective-resolution fixtures before the durable run.

Exact invocation:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin liu_schulz_orbit_subsets -- \
  --prime 5 --r 2 --class-bound 32 \
  --output data/ar-map-counterexample/liu-schulz-order4-orbit-subsets-gf5.tsv
```

The machine-readable certificate is
`liu-schulz-order4-orbit-subsets-gf5.tsv`,
with SHA-256 hash

```text
ebde1d6619607da4734b295558f620b42ebd3bd52511193e2063c38a53e123eb  liu-schulz-order4-orbit-subsets-gf5.tsv
```

The `elapsed_ms` column is intentionally nondeterministic. Two complete runs
had identical presentation and classification columns; only timings changed.

## Result

No order-four orbit subset over `GF(5)` is a counterexample. Within this
finite stratum, `Omega^2`-stability separates the three
Auslander--Gorenstein cases from the twelve cases with an infinite-pd
injective. This is a computed pattern, not an unrestricted theorem about
Liu--Schulz modules or fields.

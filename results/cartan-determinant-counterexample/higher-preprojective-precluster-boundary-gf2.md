# The smallest tensor higher-preprojective precluster boundary over `GF(2)`

Date: 2026-08-10
Agent: codex

## Question and exact scope

This computation tests the first canonical tensor higher-preprojective input
to the theory-first CM-Auslander compiler.  It is an exact computation over
`GF(2)`; it is not a field-independent classification.

Let `A_2^2=k(0->1->2)/(a_0a_1)` and let
`R=Pi_3(A_2^2)`, with degree dimensions `(5,1)`.  The ambient algebra is the
diagonal product

```text
Gamma = direct_sum_(i>=0) R_i^op tensor R_i.
```

Starting from the indecomposable projective and injective right
`Gamma`-modules, the verifier forms the minimal closure under `tau_2` and
`tau_2^{-1}` and calls its basic additive generator `M`.  It then constructs
QPA's quiver presentation of the endomorphism algebra `B` of `M`.  Passing to
the opposite convention used for left modules changes neither dimension,
global dimension, nor Cartan determinant.

## Exact output

The verifier establishes:

```text
dim Gamma = 26,       vertices = 9,       arrows = 13,
Loewy length Gamma = 3,

number of summands of M = 15,
Ext^1_Gamma(M,M) = 0,
det(dim Hom_Gamma(M_i,M_j)) = 0,

dim B = 48,           vertices = 15,      arrows = 24.
```

Every third syzygy of a simple `B`-module is one of six nonprojective
indecomposable modules.  Closing these six modules under syzygy produces no
new isomorphism class.  Modulo maps through the fifteen indecomposable
projectives, their stable Hom matrix is `I_6`, and syzygy permutes them by

```text
0 -> 1 -> 2 -> 5 -> 4 -> 3 -> 0.
```

For the direct sum `G` of the fifteen projectives and these six modules,

```text
det(dim Hom_B(G_i,G_j)) = 1.
```

The full audit constructs the quiver algebra attached to this 21-object
generator and independently obtains

```text
dimension = 111,
vertices = 21,
arrows = 30,
Cartan determinant = 1,
global dimension = 3.
```

Thus this canonical smallest tensor higher-preprojective/precluster input
does not produce a Cartan counterexample.  The proof that the six modules
exhaust all nonprojective Cohen--Macaulay modules, rather than merely a
computed sample, is recorded in the associated thread note.

## Reproduction

From the repository root, the quick structural audit is

```bash
CARGO_TARGET_DIR=/tmp/cartan-hpp-durable-target \
  cargo +1.89.0 run \
  --manifest-path experiments/cartan-determinant-counterexample/higher-preprojective-precluster-boundary/Cargo.toml \
  --offline --quiet
```

The complete presentation and global-dimension audit is

```bash
CARGO_TARGET_DIR=/tmp/cartan-hpp-durable-target \
  cargo +1.89.0 run \
  --manifest-path experiments/cartan-determinant-counterexample/higher-preprojective-precluster-boundary/Cargo.toml \
  --offline --quiet -- \
  --full \
  --output data/cartan-determinant-counterexample/higher-preprojective-precluster-boundary-gf2.json
```

The full run is deterministic and took about four minutes in this session.
The generated local certificate is
`data/cartan-determinant-counterexample/higher-preprojective-precluster-boundary-gf2.json`
(7,909 bytes in the recorded run).  It includes the full 21-by-21 Cartan
matrix, all six dimension vectors, the third-syzygy assignment of every
simple, the stable Hom matrix, and the syzygy permutation.  The `data/`
directory is intentionally ignored by Git.

## Backend and conventions

- Rust `1.89.0`, Cargo `1.89.0`.
- Source-faithful QPA Rust port: `qpa-core 0.1.0` and `qpa-gbnp 0.1.0`.
- `numerica 2.1.0`, specialized `GF(2)` coefficients.
- Right modules; QPA path-algebra and endomorphism-presentation conventions.
- The diagonal algebra is built first by exact structure constants, avoiding
  any ambiguity about path-product order.
- Quotient dimensions, module decomposition, isomorphism, Ext, syzygies,
  stable Hom modulo projectives, endomorphism presentations, Cartan matrices,
  and simple resolutions are all computed by the QPA port.
- Bareiss elimination over the integers is used only to take determinants of
  the exact integer Hom and Cartan matrices returned by QPA.

The verifier contains assertions for every displayed invariant and rejects an
endomorphism presentation if QPA reports that its relation search may be
incomplete.

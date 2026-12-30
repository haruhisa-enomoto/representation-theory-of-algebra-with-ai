# Computation: small acyclic nonmonomial relation families

Date: 2026-07-21T11:01:03+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Over `GF(2)`, test whether a connected simple acyclic bound quiver in one of
five small relation families can have a well-defined bijective right
Auslander--Reiten map without being Auslander--Gorenstein.

The search covers exactly 356,751 presentation orbits. It is complete in the
following finite strata:

- one binomial relation on four, five, or six vertices;
- one binomial and one monomial relation on four or five vertices, and on
  six vertices with six through nine arrows;
- two binomial relations on five vertices, and on six vertices with six
  through eight arrows;
- two binomial and one monomial relation on five vertices, and on six
  vertices with six or seven arrows; and
- three binomial relations on five vertices, and on six vertices with six or
  seven arrows.

No claim is made about other coefficient fields, parallel arrows, quivers with
oriented cycles, larger quivers, denser omitted six-vertex strata, or other
relation spaces.

## Conventions and encoding

Every quiver is connected, has no loops or parallel arrows, and is represented
in a topological order. The generator enumerates every forward-arrow subset
and canonicalizes under all vertex permutations, so this represents every
simple acyclic quiver in the stated scope. Relation paths have length at least
two.

A binomial is `p+q` for two distinct parallel paths. Multiple binomials are
required to be linearly independent over `GF(2)`, and the generator
canonicalizes the full generated relation subspace, not merely the displayed
basis. In a mixed family, the monomial relation does not divide a displayed
binomial term. Canonicalization removes quiver automorphisms and changes of
binomial basis. Different retained presentations may still define isomorphic
quotients; the totals therefore count presentation orbits, not asserted
algebra-isomorphism classes. This harmless overcount does not weaken
exhaustion of the stated families.

Vertices and arrow indices in certificates are zero-based. Rust QPA constructs
the actual quotient algebra and uses finitely generated right modules. The
shared classifier computes projective covers, injectivity, minimal projective
resolutions, tops, and injective dimensions through `qpa-core` and `qpa-gbnp`.
It first tests the necessary 1-Gorenstein condition. It then reads the last
nonzero projective in each indecomposable injective resolution, tests whether
the assignments form a permutation, and checks every Auslander bound. The
resolution cutoff is `2n+2`; no candidate reached it.

## Implementation

- Generator: `experiments/ar-map-counterexample/one-binomial-acyclic-rust-qpa`
- Shared module classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: specialized `GF(2)` backend
- Nondeterminism: none. Rayon changes scheduling only; results are collected in
  deterministic candidate order.
- Compatibility gate: `uv run python tools/research_preflight.py --profile qpa`
  passed the exact projective- and injective-resolution fixtures.
- Calibration: the diamond is Auslander--Gorenstein with terminal permutation
  `[4,3,2,1]`; the pentagon is nonbijective with terminal list
  `[5,5,4,2,1]`; the `M3` incidence algebra has terminal multiplicity two and
  is not well-defined.

Each run used this exact command form:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/one-binomial-acyclic-rust-qpa/Cargo.toml -- \
  --family FAMILY --vertices N [--min-arrows A --max-arrows B] \
  --threads T --batch-size BATCH --record-survivors-only \
  --output data/ar-map-counterexample/FILE.tsv
```

The exact substitutions were:

| family | vertices | arrows | threads | batch | output suffix |
|---|---:|---:|---:|---:|---|
| one-binomial | 4 | all | 4 | 100 | `one-binomial-acyclic-size-4` |
| one-binomial | 5 | all | 8 | 300 | `one-binomial-acyclic-size-5` |
| one-binomial | 6 | all | 16 | 3,200 | `one-binomial-acyclic-size-6` |
| binomial-plus-monomial | 4 | all | 4 | 100 | `binomial-plus-monomial-acyclic-size-4` |
| binomial-plus-monomial | 5 | all | 12 | 1,000 | `binomial-plus-monomial-acyclic-size-5` |
| binomial-plus-monomial | 6 | 6--9 | 16 | 4,000 | `binomial-plus-monomial-acyclic-size-6-arrows-6-9-survivors` |
| two-binomials | 5 | all | 12 | 1,200 | `two-binomials-acyclic-size-5` |
| two-binomials | 6 | 6--8 | 16 | 3,200 | `two-binomials-acyclic-size-6-arrows-6-8-survivors` |
| two-binomials-plus-monomial | 5 | all | 12 | 1,800 | `two-binomials-plus-monomial-acyclic-size-5-survivors` |
| two-binomials-plus-monomial | 6 | 6--7 | 12 | 1,800 | `two-binomials-plus-monomial-acyclic-size-6-arrows-6-7-survivors` |
| three-binomials | 5 | all | 12 | 1,200 | `three-binomials-acyclic-size-5-survivors` |
| three-binomials | 6 | 6--7 | 12 | 1,200 | `three-binomials-acyclic-size-6-arrows-6-7-survivors` |

For rows marked `all`, the arrow bounds were omitted. The remaining rows used
the displayed `--min-arrows` and `--max-arrows` values. The `.tsv` suffix is
added to each output suffix above.

## Output

| family | vertices/arrows | total | not 1-Gorenstein | not well-defined | nonbijective | Auslander--Gorenstein |
|---|---:|---:|---:|---:|---:|---:|
| one binomial | 4/all | 12 | 11 | 0 | 0 | 1 |
| one binomial | 5/all | 852 | 849 | 0 | 1 | 2 |
| one binomial | 6/all | 79,500 | 79,493 | 0 | 4 | 3 |
| binomial + monomial | 4/all | 10 | 10 | 0 | 0 | 0 |
| binomial + monomial | 5/all | 4,978 | 4,976 | 0 | 0 | 2 |
| binomial + monomial | 6/6--9 | 205,017 | 205,004 | 1 | 6 | 6 |
| two binomials | 5/all | 2,954 | 2,951 | 1 | 0 | 2 |
| two binomials | 6/6--8 | 24,885 | 24,870 | 5 | 2 | 8 |
| two binomials + monomial | 5/all | 15,012 | 15,006 | 6 | 0 | 0 |
| two binomials + monomial | 6/6--7 | 11,534 | 11,490 | 38 | 2 | 4 |
| three binomials | 5/all | 8,254 | 8,254 | 0 | 0 | 0 |
| three binomials | 6/6--7 | 3,743 | 3,731 | 4 | 0 | 8 |
| **Total** |  | **356,751** | **356,645** | **55** | **15** | **36** |

No candidate has status `COUNTEREXAMPLE` or `RESOLUTION_BOUND`. Compact
certificates retain every row not rejected at the 1-Gorenstein gate and put
the exhaustive counts in the final comment line.

Certificate SHA-256 hashes:

```text
32acf9adde32fbf86406c312949785ed04d63135514107dc2186a58e16e08711  binomial-plus-monomial-acyclic-size-4.tsv
68863045a58728dc11549c70791d364c8b30f1dc05394e2d11922b8aeeceacc1  binomial-plus-monomial-acyclic-size-5.tsv
f3c0146da3042386367bb133ff8dd5c72affb611e476a4befe1fd4c49c081018  binomial-plus-monomial-acyclic-size-6-arrows-6-9-survivors.tsv
b09084496aaf2b01f48c93de58cea19522b7d014946c6b62f21a69518fbbdd15  one-binomial-acyclic-size-4.tsv
0edd61a5a32cf914c35ca553e272c5f7a0f0eefceace4494ef9caa9adf079497  one-binomial-acyclic-size-5.tsv
499f46d9b5445d0e6570ce51c7a6ded5fdd94f421fc77ad72abbd6d1495bfacf  one-binomial-acyclic-size-6.tsv
1128867e6be4dc143173815783093085e8a02a4ed688de671f41a6371fcd02ca  three-binomials-acyclic-size-5-survivors.tsv
103b111568f0a044413670108302bc2f00e6c0f59074aeb600c7f8c638875ac3  three-binomials-acyclic-size-6-arrows-6-7-survivors.tsv
fbb899c12015bbe4a0593f1001fe0502f00b0175af2c48a8d7bc85e8c89c6152  two-binomials-acyclic-size-5.tsv
09e3a89b6b23fb00fc3e5d150ffc2099cae918be475e2589eae1b648aad1a5f5  two-binomials-acyclic-size-6-arrows-6-8-survivors.tsv
6b3b32ca712bf9aa8cd6785b5753042dfc3aa930e6ef60944d7e060aab7c33cb  two-binomials-plus-monomial-acyclic-size-5-survivors.tsv
ef7fb48a6f9f4480fc6376db6b5d76b7b6d99080362b636c35940a20d9011ab3  two-binomials-plus-monomial-acyclic-size-6-arrows-6-7-survivors.tsv
```

## Result

There is no `GF(2)` counterexample in the finite strata above. Whenever the
right AR map is well-defined and bijective, every Auslander bound passes. The
quivers are acyclic and the relations are admissible, so these algebras have
finite global dimension; the 36 surviving cases are therefore Auslander
regular.

The negative result is field-specific. It does not establish the conjecture
for these presentation shapes over an algebraically closed field, because
homological ranks can depend on the characteristic.

## Canonical implications

The sparse acyclic one-, two-, and three-binomial strata above are exhausted
over `GF(2)`. Further brute-force density expansion has diminishing value: in
the completed six-vertex mixed strata, all survivors were already concentrated
at the sparse end. A materially different next probe should vary the
coefficient field or introduce controlled oriented cycles while continuing to
delegate all module computations to Rust QPA.

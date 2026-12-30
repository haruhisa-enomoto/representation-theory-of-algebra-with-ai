# Computation: rigid sextuples over preprojective A4

Date: 2026-07-21T21:21:14+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `B` be the preprojective algebra of Dynkin type `A4` over `GF(2)`, and let
`X_1,...,X_30` be the nonprojective indecomposable right `B`-modules of length
at most five in the QPA enumeration. A subset `S` is called rigid here when

```text
Ext_B^1(X_i,X_j)=0 for every ordered pair X_i,X_j in S.
```

For every rigid six-element subset, the calculation constructs the basic
bound-quiver algebra

```text
E_S = End_B(B direct-sum (direct-sum_{X in S} X))
```

and classifies its right Auslander--Reiten map. The exact QPA compatibility
calculation gives the following rigid-subset counts:

| cardinality | rigid subsets |
|---:|---:|
| 1 | 30 |
| 2 | 254 |
| 3 | 910 |
| 4 | 1,562 |
| 5 | 1,266 |
| 6 | 388 |

There is no rigid subset of larger cardinality, and the inclusion-maximal
rigid subsets are exactly the 388 sextuples. Thus every rigid subset in this
bounded list extends to one of the sextuples classified here.

This is not a classification of nonrigid subsets, of modules beyond the
length-five cutoff, or of modules first defined over a larger field.

## Conventions and computation

The doubled `A4` quiver has arrows

```text
a0: 1 -> 2,  a1: 2 -> 1,
a2: 2 -> 3,  a3: 3 -> 2,
a4: 3 -> 4,  a5: 4 -> 3
```

and relations `a0*a1`, `a1*a0+a2*a3`, `a3*a2+a4*a5`, and
`a5*a4`. All modules are right modules. QPA performs the bounded
indecomposable enumeration, projective removal, every directed `Ext^1`
calculation, endomorphism-algebra construction, projective resolutions,
decompositions, and module-isomorphism tests. Python supplies only candidate
enumeration, orchestration, and certificate handling.

The rigid sextuples are ordered lexicographically by their zero-based module
indices. Endomorphism-algebra conversion searches through path-length layer
eight and rejects a case unless QPA certifies that its relations are complete.
All 388 conversions completed. Their final relation-search lengths were six
in 184 cases, seven in 190 cases, and eight in 14 cases.

The shared classifier computes two resolution steps, checks whole-syzygy
periodicity through that depth, and can explore up to 64 indecomposable
syzygy-summand classes. No cutoff occurred. Every case was
Auslander--Gorenstein, with terminal permutation

```text
[4, 3, 2, 1, 5, 6, 7, 8, 9, 10].
```

## Implementation and mixed-engine boundary

- Default program:
  `experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py`
- Frozen Rust reproducer:
  `experiments/ar-map-counterexample/gendo-preprojective-a4-rust-qpa`
- Shared classifier: `lib/ar_map_qpa`
- QPA API version: `qpa-rust` 0.1.0
- Python: 3.12.11
- Rust toolchain for the saved chunks: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: `GF(2)`
- Module side: right

The first 387 rows were computed with the Rust-QPA crate boundary on the
disjoint intervals

```text
[0,97), [97,194), [194,291), [291,387).
```

Each saved Rust invocation had the form

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path \
  experiments/ar-map-counterexample/gendo-preprojective-a4-rust-qpa/Cargo.toml \
  -- --subset-size 6 --rigid-only --start-index START --end-index END \
  --output OUTPUT
```

After the project changed its default boundary to the Python QPA binding,
indices 0, 97, 194, and 386 were recomputed there. Module selections,
dimension certificates, endomorphism-algebra vertex counts, relation-search
lengths, classifications, and terminal permutations matched the Rust rows
exactly. The sole missing row, index 387, was then computed with

```bash
uv run python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 6 --rigid-only --start-index 387 --end-index 388 \
  --output \
  .research-scratch/ar-map-counterexample/qpa-python-migration/index-387.tsv
```

The merged certificate was audited by rebuilding the 30 QPA modules and the
full QPA `Ext^1` compatibility matrix, checking its exact 388-row candidate
order and encodings, and verifying that no rigid sextuple extends to size
seven:

```bash
uv run python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 6 --rigid-only \
  --audit-certificate \
  data/ar-map-counterexample/gendo-preprojective-a4-rigid-sextuples-gf2.tsv
```

A deterministic Bron--Kerbosch enumeration of the mutual QPA compatibility
graph found the 388 maximal rigid subsets. An independent exhaustive test of
all 768,211 subsets of sizes one through six reproduced the rigid counts
above and the same maximal list:

```bash
uv run python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --maximal-rigid-only --selection-summary \
  --selection-summary-output \
  data/ar-map-counterexample/gendo-preprojective-a4-rigid-lattice-gf2.json
```

## Output

| classification | count |
|---|---:|
| Auslander--Gorenstein | 388 |
| all other classifications | 0 |
| unresolved | 0 |
| counterexample | 0 |
| **total** | **388** |

The machine-readable certificate is
`gendo-preprojective-a4-rigid-sextuples-gf2.tsv`.
Its SHA-256 hash is:

```text
d0dc8abd9ab9f01981dee53cd98777b9ff59399fc21dd8ca9e878bb51bad924e  gendo-preprojective-a4-rigid-sextuples-gf2.tsv
```

The independently cross-checked compatibility summary is
`gendo-preprojective-a4-rigid-lattice-gf2.json`,
with SHA-256 hash:

```text
085f90702b61abf78a2510adf48af4ff22e56ac598fee24879099db07f04deef  gendo-preprojective-a4-rigid-lattice-gf2.json
```

## Result

No inclusion-maximal rigid subset in this bounded 30-module list produces a
counterexample. The maximal rigid subsets are precisely the 388 sextuples,
and every corresponding endomorphism algebra is Auslander--Gorenstein. By
claim 3, the same conclusion holds after base change to every field extension
of `GF(2)` for these exact split basic algebras.

Any next test inside this 30-module list must therefore leave the rigid locus;
the other distinct alternative is to leave the length-five module cutoff.

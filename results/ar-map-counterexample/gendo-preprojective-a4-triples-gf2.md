# Computation: triple generator-cogenerators over preprojective A4

Date: 2026-07-21T14:48:23+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `B` be the preprojective algebra of Dynkin type `A4` over `GF(2)`, and let
`X_1,...,X_30` be the nonprojective indecomposable right `B`-modules of length
at most five in the deterministic Rust-QPA enumeration. For every three-element
subset `S` of this list, the calculation constructs

```text
E_S = End_B(B ⊕ ⊕_{X in S} X)
```

as a basic bound-quiver algebra and classifies its right Auslander--Reiten map.
The exact finite scope contains `binomial(30,3)=4,060` subset-indexed cases. It
does not assert that the length cutoff exhausts all indecomposable `B`-modules,
and it does not cover other subset sizes, repeated nonprojective summands, or
generator-cogenerators first defined over a larger field.

## Conventions and encoding

The doubled `A4` quiver has arrows

```text
0 -> 1, 1 -> 0, 1 -> 2, 2 -> 1, 2 -> 3, 3 -> 2
```

and relations `a0*a1=0`, `a1*a0+a2*a3=0`,
`a3*a2+a4*a5=0`, and `a5*a4=0`. All modules are right modules. The program
compares the bounded indecomposable enumeration with the four QPA-computed
indecomposable projectives and retains exactly 30 nonprojective isomorphism
classes. Indices 0 through 4,059 enumerate the triples lexicographically. Each
row records the one-based module indices and their dimension vectors.

The endomorphism-algebra conversion searches through path-length layer eight
and rejects a row unless Rust QPA certifies that its relation set is complete.
All 4,060 searches completed. Their final search lengths were four in 628
cases, five in 2,150, six in 1,096, seven in 184, and eight in two.

The shared classifier computes two resolution steps, checks whole-syzygy
periodicity through that depth, and then explores up to 64 nonprojective
indecomposable syzygy-summand classes using QPA projective covers,
decompositions, and module-isomorphism tests. All 3,122 infinite-pd outcomes
are certified by a directed cycle in that graph; no graph needed more than 18
classes. Thus no runtime cutoff is treated as a classification.

## Implementation

- Program: `experiments/ar-map-counterexample/gendo-preprojective-a4-rust-qpa`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: specialized `GF(2)` backend
- Module side: right
- Nondeterminism: none apart from the recorded elapsed-time column
- Compatibility gate: the Rust-QPA projective/injective-resolution fixtures
  passed before this campaign run
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable

The release binary was built under
`/tmp/homological-conjectures-qpa-rust` and invoked on the four disjoint
half-open intervals

```text
[0,1015), [1015,2030), [2030,3045), [3045,4060).
```

Each invocation had the form

```bash
/tmp/homological-conjectures-qpa-rust/release/ar-map-gendo-preprojective-a4 \
  --subset-size 3 --start-index START --end-index END \
  --output .research-scratch/ar-map-counterexample/a4-triples/BATCH.tsv
```

The four outputs were merged in index order after each process exited
successfully. The durable certificate records the exact intervals in its
header, and a separate audit checked contiguous indices 0 through 4,059,
aggregate counts, conversion bounds, and witness forms.

## Output

| classification | count |
|---|---:|
| Auslander--Gorenstein | 928 |
| infinite projective dimension of an indecomposable injective | 3,122 |
| well-defined but nonbijective terminal map | 10 |
| all other classifications | 0 |
| unresolved | 0 |
| counterexample | 0 |
| **total** | **4,060** |

The machine-readable certificate is
`gendo-preprojective-a4-triples-gf2.tsv`.
Its SHA-256 hash is:

```text
0a365a82f3eb8bbd4dcb538d6d77e1fd84edb90788d26ff769e91d38bd5cc5ca  gendo-preprojective-a4-triples-gf2.tsv
```

## Result

No algebra in this 4,060-member family is a counterexample. Every algebra with
a well-defined bijective right Auslander--Reiten map is among the 928
Auslander--Gorenstein cases. The other cases either have an indecomposable
injective of certified infinite projective dimension or a nonbijective
terminal assignment.

Claim 3 transfers the same conclusion to every field extension of `GF(2)` for
these 4,060 base-changed split basic algebras. This does not enumerate all
generator-cogenerators over the algebraic closure.

## Canonical implications

Together with claim 8, every singleton, pair, and triple in this bounded
30-module list is excluded. Larger subsets remain open, but a blind quadruple
run would already have 27,405 cases; a more selective structured extension or
another construction family may have better expected value.

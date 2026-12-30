# Computation: Nakayama vertex-partition rank compression

Date: 2026-07-21T22:41:22+09:00
Agent: codex
Status: verified-computationally

## Scope

Let `A(c)` be the cyclic Nakayama algebra over `GF(2)` with Kupisch series
`c`. The four source series are

```text
[3,4,4,4], [5,6,6], [3,4,3,4], [5,6,5,6,6,6].
```

These are explicit representation-finite examples drawn from Enomoto,
arXiv:2301.13498v2, TeX lines 1122--1156, 1193--1215, and 1340--1356. They
cannot themselves refute boundedness. They are used here only because all
indecomposables can be enumerated and many are self-orthogonal.

For every proper set partition `pi` of the vertices, form the unital
subalgebra

```text
B_pi = (direct sum over blocks C of GF(2) * sum_{i in C} e_i) + J(A(c)).
```

Its rank is the number of blocks. Restrict every self-orthogonal
indecomposable `A(c)`-module to `B_pi`, decompose it, deduplicate isomorphism
types, and test all positive self- and cross-Ext groups. This covers all 234
proper partitions of the four source vertex sets.

The computation also enumerates every indecomposable target module through
total dimension six for 15 selected partitions whose restricted modules came
closest to the rank bound: four rank-three, two rank-four, and nine rank-five
targets.

## Source and restriction results

The complete source enumeration and maximum restricted clique sizes are:

| Kupisch series | Source indecomposables | Source self-orthogonal | Proper partitions | Maximum clique by target rank |
|---|---:|---:|---:|---|
| `[3,4,4,4]` | 15 | 9 | 14 | rank 1: 0; rank 2: 1; rank 3: 3 |
| `[5,6,6]` | 17 | 10 | 4 | rank 1: 0; rank 2: 1 |
| `[3,4,3,4]` | 14 | 10 | 14 | rank 1: 0; rank 2: 1; rank 3: 3 |
| `[5,6,5,6,6,6]` | 34 | 20 | 202 | rank 1: 0; rank 2: 1; rank 3: 2; rank 4: 4; rank 5: 5 |

No restricted compatibility clique is larger than the target rank, and no
closure is unresolved. In the 15 direct target searches, QPA finds 1,040
indecomposable occurrences, 169 self-orthogonal occurrences, and 462
compatible pairs. Every maximum clique again has size exactly the target rank;
none is oversized and none is unresolved.

## Method

QPA constructs each source and target quotient. For each partition, an actual
quotient-to-quotient algebra homomorphism maps a block idempotent to the sum of
its source idempotents and maps every radical arrow identically. QPA performs
scalar restriction, decomposition, isomorphism testing, indecomposable-module
enumeration, syzygies, and Ext. The restriction calculations use bounds of
256 indecomposable syzygy types and total syzygy dimension 1,024.

No representation-finiteness prefilter is applied to target algebras. Such a
classification would be an additional potentially expensive computation and
is unnecessary for the cheaper restriction and bounded module searches. The
result makes no claim that any particular target is representation-infinite.

## Implementation and reproduction

- Program:
  `experiments/boundedness-counterexample/nakayama-rank-compression-python-qpa.py`
- Reusable closure code: `lib/boundedness_qpa.py`
- Backend: `qpa-rust` Python binding version `0.1.0`
- Python: `3.12.11`
- Field and side: `GF(2)`, finitely generated right modules
- Certificate:
  `data/boundedness-counterexample/nakayama-rank-compression-gf2.json`

Run from the repository root:

```bash
uv run python \
  experiments/boundedness-counterexample/nakayama-rank-compression-python-qpa.py
```

Two complete runs produced byte-identical certificates with SHA-256

```text
0613c8e3a21a892a2e30e129f2208b4f0dd639073576fa8fead9d5fc33c08df8
```

## Limitations

The restriction statement concerns only the source self-orthogonal modules,
not all modules over all 234 targets. The arbitrary-module statement concerns
only the 15 listed target presentations and modules through dimension six.
Neither is a representation-type classification.

## Canonical implications

Simply identifying primitive idempotents while keeping the entire radical
does not preserve enough all-degree compatibility to beat the reduced rank in
these four dense Nakayama sources. Larger repetitions of the same partition
sweep have lower expected value unless a theorem predicts which Ext groups
survive. Representation-finite algebras remain useful as sources for an
algebra-changing construction, but not as candidate counterexamples.

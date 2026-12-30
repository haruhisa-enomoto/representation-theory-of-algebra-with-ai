# Exact tensor-cube capacity of three complete Nakayama source pools

Date: 2026-07-22T14:44:14+09:00
Agent: codex
Status: verified-computationally

## Scope

For the complete elementary self-orthogonal pools of the cyclic Nakayama
algebras over `GF(2)` with Kupisch series

```text
[5,6,6], [3,4,4,4], [3,4,3,4],
```

form all tensor words of length three and apply the exact positive/strong
criterion of `boundedness-counterexample:20`.  The graphs below are
unrestricted: they impose no pairwise non-isomorphism filter and therefore
can only overcount possible basic tensor summands.

## Result

| Kupisch series | rank | letters | words | edges | projective lower bound | exact maximum clique |
|:--|--:|--:|--:|--:|--:|--:|
| `[5,6,6]` | 3 | 10 | 1,000 | 125,840 | 27 | 27 |
| `[3,4,4,4]` | 4 | 9 | 729 | 158,949 | 64 | 64 |
| `[3,4,3,4]` | 4 | 10 | 1,000 | 350,284 | 64 | 64 |

Thus each word graph has clique number exactly `rank^3`.  The lower bounds
are the mutually non-isomorphic tensor products of indecomposable
projectives.

The first two maxima were decided directly.  For `[3,4,3,4]`, the letter
permutation

```text
(0 2)(1 3)(4 6)(5 7)(8 9)
```

acts independently in the three coordinates, and coordinate permutations
also preserve the entire 1,000-vertex graph.  The five generators were
checked edge by edge.  They give 35 word orbits, of which 31 are
nonprojective.  Any hypothetical 65-clique contains a nonprojective word, so
an automorphism moves one of its words to one of the 31 representatives.
After forcing a representative, its neighbor graph has eight universal
vertices.  Peeling them reduces the required neighbor clique from 64 to 56.
An exact maximum-clique calculation gives 55 in every one of the 31 peeled
graphs.  Hence every forced neighbor graph has maximum 63 and no 65-clique
exists.

## Computation

The inherited relation tables are

```text
data/boundedness-counterexample/nakayama-tensor-k566-gf2.json
data/boundedness-counterexample/nakayama-tensor-k3444-gf2.json
data/boundedness-counterexample/nakayama-tensor-k3434-gf2.json
```

They were produced with the source-faithful QPA Rust engine through the
Python `qpa` API, over `GF(2)` for right modules, and already certify every
positive Ext degree for every elementary letter.  Generate the length-three
graphs with, for example,

```text
uv run python experiments/boundedness-counterexample/tensor-word-capacity/export_tensor_graph.py data/boundedness-counterexample/nakayama-tensor-k3434-gf2.json GRAPH.clq --length 3 --unrestricted
```

Prepare the 31 exact forced decisions with

```text
uv run python experiments/boundedness-counterexample/tensor-word-capacity/nakayama_length3_orbit_reduction.py GRAPH.clq OUT --alphabet 10 --length 3 --sigma 2,3,0,1,6,7,4,5,9,8 --projectives 4,6,8,9 --target 65
```

The exact clique solver was MoMC2016 by Chu-Min Li and Hua Jiang, using the
authors' revised 2019 source at
`https://www.mis.u-picardie.fr/~cli/MoMC2016.c`, SHA-256
`ffe9251b95853997e43426a401c0c8e0d4eb8488375d9e753286bd60aebd3ccd`.
It was compiled on `x86_64` with GCC 11.4.0 by

```text
gcc -O3 -DNDEBUG -DMOMC MoMC2016.c -o MoMC -lm
```

The machine-readable decision record is
`data/boundedness-counterexample/nakayama-tensor-length3-decisions-gf2.json`.
The three durable exporters regenerated graphs identical to the decided
graphs; the orbit reducer independently regenerated all 31 decided edge
sets.

## Limitations

This is a complete length-three word calculation for the three displayed
pools only.  It does not cover arbitrary tensor-product modules, other
Nakayama algebras, or the 20-letter rank-six pool `[5,6,5,6,6,6]`.  That
last tensor cube has 8,000 words and was not opened without a mechanism
predicting a break from the repeated exact-rank boundary.

## Canonical implications

The nontransitive positive/strong geometry in these three complete Nakayama
pools still cannot amplify past tensor rank at word length three.  Repeating
these same pools at length two or three has no expected value; a continuation
needs a different elementary relation table or a structural reason to attack
the rank-six cube.

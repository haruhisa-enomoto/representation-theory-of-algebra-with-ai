# Exact tensor-square capacity of the four Nakayama source pools

Date: 2026-07-22T13:06:42+09:00
Agent: codex
Status: verified-computationally

## Scope

This computation returns to the four cyclic Nakayama algebras used as source
algebras in claim 12, with Kupisch series

```text
[3,4,4,4], [5,6,6], [3,4,3,4], [5,6,5,6,6,6].
```

They are the explicit representation-finite Wakamatsu-tilting examples from
Enomoto, arXiv:2301.13498v2.  The last example is especially relevant because
its directed Wakamatsu relation is nontransitive.  Rather than compressing
vertices, the present computation takes the complete pool of indecomposable
self-orthogonal modules over each source and applies the exact tensor-square
criterion of claim 20.

For elementary letters `M_r`, the recorded relations are

```text
P(r,s): Ext^{>0}(M_r,M_s)=0,
S(r,s): P(r,s) and Hom(M_r,M_s)=0.
```

The unrestricted word graph imposes no non-isomorphism filter, so it can only
overcount possible basic tensor summands.

## Result

| Kupisch series | rank | all indecomposables | self-orthogonal letters | positive pairs | strong pairs | tensor words | word-graph edges | maximum clique |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| `[3,4,4,4]` | 4 | 15 | 9 | 63 | 24 | 81 | 1,800 | 16 |
| `[5,6,6]` | 3 | 17 | 10 | 63 | 14 | 100 | 1,330 | 9 |
| `[3,4,3,4]` | 4 | 14 | 10 | 78 | 40 | 100 | 2,982 | 16 |
| `[5,6,5,6,6,6]` | 6 | 34 | 20 | 292 | 150 | 400 | 46,792 | 36 |

In every row the clique number is exactly `rank^2`.  The `rank^2` tensor
products of indecomposable projectives give the lower bound.  Exact target
decisions found no clique of size `rank^2+1` in the unrestricted graph.

All 80 indecomposable modules in the four complete representation-finite
categories were considered.  There are 49 self-orthogonal occurrences, no
unresolved all-degree check, and no nontrivial End-residue degree.

## Computation and audit

The relation-table generator is
`experiments/boundedness-counterexample/nakayama-tensor-capacity-python-qpa.py`.
Actual algebra, module, Hom, Ext, endomorphism, and syzygy computations use the
source-faithful QPA Rust port through the Python `qpa` API.  The session QPA
preflight passed.  Conventions are `GF(2)`, right modules, workspace API
version `0.1.0`, and Rust toolchain `1.88.0`.

For each Kupisch series, run for example:

```text
uv run python experiments/boundedness-counterexample/nakayama-tensor-capacity-python-qpa.py --kupisch 5,6,6 --output data/boundedness-counterexample/nakayama-tensor-k566-gf2.json
```

The word graphs are exported with
`experiments/boundedness-counterexample/tensor-word-capacity/export_tensor_graph.py`
and decided by the validated exact solver `max_clique.rs` from claim 21.
The three smaller negative decisions use respectively 20, 15, and 1,966
search nodes.  The rank-six graph uses 840,157,517 nodes and 782.666074
seconds with eight threads and split depth two.  Its durable relation table is
identical, entry for entry, to the table from which the decided 400-vertex,
46,792-edge graph was exported.

The four complete relation tables and
`nakayama-tensor-decisions-gf2.json` are under
`data/boundedness-counterexample/`.

## Limitations

This closes tensor words of length two from the complete self-orthogonal
module pools of these four source algebras.  It is not a theorem for all
Nakayama algebras, arbitrary tensor-product modules, or longer tensor words.

## Canonical implications

Even the full nontransitive one-way Ext geometry of Enomoto's rank-six
example has tensor-square capacity exactly equal to tensor rank.  Repeating
length two on these sources has no value.  A continuation would need longer
words or a source whose directed relation table breaks this observed cap.

# Exact tensor-square boundary in the coil and Rickard--Schofield pools

Date: 2026-07-22T11:20:44+09:00
Agent: codex

## Exact graph tested

For elementary indecomposable self-orthogonal letters `M_1,...,M_m`, retain
the directed relations from claim 20,

```text
P(r,s): Ext^{>0}(M_r,M_s)=0,
S(r,s): P(r,s) and Hom(M_r,M_s)=0.
```

The length-two word graph has vertex set `{1,...,m}^2`.  Distinct words `u,v`
are adjacent when positive Ext vanishes in both directions, equivalently when
in each direction either one coordinate is strong or both coordinates are
positive.  This is the exact Kunneth criterion of claim 20.

The **unrestricted** graph does not require a certificate that the two word
modules are non-isomorphic.  It can therefore overcount the number of
summands, never undercount it.  If this graph has no clique larger than the
rank of the tensor-square algebra, then the recorded letters cannot produce a
boundedness counterexample at word length two.

## Rickard--Schofield result

The full symmetry-reduced scopes inherited from claims 15 and 18 were
recomputed with both positive and strong directed relations:

| arms | rank | module bound | classes | elementary occurrences | positive arrows including diagonals | strong arrows |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 5 | 10 | 99 | 738 | 208 |
| 3 | 5 | 5 | 31 | 478 | 5,500 | 1,836 |
| 4 | 6 | 4 | 90 | 1,694 | 22,923 | 9,119 |

All 131 unrestricted word graphs have no clique of size respectively 17, 26,
or 37.  Thus no tensor-square word family from these pools exceeds the tensor
algebra rank.  There are no unresolved closures.  All residue degrees are one.

As a cross-check, every one of the 131 certified-type counts and strong-arrow
counts agrees with the earlier independently stored claim-18 data.  The few
rows where the unrestricted graph is larger than the dimension-certified
graph are negative in both graphs.

## Selected coil result

Among the 21 rank-six Happel--Unger pair compressions, merging vertices 4 and
5 gave the richest strong relation in claim 18.  Its exact relation table has

```text
26 elementary letters,
498 positive arrows including 26 diagonals,
282 strong arrows.
```

There are 676 length-two words.  The strongly separated graph has 123,702
edges and no 37-clique.  The unrestricted graph has 125,676 edges; every one
of its extra compatible pairs has unequal tensor dimension vector, so this
unrestricted graph is itself a non-isomorphism-certified graph.  An exact
search exhausted 4,200,509,656 nodes and found no 37-clique.

This is a selected-pool exclusion, not a scan of all 21 coil word graphs.

## Computation and audit

Actual algebra, module, Hom, Ext, and syzygy-closure computations use the
source-faithful QPA Rust port through `uv run` and the Python `qpa` binding over
the prime field `GF(2)`.  The exact word graphs are finite combinatorial
objects.  Their target-clique decisions use the coloring branch-and-bound
solver in
`experiments/boundedness-counterexample/tensor-word-capacity/max_clique.rs`,
compiled with `rustc 1.88.0 (6b00bc388 2025-06-23)`.

The solver was audited on 255 target decisions over 30 small random graphs,
with every answer matching brute force.  Its one-thread and root-split forms
also agree on the safe-coil decision; the root-split run visits 43,331,823
recursive nodes, one fewer because the root invocation itself is omitted.

Programs, detailed machine-readable outputs, commands, and conventions are
recorded in
[`exact-tensor-square-capacity-gf2.md`](../../../results/boundedness-counterexample/exact-tensor-square-capacity-gf2.md).

## Canonical implications

- The exact claim-20 tensor-square mechanism is closed in every recorded
  Rickard--Schofield pool at the inherited module bounds.
- The same mechanism is negative in the richest strong-edge coil compression
  pool `[4,5]`.
- Future use of these sources needs a larger module pool, longer tensor words,
  or a changed construction; repeating their length-two word graphs has no
  value.

# Boundedness counterexample computations

New experiments in this thread should use the source-faithful QPA engine
through its Python package, `qpa`, by default.  The package is a locked editable
project dependency, so commands run from the repository root have the form

```bash
uv run python experiments/boundedness-counterexample/<experiment>.py
```

The completed Rust experiments remain the durable discovery programs for their
recorded strata.  They should not be translated merely for language
uniformity.  Direct use of `qpa-core` and `qpa-gbnp` remains appropriate when a
timed pilot shows that search orchestration or native parallelism is the
bottleneck.

## Split-local dimension-six algebras of Loewy length at least four

The three normalized presentation families and the exact regular/injective
test are implemented in:

- `local-dimension6-layer-221-python-qpa.py`;
- `local-dimension6-layer-311-python-qpa.py`;
- `local-dimension6-layer-2111-python-qpa.py`; and
- `local-dimension6-regular-injective-python-qpa.py`.

Together they cover all 332 nonuniserial normalized presentations over
`GF(2)`. The arbitrary-module searches contain 17,884 indecomposable
occurrences and no nonzero self-orthogonal module in the recorded bounds; the
regular/injective test has no surviving pair. Exact commands and limitations
are in the
[result summary](../../results/boundedness-counterexample/local-dimension6-long-loewy.md).

The migration fixture
[`kronecker-return-mask-f-python-qpa.py`](kronecker-return-mask-f-python-qpa.py)
checks the smallest closed rank-two case that exercises indecomposable-module
enumeration, Ext, syzygies, decomposition, isomorphism testing, and cross-Ext
compatibility.  It compares the Python result with mask `f` in
`rank2-kronecker-return-rad3-through-dimension-6.tsv`:

```bash
uv run python \
  experiments/boundedness-counterexample/kronecker-return-mask-f-python-qpa.py
```

The expected semantic row is

```text
mask=f  algebra_dimension=5  indecomposables=19  self_orthogonal=3
unresolved=0  compatible_pairs=2  compatible_triples=0
```

Agreement is a migration/regression check, not independent verification: the
Python binding and the Rust crates call the same QPA engine.

## Kronecker-return local restrictions

The first Python-native campaign stratum restricts all 69 self-orthogonal
indecomposable occurrences from the closed rank-two Kronecker-return family to
the local subalgebra `GF(2)·1+J(A)`.  Run it with:

```bash
uv run python \
  experiments/boundedness-counterexample/kronecker-return-local-restrictions-python-qpa.py \
  --output data/boundedness-counterexample/kronecker-return-local-restrictions-gf2.json
```

The program uses QPA algebra homomorphisms and scalar restriction, verifies the
source rows against the Rust certificate, and deduplicates restricted modules
before testing all-degree self- and cross-Ext.  Two complete runs produced the
certificate hash

```text
409592ef39281f6555ea8bb4dc9447905443af1dbffebe44b9a54f8ba5633dcb
```

All 69 restrictions remain indecomposable and none remains self-orthogonal.
See the [result summary](../../results/boundedness-counterexample/kronecker-return-local-restrictions.md)
for the exact scope and limitations.

## Small cyclic rank-two radical-square-zero algebras

The complete multiplicity sweep with two to four arrows is:

```bash
uv run python \
  experiments/boundedness-counterexample/rank2-small-radical-square-zero-python-qpa.py
```

It covers the 38 connected cyclic multiplicity tuples whose separated quiver
is non-Dynkin, through summand dimension four, and extends the best small case
through dimension six. Two complete runs produced the byte-identical
certificate

```text
d08dbabc28247c32549eb7e9278548d39e1089d99725c9b211267e0762e5a71e
```

See the [result summary](../../results/boundedness-counterexample/rank2-small-radical-square-zero.md).

## One-point two-loop radical-cube-zero family

The one-point family with `a:1->2`, loops `x,y` at vertex 2, every cubic path
zero, and an arbitrary subset of the six quadratic paths zero is:

```bash
uv run python \
  experiments/boundedness-counterexample/one-point-two-loop-rad3-python-qpa.py
```

The complete 64-presentation dimension-four sweep and three targeted larger
runs have byte-identical certificate hash

```text
643386d51783c4980670c940f84453230874f1f28b6d8ac6348494a437709249
```

See the [result summary](../../results/boundedness-counterexample/one-point-two-loop-rad3.md).

## Nakayama vertex-partition rank compression

The vertex-partition experiment starts from four explicit representation-finite
cyclic Nakayama algebras, restricts their self-orthogonal indecomposables to
all proper block-idempotent subalgebras, and searches selected target algebras
directly:

```bash
uv run python \
  experiments/boundedness-counterexample/nakayama-rank-compression-python-qpa.py
```

Two complete runs produced the byte-identical certificate

```text
0613c8e3a21a892a2e30e129f2208b4f0dd639073576fa8fead9d5fc33c08df8
```

The representation-finite sources are not candidate counterexamples; they
serve only as dense, explicitly enumerable sources for an algebra-changing
rank-compression construction. No expensive representation-finiteness
prefilter is used on the targets. See the
[result summary](../../results/boundedness-counterexample/nakayama-rank-compression.md).

## Two-by-two rank-two radical-cube-zero family

The complete monomial sweep on the quiver with `a,b:1->2` and `c,d:2->1` is:

```bash
uv run python \
  experiments/boundedness-counterexample/rank2-two-by-two-rad3-python-qpa.py
```

It covers all 256 choices of quadratic monomial relations, with every cubic
path zero, through summand dimension four. The richest selected mask is also
searched through dimension six. Two complete runs produced the byte-identical
certificate

```text
9185f0e019a1a77fd9086ab8644ca9c0f13c4ffacce59031c5470be3c000911b
```

Every presentation is representation-infinite via its radical-square-zero
quotient, so the computation does not use a representation-finiteness
prefilter. See the
[result summary](../../results/boundedness-counterexample/rank2-two-by-two-rad3.md).

## Rank-three hereditary tensor-square pools

The exact claim-20 tensor-square gate for selected acyclic rank-three path
algebras is:

```bash
uv run python \
  experiments/boundedness-counterexample/hereditary-rank3-tensor-python-qpa.py \
  --bound 4 \
  --output data/boundedness-counterexample/hereditary-rank3-tensor-gf2-d4.json
```

The candidate pool includes all indecomposables through the stated total
dimension and all indecomposable projectives and injectives without that
bound.  The durable data retain the complete positive and strong directed
relations.  All eight dimension-four profiles and the two selected
dimension-five rows have unrestricted tensor-square clique number exactly
nine, equal to the tensor-algebra rank.  See the
[result summary](../../results/boundedness-counterexample/hereditary-rank3-tensor-gf2.md).

## Complete Nakayama tensor-square pools

The four cyclic Nakayama sources from the rank-compression experiment have a
separate exact tensor-square relation generator:

```bash
uv run python \
  experiments/boundedness-counterexample/nakayama-tensor-capacity-python-qpa.py \
  --kupisch 5,6,6 \
  --output data/boundedness-counterexample/nakayama-tensor-k566-gf2.json
```

Run the same command for `[3,4,4,4]`, `[3,4,3,4]`, and
`[5,6,5,6,6,6]`.  Export the unrestricted word graph with
`tensor-word-capacity/export_tensor_graph.py` and decide target `rank^2+1`
with `tensor-word-capacity/max_clique.rs`.  Every complete source pool has
maximum tensor-square clique exactly `rank^2`; see the
[result summary](../../results/boundedness-counterexample/nakayama-tensor-capacity-gf2.md).

## Derived-pathology diagnostics

The previously unresolved `tau^2(S0)` rank-two candidate is decided without
constructing its large projective resolution:

```bash
uv run python \
  experiments/boundedness-counterexample/verify_rank2_three_forward_tau2.py \
  --output data/boundedness-counterexample/rank2-three-forward-tau2.json
```

Its self-`Ext^1` has dimension `18`; see the
[result summary](../../results/boundedness-counterexample/rank2-three-forward-tau2.md).

The smallest source--sink vertex-gluing model and its exact positive shift
cycle are verified by:

```bash
uv run python \
  experiments/boundedness-counterexample/verify_source_sink_gluing_cycle.py \
  --output data/boundedness-counterexample/source-sink-gluing-cycle.json
```

See the
[result summary](../../results/boundedness-counterexample/source-sink-gluing-cycle.md).

## Presilting complexes in a bounded window (Chang--Tang tensor model)

`presilting-window-rank2-python-qpa.py` enumerates minimal complexes of
projectives over the sixteen finite-global-dimension rank-two orbit algebras
of claim 37, encoded as right modules over `A (x) R_N` so that the engine's
`Ext^r` equals the homotopy-category `Hom(X, Y[r])` for `r >= 1`
(arXiv:2608.20722v1, TeX lines 369--570).  It reports rigid indecomposables,
their placements in the window, the exact compatibility graph, and the clique
number; `--module-bound d` also places minimal resolutions of self-orthogonal
modules through dimension `d`.  Run one orbit per process:

```bash
uv run python experiments/boundedness-counterexample/presilting-window-rank2-python-qpa.py \
  --orbits 4 --window 2 --multiplicity-bound 4 \
  --output data/boundedness-counterexample/presilting-window/w2-b4-orbit4.json
```

The recorded scope is in
`results/boundedness-counterexample/presilting-window-rank2-gf2-w2-b4.md`.

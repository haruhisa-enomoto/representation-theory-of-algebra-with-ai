# Structured small-search and rank-compression exclusions

Date: 2026-07-21T22:41:22+09:00
Agent: codex
Status: verified-computationally

## Statement

Three Python/QPA computations close distinct finite counterexample searches.

1. Among all 38 connected cyclic rank-two radical-square-zero quivers over
   `GF(2)` with two to four arrows and non-Dynkin separated quiver, no basic
   self-orthogonal module with three indecomposable summands occurs through
   summand dimension four. The best small case is also negative through
   dimension six.
2. On the quiver `a:1->2` with two loops at vertex 2, all 64 monomial
   radical-cube-zero quadratic masks are negative through summand dimension
   four. Three selected masks remain negative through dimensions five or six.
3. Restricting the self-orthogonal indecomposables of four explicit cyclic
   Nakayama algebras to all 234 proper vertex-partition subalgebras never
   creates a compatibility clique larger than the reduced rank. Direct
   searches through dimension six in 15 selected target algebras are also
   negative.

Every positive Ext assertion is certified by a finite indecomposable syzygy
closure, and every recorded closure terminates. These are bounded exclusions,
not a proof of the boundedness conjecture.

## Evidence

The maintained programs are:

- `experiments/boundedness-counterexample/rank2-small-radical-square-zero-python-qpa.py`;
- `experiments/boundedness-counterexample/one-point-two-loop-rad3-python-qpa.py`;
- `experiments/boundedness-counterexample/nakayama-rank-compression-python-qpa.py`.

They use `qpa-rust` Python binding version `0.1.0`, Python `3.12.11`, `GF(2)`,
and finitely generated right modules. The exact certificate hashes are:

```text
d08dbabc28247c32549eb7e9278548d39e1089d99725c9b211267e0762e5a71e  rank2 small radical-square-zero
643386d51783c4980670c940f84453230874f1f28b6d8ac6348494a437709249  one-point two-loop radical-cube-zero
0613c8e3a21a892a2e30e129f2208b4f0dd639073576fa8fead9d5fc33c08df8  Nakayama rank compression
```

Each program was run twice from the repository root with its default output:

```bash
uv run python experiments/boundedness-counterexample/rank2-small-radical-square-zero-python-qpa.py
uv run python experiments/boundedness-counterexample/one-point-two-loop-rad3-python-qpa.py
uv run python experiments/boundedness-counterexample/nakayama-rank-compression-python-qpa.py
```

The second runs wrote separate scratch files. All three pairs were
byte-identical under `cmp` and had the hashes above. Full scopes, counts,
bounds, and limitations are in the three corresponding result summaries.

The Nakayama source examples are representation-finite and therefore cannot
be counterexamples. They were used solely as a supply of explicitly
enumerable self-orthogonal modules for a rank-changing target construction.
No expensive representation-finiteness prefilter was applied to the target
algebras; their cheap restriction or bounded module computations were run
directly.

## Canonical implications

Small rank-two Loewy-length enlargements continue to produce compatible pairs
but not the required triangle. The vertex-partition construction can preserve
cliques right up to the reduced rank, but does not exceed it in any tested
source or target. Continuing either sweep without a new structural reason has
lower expected value than changing the Ext mechanism, for example by turning
an eventual self-orthogonality pattern into all-degree vanishing.

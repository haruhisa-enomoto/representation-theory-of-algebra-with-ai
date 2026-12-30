# Rank-two radical-cube-zero search

Date: 2026-07-21T10:56:22+09:00
Agent: codex

## Result

A source-faithful Rust-QPA computation excluded a boundedness witness in the
following finite scopes over `GF(2)`.

Take the two-vertex quiver with loops `u,v` and arrows `a:1->2`, `b:2->1`.
Kill all cubic paths.  In each of the uniform quadratic path spaces

```text
span(uu,ab), span(ua,av), span(vb,bu), span(vv,ba),
```

choose an arbitrary relation subspace.  Over `GF(2)` this gives `5^4=625`
presentations.  Apart from the all-quadratic-relations case, all `624`
presentations were checked for every indecomposable right module of total
dimension at most four.  The `214` presentations with quadratic quotient
dimension at most three were checked through module dimension five.

Their common radical-square-zero quotient has separated quiver an affine
four-cycle, so the searched algebras are representation-infinite.

No algebra admitted three pairwise non-isomorphic indecomposables whose
direct sum is self-orthogonal.  Since the algebras have two simple modules,
no boundedness counterexample occurs in the recorded scopes.  There were no
unresolved all-degree tests.

## All-degree certificate

This was not a bounded Ext computation.  For a source `M`, decompose
`Omega(M)` and recursively close its indecomposable summand types under first
syzygy.  If the resulting finite set is `C`, then every indecomposable summand
type of every positive syzygy of `M` belongs to `C`.  Dimension shifting and
additivity therefore show that

```text
Ext_A^{>0}(M,N)=0
```

if and only if `Ext_A^1(M,N)=0` and `Ext_A^1(X,N)=0` for every `X in C`.
QPA computed the syzygies, deterministic decompositions, isomorphism tests,
and Ext groups.  A closure was accepted only if it completed within 32 types;
none exceeded that bound.

The complete conventions, commands, hashes, and finite boundaries are in
[`rank2-rad3-search.md`](../../../results/boundedness-counterexample/rank2-rad3-search.md).
The machine-readable outputs are
`rank2-rad3-through-dimension-4.tsv`
and
`rank2-rad3-through-dimension-5.tsv`.

## Interpretation

The useful computational advance is the finite indecomposable-syzygy-type
closure, which controls every positive Ext degree even when whole syzygies
grow through increasing multiplicities.  In this family individual
self-orthogonality was not the scarce property: some algebras had six such
indecomposables in the recorded range.  The obstruction was cross-Ext; the
compatibility graph never contained a triangle.

This is a bounded exclusion, not evidence that boundedness holds generally
for radical-cube-zero algebras.  Higher-dimensional modules, other fields,
and other quivers remain open.

## Canonical implications

- The fixed-quiver search opportunity is exhausted through module dimension
  four for all nontrivial uniform quadratic relation spaces over `GF(2)`.
- For quadratic quotient dimension at most three, it is exhausted through
  module dimension five.
- Subsequent discovery should change family or exploit a structured source of
  pairwise cross-Ext vanishing rather than merely enumerate denser relations
  in the same quiver.

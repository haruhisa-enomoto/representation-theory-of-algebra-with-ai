# The first-extension graph characterizes tree algebras

Date: 2026-08-25T09:38:11+09:00<br>
Agent: codex<br>
Status: proved/agent

## Statement

Let `A` be a finite-dimensional basic algebra over an algebraically closed
field, and let `S_1,...,S_n` represent its simple modules.  Form a finite
undirected multigraph `G_Ext(A)` as follows:

- its vertices are the isomorphism classes `[S_i]`;
- it has `dim Ext_A^1(S_i,S_i)` loops at `[S_i]`;
- for `i != j`, it has
  `dim Ext_A^1(S_i,S_j) + dim Ext_A^1(S_j,S_i)` edges between `[S_i]`
  and `[S_j]`.

Then `A` is a tree algebra if and only if `G_Ext(A)` is a tree.  Equivalently,
the following entirely homological conditions hold:

1. `Ext_A^1(S_i,S_i)=0` for every `i`;
2. the graph whose vertices are the simples and whose edges are the nonzero
   cross-`Ext^1` groups is connected; and
3. `sum_(i<j) (dim Ext_A^1(S_i,S_j)+dim Ext_A^1(S_j,S_i)) = n-1`.

This answers the literal homological-characterization request `FDA23-026`.

## Proof

Let `J=J(A)` and choose primitive orthogonal idempotents `e_1,...,e_n` so
that the corresponding simple modules are the `S_i`.  The ordinary Gabriel
quiver of `A` is intrinsic up to isomorphism.  Its arrow space between two
vertices is the appropriate corner of `J/J^2`; dualizing the standard
radical-layer description gives, up to the harmless choice of left-versus-
right orientation,

```text
number of arrows i -> j = dim_K Ext_A^1(S_i,S_j).
```

Reversing every arrow does not change the underlying undirected multigraph.
It follows immediately that the underlying undirected multigraph of the
ordinary quiver is exactly `G_Ext(A)`.

By the Atlas definition, a basic algebra is a tree algebra precisely when
this underlying graph is a tree.  This proves the first criterion.  For the
expanded criterion, a finite undirected multigraph is a tree exactly when it
has no loops, is connected, and has `n-1` edges.  In a connected multigraph
the `n-1` edge count also excludes parallel-edge and cycle multiplicities.

Every ingredient in the construction is preserved by an equivalence of
module categories: such an equivalence permutes the simple objects and
preserves all `Ext^1` groups.  Thus this is a Morita-invariant homological
characterization, not a criterion depending on a chosen presentation
`KQ/I`.

## Scope guard

The result answers the frozen question as written.  It does not claim that
being a tree algebra is invariant under derived equivalence; derived
equivalence was not part of `FDA23-026`.  If the Atlas prose intended a
stronger characterization avoiding even the intrinsic first-extension
quiver, that additional requirement is not stated in the frozen target.

## Canonical implications

- `FDA23-026` is `proved/agent`.
- The exact Morita-invariant test is the tree condition on the undirected
  first-extension multigraph of the simple modules.

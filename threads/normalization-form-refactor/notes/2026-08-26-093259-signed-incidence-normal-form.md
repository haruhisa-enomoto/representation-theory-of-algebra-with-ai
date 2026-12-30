# Signed correction graphs have only one order-two torsion block

Date: 2026-08-26T09:32:59+09:00
Agent: codex
Status: proved/agent

## Purpose

After endpoint-port localization, the linear part of representative change is
an incidence map.  An ordinary contour connects two distinct endpoint gauges.
A repeated endpoint is a signed loop, and its derivative is multiplication by
two.  The integral normal form of this map explains the entire
characteristic dependence before any field is chosen.

This note gives the self-contained graph theorem.  The representation-theory
task of constructing the graph and excluding its free cycles is separate.

## 1. Signed incidence map

Let `Γ=(V,E)` be a finite connected multigraph.  Loops are allowed.  Give each
oriented edge `e` a sign `σ_e∈{+1,−1}`; reversing its orientation does not
change the resulting integral equivalence class.  Define

```text
d_Γ:ℤ^V→ℤ^E,
(d_Γx)_e=x_{h(e)}−σ_e x_{t(e)}.                       (1.1)
```

For a positive loop the row is zero.  For a negative loop it is `2x_v`.

A closed walk is **balanced** when the product of its edge signs is `+1`.
The graph is balanced when every closed walk is balanced, and unbalanced
otherwise.  Put

```text
c=|E|−|V|+1,
```

the cyclomatic number of the connected graph.

## 2. Integral normal form

### Proposition 1

The cokernel of (1.1) is

```text
coker d_Γ ≅ ℤ^c                         if Γ is balanced,
coker d_Γ ≅ ℤ^(c−1) ⊕ ℤ/2              if Γ is unbalanced.   (2.1)
```

Equivalently, the Smith normal form has only unit diagonal entries when `Γ`
is balanced, and has exactly one additional diagonal entry `2` when `Γ` is
unbalanced.  All other cokernel coordinates are free cycle coordinates.

#### Proof

Choose a spanning tree `T`.  Multiplying a vertex coordinate by `−1` changes
the signs of all incident edges and is a unimodular column operation.  Starting
at a root and proceeding outwards, switch vertices so that every edge of `T`
has sign `+1`.

Order the nonroot vertices so that leaves occur first.  The tree rows then
contain a unit pivot `x_v−x_parent(v)`.  Integral row and column elimination
contracts all tree edges and leaves `|V|−1` unit diagonal entries.  All vertex
coordinates have thereby been identified with one root coordinate `x`.

Each of the `c` remaining chord rows is now either

```text
x−x=0
```

or

```text
x−(−x)=2x.                                           (2.2)
```

The first case occurs when the fundamental cycle of the chord is balanced;
the second when it is unbalanced.  If every chord row is zero, the residual
map is zero into `ℤ^c`, giving the first line of (2.1).

If at least one row is `2x`, use row operations to subtract it from every
other `2x` row.  Exactly one diagonal entry `2` remains and the other `c−1`
rows are zero.  This gives the second line.  A graph has an unbalanced closed
walk exactly when at least one fundamental cycle is unbalanced, so the two
cases are precisely balanced and unbalanced. ∎

## 3. The finite-type shape forced downstream

### Corollary 2

Suppose every connected correction component has no free integral cokernel.
Then it is one of the following at the incidence level:

1. a balanced tree, whose incidence map has only unit pivots; or
2. an unbalanced unicycle, whose incidence map has unit pivots and one final
   multiplication-by-two block.

After tensoring with a field `k`, every component clears if `char(k)≠2`.  In
characteristic two, each unbalanced unicycle leaves one one-dimensional
residue.

#### Proof

A balanced component has free rank `c`, so absence of a free cokernel forces
`c=0`, hence a tree.  An unbalanced component has free rank `c−1`, so it forces
`c=1`, hence an unbalanced unicycle.  Tensor the Smith normal forms of
Proposition 1 with `k`. ∎

The unbalanced unicycle may be contracted along its unit tree edges to one
negative loop.  Its residual derivative is literally

```text
x↦2x.                                                 (3.1)
```

Thus no other prime characteristic can appear in a two-port correction
system.  A coefficient `q>2` can arise only before two-port reduction, from
one input repeated `q` times; the carrier theorem must exclude those higher
repetitions by representation-finiteness.

## 4. Nonlinear lifting

The signed incidence theorem concerns the associated graded of the correction
action.  Once carrier depth orders the components so that nonlinear and
cross-component terms move strictly forward, Claim 2 applies.  Unit Smith
pivots become ordinary filtered blocks, and the unique `2` becomes the fold
matrix after adjoining its seam coordinate.

Consequently the new carrier obligation is not a global simultaneous-choice
argument.  It is the following sharply stated graph theorem:

```text
primitive correction support
  ⇒ signed two-port incidence graph
  ⇒ every component is a tree or an unbalanced unicycle,
     and every unbalanced unicycle is the completed isolated order-two fold.
                                                               (4.1)
```

The first implication is port localization.  Free cycles in the second
implication should produce closed alternating ray chains.  The last
implication contains the genuinely local representation-finite carrier work.

## Canonical implications

- The associated graded correction matrix needs no case-by-case row
  reduction; its Smith form is determined by balance and cycle rank.
- Ordinary components require only unit pivots.
- The unique possible torsion block is multiplication by two on an unbalanced
  unicycle.


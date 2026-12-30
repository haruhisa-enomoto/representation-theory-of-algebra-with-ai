Date: 2026-07-12 10:05 JST
Agent: codex
Type: handoff

# Cluster-tilted type A: exact dual-tree reduction and the terminal-ear wall

## Outcome

The named class of cluster-tilted algebras of Dynkin type `A` does **not**
collapse to self-opposite algebras.  The shortcut already fails for the
hereditary source and sink forks of type `A_3`, and the targeted computation
below gives non-self-opposite examples with a genuine oriented 3-cycle.

There is nevertheless a particularly clean global normal form.  If `T` is a
triangulation and `t_T` its dual tree, then the indecomposable modules of the
cluster-tilted algebra are precisely the thin modules supported on nonempty
edge-paths of `t_T`.  Passing to the opposite reverses all local orientations
but leaves this path set fixed.  Thus cluster-tilted `A` OP is an exact
path-on-a-tree reversal identity.

The reduction does not close a terminal-triangle induction.  Deleting a leaf
of `t_T` exposes every path from that leaf to the old tree.  The alternating
hereditary `A` examples already give arbitrarily many independently testable
remote peak/valley ports, and a terminal 3-valent vertex splits this unbounded
rooted response into two branches.  Hence no fixed finite, scalar, or
triangle-count terminal-ear state can prove the class theorem.  A genuinely
global cancellation on all tree paths is still required.

No OP or weak-OP counterexample was found.  This note does not claim the full
cluster-tilted `A` theorem.

## 1. Exact published normal form

Caldero--Chapoton--Schiffler, *Quivers with relations arising from clusters
(`A_n` case)*, Transactions AMS 358 (2006), 1347--1364, construct from a
triangulation `T`:

- the dual planar tree `t_T`, whose edges are the internal diagonals;
- the quiver `Q_T`, the oriented line graph of `t_T`;
- the relations saying that two successive arrows in every oriented triangle
  compose to zero.

Exact source locators are
`references/items/arxiv/math-0401316v1/source/CaChSc7.tex:241-276,331-400`.
Their equivalence theorem and classification say that every indecomposable is
multiplicity-free, is determined by its type-`A` full support, and corresponds
to a diagonal not in `T`; see the same file at `:766-807,896-923`.

For a field-independent bound-quiver formulation, Buan--Vatne's description
of the type-`A` mutation class says that every nontrivial cycle is an oriented
3-cycle and gives the degree restrictions at vertices:
`references/items/arxiv/math-0701612v2/source/CTA_An_classificationrevised.tex:194-257`.

### Proposition 1 (dual-tree path form)

Let `A` be a basic cluster-tilted algebra of type `A_n` over an algebraically
closed field.  There is a tree `t` with `n` edges and degree at most three such
that:

1. vertices of `Q_A` are edges of `t`;
2. adjacent edges of `t` give one quiver arrow, and the three edges at a
   3-valent tree vertex give an oriented 3-cycle;
3. the relations are all successive length-two paths in these 3-cycles;
4. `ind A` is naturally the set of nonempty edge-paths of `t`; the module on a
   path has one-dimensional spaces at its edges and identity maps along its
   consecutive quiver arrows.

In particular,

```text
|ind A| = n(n+1)/2.                                      (1.1)
```

### Proof

The first three statements are the triangulation construction above.  They
also make `A` a string algebra.  A string cannot traverse two sides of one
oriented triangle: in one direction it contains a defining length-two zero
relation, and in the other it contains the inverse of such a relation.
Consequently a string cannot run around a cycle of the line graph and is
exactly a simple edge-path in the underlying dual tree.  Conversely, every
edge-path uses at most two edges at a 3-valent tree vertex and therefore reads
as a valid string.  There is no band.  Its string module is the stated thin
module.  A nonempty edge-path is uniquely determined by its unordered pair of
extreme edges, allowing the two extremes to agree, which gives (1.1).  This
argument uses only the monomial bound quiver and works over the campaign
field.  QED.

## 2. Opposite and the exact remaining identity

Reflecting the polygon reverses its cyclic orientation.  Equivalently, keep
the dual tree and reverse every arrow in its oriented line graph.  The three
zero relations at each 3-valent tree vertex reverse with the arrows.  Hence

```text
A(T)^op isomorphic to A(T^mirror).                       (2.1)
```

The edge-path labels of Proposition 1 are unchanged.  Along a path, however,
every peak becomes a valley.  The graph-map trace criterion gives

```text
P in Fac(add C)
<=> every peak of P is covered by an image substring from a path in C,  (2.2)
```

with the dual valley criterion for `Sub(add C)`.  This retains sums of images
from several selected modules, so (2.2) is not the false single-source test.

Thus cluster-tilted `A` OP is exactly invariance of the graded peak-coverage
closure sum on all paths of `t` under reversing every local arrow.  Reflection
alone turns (2.2) into the valley criterion and proves only
`R_S(A)=R_Q(A^op)`, the trivial dual half.  It supplies no quotient-to-quotient
identity.

## 3. Self-opposite shortcut is false

Take the hereditary cluster-tilted algebra with quiver

```text
1 -> 2 <- 3.
```

Its opposite has a vertex of out-degree two and no vertex of in-degree two;
the original has the reverse degree property.  The directed quivers, hence
the algebras, are not isomorphic.  This is already type `A_3`.

The same failure occurs with a genuine triangle in both targeted `A_5`
specimens of Section 5: their directed quivers are not isomorphic to their
reversals.  Therefore self-oppositeness is not a route even after excluding
the hereditary members.

## 4. Focused terminal-ear attempt and its exact obstruction

Let `e` be a leaf edge of `t` and let `t'=t-e`.  Besides the old path modules,
the enlarged algebra has exactly one new module

```text
P(e,f)
```

for every edge `f` of `t`, namely the unique path from `e` to `f`.  Therefore
the boundary exported by leaf deletion is the complete rooted-path response
of `t'`, not merely the simple at the incident quiver vertex.

- If the old endpoint of `e` is 2-valent, all new paths share one initial
  arrow and then see every rooted path in `t'`.
- If it is 3-valent, `e` lies in a terminal oriented triangle and the new
  paths split according to the two old branches.  This gives two complete
  rooted-path responses; it does not reduce them.

This boundary is provably unbounded before global contraction.  The family
`H_r` in
`2026-07-12-0848-codex-signed-leaf-transfer-and-boolean-boundary.md`, Section
5, is an alternating hereditary path, hence itself a cluster-tilted algebra
of type `A`.  Its long leaf path has `r` valley ports and private old detector
modules `U_j`, with

```text
U_j detects port p_i  <=>  i=j.                         (4.1)
```

Consequently an admissibility-complete leaf interface contains a Boolean
lattice of rank `r-1`.  I checked the proof there independently: the common
two-arrow substring gives the required graph map at `p_j`, while disjoint
support excludes every other port; deleting chosen `U_j` then separates all
`2^(r-1)` traces.

This rules out a bounded local terminal-ear transfer, including one based on
the number of triangles, local degrees, a fixed list of marked simples, or the
unmarked profile of `t'`.  It does **not** rule out a cancellation performed
only after summing the full unbounded response.  Such a global cancellation
is precisely the remaining class-level problem.

## 5. Exact same-derived-class profile obstruction

Two cluster-tilted algebras of type `A_n` are derived equivalent exactly when
their quivers have the same number of 3-cycles (Buan--Vatne,
`references/items/arxiv/math-0701612v2/source/CTA_An_classificationrevised.tex:97-117,673-691`).

The paired targeted computation

```text
bash tools/uv-run python experiments/gentle-op/cluster_tilted_a_profile_probe.py
```

uses the QPA Hom-image/joint-kernel backend and the direct-sum Horn closure
systems.  It compares two non-self-opposite type-`A_5` algebras, each with one
oriented 3-cycle and two ear vertices.  Their exact quotient profiles are

```text
[3][4]^3[5]
 = [1,5,15,34,62,95,125,143,143,125,95,62,34,15,5,1],

[3]^2[4][5]^2
 = [1,5,15,33,59,89,116,132,132,116,89,59,33,15,5,1]. (5.1)
```

Their totals are `960` and `900`.  Both match their submodule profiles
coefficientwise; neither is a counterexample.  But (5.1) proves that rank and
triangle count, hence derived class, do not determine `R_Q`.  A scalar
terminal-triangle recursion or mutation/derived-invariance proof is therefore
impossible.

Artifacts:

- `experiments/gentle-op/cluster_tilted_a_profile_probe.py`;
- `data/gentle-op/cluster_tilted_a_profile_probe.json`;
- `results/gentle-op/cluster_tilted_a_profile_probe.md`.

## 6. Adversarial audit and handoff

1. **Direct sums:** (2.2) uses the full trace, and the computation uses sums of
   Hom images and joint kernels.  No single-module quotient shortcut occurs.
2. **Right modules/opposite:** reversing all arrows exchanges peak and valley
   data and proves only the trivial Q/S duality until a global aggregate
   identity is supplied.
3. **Field:** Proposition 1 is a monomial string argument and is independent of
   scalar counts.  The numerical certificate is explicitly over `GF(2)` and is
   used only to refute a structural profile formula, not to assert the
   algebraically closed-field class theorem.
4. **Equivalent gap:** the path-reversal state sum in Section 2 is exactly as
   strong as cluster-tilted `A` OP and remains open.
5. **Scope of the obstruction:** the Boolean lower bound refutes bounded
   admissibility-complete transfer, not every possible global signed
   cancellation.

The sharp remaining target is:

> For every degree-at-most-three tree with the triangulation-induced local
> orientations, prove that the graded quotient peak-coverage sum on all edge
> paths is invariant under reversing all local orientations.

This is a substantially cleaner target than arbitrary gentle OP, but it is
nonlocal.  Any next attempt should start with a global path ordering,
permutation code, or cancellation on the entire dual tree, not another fixed
terminal-interface table.

## Proposed ledger changes

- Add the cluster-tilted type `A` dual-tree path normal form as an exact named
  subtarget: indecomposables are the `n(n+1)/2` thin edge-path modules and the
  opposite reverses all local orientations.
- Record the self-opposite shortcut as refuted already by hereditary `A_3`,
  with nonhereditary `A_5` witnesses in the paired artifacts.
- Record that rank plus number of oriented 3-cycles does not determine the
  quotient profile: the two one-triangle `A_5` profiles in (5.1) have totals
  `960` and `900`.
- Record the terminal-ear boundary wall: alternating hereditary `A` gives
  unbounded Boolean remote-port rank, and a terminal triangle splits rather
  than removes that rooted response.  Global cancellation remains open.

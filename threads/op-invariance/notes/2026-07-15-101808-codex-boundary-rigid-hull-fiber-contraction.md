Date: 2026-07-15T10:18:08+09:00
Agent: codex
Type: theory
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, rewriting-confluence

# Boundary-rigid hull fibers make plateau contraction unconditionally safe

## Outcome

The safe-contraction hypothesis left open in
`2026-07-15-095306-codex-length-controlled-hull-plateau-termination-and-three-control-repair.md`
is automatic in the approximation-kernel coordinate model.

Fix a coordinate rank.  If two hereditary coordinate states have the same
quotient/submodule hull pair and one of them is a quotient boundary or a
submodule boundary, then the two states are equal.  Consequently every
nontrivial equal-hull fiber is boundary-free.  In particular, every weak
component of **all** genuine rank-preserving plateau pivots which meets either
boundary is a singleton.

It is therefore safe to contract the whole undirected plateau graph, with no
acyclicity, confluence, or secondary-potential assumption inside a plateau.
Every remaining strict edge raises the hull pair, so the contracted graph is
acyclic; quotient boundaries remain literal sources, submodule boundaries
remain literal sinks, and boundary multiplicities in weak components are
unchanged.  The lollipop's formerly computational singleton-boundary-fiber
check is an instance of this theorem, not an accidental feature of that
control.

This removes plateau termination and plateau boundary control from the
order-free contraction route.  It does **not** prove universal boundary
alignment: completeness/confluence and fixed-algebra source uniqueness are
still required on the contracted strict graph.  The contraction is useful
because those statements can now be formulated fiberwise, allowing a strict
edge to be furnished by any representative of an equal-hull plateau class.

## 1. Coordinate setup

Work in one fixed finite Krull--Schmidt hull category `B`.  With the standing
coordinate convention, put

```text
Omega = ind B - Inj B,
I_R   = add(Inj B union R),
P_R   = add(Proj B union tau^-R),
H(R)  = (Fac(I_R),Sub(P_R)).                              (1.1)
```

The Auslander--Reiten translate gives a bijection

```text
tau^- : ind B - Inj B  ->  ind B - Proj B.                (1.2)
```

Thus `Inj B` is disjoint from every coordinate set `R`, and `Proj B` is
disjoint from `tau^-R`.  A legal one-object pivot replaces one coordinate by
one coordinate.  A corrected balanced block pivot also preserves coordinate
rank because its new `tau L_i` are distinct and avoid the retained coordinate
set.  Hence every legal plateau component lies in one fixed rank `k=|R|`.

Call `R` a Q boundary when

```text
Fac(I_R)=I_R,                                             (1.3)
```

and an S boundary when

```text
Sub(P_R)=P_R.                                             (1.4)
```

These are exactly the boundary notions used in the audited long-pivot graph.

## 2. Boundary-rigidity lemma

### Theorem 2.1

Let `R,R' subset Omega` have the same cardinality and satisfy

```text
H(R)=H(R').                                               (2.1)
```

If `R` is a Q boundary or an S boundary, then `R'=R`.

### Proof: Q side

Suppose `R` is a Q boundary.  Equality of the first hull coordinates gives

```text
Fac(I_R')=Fac(I_R)=I_R.                                   (2.2)
```

Every object is a quotient of itself, so `I_R' subset Fac(I_R')`.  Hence

```text
I_R' subset I_R.                                         (2.3)
```

Both basic additive subcategories have exactly
`|ind Inj B|+|R|` indecomposable summands, because coordinates are
noninjective and `|R'|=|R|`.  Inclusion in (2.3) is therefore equality.  After
removing the common injective wall, `R'=R`.

### Proof: S side

Suppose `R` is an S boundary.  Equality of the second hull coordinates gives

```text
Sub(P_R')=Sub(P_R)=P_R.                                   (2.4)
```

Every object is a submodule of itself, so `P_R' subset Sub(P_R')`, whence
`P_R' subset P_R`.  By (1.2), both basic projective walls have exactly
`|ind Proj B|+|R|` indecomposable summands.  Thus `P_R'=P_R`.  Removing the
common ambient projectives and applying injectivity of `tau^-` gives
`R'=R`.  QED

### Corollary 2.2

At fixed coordinate rank, every full hull fiber

```text
H^(-1)(F,S)                                               (2.5)
```

which meets `Q union S` is a singleton.  Hence no nonidentity
rank-preserving equal-hull pivot, one-object or balanced block, can be
incident with a boundary state.

This is stronger than merely saying that a plateau component contains at
most one boundary of each type.  It also uses the actual wall parametrization
of the approximation-kernel construction; it is not a theorem about an
arbitrary rewrite system labelled by a potential.

## 3. Unconditional plateau-contraction theorem

Fix rank `k`, and let `G_k` have the hereditary coordinate states of rank `k`
as vertices.  Admit any collection of genuine hull-admissible,
rank-preserving approximation-kernel pivots, including corrected balanced
blocks.  Separate its edges into

```text
strict:   H(R)<H(R'),
plateau:  H(R)=H(R').                                    (3.1)
```

Let `Pi_k` be the weak equivalence relation generated by all plateau edges,
ignoring their directions, and let `bar G_k` be obtained by contracting its
classes and retaining the strict edges.

### Theorem 3.1

The contraction has the following properties.

1. Every `Pi_k`-class meeting `Q union S` is a singleton.
2. The maps from Q and S boundaries to vertices of `bar G_k` are injective
   and retain every boundary mark with multiplicity one.
3. Every edge of `bar G_k` strictly raises the hull pair.  Consequently
   `bar G_k` is acyclic, even if the directed plateau graph has cycles.
4. Every Q boundary is a literal source of `bar G_k`, and every S boundary is
   a literal sink.
5. Weak components of `bar G_k` correspond to weak components of the graph
   obtained from `G_k` by retaining both strict and plateau edges, and the
   numbers of Q and S boundaries in corresponding components are identical.

### Proof

Part 1 is Corollary 2.2, and Part 2 follows.  A strict edge cannot become an
internal edge after contraction because every plateau class has one fixed
hull pair, while a strict edge changes that pair.  Along every quotient edge
the hull pair therefore strictly increases, which proves Part 3.

The established approximation-kernel boundary argument says that no genuine
hull-admissible pivot enters a Q boundary and none leaves an S boundary.
Since their contraction classes are singleton, contraction creates no new
incidence at those vertices; this proves Part 4.  Finally, contraction of
weakly connected subgraphs preserves the weak-component partition, and
Parts 1--2 preserve its boundary marks exactly.  This proves Part 5.  QED

The theorem applies equally to the full equal-hull fibers rather than merely
the plateau-connected subfibers.  That coarser quotient is a valid
boundary-counting certificate.  It should not be called a rewrite quotient
unless one separately shows that its representatives are connected by
genuine plateau moves or that strict moves are representative-independent.

## 4. Fiberwise fixed-algebra alignment criterion

The preceding theorem yields a clean replacement for the earlier
length-selected conditional result.

### Corollary 4.1

Suppose the contracted strict graph `bar G_k` satisfies:

1. every non-S vertex in a boundary-relevant weak component has an outgoing
   strict edge;
2. every pair of outgoing strict edges from one contracted vertex is joinable
   in `bar G_k`;
3. dually, every non-Q vertex in a boundary-relevant component has an incoming
   strict edge and every pair of incoming strict edges is reverse-joinable.

Then every boundary-relevant component of `bar G_k`, and therefore of the
uncontracted strict-plus-plateau graph, contains exactly one Q-boundary source
and exactly one S-boundary sink.

### Proof

Theorem 3.1 gives termination.  Conditions 1--2 and Newman's lemma give one
forward normal form in each weak component; by Condition 1 and the S-sink
implication, the normal forms are exactly the S boundaries.  Applying the
same argument to the reversed finite graph using Condition 3 gives exactly
one Q boundary.  Theorem 3.1(5) transports the counts back before contraction.
QED

The new point is that the critical-pair and completeness hypotheses are
imposed on plateau **classes**, not on individual coordinate states.  If a
strict pivot disappears at one representative but is available at another
equal-hull representative, the contracted relation retains it.  Thus
representative changes inside a plateau are absorbed before the confluence
test.  This does not prove the three hypotheses; it identifies a genuinely
smaller fixed-algebra problem.

## 5. Relation to the length rule and exact controls

The length-controlled orientation remains a valid way to obtain an actual
terminating rewrite on individual states.  The contraction theorem shows that
it is unnecessary for the componentwise boundary count:

```text
directed plateau cycles, nondecreasing plateau moves, and absence of a
global secondary potential are harmless after weak plateau contraction.   (5.1)
```

The existing permanent audit
`data/op-invariance/long_pivot_plateau_fiber_audit.json` already checks the
contracted graph on asymmetric Nakayama, commutative diamond, and the
lollipop.  The lollipop's two nontrivial classes are

```text
{49,97}, {51,99}.                                         (5.2)
```

They are boundary-free by Theorem 2.1, while the strict quotient has the
aligned paths induced from

```text
112 -> {49,97} -> 81,
114 -> {51,99} -> 83.                                    (5.3)
```

The former artifact treated boundary-freeness as a bounded check.  Its exact
graph counts remain valid, but the boundary-freeness conclusion is now proved
in general and requires no further computation.

## 6. Exact remaining gap

At fixed `A`, the plateau part of O8 now has an unconditional safe quotient.
The remaining theorem is not plateau termination or boundary purity.  It is
the strict quotient package in Corollary 4.1:

```text
fiberwise forward completeness and local confluence,
fiberwise reverse completeness and reverse local confluence.              (6.1)
```

These are still collectively OP-strength when required in every hull and
rank.  The rephrasing is nevertheless substantive: approximation kernels are
now allowed to change representatives freely inside a boundary-free equal-
hull class before a strict move is demanded.  A decisive future obstruction
would be an exact realizable contracted component with either a non-S forward
normal form, a non-Q reverse normal form, or a nonjoinable strict critical
pair.  A plateau cycle or a non-length-decreasing plateau move is no longer an
obstruction to the contraction route.

No new computation is used in this note, so no new paired experiment artifacts
are required.

## Proposed ledger changes

- Upgrade the safe plateau-contraction condition in row 32/O8 to a theorem:
  every fixed-rank hull fiber meeting Q or S is singleton, hence weak
  contraction of all genuine plateau pivots preserves boundary states,
  multiplicities, sources, and sinks and yields an acyclic strict quotient.
- Clarify that the length-descending rule is needed only for an oriented
  state-level rewrite, not for the order-free component-counting quotient;
  plateau cycles and nondecreasing plateau moves are harmless after
  contraction.
- Replace the universal plateau-termination/boundary-purity gap by fiberwise
  forward/reverse completeness and (co)confluence on the contracted strict
  graph.  Keep fixed-`A` alignment, OP, and weak OP open.

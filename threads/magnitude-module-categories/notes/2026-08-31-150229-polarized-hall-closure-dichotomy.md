# Minimal polarized Hall obstructions are cycles or rooted trees

Date: 2026-08-31T15:02:29+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note gives the exact abstract shape of a minimal base-Hall failure and
of a minimal tight set blocking the reserve copy in Claim 82.  The graph
lemma is `proved/agent` and needs no representation theory.  A refined exact
diagnostic then shows that all eleven one-sided reserve obstructions in the
748-state corpus are either cyclic or singleton rooted trees.

## 1. Minimal base failure

Let `G` be a finite bipartite graph with demand vertices `D` and resources
`R`.  Suppose Hall fails, and choose an inclusion-minimal demand set `T` with

```text
|N(T)|<|T|.
```

Every proper subset of `T` satisfies Hall.  For `d in T`,

```text
|N(T-d)| >= |T|-1,
```

while `N(T-d) subset N(T)`.  It follows simultaneously that

```text
|N(T)|=|T|-1,       N(T-d)=N(T) for every d in T.      (1)
```

Thus every resource in the induced incidence graph on `T union N(T)` has
degree at least two.  The graph is connected: otherwise each proper demand
part belonging to one connected component would satisfy Hall, and summing
over components would contradict `(1)`.

Put `s=|T|`.  The graph has `2s-1` vertices and at least `2s-2` edges.
Consequently it either contains a cycle, or it is a tree and every resource
has degree exactly two.  In the tree case, contracting each degree-two
resource gives an ordinary tree on the demand vertices.  This is the only
acyclic shape a minimal polarized base failure can have.

## 2. Minimal reserve obstruction

Now assume base Hall holds.  Fix a demand `X`, and suppose a second labelled
copy of `X` cannot be added to a matching.  Hall's theorem gives a tight set
`T` with

```text
X in T,       |N(T)|=|T|.                              (2)
```

Choose `T` inclusion-minimal among tight sets containing `X`.  The induced
incidence graph is connected: every connected component separately satisfies
Hall, so equality in their sum would make the component containing `X` a
smaller tight set if another component existed.

For `d in T-{X}`, the set `T-d` still contains `X` and is not tight by
minimality.  Hence

```text
|N(T-d)|>=|T|=|N(T)|,
```

so `N(T-d)=N(T)`.  No resource is private to a demand other than `X`.
Removing `X` and using base Hall shows that at most one resource is private
to `X`.

The induced graph has `2|T|` vertices.  If `X` has no private resource, every
resource has degree at least two, so the graph contains a cycle.  If it has
one private resource, then either a cycle still occurs or equality in the
edge count holds.  In the latter case the graph is a tree, its unique
resource leaf is the private resource of `X`, and every other resource has
degree two.  Therefore every minimal reserve obstruction has the dichotomy

```text
cyclic closure
or
rooted tree with one X-private resource leaf.          (3)
```

## 3. Refined exact diagnostic

The closure probe now deletes redundant demands from every tight closure and
records its incidence graph and cycle rank.  The five-point incidence run and
a targeted run of the six six-point states containing the remaining
one-sided failures account for all eleven forced-mesh failures:

```text
forced meshes with a one-sided tight closure            11
distinct minimized tight closures                        9
non-singleton closures                                   7
non-singleton closures with positive cycle rank           7
singleton rooted-tree closures                           2
```

Every closure has at most three demands.  The seven non-singleton closures
have cycle rank one or three.  The two acyclic cases consist only of the
reserve mesh and its single polarized leaf path.  No nontrivial rooted-tree
closure occurs in this corpus.

Commands:

```text
uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --incidence-quick --polarity-probe --polarity-closure-probe \
  > .research-scratch/magnitude-module-categories/polarity-closure-incidence5-minimal.out

uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --algebra-filter incidence_6_42,incidence_6_55,incidence_6_60,incidence_6_74,incidence_6_75,incidence_6_87 \
  --polarity-probe --polarity-closure-probe \
  > .research-scratch/magnitude-module-categories/polarity-closure-incidence6-minimal.out
```

The runs use the source-faithful `qpa` Python binding 0.1.0, `GF(2)`, right
modules, left-to-right path composition, and uncapped knitting.

## 4. Consequence for the proof campaign

Claim 82's open theorem is no longer an undifferentiated min-cut statement.
There are three exact representation-theoretic tasks:

1. exclude the demand-tree and cyclic forms of a minimal base failure;
2. exclude simultaneous monic and epic cyclic closures through one mesh; and
3. show that a rooted reserve tree on one side forces strict slack on the
   other side.

Claim 78's defect-excess rank is naturally suited to the cyclic cases.  Its
remaining defect is precise: a cycle in the demand--path incidence graph need
not yet lift to a directed occurrence cycle because jumping between two
occurrences of a complete finite arrow orbit can reset the rank.  The rooted
tree case requires a boundary argument rather than cycle descent.

## Canonical implications

- Use the cycle/rooted-tree dichotomy, not an arbitrary min-cut, as the local
  normal form for the polarized Hall proof.
- Treat complete finite-orbit reset cancellation and rooted-tree boundary
  slack as the two remaining mechanisms, rather than seeking pointwise orbit
  separation.

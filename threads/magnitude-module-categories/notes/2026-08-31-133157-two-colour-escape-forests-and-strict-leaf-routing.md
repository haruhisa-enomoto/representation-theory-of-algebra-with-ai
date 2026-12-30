# Two-colour escape forests and the strict leaf-routing target

Date: 2026-08-31T13:31:57+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claims 78--79 in the terminal representation-finite category.  This
note strengthens Claim 79 by retaining both complementary escape choices:
the escape incidence graph has a proper two-edge-colouring, and each colour
gives an injective escape selection and hence a directed path forest.  This
is `proved/agent` and cover-free.

The note then formulates a strict leaf-routing matching on one of these path
forests.  That matching would prove the strict terminal magnitude inequality
directly, without first proving Claim 67's block-union reduction `(BR)`.  The
matching is open universally.  Its exact 748-state regression is
`verified-computationally` only in the scope recorded below.

## 1. Both escape branches split into path forests

Use Claim 79's bipartite escape incidence graph.  Its left vertices are the
nonlocal three-middle factor-order covers.  Its right vertices are ordinary
fixed-charge strips, and a cover is incident with the two strips containing
its complementary Claim 75 escapes.  Every left vertex has degree exactly
two and every right vertex has degree at most two.

Every connected component of a bipartite graph of maximum degree two is a
path or an even cycle.  Colour the edges of each component alternately with
colours `0,1`.  At a left vertex the two incident edges receive different
colours, while a right vertex is incident with at most one edge of either
colour.  Thus, for each `epsilon in {0,1}`, the edge of colour `epsilon`
defines an injective escape choice

```text
sigma_epsilon : nonlocal covers -> ordinary strips,
```

and the two choices use the two complementary escapes of every cover.

For either colour, direct the chosen edge from the strip containing the
farther fixed-charge occurrence to its escape strip.  Claim 79's source-side
argument gives outdegree at most one, and the proper edge-colouring gives
indegree at most one.  Claim 78's defect excess `g` strictly decreases on
every such edge, so there is no directed cycle.  Hence each colour gives a
disjoint union of directed paths and isolated strips.  The same alternating
edge-colouring works after strips are cut at crossing mixed hooks.

This is stronger than selecting one Hall matching: it retains both branches
of Claim 77's defect fork as two simultaneous, complementary path forests.

## 2. The strict leaf-routing graph

Fix one injective escape selection and its directed path forest.  Let `L` be
the set of its path components which contain a canonical occurrence at a
one-middle mesh.  Every one-middle mesh has one monic and one epic canonical
occurrence.  Their strips have no outgoing nonlocal cover because they are
the near extrema of their factor orders.  Distinct canonical occurrences
therefore lie on distinct directed paths.  Consequently, if `u` is the
number of one-middle meshes, then

```text
|L|=2u.                                                (1)
```

Let `f` be the number of finite arrow-translation orbits and `t` the number
of three-middle meshes.  Define a bipartite graph with right side `L` as
follows.

- A finite arrow orbit is adjacent to every leaf path containing any arrow
  occurrence of the complete orbit.
- A three-middle mesh is adjacent to every leaf path containing one of its
  six upper or lower port occurrences.

Use two labelled copies of every finite-orbit and three-mesh demand.  If
`t>0`, choose any three-mesh `X_0` and add two further copies of its demand.
Call the resulting condition **strict leaf routing**:

```text
all 2f+2t+2 demands match to distinct paths in L.       (SLR)
```

The use of every occurrence of a finite orbit is load-bearing.  Restricting
that neighborhood to its two literal AR-boundary arrows repeats the false
endpoint-only mechanism of Claim 39; exceptional simple boundary charges
need the interior support of the complete orbit.

By `(1)`, `(SLR)` gives

```text
2(f+t+1) <= 2u,
u >= f+t+1.                                            (2)
```

For the full terminal arrow-orbit family, Claim 71 has `b=0`, so `(2)` is
exactly its strict boundary-leaf inequality.  It proves positive terminal
surplus whenever `t>0`.  When `t=0`, Claim 30's terminal formula already has
zero surplus.  Thus a universal proof of `(SLR)` would replace the current
two-step `(BR)+(BL)` route for the terminal total, although the block-union
route would remain a stronger subset theorem.

## 3. Exact diagnostic

The durable verifier constructs the complete fixed-charge orders, the two
actual escapes of every nonlocal cover, an injective escape selection, and
the resulting leaf-routing graphs.  For every three-mesh in a state it tests
the two additional reserve copies, not merely one favourable choice of
`X_0`.

Across the established 748 terminal states it finds

```text
full-orbit two-copy matching failures          0,
matching failures after restriction to L      0,
strict reserve matching failures              0.
```

In every state the number of leaf paths is exactly `2u`.  In every state
with `t>0`, every one of its `t` possible reserve meshes supports all two
additional copies.  These assertions are finite evidence only; they do not
prove `(SLR)`.

Evidence and regeneration:

- [`verify_factor_order_escape_leaf_routing.py`](../../../experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py)
- [`factor-order-escape-leaf-routing.md`](../../../results/magnitude-module-categories/factor-order-escape-leaf-routing.md)
- local machine-readable output
  `data/magnitude-module-categories/factor-order-escape-leaf-routing.json`

The computation uses the source-faithful `qpa` Python binding 0.1.0,
`GF(2)`, right modules, left-to-right path composition, and uncapped
knitting.

## 4. Remaining obstruction

The open theorem is the Hall condition for the strict leaf-routing graph.
Equivalently, every set of finite-orbit and three-mesh demands must meet at
least twice as many leaf paths, with two further paths whenever the set
contains a three-mesh.  Claim 78 excludes cycles made only from ordinary
factor-order moves and three-mesh switches.  It does not control the reset
created by moving between two occurrences of one complete finite arrow
orbit.  That finite-orbit hook stitching is the same boundary interaction
which blocked the earlier coloured-crown arguments.

The useful gain is therefore precise but incomplete: all three-middle
branching has been replaced by two finite acyclic routing networks, the
exceptional boundary is normalized automatically by complete-orbit support,
and the remaining theorem is one strict Hall/min-cut statement on paths
ending at canonical anchors.  A further equivalent matching formula would
not close the campaign; the next step must exclude a minimal deficient
finite-orbit closure or prove its two-unit reserve.

## Canonical implications

- Strengthen Claim 79 to two complementary injective escape selections and
  two defect-ranked path forests.
- Use `(SLR)` as the preferred direct terminal target; it bypasses `(BR)` for
  the full terminal total if proved.
- Keep complete finite-orbit support.  Boundary endpoints alone are false.
- Keep equality through rejection separate: `(SLR)` would make terminal
  equality imply `t=0`, but it would not transport `beta<=2` backward.

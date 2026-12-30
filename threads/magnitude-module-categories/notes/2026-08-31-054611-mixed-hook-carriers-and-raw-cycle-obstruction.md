# Mixed-hook carriers and the raw cycle obstruction

Date: 2026-08-31T05:46:11+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claims 68--69.  This note tests whether the directed mixed-hook
quotient of the hook-cut blocks is acyclic and refutes that statement in two
exact terminal incidence-algebra examples.  It then tests the smaller graph
obtained by suppressing blocks which contain no three-mesh.

Every assertion about the 748-state corpus is `verified-computationally` in
that scope only.  The two displayed algebras are representation-finite by the
positive-definite incidence-algebra criterion.  No universal carrier
isolation or positivity theorem is proved here.

## 1. The raw directed quotient is not a DAG

Recall that a mixed two-mesh directs an edge from its high hook-cut block to
its low block.  The durable Claim 67 verifier now performs an exact directed
cycle test on this quotient.  It finds two failures among the 748 terminal
states:

```text
incidence_6_28_terminal_0,
incidence_6_35_terminal_0.
```

The first is the incidence algebra of the six-element order whose nontrivial
ordered pairs are

```text
(2,4), (1,2), (0,4), (3,4), (1,4), (0,5), (1,3).
```

Its quotient has two relevant blocks, with mixed-hook multiplicities

```text
empty block -> branching block     1,
branching block -> empty block     2.
```

The branching block has weight two and three-mesh type profile

```text
33, 12, 02, 03.
```

The empty block contains two arrow orbits joined twice, once through a type
`00` two-mesh and once through a type `22` two-mesh.  It is therefore a
genuine bicoloured two-mesh carrier cycle, although it contains no
three-mesh.

The second example is the incidence algebra with nontrivial ordered pairs

```text
(2,4), (0,4), (3,4), (1,5), (0,3), (0,2), (0,5).
```

It is the dual pattern.  The mixed-hook multiplicities are two from the
branching block to the empty block and one back.  The branching block again
has weight two, now with type profile

```text
00, 12, 03, 13,
```

and the empty carrier again consists of one type `22` and one type `00`
two-mesh between the same two orbit vertices.

Thus Liu's degree order cannot be promoted directly to an acyclic order on
all hook-cut blocks.  The obstruction is exactly a carrier which switches
between the monic right-degree order and the epic left-degree order; neither
degree alone orders the complete cycle.

## 2. Suppressing empty carriers

Call a block **branching-empty** if it contains no three-mesh.  Form the
reduced directed graph on the blocks containing three-meshes by inserting an
edge `C->D` when the raw quotient has a directed path from `C` to a distinct
`D` whose internal blocks are branching-empty.  A path which returns to `C`
is recorded separately as a self-return.

In the exact 748-state corpus the reduced graph has

```text
edges between distinct branching blocks       0,
directed-cycle states                          0,
self-returns                                   2.
```

The two self-returns are precisely the examples in Section 1.  Each returns
to a weight-two block and passes through a positive aligned type: `02` in the
first example and `13` in the second.  This is consistent with Claim 69's
two aligned reserve exceptions, although the computation does not prove that
those exceptions are necessary universally.

Evidence and regeneration:

- [`verify_arrow_orbit_mesh_hall.py`](../../../experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py)
- [`arrow-orbit-mesh-hall.md`](../../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)
- local machine-readable output
  `data/magnitude-module-categories/arrow-orbit-mesh-hall.json`

The conventions and exact corpus are those of Claims 67--69: the
source-faithful `qpa` Python binding, `GF(2)`, right modules, left-to-right
path composition, and uncapped knitting.

## 3. Revised local target

The raw-DAG strategy is closed.  A sharper possible theorem is the following
mixed-hook carrier statement:

1. a directed carrier path with branching-empty interior cannot join two
   distinct blocks containing three-meshes; and
2. a carrier self-return forces an aligned type `(0,2)` or `(1,3)` in the
   returning block.

The first part would isolate the branching blocks from one another after the
empty two-colour carriers are suppressed.  The second would charge every
remaining carrier cycle to the positive unit in Claim 69.  These statements
would still not prove block positivity by themselves: serial `33` or `00`
defects inside one isolated block remain possible at the level of degree
inequalities.  They would, however, remove the mixed-hook boundary
permutation from that remaining interior problem.

The natural proof input is Brenner's mono--epi switch theorem on an empty
carrier, together with the strict Liu right- and left-degree comparisons on
its type `22` and type `00` smoothings.  A proof must couple the two degree
orders at the switch; using either order alone is refuted by Section 1.

## Canonical implications

- Do not assume that the raw directed mixed-hook quotient is acyclic.
- Record the two exact carrier-cycle counterexamples and the zero reduced
  edge count as finite diagnostics.
- Replace raw block-DAG induction by the mixed-hook carrier-isolation target.
- Keep serial monochromatic defects inside one branching block as a separate
  unresolved obligation.

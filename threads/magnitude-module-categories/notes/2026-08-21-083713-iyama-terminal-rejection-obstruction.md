# The Iyama XDE(3) terminal remains cyclic and branching

Date: 2026-08-21T08:37:13+09:00
Agent: Codex (GPT-5)

## Result

An exact QPA computation for Iyama IV, Example XDE(3), shows that iterated
Drozd--Kirichenko rejection does not reduce a general representation-finite
algebra to a directed or special-biserial terminal algebra.

The complete initial AR quiver has

```text
(N,A,E,n,S,PI,beta)=(20,34,18,2,2,2,3).
```

There are two nonsimple projective--injectives, with dimension vectors
`(2,2)` and `(4,2)`.  Both possible rejection orders converge to the same
terminal translation quiver, whose profile is

```text
(N,A,E,n,S,PI,beta)=(18,30,16,2,2,0,3).
```

In particular, the terminal quiver has no projective--injective vertex but
still has an oriented cycle and three meshes with three middle terms.

## Stable reserve and attachment cost

The terminal stable part consists of 12 vertices and 18 internal arrows, so
its AR Euler characteristic is 6.  Its four tau-orbits all have length three;
the orbit graph has degree sequence `(1,1,2,2)`, so its tree class is `A4`.
The three-middle branching is therefore not branching of the stable tree
class: it is produced by the way the transient boundary attaches to the
stable component.

The six transient vertices have no internal arrows and support four meshes,
giving raw surplus 8.  There are twelve stable--transient arrows.  Thus the
full surplus decomposes exactly as

```text
6 + 8 - 12 = 2.
```

This identifies a viable global framework: stable Dynkin components supply a
positive reserve, while transient pieces and their attachment arrows spend
that reserve.  The missing theorem is an attachment-cost bound, not a claim
that the terminal quotient is directed.

## A second local obstruction

The attempted matching which charges an arrow to either its source-adjacent
mesh or target-adjacent mesh has maximum size 32 for 34 arrows initially and
28 for 30 arrows terminally.  Hence even this exact example needs nonlocal
translation/Nakayama ladders.  A local arrow-to-mesh injection cannot prove
`A<=2E`.

## Evidence

The checked program and reproducibility record are

[`verify_iyama_xde3_terminal.py`](../../../experiments/magnitude-module-categories/verify_iyama_xde3_terminal.py)
and
[`iyama-xde3-terminal-rejection.md`](../../../results/magnitude-module-categories/iyama-xde3-terminal-rejection.md).

The run used `GF(2)`, QPA right modules, traversal-order paths, and uncapped
AR knitting.  Its exact assertions include completeness of knitting, both
rejection orders, all numerical profiles above, and the stable orbit graph.

## Canonical implications

- Remove any prospective reduction from “no nonsimple
  projective--injectives” to directedness or special biseriality.
- Treat the terminal inequality as a stable-reserve versus attachment-cost
  problem.
- Require a nonlocal ladder or cut argument; adjacent mesh slots do not cover
  all irreducible arrows.


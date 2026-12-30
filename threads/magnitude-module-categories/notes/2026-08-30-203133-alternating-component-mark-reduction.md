# Alternating-component mark reduction

> **Corrected 2026-08-30.**  The alternating-component construction and the
> conditional double count in Sections 1--2 are valid.  The finite evidence
> in Section 3 and the proposed universal mark bounds in Section 4 used a
> verifier which compared the wrong port coordinates and are withdrawn.  The
> corrected computation retains the alternating-component Hall matching but
> refutes the two-mark shortcut.  See
> [`2026-08-30-210914-alternating-mark-verifier-correction.md`](2026-08-30-210914-alternating-mark-verifier-correction.md).

Date: 2026-08-30T20:31:33+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 57's terminal representation-finite category and fix its
opposed-port mono and epi path decompositions.  This note gives an elementary
alternating-component realization of the full positive reserve and reduces
terminal nonnegativity to two explicit passage-mark bounds.  The construction
and reduction are `proved/agent` and use no covering theory.  The two universal
mark bounds remain open; they hold in the exact 749-state computation recorded
below.

## 1. Pair the two path decompositions

The mono and epi decompositions each have one path for every one-middle mesh.
At each one-middle mesh, join the mono and epi paths which start there.  Call
this the source edge.

Each remaining path end has one of two forms.

1. A mono path ends at the projective end of a finite arrow-translation orbit,
   while an epi path ends at its injective end.  Join those two paths by the
   canonical boundary edge.
2. At a nonmonochromatic three-mesh `X`, put `d_X=q_X-p_X>=1`.  There are
   exactly `d_X` unmatched mono ends and `d_X` unmatched epi ends.  Choose one
   end of each colour and join their paths by an ordinary terminal edge.

Use the mono and epi paths as vertices of a multigraph `G`; parallel source
and terminal edges are retained.  Every vertex has its one source edge and at
most one terminal edge.  Hence every component of `G` is either a cycle or an
open path.  At `X`, precisely `d_X-1` mono and `d_X-1` epi ends remain
unpaired.  These are all degree-one vertices of `G`.  Therefore

```text
number of open components of G
  =sum_(X nonmonochromatic)(d_X-1)=:R.                 (1)
```

Indeed each open component has two degree-one vertices.  Since every edge of
`G` joins a mono path to an epi path and every vertex has a source edge, its
two degree-one vertices have opposite colours.

Thus the positive reserve is not merely an algebraic sum: it is exactly the
set of open alternating components.

## 2. Mark the monochromatic passages

At a type `33` mesh, the chosen derangement gives three opposed monic
passages.  Mark the mono path containing each passage, retaining passage
multiplicity.  Dually, mark the three epi passages at a type `00` mesh.
Let `D` be the set of these monochromatic meshes.  For `Y in D`, let `m(Y)`
be the number of its three marks which lie on open components of `G`.  For an
open component `C`, let `w(C)` be the total number of marked passage
occurrences it carries.

The exact remaining representation-theoretic target is

```text
m(Y)>=2  for every Y in D,                             (2)
w(C)<=2  for every open component C.                   (3)
```

If `(2)` and `(3)` hold, count the same open marks in two ways:

```text
2|D| <= sum_(Y in D)m(Y)
      = sum_(C open)w(C) <= 2R.
```

Consequently `|D|<=R`.  Since a nonmonochromatic mesh contributes `d_X-1`
to terminal surplus and a monochromatic mesh contributes `-1`,

```text
terminal surplus=R-|D|>=0.                             (4)
```

This avoids the general Hall theorem entirely.  It does not yet prove the
strict form needed for terminal equality.  Equality in `(4)` would force
every inequality in the mark count to be saturated: every monochromatic mesh
would have exactly two open marks and every open component would carry
exactly two marks.  Ruling out that global saturation when a three-mesh is
present is a separate equality obligation.

## 3. Exact finite diagnostic

The promoted verifier constructs `G`, its passage marks, and the associated
distinct-neighborhood graph from exact QPA AR data.  Its scope is `GF(2)`,
right modules, uncapped knitting, and 749 terminal states:

- 472 orientations of Dynkin `D4`--`D8`, `E6`, `E7`, and `E8`;
- 131 positive-definite incidence algebras on five or six points;
- 75 prior bound-path cases;
- 70 tested `S5` cases; and
- the radical-square-zero bidirected three-star.

There are no failures of `(1)`, `(2)`, or `(3)`.  Among the 351 states with a
monochromatic demand, the minimum `m(Y)` is two in 74 states and three in 277;
the maximum `w(C)` is one in 321 states and two in 30.  Across the full scope
there are 5,327 open components and 355 monochromatic meshes.  The stronger
distinct-neighborhood Hall graph also has no failure.

The only state in which an open component is shared by two distinct demands
is the 22nd positive-definite six-point incidence poset, whose order relation
is

```text
0<1, 0<2, 0<4, 0<5, 1<4, 2<4, 3<4.
```

It has one `33` and one `00` demand with the same two open neighbors; the
demand--resource graph is a four-cycle.  Thus private exits are false in
general, while the two-mark bound is sharp.

Evidence:

- [`alternating-component-mark-diagnostics.md`](../../../results/magnitude-module-categories/alternating-component-mark-diagnostics.md)
- [`verify_alternating_component_mark_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py)
- local machine-readable output
  `data/magnitude-module-categories/alternating-component-mark-diagnostics.json`

## 4. Remaining no-hook statement

The preferred proof target is now **mark separation**, not arbitrary Hall:

- at most one of the three passages of a fixed monochromatic mesh can belong
  to closed alternating components; and
- an open alternating component contains at most two monochromatic passage
  occurrences.

The first statement is `(2)` and the second is `(3)`.  Brenner's remark after
Lemma 3.4 supplies a cover-free composition-length propagation theorem for a
sectional chain issuing from an irreducible monic fork, and its dual.  It does
not itself prove mark separation.  The missing step is to lift two closed
passages at one fork, or three marks on one open component, to a sectional
fork configuration satisfying Brenner's hypotheses.  This orientation lift
must be carried out inside the finite AR quiver; unfolding repeated vertices
would violate the campaign contract.

## Canonical implications

- Add the alternating-component reserve realization and mark-count criterion
  as Claim 58.
- Replace the broad two-fold Hall target in active state by the two explicit
  mark-separation inequalities.
- Retain strict terminal saturation as a separate equality target after
  nonnegativity.

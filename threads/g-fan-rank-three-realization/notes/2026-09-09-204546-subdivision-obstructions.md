# Subdivision obstructions in complete rank-three g-fans

Date: 2026-09-09T20:45:46+09:00
Agent: Codex
Status: proved/agent for the arguments; verified-computationally for the
explicit finite checks; identified literature inputs as stated below.

## Scope and inputs

The owner requested a short directed investigation in a new thread, not a
full-resolution campaign or a theory-development program. The question is
whether the construction-based classification of complete rank-two g-fans
has a useful rank-three analogue without convexity. Work over an arbitrary
field with right modules and primitive g-vectors in the projective basis.

This note establishes limitations of stellar subdivision and supplies a
local criterion. It does not classify general rank-three fans or claim
priority for these elementary consequences of known properties.

The following versioned sources are already held locally and were read at
the indicated locators:

- Aoki–Higashitani–Iyama–Kase–Mizuno, *Fans and polytopes in tilting
  theory I: Foundations*, [arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4).
  `references/items/arxiv/2203.15213v4/source/arxiv-source.tex:1329–1340`
  proves flagness of the g-simplicial complex. The proof is simply that
  the presilting condition for a direct sum is a pairwise Hom-vanishing
  condition.
- The same authors, *II: g-fans of rank 2*,
  [arXiv:2301.01498v2](https://arxiv.org/abs/2301.01498v2).
  `arxiv-source.tex:2500–2507, 2564–2625` defines sum-ray subdivision
  and proves generation of each mixed quadrant by subdivisions;
  `4348–4375` gives the algebraic realization theorem.
- The same authors, *III: Classification of convex g-fans of rank 3*,
  [arXiv:2508.18678v1](https://arxiv.org/abs/2508.18678v1).
  `2_Preliminaries.tex:91–110` gives the nonnegative mutation wall
  relation; `135–153` gives wall-normal and orientation constraints.
  `1_Introduction.tex:81–90` states the exhaustive 61-class theorem.
  Under `Tables/Figures_61alg_poly/`, `poly8v14-3.tex` and
  `poly10v14-5.tex` supply the two fans used below. In the latter,
  lines 28–36 give the nine rays, lines 44–71 their edges, and
  lines 91–101 the realizing quiver `1→2, 1→3`.
- Demonet–Iyama–Reading–Reiten–Thomas, *Lattice theory of torsion
  classes*, [arXiv:1711.01785v2](https://arxiv.org/abs/1711.01785v2),
  `arxiv-source.tex:512–515`, states complete semidistributivity of
  the torsion-class lattice. This motivates an additional finite test;
  the explicit fan's order properties are verified directly.

The source matching and arbitrary-field scope of the convex classification
are inherited from the [checked baseline](../../g-fan-classification/notes/2026-09-06-063455-classification-baseline-and-rank-four-mandate.md).
No new algebra or module computation was used. All computations below are
exact lattice geometry and finite combinatorics.

## Why subdivision of a maximal cone fails

A simplicial complex is flag when every set of pairwise adjacent vertices
is a face. Every g-simplicial complex is flag by the source above.

Subdivide a three-dimensional cone `cone(u,v,w)` at the ray `u+v+w`.
The three old two-dimensional faces remain, but the old maximal cone
disappears. Thus u, v, w are pairwise adjacent without forming a face.
The result cannot be a g-fan. This is independent of convexity and of
the choice of algebra.

More generally, subdivision of a maximal cone of dimension at least
three has the same obstruction. It is specifically the two-dimensional
face subdivision that remains a possible elementary move in rank three.
For a nonsingular subdivision at an interior ray of `cone(u,v)`, write
that ray as `αu+βv` with positive integers α,β. The two new determinants
have absolute values α and β, so nonsingularity forces `α=β=1`.
Thus allowing arbitrary inserted lattice rays does not enlarge the
class of nonsingular edge subdivisions considered here.

## Local criterion

Let Σ be a complete nonsingular pairwise-positive fan in ℝ³. Pairwise
positivity means that, at any wall, the sum of the two exchanged primitive
rays is a nonnegative integral combination of the wall generators.
This is necessary for a g-fan.

Fix a wall `cone(u,v)` with adjacent cones `cone(u,v,w)` and
`cone(u,v,z)`. Unimodularity gives integers a,b with

```text
w + z = a u + b v,       a,b ≥ 0.
```

Put `s=u+v` and subdivide the wall, replacing the two old cones by
`cone(u,s,w)`, `cone(s,v,w)`, `cone(u,s,z)`, `cone(s,v,z)`.
The resulting fan is pairwise positive if and only if `a=b`.

Indeed, the new walls `cone(u,s)` and `cone(s,v)` have relations

```text
w + z = (a−b)u + b s,
w + z = a s + (b−a)v.
```

Both have nonnegative coefficients exactly when `a=b`. At each new
internal wall `cone(s,w)` or `cone(s,z)`, the relation is `u+v=s`.
At an exterior wall such as `cone(u,w)`, an old relation
`v+t=c u+d w` becomes `s+t=(c+1)u+d w`; positivity persists.
All other walls are unchanged. This proves both directions.

When the old fan has sign-coherent wall normals and `a=b`, the only
additional normal test is whether the plane `span(s,w)` has a nonzero
coordinatewise nonnegative normal. The second new internal plane is the
same plane, since `z=a s−w`. The other wall planes are unchanged.
In the basis `(u,v,w)`, this normal is the difference of the first two
dual-basis vectors, up to sign.

Edge subdivision preserves flagness: among old vertices it deletes
exactly the edge uv. Every clique containing the new vertex s contains
at most one of u,v, and its remaining vertices lie in the old link of
uv. Old flagness then supplies the required old face and hence the new
face. Completeness and nonsingularity also persist. To retain the marked
projective cones, do not subdivide a face of either distinguished cone.

These facts are necessary geometric tests, not a realization theorem.

## A g-fan with no possible last subdivision

Consider the path algebra of the quiver `1→2, 1→3`, over any field.
Its g-fan is AHIKM III Table entry 10. Write

```text
p = e₁−e₂,    q = e₁−e₃,    r = e₁−e₂−e₃.
```

Its rays are the six coordinate rays together with p,q,r. Its 14 maximal
cones have the following generator triples:

```text
(−e₁,−e₂,−e₃)  (−e₁,−e₂,e₃)   (−e₁,−e₃,e₂)  (−e₁,e₃,e₂)
(−e₂,−e₃,r)    (−e₂,e₃,p)     (−e₂,r,p)      (−e₃,e₂,q)
(−e₃,r,q)      (e₃,e₂,e₁)     (e₃,p,e₁)     (e₂,q,e₁)
(r,p,q)        (p,q,e₁).
```

A new ray introduced by an edge subdivision belongs to exactly four
maximal cones. Rays p and q each belong to five cones, so neither can
be the ray introduced at the last step. Coordinate rays were already
present in the initial coordinate fan and cannot be inserted at a later
step. Only r remains.

The link of r is the four-cycle with edges
`{−e₂,−e₃}`, `{−e₂,p}`, `{p,q}`, `{q,−e₃}`.
Thus there are exactly two possible inverse edge subdivisions, with
endpoints `−e₂,q` or `−e₃,p`; both endpoint sums are r.

For endpoints `−e₂,q`, the predecessor has adjacent cones
`cone(−e₂,p,e₃)` and `cone(−e₂,p,q)`. Their exchanged rays satisfy

```text
e₃ + q = e₁ = p − (−e₂).
```

One wall coefficient is −1. For endpoints `−e₃,p`, the corresponding
bad relation at `cone(−e₃,q)` is

```text
e₂ + p = e₁ = q − (−e₃).
```

Both predecessors fail a necessary condition for a g-fan. This exhausts
all possible last edge subdivisions, without imposing convexity on the
predecessor. Subdivision of a maximal cone was already excluded by
flagness. Hence no sequence of nonsingular stellar subdivisions through
g-fans can generate this fan from the coordinate fan. Interspersed
projective-coordinate symmetries do not change the argument, since they
commute with subdivision and preserve these obstructions.

This rules out a direct subdivision-only extension of the rank-two
recipe. It does not rule out multiple seeds, inverse moves, or different
algebraic constructions.

## A subdivision that passes the basic tests but is not realizable

Take AHIKM III Table entry 8, with rays

```text
±e₁, ±e₂, ±e₃, e₁−e₂, e₂−e₃, e₁−e₃.
```

Subdivide the wall with generators `−e₃, e₁−e₂`. Its exchanged rays
are `−e₂, e₁−e₃`, and their sum equals the sum of the wall generators,
so the local coefficients are `(1,1)`. The inserted ray is
`r=e₁−e₂−e₃`.

For a fully explicit certificate, number the resulting rays as follows:

```text
0=−e₁  1=−e₂  2=−e₃  3=e₃  4=e₂−e₃
5=e₂   6=r    7=e₁−e₂  8=e₁−e₃  9=e₁.
```

The 16 maximal cones are

```text
012 013 024 035 045 126 137 167
248 268 359 379 459 489 678 789.
```

The fan is complete, nonsingular, sign-coherent, and flag by construction.
The certificate verifies supporting hyperplanes for all simplices, hence
convexity, all nonnegative wall relations, and all sign-coherent wall
normals. The oriented adjacency graph is exactly the Hasse graph of a
16-element semidistributive lattice, with the positive and negative
projective cones as its extrema. Both semidistributive identities are
checked on every triple of elements.

Nevertheless, its exact rays and cones match none of the 61 published
convex fans under the 12 allowed coordinate symmetries. The exhaustive
classification therefore excludes algebraic realization over every field.
The data and the small verifier are linked in the
[computation record](../../../results/g-fan-rank-three-realization/subdivision-probe.md).

Thus even passing these geometric and order tests does not justify an
edge-subdivision realization theorem. The exclusion here depends on the
published classification; an intrinsic algebraic explanation would be a
useful further result.

## Finite diagnostic and remaining scope

The diagnostic checks every nonprojective two-dimensional face of one
representative of each of the 61 published convex rank-three fans:
1,710 operations. Each operation inserts the sum of the two primitive
edge generators. The output includes every generated fan and its tests.

- 463 operations pass positivity and wall-normal tests; all are flag and
  their oriented adjacency graphs are semidistributive lattices.
- Of these, 112 remain convex. Exactly 76 operations match the 61-class
  catalog; the other 36 give 19 distinct nonrealizable classes.
- The remaining 351 passing operations are nonconvex candidates. Their
  realization was not decided, and 351 is not an inequivalent-class count.
- Only 15 of the 61 classes are reachable from the coordinate fan using
  edges in this finite transition graph. This statement requires every
  intermediate fan to remain convex and classified. The separate
  nine-ray obstruction above has no such convexity restriction.

The next useful step would be to seek additional realizable seeds and
operations with an algebraic justification, or explain the ten-ray
obstruction intrinsically. No sufficiency criterion or nonconvex
classification has been established.

The forward-citation command `uv run python tools/reference_citations.py
arxiv:2508.18678v1 --json` exited 2: Semantic Scholar did not accept its
nearest title match (which retained TeX dollar delimiters), and OpenAlex
did not resolve the title. Zero returned citations are not evidence of
no citations. The public searches did not identify a general rank-three
resolution. Priority is not claimed.

## Canonical implications

Create the owner-authorized directed-investigation thread, retaining the
three reusable statements in its claim catalog and the precise finite
scope in the computation manifest. The general target remains open;
there is no full campaign or theory-development mandate.

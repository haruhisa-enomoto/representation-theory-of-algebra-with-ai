# Thread: complete rank-three g-fan realization

Status: dormant (owner status audit 2026-12-30; last work 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T20:39:28+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction

On 2026-09-09 the owner requested a new thread and a short investigation of
complete rank-three g-fan classification without convexity, followed by a
report. A full-resolution campaign and a theory-development program were
explicitly not requested. This thread has no campaign mandate or manuscript
allocation.
The owner subsequently requested investigation of gluing, rotation, and
additional operations. This continues the directed investigation without
upgrading its authorization profile.

## Conventions

Basic finite-dimensional algebras over an arbitrary field, right modules,
and g-vectors `[T⁰]−[T⁻¹]` in the ordered projective basis. Complete fans
are the target; arbitrary infinite incomplete fans are outside this initial
investigation. Equivalence preserves the unordered projective cone pair:
coordinate permutations and simultaneous sign reversal in fixed coordinates.
Fan incidence is part of the data.

An edge subdivision means stellar subdivision of a two-dimensional cone
`cone(u,v)` at the primitive vector `u+v`, replacing every containing
three-dimensional cone. Intermediate fans need not be convex unless a
statement explicitly requires it.

## Current theory map

AHIKM II realizes every complete rank-two sign-coherent fan. AHIKM III
classifies 61 convex rank-three g-fans. The exact source baseline is in the
[existing convex-classification thread](../g-fan-classification/notes/2026-09-06-063455-classification-baseline-and-rank-four-mandate.md).
The completed rank-four campaign remains in that separate thread.

The [gluing investigation](notes/2026-09-09-210722-gluing-and-half-fan-rotation.md)
proves that the fiber product of two elementary algebras over their common
semisimple quotient glues the selected orthant fans whenever their active
cross bimodules never overlap in an orthant. This supplies connected
complete rank-three fans with `m+7` rays for every `m≥1`, nonconvex
for `m≥3`, over every field. It is a proved extension of the source
gluing mechanism, with no priority claim.

For elementary radical-square-zero algebras, adding an arrow gives an
exact simultaneous change of two orthants. In rank three, this constructs
all 13 complete fan classes in that family, including the fork
`1→2, 1→3` that cannot be reached by subdivisions alone. The
[finite diagnostic](../../results/g-fan-rank-three-realization/gluing-rotation-probe.md)
checks all 64 labelled representatives and 192 insertions. Using these
13 classes as seeds for the previously certified convex subdivision
transitions reaches 44 of the 61 convex classes. This is not a general
subdivision realization theorem.

AHIKM identify the negative half of the starting fan with the positive
half after left silting mutation. For the [complementary half](notes/2026-12-31-203233-complementary-half-and-double-mutation.md),
the incoming module over the remaining corner and its action suffice.
Successive mutations at that vertex track successive syzygies. Mutating
back after restarting at the new stalk algebra gives an explicit quotient.
This yields an exact [gluing criterion](notes/2026-12-31-203328-gluing-by-a-common-quotient.md)
when prescribing both mutation algebras. Any elementary halves over the
same field with an unsubdivided common coordinate section can be glued.

The [rank-three constructions](notes/2026-12-31-203448-fork-mutations-and-failure-of-gluing.md)
show why the full marked starting fan alone cannot determine its mutation.
From a fixed incoming fork fan, the actual complementary half after left
mutation can be any elementary half with that coordinate section, even
an incomplete one. In contrast, operation 255 combines two realizable
halves agreeing on a once-subdivided plane and on the projected stalk
links, yet violates a necessary pairing condition. The earlier diagnostic
also gives a source-entry-14 counterexample to arbitrary changes of the
distinguished projective cone pair.

The [initial investigation](notes/2026-09-09-204546-subdivision-obstructions.md)
supplies the exact edge-subdivision positivity criterion and the
subdivision-only obstruction, allowing nonconvex intermediate fans.

Basic fan geometry and the oriented semidistributive lattice are also
insufficient for realization: a specific convex ten-ray subdivision of
AHIKM III Table entry 8 passes those tests but is absent from all 61 classes.
The proof has exact finite computational premises and the literature
classification as a dependency; it is not an independent audit of AHIKM III.
New arguments are `proved/agent`, not owner-checked.

The [initial finite diagnostic](../../results/g-fan-rank-three-realization/subdivision-probe.md)
checks 1,710 edge subdivisions. Within the convex classified fans, only
15 classes are reachable from the coordinate fan by these moves.
All 1,710 labelled operations are now decided. Of these, 296 are
realizable and 1,414 impossible. Among the 351 nonconvex cases passing
the basic tests there are 220 elementary realizations over every field
and 131 exclusions over every field. The [first certificates](../../results/g-fan-rank-three-realization/coordinate-walls.md)
and [remaining certificates](../../results/g-fan-rank-three-realization/path-profiles.md)
check incidence exactly. The algebraic deductions are `proved/agent`.

[Coordinate-parallel walls and gluing](notes/2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md)
also give an intrinsic exclusion of the ten-ray example and a fork with
two nonzero radical actions at the shared vertex and a rectangular grid.
[One-ray](notes/2026-12-31-200809-opposite-pairings-and-short-path-realizations.md)
and [two-ray](notes/2026-12-31-201555-two-ray-corner-pairing.md)
multiplication tests relate edges in opposite mixed orthants, including
for nonsplit algebras. [Gluing along a shared vertex](notes/2026-12-31-201555-two-orthant-paths-and-dual-number-gluing.md)
realizes arbitrary mixed chains with matching extreme coefficients
one or two. Short paths, [column and row modules](notes/2026-12-31-201919-columns-and-rows-of-a-two-vertex-algebra.md)
and [linked subdivisions](notes/2026-12-31-202148-two-linked-changes-of-the-corner-chain.md)
supply the other constructions.

## Current opportunities

The unrestricted complete rank-three realization problem remains open in
this thread. The short investigation refutes a proposed generation method;
it does not rule out a structural classification. Current public discovery
found no general solution, but the forward-citation lookup failed to resolve
the source on both providers, so novelty is not certified.

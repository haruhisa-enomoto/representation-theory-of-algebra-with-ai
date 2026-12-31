# Thread: complete rank-three g-fan realization

Status: dormant (owner status audit 2026-12-30; last work 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T18:23:32+09:00 by Codex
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

AHIKM already prove an arbitrary-rank half-fan correspondence under
silting mutation. It supplies a rigorous rank-three rotation of one
half-space, but not control of the complementary half or a general
complete-fan rotation rule. The same diagnostic gives a source-entry-14
counterexample to arbitrary changes of the distinguished projective
cone pair, even when sign-coherence and wall-normal tests pass.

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
[Coordinate-parallel walls and gluing](notes/2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md)
give an intrinsic exclusion of the ten-ray example and settle 173 of
the 351 nonconvex operations passing the basic tests. Projected links
and interior walls exclude 115, and disjoint gluing realizes 58 over every
field. These are [operation counts](../../results/g-fan-rank-three-realization/coordinate-walls.md).
The same note constructs a fork with two nonzero radical actions at the
shared vertex and a rectangular grid in the mixed orthant.

## Current opportunities

- Control the complementary half of a mutated fan, or identify hypotheses
  that permit gluing it to a known half-fan.
- The September finite list has 178 nonconvex cases undecided by the
  current obstructions and gluing tests.

The unrestricted complete rank-three realization problem remains open in
this thread. The short investigation refutes a proposed generation method;
it does not rule out a structural classification. Current public discovery
found no general solution, but the forward-citation lookup failed to resolve
the source on both providers, so novelty is not certified.

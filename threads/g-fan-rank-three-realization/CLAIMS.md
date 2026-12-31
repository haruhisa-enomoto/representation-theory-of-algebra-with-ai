# Durable claims: complete rank-three g-fan realization

### 1. Exact positivity criterion for an edge subdivision

Status: proved/agent

Statement: Let Σ be a complete nonsingular pairwise-positive fan in ℝ³.
For a two-dimensional cone `cone(u,v)`, write its adjacent maximal cones
as `cone(u,v,w)` and `cone(u,v,z)`, using primitive rays, and write
`w+z=a u+b v`, with `a,b≥0`. The stellar subdivision of Σ at `u+v`
is pairwise positive if and only if `a=b`.

Evidence:

- [Proof](notes/2026-09-09-204546-subdivision-obstructions.md#local-criterion).

Dependencies: none.

### 2. Subdivisions do not generate all complete rank-three g-fans

Status: proved/agent

Statement: Over every field k, the g-fan of the path algebra of
`1→2, 1→3` cannot be obtained from the coordinate fan Σ(k³) by a finite
sequence of nontrivial nonsingular stellar subdivisions in which every
intermediate marked fan is a g-fan. This remains true when nonconvex
intermediate fans and projective-coordinate permutations or simultaneous
sign reversal are allowed.

Evidence:

- [Proof and exact source identification](notes/2026-09-09-204546-subdivision-obstructions.md#a-g-fan-with-no-possible-last-subdivision).
- [Witness verification](../../results/g-fan-rank-three-realization/subdivision-probe.md).

Dependencies: AHIKM I flagness and pairwise positivity; AHIKM III Table
entry 10, with exact locators in the proof note.

### 3. Strong geometric and order conditions do not suffice for realization

Status: proved/agent

Statement: There exists a complete nonsingular sign-coherent fan in ℝ³
whose underlying simplicial complex is flag, whose associated union of
primitive g-simplices is convex, whose mutation wall relations are
pairwise positive, and whose wall normals are sign-coherent in projective
coordinates, such that the adjacency orientation away from the positive
projective cone is the Hasse diagram of a finite semidistributive lattice,
with the projective cones as extrema, but which is not a g-fan of any
finite-dimensional algebra over any field.

Evidence:

- [Construction and exclusion](notes/2026-09-09-204546-subdivision-obstructions.md#a-subdivision-that-passes-the-basic-tests-but-is-not-realizable).
- [Exact certificate and verification](../../results/g-fan-rank-three-realization/subdivision-probe.md).

- [Intrinsic nonrealizability proof, §1](notes/2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md).

Dependencies: Claim 6 and finite exact checks for the example's geometric
and order properties. The earlier exclusion also uses AHIKM III.

### 4. Gluing algebras with disjoint active orthants

Status: proved/agent

Statement: Let A and B be elementary finite-dimensional k-algebras with
identified semisimple quotients kⁿ and matching ordered primitive
idempotents. For each sign vector ε, let e₊ and e₋ be the sums of
the positive and negative idempotents. Assume for every ε that
`e₊Ae₋=0` or `e₊Be₋=0`. For `Γ=A×_{kⁿ}B`, in projective
coordinates, `Σ(Γ)ε=Σ(A)ε` whenever `e₊Be₋=0`, and
`Σ(Γ)ε=Σ(B)ε` whenever `e₊Ae₋=0`. In particular, Γ has a
complete g-fan if and only if both A and B do.

Evidence:

- [Proof and connected nonconvex rank-three application](notes/2026-09-09-210722-gluing-and-half-fan-rotation.md#gluing-when-the-active-sign-regions-do-not-overlap).

Dependencies: AHIKM II arbitrary-rank sign decomposition and annihilator
quotient theorem, with locators in the proof note.

### 5. Complete elementary radical-square-zero rank-three fans

Status: proved/agent

Statement: An elementary finite-dimensional algebra A of rank three
with `(rad A)²=0` has a complete g-fan if and only if its Gabriel quiver
has at most one arrow in each ordered pair of distinct vertices; loops
are unrestricted and do not affect the fan. Over every field, these
complete fans comprise exactly 13 classes under coordinate permutations
and simultaneous sign reversal, and all are convex. For the loopless
representatives `A=kQ/J²`, inserting a missing arrow i→j changes only
the two orthant subfans with `εᵢ=+, εⱼ=−`; each resulting piece is
the corresponding coordinate, A₂, or A₃ fork piece determined by the
arrows from positive to negative vertices.

Evidence:

- [Proof and precise scope](notes/2026-09-09-210722-gluing-and-half-fan-rotation.md#arrow-insertion-as-a-simultaneous-change-of-two-orthants).
- [Exact finite classification and insertion checks](../../results/g-fan-rank-three-realization/gluing-rotation-probe.md).

Dependencies: AHIKM II sign decomposition; Aoki's signed separated-quiver
finiteness criterion; AHIKM III fork template and exact finite comparison.

### 6. Coordinate-parallel walls continue along lines

Status: proved/agent

Statement: In a complete g-fan over any field, if the span of a wall
contains a coordinate axis, every line parallel to that axis meeting the
relative interior of the wall is contained in the union of walls. In
rank three the two opposite coordinate links agree after projection and
contain every ray projected from a wall parallel to that axis.

Evidence: [Line argument and ten-ray obstruction](notes/2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md).

Dependencies: AHIKM I, Newton polytopes and complete g-fans.

### 7. Two active branches with independent triangular actions

Status: proved/agent

Statement: For m,n≥1 and any field, use the upper block triangular
algebra with diagonal R_m ×_k R_n, k, k, where R_d is scalar plus strictly
lower triangular d by d matrices, and with just the two natural column
modules from vertex 1. Its g-fan is complete, with mixed orthant (+,−,−)
given by the unit grid on (1,−a,−b) for 0≤a≤m, 0≤b≤n, decreasing
diagonals and exterior strips coned to the corresponding negative axes.
It is nonconvex for max(m,n)≥3.

Evidence: [Construction and calculation, §2](notes/2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md).

Dependencies: Two-term completion and corner restriction.

### 8. Decisions on nonconvex edge subdivisions

Status: verified-computationally (exact finite incidence) with proved/agent deductions

Statement: Among the 351 September nonconvex subdivisions passing the
basic tests, 115 are impossible over any field and 58 admit realizations
over every field. This counts operations and leaves 178 undecided by
these tests.

Evidence: [Certificate manifest](../../results/g-fan-rank-three-realization/coordinate-walls.md)
and [algebraic deductions](notes/2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md).

Dependencies: Claims 4 and 6, AHIKM II rank-two realization and AHIKM III
elementary seeds.

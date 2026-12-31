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

### 8. Multiplication tests on opposite mixed orthants

Status: proved/agent

Statement: In a complete rank-three g-fan suppose the ik and kj mixed
quadrants have extreme rays G=a e_i−e_k next to e_i and F=e_k−b e_j
next to −e_j, with a,b positive. Adjacency is in the full fan.

* If the ij mixed quadrant has only A=e_i−e_j off the axes, adjacency
  of G to −e_j implies a≤b, adjacency of F to e_i implies b≤a, and
  for a=b the two adjacencies are equivalent.
* Suppose instead its only mixed rays are A and e_i−2e_j, with a=b=2.
  If H=e_i−e_j−e_k and U=2e_i−2e_j−e_k are rays and H is adjacent to
  both −e_j and −e_k, then A is adjacent to F iff U is adjacent to −e_j.

Evidence: [One-ray proof, §1](notes/2026-12-31-200809-opposite-pairings-and-short-path-realizations.md)
and [two-ray proof](notes/2026-12-31-201555-two-ray-corner-pairing.md).

Dependencies: Two-term homotopy and corner restriction over arbitrary fields.

### 9. Gluing chains at matching extremes

Status: proved/agent

Statement: Let ik and kj carry arbitrary complete nonsingular rank-two
sign-coherent fans subdivided only in their (+,−) quadrants, with extreme
rays a e_i−e_k at e_i and e_k−a e_j at −e_j for a common a∈{1,2}.
Over every field there is an elementary rank-three realization with only
one additional noncoordinate ray A=e_i−e_j. For i alone positive, cone
the ik chain to −e_j, then subdivide the edge e_i,−e_j at A. Use the
opposite rule at j alone negative, leaving the single-chain and coordinate
pieces in the other orthants unchanged.

Evidence: [Construction and proof, §2](notes/2026-12-31-201555-two-orthant-paths-and-dual-number-gluing.md).

Dependencies: AHIKM II rank-two realization and sign decomposition.

### 10. Decisions on all September edge subdivisions

Status: verified-computationally (exact finite incidence) with proved/agent deductions

Statement: Of the 1,710 labelled subdivisions of nonprojective edges
of the 61 specified AHIKM III rank-three representatives, 296 are
realizable and 1,414 impossible. Among the 351 nonconvex operations
passing the positivity and wall-normal tests, 220 admit elementary
realizations over every field and 131 are impossible over any field.
The distinguished projective cone pair is preserved throughout.

Evidence: [Original list](../../results/g-fan-rank-three-realization/subdivision-probe.md),
[coordinate-wall decisions](../../results/g-fan-rank-three-realization/coordinate-walls.md),
[remaining certificates and construction proofs](../../results/g-fan-rank-three-realization/path-profiles.md).

Dependencies: Claims 4, 6, 7, 8 and 9, AHIKM I necessary conditions,
AHIKM II rank-two realization and AHIKM III convex representatives.

### 11. The complementary half and successive syzygies

Status: proved/agent

Statement: In arbitrary rank at least two, at a primitive e=e_i write
f=1−e, R=eAe, S=fAf, X=eAf, Y=fAe. Let L(A), D(A) denote the stalk
left and right silting mutation endomorphism algebras at i. The negative
i-half of L(A) is unchanged if X and both pairings are set to zero
before mutation. Its incoming module is Ω_S Y and the right action is
given by all lifts of the R-action to the projective cover. This rule
iterates over the same S. If Y is projective the negative half is the
cone from −e_i on Σ(S).

Evidence: [Projective-cover formula, §1](notes/2026-12-31-203233-complementary-half-and-double-mutation.md).

Dependencies: AHIKM I sign decomposition and annihilator quotient criterion.

### 12. Mutating back at the same vertex

Status: proved/agent

Statement: With Claim 11 notation put Y₀={y∈Y : yX=0}, X₀={x∈X : Yx=0}.
Restarting at the stalk complex of each new algebra gives labelled
isomorphisms L(D(A))≅A/(Y₀+XY₀) and D(L(A))≅A/(X₀+X₀Y). The first
quotient preserves the positive i-half, the second the negative i-half.
The image of L consists exactly of algebras with Y₀=0, and that of D
exactly of algebras with X₀=0.

Evidence: [Proof, §§2–3](notes/2026-12-31-203233-complementary-half-and-double-mutation.md).

Dependencies: Claim 11 and the sign quotient criterion.

### 13. Gluing halves with specified mutation algebras

Status: proved/agent

Statement: In the notation of Claims 11–12 let
C(A)=A/(Y₀+XY₀+X₀+X₀Y). There is a basic algebra G over the common
field with D(G)≅D(A), L(G)≅L(B) iff C(A)≅C(B), preserving labelled
idempotents. One may take the fiber product of L(D(A)) and D(L(B))
over that quotient. Every such G has the positive i-half of A and
negative i-half of B.

Evidence: [Gluing criterion](notes/2026-12-31-203328-gluing-by-a-common-quotient.md).

Dependencies: Claim 12.

### 14. Gluing along a coordinate section

Status: proved/agent

Statement: In arbitrary rank, if e_j Y X e_k=0 for distinct j,k≠i,
dropping Y preserves the positive i-half and dropping X preserves
the negative i-half. Two algebras satisfying this condition with the
same labelled S and isomorphic residue division rings at i admit
gluing of their respective positive and negative halves. Any two
elementary halves over the same field sharing an unsubdivided coordinate
section admit such gluing even when their corner rings differ.

Evidence: [Sign regions and triangular parts](notes/2026-12-31-203328-gluing-by-a-common-quotient.md).

Dependencies: Claim 4, sign decomposition and the annihilator quotient criterion.

### 15. Arbitrary complementary halves from a fixed fork fan

Status: proved/agent

Statement: In rank three let F⁺,F⁻ be the positive and negative i-halves
of the outgoing and incoming forks at i respectively. For any elementary
halves H⁺,H⁻ over the same field with unsubdivided common coordinate
plane, there is a connected elementary A with halves (H⁺,F⁻) and L(A)
with halves (F⁺,H⁻). Thus even completeness after mutation is not
determined by the complete marked fan and mutation vertex.

Evidence: [Construction, §1](notes/2026-12-31-203448-fork-mutations-and-failure-of-gluing.md).

Dependencies: Claims 5, 11 and 14.

### 16. Agreement of the coordinate section and projected links is insufficient

Status: proved/agent

Statement: Over every field there exist two opposite rank-three halves
obtained by left and right mutation respectively from algebras with
complete fans, with the same once-subdivided common coordinate plane
and identical projected links of the opposite coordinate stalks, whose
union cannot be a g-fan over any field.

Evidence: [Construction and exclusion, §2](notes/2026-12-31-203448-fork-mutations-and-failure-of-gluing.md).

Dependencies: Claims 8, 9 and 12 and the AHIKM half-fan correspondence.

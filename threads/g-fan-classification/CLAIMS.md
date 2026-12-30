# Durable claims: g-fan classification

Use the [campaign conventions](CAMPAIGN.md): basic finite-dimensional
algebras over an arbitrary field, right projectives, and
`g(T) = [T⁰] − [T⁻¹]` in the ordered projective basis. Fan equivalence
preserves the unordered pair of projective cones; in rank four its group
is `G = S₄ × {±1}`, with simultaneous sign reversal.

For ordered primitive idempotents `e`, write `l_ij` and `r_ij` for the
minimal left and right generator numbers of `e_iAe_j` over `e_iAe_i`
and `e_jAe_j`. Put `h_ij=0` if `e_iAe_j ⊆ rad² A`, and `h_ij=1`
otherwise; `d(A,e)` is the off-diagonal tuple `(l_ij,r_ij,h_ij)`.

### 1. Rank-four classification and corner determination

Status: proved/agent

Statement: Over every field, there are exactly 395 convex rank-four
g-fan classes under `G`: 307 connected and 88 decomposable. The same
integral fans occur over every field, and each has an explicit elementary
realizing algebra. The four labelled rank-three corner fans determine
the full fan in fixed projective coordinates. Every primitive g-vector
has coordinates of absolute value at most two, and this bound is sharp.

Evidence:

- [Shorter proof from finite silting certificates](notes/2026-09-06-125954-shorter-rank-four-proof.md).
- [Classification proof and audited scope](notes/2026-09-06-113456-classification-of-convex-rank-four-g-fans.md).
- [All representatives, realizing algebras, and certificates](../../results/g-fan-classification/rank-four-classification.md).

Dependencies: [2](#2-exhaustive-geometric-completion-from-corners), [4](#4-global-arrows-from-cyclic-corners), [5](#5-necessary-reduction-and-wall-conditions).

### 2. Exhaustive geometric completion from corners

Status: proved/agent

Statement: In dimensions three and four, for compatible complete convex
corner g-fans and a specified finite set of primitive full-support rays,
the finite construction in the evidence enumerates exactly all complete
convex flag unimodular sign-coherent fans with those corners and allowed
full-support rays, containing the projective cone pair and satisfying
nonnegative integral adjacent mutation relations of total at most two.
Algebraic realization is an additional condition.

Evidence:

- [Finite formulation and completeness proof](notes/2026-09-06-080954-corner-atlases-and-exact-completion.md).
- [Mutation-closure completeness](notes/2026-09-06-084732-rank-three-reductions-exclude-five-completions.md).
- [Maintained implementation](../../lib/g_fan_completion.py).

Dependencies: none.

### 3. Global data determine the labelled fan

Status: refuted

Statement: For convex rank-four algebras `(A,e)` and `(B,f)` over the
same field, `d(A,e)=d(B,f)` implies `Σ(A,e)=Σ(B,f)` in fixed
projective coordinates. The recorded refutation is over `GF(5)`;
it does not refute determination up to `G`.

Evidence:

- [Counterexample and exact scope](notes/2026-09-06-070438-diamond-labelled-determination.md).
- [Computational certificate and verifier manifest](../../results/g-fan-classification/diamond-determination.md).

Dependencies: none.

### 4. Global arrows from cyclic corners

Status: proved/agent

Statement: Let `A` be basic finite-dimensional of rank `n≥3`, with each
nonzero `e_iAe_j` cyclic as a module on at least one side. Then
`h_ij(A)=min_{k≠i,j} h_ij(e_{ijk}Ae_{ijk})`, where
`e_{ijk}=e_i+e_j+e_k`. Every g-convex algebra satisfies this cyclicity
hypothesis. Its directed graph with edges `i→j` for `h_ij=1` has at
most two incoming and two outgoing distinct neighbours at each vertex,
and `e_iAe_j≠0` implies a directed path from `i` to `j`. These statements
hold over an arbitrary field.

Evidence:

- [Minimum formula, degree bound, and reachability proof](notes/2026-09-06-082233-global-arrows-from-cyclic-corners.md).

Dependencies: none.

### 5. Necessary reduction and wall conditions

Status: proved/literature

Statement: For a convex g-fan of rank `n≥2` over any field, projecting
the star of a primitive ray to its integral quotient lattice gives the
g-fan of a convex algebra of rank `n−1`. Every wall has a nonzero normal
with nonnegative coordinates; equivalently, every row of the inverse
of a maximal-cone generator matrix has one coordinate sign. In rank
four, every ray reduction is therefore GL₃(ℤ)-equivalent to one of
the 61 published convex rank-three g-fans.

Evidence:

- [Exact source identities, locators, and lattice conventions](notes/2026-09-06-084732-rank-three-reductions-exclude-five-completions.md#the-necessary-reduction-and-wall-conditions).

- [General-rank source locators and quotient convention](notes/2026-09-06-113456-classification-of-convex-rank-four-g-fans.md#conventions-and-literature-premises).

Dependencies: none.

### 6. Field independence for string presentations

Status: proved/agent

Statement: Fix a string bound quiver `(Q,I)` with admissible monomial
relations. The full integral g-fan of `kQ/I` in the ordered projective
basis is independent of the field, without a representation-finiteness
hypothesis. Representation finiteness is also independent of the field.

Evidence:

- [Proof and exact string-theory sources](notes/2026-09-06-095734-field-independence-of-all-string-g-fans.md).

Dependencies: none.

### 7. Acyclic monomial rank-four classification

Status: proved/agent

Statement: Over every field, acyclic monomial algebras with four vertices
realize exactly 21 convex g-fan classes under `G`, of which 14 are
connected. Each class has a fixed bound-quiver presentation realizing it
over every field.

Evidence:

- [Exhaustiveness and field-transfer proof](notes/2026-09-06-091746-acyclic-monomial-rank-four-classification.md).
- [Representative presentations and computational certificates](../../results/g-fan-classification/rank-four-acyclic-monomial.md).

Dependencies: [1](#1-rank-four-classification-and-corner-determination), [4](#4-global-arrows-from-cyclic-corners), [6](#6-field-independence-for-string-presentations).

### 8. Gentle convexity and rank-four classification

Status: proved/agent

Statement: A gentle algebra over any field is g-convex if and only if
it is representation-finite. In rank four, convex gentle g-fans have
exactly 222 classes under `G`, of which 180 are connected. Each class
has a fixed bound-quiver presentation realizing it over every field.

Evidence:

- [Gentle criterion, exact sources, and exhaustiveness](notes/2026-09-06-095734-gentle-convexity-criterion-and-complete-family.md).
- [All representatives and computational certificates](../../results/g-fan-classification/rank-four-finite-gentle.md).

Dependencies: [6](#6-field-independence-for-string-presentations).

### 9. Finite realization test for a fixed string presentation

Status: proved/agent

Statement: Let `A=kQ/I` be a finite-dimensional string algebra and `F` a
finite complete simplicial integral fan containing the projective cone pair.
Put `B_A(v)=Σ_i max(v_i,0) dim_k(e_iA)`. Then `Σ(A)=F` if and only if
each ray `v≠−e_i` admits a string module `M_v` of dimension at most
`B_A(v)` with g-vector `v`, such that every maximal cone gives a τ-rigid
pair of the assigned modules and negative projectives. This is a finite
test using strings of length at most `max_v B_A(v)−1`.

Evidence:

- [Dimension bound and complete-coverage proof](notes/2026-09-06-102327-finite-string-realization-certificates.md).
- [QPA realization verifier](../../lib/g_fan_realization_qpa.py).
- [Exact finder and pruning proof](notes/2026-09-06-110134-quadratic-string-classification-and-realized-frontier.md#exact-string-search-and-prefix-pruning).

Dependencies: [6](#6-field-independence-for-string-presentations).

### 10. Representation-finite quadratic string classification

Status: proved/agent

Statement: Over every field, representation-finite quadratic string
algebras of rank four realize exactly 333 convex g-fan classes under `G`,
of which 268 are connected. Every class has a fixed string presentation
realizing it over every field.

Evidence:

- [Exhaustiveness and field-transfer proof](notes/2026-09-06-110134-quadratic-string-classification-and-realized-frontier.md).
- [Presentations and certificate manifest](../../results/g-fan-classification/rank-four-finite-quadratic-string.md).

Dependencies: [6](#6-field-independence-for-string-presentations).

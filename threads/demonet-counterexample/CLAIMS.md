# Durable claims: Demonet counterexample constructions

### 1. Rank-three test fibres need a common irrational missing direction

Status: proved/agent; not independently audited or owner-checked.

Statement: In an irreducible family of split basic labelled laws with fixed radical block dimensions, every real cone at any geometric fibre is contained in a cone at the geometric generic fibre. If the generic fibre has rank three and is E-finite but brick-infinite, all fibres miss a common irrational ray. No finite list of fibres with rational-polyhedrally decomposable real missing sets (unions of relatively open rational polyhedral cones away from zero) can then cover the lattice collectively.

In characteristic zero, each semistable dimension vector at a fixed rational generic weight persists on every special fibre. Near a missing generic direction, unbounded pairwise nonproportional primitive facet normals must therefore be semistable dimension vectors simultaneously on every test fibre at the same nearby weights. On a rational slice a convex open region with generic rational coverage lies in one chamber if the common special-fibre monoids of semistable dimensions at its rational weights annihilate the slice. [Specialization and the common normal test](notes/2026-12-07-010434-specialization-of-semistable-dimensions-excludes-common-holes.md).

For a primitive stable generic vector d each special fibre contains a stable brick of that vector. Along a trait, the stability cone of a single such brick has a finite coherent subdivision by stability cones of actual special reductions, described by determinant valuations. An unobstructed brick with a self-extension on a characteristic-zero special fibre forces generic E-infinitude. More generally a generic counterexample requires test-fibre stable bricks retaining linearly growing total second Betti and Bass numbers. [Simultaneous stable reductions](notes/2026-12-07-013612-determinant-valuations-and-stable-specializations-of-one-brick.md) and [Relative deformations and homological specialization](notes/2026-12-07-013612-unobstructed-bricks-persist-and-stable-specializations-retain-large-second-betti-numbers.md).

Evidence: [Moving spokes and real specialization](notes/2026-11-22-125315-moving-spokes-and-a-common-real-hole.md).

Dependencies: brick-semibrick-bicompact:1 and the [deformation of presilting tuples](../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md).

### 2. Uniform size bound for stable modules at a covered weight

Status: proved/agent; not independently audited or owner-checked.

Statement: For a basic algebra of dimension D over an algebraically closed field, a covered integral weight with positive and negative multiplicity sums b₊,b₋ has no stable module of dimension exceeding D+D²b₊b₋. On an irreducible curve of labelled laws, unbounded stable dimensions on distinct fibres for bounded integral stabilizing weights force a missing generic weight. In particular this holds for simple modules of projective universal localizations whose signed classes stay bounded.

More precisely, for the simple objects S_i and the basic Cartan multiplicities c_ij of the semistable category at a covered weight, the weighted sum Σ c_ij dim(S_i) dim(S_j) satisfies the same bound. In particular every stable dimension is at most its square root. [The full weighted Cartan estimate](../brick-semibrick-bicompact/notes/2026-12-07-013612-the-weighted-cartan-size-of-a-semistable-reduction.md).

Evidence: [Covered weights and resonance](notes/2026-11-22-125418-covered-weights-bound-stable-sizes-in-resonant-fibres.md).

Dependencies: Yurikusa's semistable-perpendicular theorem; brick-semibrick-bicompact:24 for closedness of the missing-weight locus.

### 3. Cutting a monomial zero relation with a pendant path

Status: proved/agent; not independently audited or owner-checked.

Statement: Let a pendant path of length r in a finite-dimensional monomial quiver algebra over an algebraically closed field have only exterior incidences a:x→v and b:v→y at its root, with ba=0. Bricks meeting the exterior are covered by r+2 monomial cut quivers, each preserving brickness, distinguishing isoclasses within the cut and folding dimension vectors linearly. If the exterior is a forest, brick-infinitude implies infinitely many bricks of one dimension vector. This proves Demonet for quadratic monomial quivers consisting of a simple cycle of length at least two with at most one pendant path at each cycle vertex.

Evidence: [Pendant-path cuts and a non-biserial minimal example](notes/2026-11-22-134006-cutting-a-pendant-path-at-a-monomial-zero-relation.md).

Dependencies: brick-semibrick-bicompact:29 for the strongly simply connected case; the brick-discreteness criterion for E-finiteness.

### 4. Path images and kernels force quadratic local radicals

Status: proved/agent; not independently audited or owner-checked.

Statement: Let A be an E-finite finite-dimensional monomial algebra over an algebraically closed field and mark every path image and kernel in each vertex space of a brick M. For any K, if the total dimension of the basic configurations (one copy of each local indecomposable type per vertex) is at most K, then all sufficiently large M satisfy Σᵥ dim rad End(configuration at v) ≥ c(A,K)(dim M)² with c(A,K)>0. For jointly coordinate configurations two strictly nested masks at one vertex must each occur with multiplicity proportional to dim M. For any fixed locally Hom-orthogonal list of scalar-endomorphism types, finiteness versus a fixed-vector brick family is decided by positivity of a hereditary Euler form on the saturated rational cone of admissible multiplicities.

Evidence: [Local profiles and the quadratic obstruction](notes/2026-11-22-140018-path-images-kernels-and-local-radicals-of-monomial-bricks.md).

Dependencies: brick-semibrick-bicompact:22; the tensor-blowup and canonical-decomposition inputs in the evidence.

### 5. Path supports of ideals suffice for brick quotients

Status: proved/agent (using the agent tree-lifting theorem); not independently audited or owner-checked.

Statement: For any ideal J in an E-finite monomial algebra A over an algebraically closed field, let H be the ideal generated by all nonzero-basis paths appearing in elements of J. The inflated bricks of A/J and A/H coincide. In particular a monomial counterexample minimized among monomial quotients is minimal brick-infinite among all quotients and has only finitely many unfaithful bricks. A brick with nonmonomial annihilator in any finite-dimensional monomial algebra certifies infinitely many bricks in its own dimension vector.

Evidence: [Annihilators and path supports](notes/2026-11-22-140018-path-images-kernels-and-local-radicals-of-monomial-bricks.md#arbitrary-quotients-do-not-evade-monomial-minimality-under-e-finiteness).

Dependencies: brick-semibrick-bicompact:58 (lifting indecomposable open orbits).

### 6. Missing-weight height and small witnesses on special fibres

Status: proved/agent, pending independent audit and owner check.

Statement: Over an algebraically closed field let h be the minimum maximum coordinate of a missing integral weight for a split basic E-infinite algebra of dimension D and rank n. If L is the minimum maximum summand length in an equal-class pair with one-way zero Hom, then L ≤ Dnh and h ≤ nL^(n−1). In a one-parameter polynomial family of fixed labelled block dimensions with E-finite geometric generic fibre, at most O(L^((n−1)(n+2))) geometric parameters admit such a pair with summand lengths at most L.

Evidence: [Witness sizes, Frobenius periods and limiting weights](notes/2026-11-26-211514-missing-weight-height-and-frobenius-period-witnesses.md).

Dependencies: brick-semibrick-bicompact:9 and 24 and the minimum-image construction.

### 7. Hereditary fans with one common irrational hole and their realization on a slice

Status: proved/agent, pending independent audit and owner check.

Statement: Five split hereditary algebras on five fixed labels collectively cover every integral projective weight. The intersection of their real missing sets is the ray generated by (1,φ,φ,−φ²,−φ³), with φ=(1+√5)/2. Four hereditary species over any finite field give the analogous ray (√2,1,−1−√2,−2−√2). The five split tests occur on a common positive rational slice of flat eight-label families. With ordered columns the generic algebra is brick-finite. With incomparable columns the generic algebra has an integral hole of minimum support four. In both cases the generic fibre covers the entire slice.

Evidence: [Hereditary tests and the ratio inequalities](notes/2026-12-07-001002-common-irrational-holes-in-labelled-hereditary-fans.md) and [Flat families and the generic fibres](notes/2026-12-07-001002-five-prescribed-fans-on-a-balanced-slice-of-flat-algebra-families.md).

Dependencies: Claim 1 for specialization of cones, the Euclidean hereditary classification, and the strongly simply connected finite-type criterion.

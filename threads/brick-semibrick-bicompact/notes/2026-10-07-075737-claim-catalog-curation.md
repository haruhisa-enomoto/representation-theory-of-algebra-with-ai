# Claim catalog curation for the brick Brauer--Thrall network thread

Date: 2026-10-07T07:57:37+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk; no new mathematical evidence

The owner asked to refactor this thread and
[brick-conjectures](../../brick-conjectures/LEDGER.md), whose boundary had
become unclear. This note records the catalog curation. No statement is
upgraded or weakened in status; no owner direction changes.

## Decisions

- This thread is now the single home of the proof work on the brick
  Brauer--Thrall implication network: second brick BT, Enomoto,
  Demonet, ordinary rigid-brick finiteness, finite-size semibrick
  uniqueness, the Angeleri Hügel--Sentieri all-wide question, Asai and the
  generic-brick conjecture. The 18 network claims kept in brick-conjectures
  (finite-size, rigid-brick, generic-brick and stable-family results) moved
  here. Literature anchors and other brick questions stay in brick-conjectures.
- 41 former entries were removed as route checkpoints,
  proof-internal steps, or closed construction routes: the weighted-line
  route (20, 21, 23--31, closed by the piecewise-hereditary theorem), rank-two
  local-minimum steps (35, 43, 45), the stable-corner chain (48--53, 55),
  subsumed two-point examples (56, 57, 61), the `A_n` stability ladder
  (76, 77, 79, 80; Asai for every `A_n` follows from geometric
  irreducibility), the Weyl and Sklyanin/cubic/elliptic construction
  internals (103, 108--114, 116, 117, 131) and route counterexamples
  (121, 124). Former 68 is merged into former 67.
- Former 18 and 19 now state only their heart theorems; their module
  consequences are contained in the piecewise-hereditary theorem.
- All remaining entries were compacted: proof sketches, witnesses and
  verification narratives were moved out of statements. Every former entry
  is preserved verbatim below, and its evidence notes are unchanged.
- The catalog is grouped by subject; numbers follow reading order.

## Former bicompact claims

| Former claim | Current location |
|---|---|
| 1 | [1. The claimed proof of Enomoto's conjecture was withdrawn and its cover-transfer step remains open](../CLAIMS.md#1-the-claimed-proof-of-enomotos-conjecture-was-withdrawn-and-its-cover-transfer-step-remains-open) |
| 2 | [74. Asai's conjecture is a finite-simple two-sided HRS-heart length problem](../CLAIMS.md#74-asais-conjecture-is-a-finite-simple-two-sided-hrs-heart-length-problem) |
| 3 | [75. Bicompactness propagates to widely generated lower covers](../CLAIMS.md#75-bicompactness-propagates-to-widely-generated-lower-covers) |
| 4 | [76. Asai's conjecture is a canonical-semibrick-pair thick-generation problem](../CLAIMS.md#76-asais-conjecture-is-a-canonical-semibrick-pair-thick-generation-problem) |
| 5 | [116. Asai's conjecture holds for all finite-dimensional gentle algebras](../CLAIMS.md#116-asais-conjecture-holds-for-all-finite-dimensional-gentle-algebras) |
| 6 | [2. Fixed-dimension brick families yield infinite semibricks, covering biserial, generalized-standard-component, and strongly simply connected algebras](../CLAIMS.md#2-fixed-dimension-brick-families-yield-infinite-semibricks-covering-biserial-generalized-standard-component-and-strongly-simply-connected-algebras) |
| 7 | [4. A minimal Enomoto counterexample lies in the faithful irrational-accumulation regime](../CLAIMS.md#4-a-minimal-enomoto-counterexample-lies-in-the-faithful-irrational-accumulation-regime) |
| 8 | [77. A bicompact counterexample is exactly obstructed by two bounded Reiten--Ringel towers](../CLAIMS.md#77-a-bicompact-counterexample-is-exactly-obstructed-by-two-bounded-reiten--ringel-towers) |
| 9 | [78. A bicompact counterexample is exactly obstructed by a finitely generated phantom socle](../CLAIMS.md#78-a-bicompact-counterexample-is-exactly-obstructed-by-a-finitely-generated-phantom-socle) |
| 10 | [80. Minimal numerical overlap is generically two-way Hom-orthogonal across components](../CLAIMS.md#80-minimal-numerical-overlap-is-generically-two-way-hom-orthogonal-across-components) |
| 11 | [81. Bicompact relative simples are bounded, with an infinite-semibrick or finite-alphabet dichotomy](../CLAIMS.md#81-bicompact-relative-simples-are-bounded-with-an-infinite-semibrick-or-finite-alphabet-dichotomy) |
| 12 | [82. Functorial finiteness is the absence of dependency cycles and infinite rays](../CLAIMS.md#82-functorial-finiteness-is-the-absence-of-dependency-cycles-and-infinite-rays) |
| 13 | [83. An alternating counterexample cycle must be genuinely branched](../CLAIMS.md#83-an-alternating-counterexample-cycle-must-be-genuinely-branched) |
| 14 | [117. Asai's conjecture holds for radical-square-zero algebras](../CLAIMS.md#117-asais-conjecture-holds-for-radical-square-zero-algebras) |
| 15 | [118. Asai's conjecture holds for forms of geometrically irreducible algebras](../CLAIMS.md#118-asais-conjecture-holds-for-forms-of-geometrically-irreducible-algebras) |
| 16 | [87. Tau-tilting reduction preserves bicompact counterexamples](../CLAIMS.md#87-tau-tilting-reduction-preserves-bicompact-counterexamples) |
| 17 | [92. Hereditary weak generators yield compact torsion dead ends](../CLAIMS.md#92-hereditary-weak-generators-yield-compact-torsion-dead-ends) |
| 18 | [119. Finite-simple bounded hearts are length in domestic and tubular weighted-projective-line type](../CLAIMS.md#119-finite-simple-bounded-hearts-are-length-in-domestic-and-tubular-weighted-projective-line-type) |
| 19 | [120. Hearts with a finite two-sided simple boundary over hereditary algebras are length](../CLAIMS.md#120-hearts-with-a-finite-two-sided-simple-boundary-over-hereditary-algebras-are-length) |
| 20 | removed: route step toward former 54; the weighted-line survivor is excluded by current 122; content in [2026-08-10-225603-cyclic-quiverlike-core.md](2026-08-10-225603-cyclic-quiverlike-core.md) |
| 21 | removed: numerical-disjointness step subsumed by current 121; content in [2026-08-10-231618-bicompact-weighted-line-numerical-disjointness.md](2026-08-10-231618-bicompact-weighted-line-numerical-disjointness.md) |
| 22 | [121. Direct bicompact HRS tilts of a weighted projective line are length](../CLAIMS.md#121-direct-bicompact-hrs-tilts-of-a-weighted-projective-line-are-length) |
| 23 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-10-235316-three-shift-obstruction.md](2026-08-10-235316-three-shift-obstruction.md) |
| 24 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-10-235825-ext-projective-free-reduction.md](2026-08-10-235825-ext-projective-free-reduction.md) |
| 25 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-11-002756-extreme-homology-cores.md](2026-08-11-002756-extreme-homology-cores.md) |
| 26 | removed: normal form used only inside the weighted-line route closed by current 122; content in [2026-08-11-002756-extreme-homology-cores.md](2026-08-11-002756-extreme-homology-cores.md) |
| 27 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-11-003437-extreme-positive-rank-coupling.md](2026-08-11-003437-extreme-positive-rank-coupling.md) |
| 28 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-11-004413-outer-controller-ext-cycles.md](2026-08-11-004413-outer-controller-ext-cycles.md) |
| 29 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-11-010456-outer-controller-cycles-are-vector-bundle.md](2026-08-11-010456-outer-controller-cycles-are-vector-bundle.md); [2026-08-11-005101-outer-cycle-type-localization.md](2026-08-11-005101-outer-cycle-type-localization.md); [2026-08-11-005736-torsion-controllers-equal-heart-endpoints.md](2026-08-11-005736-torsion-controllers-equal-heart-endpoints.md) |
| 30 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-11-010821-controller-cycles-enter-extreme-cores.md](2026-08-11-010821-controller-cycles-enter-extreme-cores.md) |
| 31 | removed: route step toward former 54; survivor excluded by current 122; content in [2026-08-11-011244-cycle-closure-projection-dichotomy.md](2026-08-11-011244-cycle-closure-projection-dichotomy.md) |
| 32 | [31. A minimal Enomoto counterexample has quadratically large tau-rigid centralizers](../CLAIMS.md#31-a-minimal-enomoto-counterexample-has-quadratically-large-tau-rigid-centralizers) |
| 33 | [32. The DIJ quotient is integrally dual to its g-vector](../CLAIMS.md#32-the-dij-quotient-is-integrally-dual-to-its-g-vector) |
| 34 | [10. Yoneda injectivity makes morphism pencils into infinite semibricks](../CLAIMS.md#10-yoneda-injectivity-makes-morphism-pencils-into-infinite-semibricks) |
| 35 | removed: refinement of former 32; the size bound is retained in current 31; content in [2026-08-11-024604-determinantal-minimum-rank-contraction.md](2026-08-11-024604-determinantal-minimum-rank-contraction.md) |
| 36 | [33. Faithful tau-rigid rays have canonical primitive facet normals](../CLAIMS.md#33-faithful-tau-rigid-rays-have-canonical-primitive-facet-normals) |
| 37 | [9. Multiple extensions of a semibrick pair produce an infinite semibrick](../CLAIMS.md#9-multiple-extensions-of-a-semibrick-pair-produce-an-infinite-semibrick) |
| 38 | [24. Canonical boundary pencils constrain every torsion class](../CLAIMS.md#24-canonical-boundary-pencils-constrain-every-torsion-class) |
| 39 | [11. Rank-two Cartan cancellation forces two dense cross-Hom contractions](../CLAIMS.md#11-rank-two-cartan-cancellation-forces-two-dense-cross-hom-contractions) |
| 40 | [25. Canonical boundary pencils bound both self-extension kernels](../CLAIMS.md#25-canonical-boundary-pencils-bound-both-self-extension-kernels) |
| 41 | [26. Nilpotent boundary squares with nonsimple image force infinite semibricks](../CLAIMS.md#26-nilpotent-boundary-squares-with-nonsimple-image-force-infinite-semibricks) |
| 42 | [27. Monic boundary targets are uniserial](../CLAIMS.md#27-monic-boundary-targets-are-uniserial) |
| 43 | removed: rank-two local-minimum route checkpoint; content in [2026-08-11-050732-local-minimum-boundary-pencil.md](2026-08-11-050732-local-minimum-boundary-pencil.md) |
| 44 | [12. Constant-rank image pencils force fixed-dimension brick families](../CLAIMS.md#12-constant-rank-image-pencils-force-fixed-dimension-brick-families) |
| 45 | removed: rank-two local-minimum route checkpoint; content in [2026-08-11-053927-rank-jump-descends-to-bricks.md](2026-08-11-053927-rank-jump-descends-to-bricks.md) |
| 46 | [84. Every nonlength dependency graph has a finite second-order witness](../CLAIMS.md#84-every-nonlength-dependency-graph-has-a-finite-second-order-witness) |
| 47 | [85. Infinite relative simples concentrate in a fixed self-extending boundary family](../CLAIMS.md#85-infinite-relative-simples-concentrate-in-a-fixed-self-extending-boundary-family) |
| 48 | removed: stable-corner route checkpoint after current 84; content in [2026-08-11-082011-aligned-branch-forces-extension-pencil.md](2026-08-11-082011-aligned-branch-forces-extension-pencil.md) |
| 49 | removed: stable-corner route checkpoint after current 84; content in [2026-08-11-085543-corner-exact-sequence.md](2026-08-11-085543-corner-exact-sequence.md) |
| 50 | removed: stable-corner route checkpoint after current 84; content in [2026-08-11-092519-brick-mediated-corner-factorization.md](2026-08-11-092519-brick-mediated-corner-factorization.md) |
| 51 | removed: stable-corner route checkpoint after current 84; content in [2026-08-11-093410-rank-floor-local-radical.md](2026-08-11-093410-rank-floor-local-radical.md) |
| 52 | removed: stable-corner route checkpoint after current 84; content in [2026-08-11-094002-radical-annihilation-square-zero.md](2026-08-11-094002-radical-annihilation-square-zero.md) |
| 53 | removed: stable-corner route checkpoint after current 84; content in [2026-08-11-094514-square-zero-mediator-head-socle.md](2026-08-11-094514-square-zero-mediator-head-socle.md) |
| 54 | [122. Asai's conjecture holds for piecewise-hereditary algebras](../CLAIMS.md#122-asais-conjecture-holds-for-piecewise-hereditary-algebras) |
| 55 | removed: stable-corner route residue; summarized in the ledger; content in [2026-08-11-110425-off-diagonal-mediator-and-massey-residue.md](2026-08-11-110425-off-diagonal-mediator-and-massey-residue.md) |
| 56 | removed: ad hoc boundary computation explained by current 93; content in [2026-08-11-111818-dual-number-affine-boundary.md](2026-08-11-111818-dual-number-affine-boundary.md) |
| 57 | removed: subsumed by current 19; content in [2026-08-11-112608-enomoto-two-point-monomial-radical-cube-zero.md](2026-08-11-112608-enomoto-two-point-monomial-radical-cube-zero.md) |
| 58 | [21. Enomoto's conjecture holds for Wang's `Q_1` and monomial `Q_2` classes](../CLAIMS.md#21-enomotos-conjecture-holds-for-wangs-q_1-and-monomial-q_2-classes) |
| 59 | [22. Enomoto's conjecture holds for Wang's radical-fifth-power two-point class](../CLAIMS.md#22-enomotos-conjecture-holds-for-wangs-radical-fifth-power-two-point-class) |
| 60 | [23. Enomoto's conjecture holds for minimal-wild and loopless two-point algebras](../CLAIMS.md#23-enomotos-conjecture-holds-for-minimal-wild-and-loopless-two-point-algebras) |
| 61 | removed: explicit family; the class is covered by the mechanism in current 13; content in [2026-08-11-115354-omega4-affine-semibrick.md](2026-08-11-115354-omega4-affine-semibrick.md) |
| 62 | [13. A quotient Grassmannian of a projective brick forces an infinite semibrick](../CLAIMS.md#13-a-quotient-grassmannian-of-a-projective-brick-forces-an-infinite-semibrick) |
| 63 | [18. Enomoto's conjecture holds for radical-square-zero algebras](../CLAIMS.md#18-enomotos-conjecture-holds-for-radical-square-zero-algebras) |
| 64 | [7. Central-radical reduction preserves both conjectures](../CLAIMS.md#7-central-radical-reduction-preserves-both-conjectures) |
| 65 | [8. Projective-injective and self-injective socle reductions](../CLAIMS.md#8-projective-injective-and-self-injective-socle-reductions) |
| 66 | [19. Enomoto's conjecture holds for all two-point radical-cube-zero algebras](../CLAIMS.md#19-enomotos-conjecture-holds-for-all-two-point-radical-cube-zero-algebras) |
| 67 | [20. Radical-cube-zero brick-infinitude concentrates in a three-block top--socle sign quotient](../CLAIMS.md#20-radical-cube-zero-brick-infinitude-concentrates-in-a-three-block-top--socle-sign-quotient) |
| 68 | [20. Radical-cube-zero brick-infinitude concentrates in a three-block top--socle sign quotient](../CLAIMS.md#20-radical-cube-zero-brick-infinitude-concentrates-in-a-three-block-top--socle-sign-quotient) (merged) |
| 69 | [14. A one-dimensional cyclic frame turns quotient Grassmannians into semibricks](../CLAIMS.md#14-a-one-dimensional-cyclic-frame-turns-quotient-grassmannians-into-semibricks) |
| 70 | [3. Enomoto's conjecture holds when Krull--Gabriel dimension is defined](../CLAIMS.md#3-enomotos-conjecture-holds-when-krull--gabriel-dimension-is-defined) |
| 71 | [123. Asai's conjecture holds for every tame algebra](../CLAIMS.md#123-asais-conjecture-holds-for-every-tame-algebra) |
| 72 | [86. A bicompact pair has a finite-point-free definable core](../CLAIMS.md#86-a-bicompact-pair-has-a-finite-point-free-definable-core) |
| 73 | [15. Excess thin cycle rank produces an infinite semibrick](../CLAIMS.md#15-excess-thin-cycle-rank-produces-an-infinite-semibrick) |
| 74 | [93. Weakly separated bicompact pairs have finite stable walls](../CLAIMS.md#93-weakly-separated-bicompact-pairs-have-finite-stable-walls) |
| 75 | [94. The wall perturbation criterion forces semistable overlap on every weak wall](../CLAIMS.md#94-the-wall-perturbation-criterion-forces-semistable-overlap-on-every-weak-wall) |
| 76 | removed: Asai for Omega_1=A_4 is closed by current 118; content in [2026-08-13-092726-omega1-missing-ray-wall-is-infinite.md](2026-08-13-092726-omega1-missing-ray-wall-is-infinite.md) |
| 77 | removed: Asai for every A_n is closed by current 118; content in [2026-08-13-094020-omega1-slope-separation-resolves-asai.md](2026-08-13-094020-omega1-slope-separation-resolves-asai.md); [2026-08-13-093717-omega1-marked-jordan-model.md](2026-08-13-093717-omega1-marked-jordan-model.md) |
| 78 | [95. Entangled torsion pairs exist over `A_5` but the first candidate is not bicompact](../CLAIMS.md#95-entangled-torsion-pairs-exist-over-a_5-but-the-first-candidate-is-not-bicompact) |
| 79 | removed: A_5 stability ladder no longer needed: current 118; content in [2026-08-13-101250-46-stables-classified-slope-32-wall-infinite.md](2026-08-13-101250-46-stables-classified-slope-32-wall-infinite.md) |
| 80 | removed: A_5 stability ladder no longer needed: current 118; content in [2026-08-13-103211-no-69-isolated-stable-and-the-odd-ladder.md](2026-08-13-103211-no-69-isolated-stable-and-the-odd-ladder.md) |
| 81 | [88. Algebraic scalar extension preserves bicompact pairs and reflects functorial finiteness](../CLAIMS.md#88-algebraic-scalar-extension-preserves-bicompact-pairs-and-reflects-functorial-finiteness) |
| 82 | [89. Quotient detection and boundary-annihilator reduction for Asai](../CLAIMS.md#89-quotient-detection-and-boundary-annihilator-reduction-for-asai) |
| 83 | [6. Non-open geometric constituents extend semibricks over finite fields](../CLAIMS.md#6-non-open-geometric-constituents-extend-semibricks-over-finite-fields) |
| 84 | [34. Faithful bricks have inverse translates with uniformly nilpotent endomorphism radical](../CLAIMS.md#34-faithful-bricks-have-inverse-translates-with-uniformly-nilpotent-endomorphism-radical) |
| 85 | [35. E-finiteness forces a uniform quadratic Euler gap](../CLAIMS.md#35-e-finiteness-forces-a-uniform-quadratic-euler-gap) |
| 86 | [36. A finite quotient cone attains the minimum normalized Euler value](../CLAIMS.md#36-a-finite-quotient-cone-attains-the-minimum-normalized-euler-value) |
| 87 | [37. Minimal brick-infinitude does not force a nonpositive Euler minimum](../CLAIMS.md#37-minimal-brick-infinitude-does-not-force-a-nonpositive-euler-minimum) |
| 88 | [38. Faithful open bricks can have inverse translates with quadratic radical](../CLAIMS.md#38-faithful-open-bricks-can-have-inverse-translates-with-quadratic-radical) |
| 89 | [39. Faithful singular minimum-rank contractions occur over brick-finite algebras](../CLAIMS.md#39-faithful-singular-minimum-rank-contractions-occur-over-brick-finite-algebras) |
| 90 | [69. Canonical wide approximations are monic or epic](../CLAIMS.md#69-canonical-wide-approximations-are-monic-or-epic) |
| 91 | [68. The all-wide approximation property passes to quotients, corners and wide module categories](../CLAIMS.md#68-the-all-wide-approximation-property-passes-to-quotients-corners-and-wide-module-categories) |
| 92 | [98. Finite wide categories preserve bicompactness across covers](../CLAIMS.md#98-finite-wide-categories-preserve-bicompactness-across-covers) |
| 93 | [99. Finite canonical wide categories force a mixed extension cycle in a bicompact counterexample](../CLAIMS.md#99-finite-canonical-wide-categories-force-a-mixed-extension-cycle-in-a-bicompact-counterexample) |
| 94 | [73. The all-wide-ff property can fail under a faithful classical cotilting equivalence](../CLAIMS.md#73-the-all-wide-ff-property-can-fail-under-a-faithful-classical-cotilting-equivalence) |
| 95 | [79. The finite-length part of a bicompact heart yields an ordinary derived-spanning wide subcategory](../CLAIMS.md#79-the-finite-length-part-of-a-bicompact-heart-yields-an-ordinary-derived-spanning-wide-subcategory) |
| 96 | [67. All-wide functorial finiteness is equivalent to left or right finiteness of every semibrick](../CLAIMS.md#67-all-wide-functorial-finiteness-is-equivalent-to-left-or-right-finiteness-of-every-semibrick) |
| 97 | [91. Coinciding compactness and cocompactness permit an infinite semidistributive lattice](../CLAIMS.md#91-coinciding-compactness-and-cocompactness-permit-an-infinite-semidistributive-lattice) |
| 98 | [90. Bounded generators give finite bicompact detection and fixed-algebra specialization](../CLAIMS.md#90-bounded-generators-give-finite-bicompact-detection-and-fixed-algebra-specialization) |
| 99 | [97. Canonical and finite wide categories have open loci, and their simples have open orbits](../CLAIMS.md#97-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits) |
| 100 | [105. An open brick can have a non-functorially-finite homogeneous wide category](../CLAIMS.md#105-an-open-brick-can-have-a-non-functorially-finite-homogeneous-wide-category) |
| 101 | [100. One self-extension direction at an open brick gives finite extension type](../CLAIMS.md#100-one-self-extension-direction-at-an-open-brick-gives-finite-extension-type) |
| 102 | [101. Uniserial subsets of canonical heart simples have finite extension type](../CLAIMS.md#101-uniserial-subsets-of-canonical-heart-simples-have-finite-extension-type) |
| 103 | removed: closed Weyl-localization construction route; content in [2026-09-08-122150-weyl-injectivity-class-has-no-finite-cogenerator.md](2026-09-08-122150-weyl-injectivity-class-has-no-finite-cogenerator.md); [2026-09-09-023312-finite-strengthenings-of-weyl-injectivity.md](2026-09-09-023312-finite-strengthenings-of-weyl-injectivity.md) |
| 104 | [102. Rigid contraction need not preserve the failure of a finite generator](../CLAIMS.md#102-rigid-contraction-need-not-preserve-the-failure-of-a-finite-generator) |
| 105 | [103. Ambient second extensions can be arbitrarily larger than those of a bicompact heart](../CLAIMS.md#103-ambient-second-extensions-can-be-arbitrarily-larger-than-those-of-a-bicompact-heart) |
| 106 | [104. Two-simple bicompact hearts admit a conditional dimension descent](../CLAIMS.md#104-two-simple-bicompact-hearts-admit-a-conditional-dimension-descent) |
| 107 | [106. A one-simple open wide category can fail both approximation properties](../CLAIMS.md#106-a-one-simple-open-wide-category-can-fail-both-approximation-properties) |
| 108 | removed: Sklyanin-encoding route internal; family closed by current 111; content in [2026-09-08-150117-linear-arrow-fibres-and-open-canonical-labels.md](2026-09-08-150117-linear-arrow-fibres-and-open-canonical-labels.md) |
| 109 | removed: Sklyanin-encoding route internal; family closed by current 111; content in [2026-09-08-150857-point-summand-lifts-are-intervals-and-never-open.md](2026-09-08-150857-point-summand-lifts-are-intervals-and-never-open.md); [2026-09-08-151845-homogeneous-point-thickenings-cannot-create-brick-lifts.md](2026-09-08-151845-homogeneous-point-thickenings-cannot-create-brick-lifts.md) |
| 110 | removed: Sklyanin-encoding route internal; family closed by current 111; content in [2026-09-08-153527-mixed-point-extensions-have-a-compatible-nilpotent-parameter.md](2026-09-08-153527-mixed-point-extensions-have-a-compatible-nilpotent-parameter.md); [2026-09-08-155158-point-filtered-lifts-cannot-be-bicompact-labels.md](2026-09-08-155158-point-filtered-lifts-cannot-be-bicompact-labels.md) |
| 111 | removed: Sklyanin-encoding route internal; family closed by current 111; content in [2026-09-08-170248-open-bricks-with-simple-top-in-the-sklyanin-encoding.md](2026-09-08-170248-open-bricks-with-simple-top-in-the-sklyanin-encoding.md) |
| 112 | removed: Sklyanin-encoding route internal; family closed by current 111; content in [2026-09-08-201329-graded-sklyanin-tails-force-a-persistent-upper-label.md](2026-09-08-201329-graded-sklyanin-tails-force-a-persistent-upper-label.md); [2026-09-08-210208-open-free-tail-lifts-and-the-persistent-upper-boundary.md](2026-09-08-210208-open-free-tail-lifts-and-the-persistent-upper-boundary.md) |
| 113 | removed: Sklyanin-encoding route internal; family closed by current 111; content in [2026-09-08-210208-open-free-tail-lifts-and-the-persistent-upper-boundary.md](2026-09-08-210208-open-free-tail-lifts-and-the-persistent-upper-boundary.md) |
| 114 | removed: proof input to current 111; content in [2026-09-08-211744-upper-sklyanin-labels-force-nilpotent-graded-endomorphisms.md](2026-09-08-211744-upper-sklyanin-labels-force-nilpotent-graded-endomorphisms.md); [2026-09-08-212635-nilpotence-forces-the-middle-simple-to-be-torsion.md](2026-09-08-212635-nilpotence-forces-the-middle-simple-to-be-torsion.md); [2026-09-23-021543-graded-prolongation-in-arbitrary-relation-degree.md](2026-09-23-021543-graded-prolongation-in-arbitrary-relation-degree.md); [2026-09-23-023558-a-generic-cubic-sklyanin-augmentation-input.md](2026-09-23-023558-a-generic-cubic-sklyanin-augmentation-input.md) |
| 115 | [111. Canonical augmentation models are finite with matrix bounds](../CLAIMS.md#111-canonical-augmentation-models-are-finite-with-matrix-bounds) |
| 116 | removed: label exclusion subsumed by current 111; content in [2026-09-08-222411-a-cubic-augmentation-example-and-its-first-completion.md](2026-09-08-222411-a-cubic-augmentation-example-and-its-first-completion.md); [2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md) |
| 117 | removed: controller calculation for the closed cubic encoding; content in [2026-09-08-224859-two-rigid-cubic-controllers-force-a-negative-dimension-form.md](2026-09-08-224859-two-rigid-cubic-controllers-force-a-negative-dimension-form.md); [2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md) |
| 118 | [107. Central and polynomial-identity criteria for finite canonical models](../CLAIMS.md#107-central-and-polynomial-identity-criteria-for-finite-canonical-models) |
| 119 | [108. Ambient second extensions bound the relations in complete semibrick models](../CLAIMS.md#108-ambient-second-extensions-bound-the-relations-in-complete-semibrick-models) |
| 120 | [109. Infinite complete algebras have PI quotients or small wild corner quotients](../CLAIMS.md#109-infinite-complete-algebras-have-pi-quotients-or-small-wild-corner-quotients) |
| 121 | removed: route counterexamples to a length bound in current 26; content in [2026-09-09-060303-quotient-tests-and-a-length-four-finite-boundary.md](2026-09-09-060303-quotient-tests-and-a-length-four-finite-boundary.md); [2026-09-09-063831-an-alternating-length-five-finite-boundary.md](2026-09-09-063831-an-alternating-length-five-finite-boundary.md) |
| 122 | [29. Monic boundary evaluation transfers bricks from a one-point extension](../CLAIMS.md#29-monic-boundary-evaluation-transfers-bricks-from-a-one-point-extension) |
| 123 | [30. Rigid upper labels bound the relations of a canonical approximation](../CLAIMS.md#30-rigid-upper-labels-bound-the-relations-of-a-canonical-approximation) |
| 124 | removed: route counterexample marking the limit of current 29; content in [2026-09-09-072024-unbounded-brick-finite-auxiliary-models.md](2026-09-09-072024-unbounded-brick-finite-auxiliary-models.md) |
| 125 | [28. Mixed self-extensions force pencils and constrain long approximations](../CLAIMS.md#28-mixed-self-extensions-force-pencils-and-constrain-long-approximations) |
| 126 | [44. Brick quotients of one copy detect tau-rigidity](../CLAIMS.md#44-brick-quotients-of-one-copy-detect-tau-rigidity) |
| 127 | [45. Universal quotient extensions give exact covering-module tests and size bounds](../CLAIMS.md#45-universal-quotient-extensions-give-exact-covering-module-tests-and-size-bounds) |
| 128 | [5. Algebraically closed scalar extension preserves all-wide approximation](../CLAIMS.md#5-algebraically-closed-scalar-extension-preserves-all-wide-approximation) |
| 129 | [70. Idempotent inverse images preserve approximation and bicompactness](../CLAIMS.md#70-idempotent-inverse-images-preserve-approximation-and-bicompactness) |
| 130 | [110. Open source-brick boundary models have finite graph coefficients](../CLAIMS.md#110-open-source-brick-boundary-models-have-finite-graph-coefficients) |
| 131 | removed: closed construction input; its exclusion is part of current 110; content in [2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md](2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md); [singular-elliptic-input.md](../../../results/brick-semibrick-bicompact/singular-elliptic-input.md) |
| 132 | [112. Projective source reflections preserve bicompact boundaries](../CLAIMS.md#112-projective-source-reflections-preserve-bicompact-boundaries) |
| 133 | [113. Multiplicity-free uniserial canonical labels have trivial reduced models](../CLAIMS.md#113-multiplicity-free-uniserial-canonical-labels-have-trivial-reduced-models) |
| 134 | [114. Projective-injective prefixes preserve canonical boundary exclusions](../CLAIMS.md#114-projective-injective-prefixes-preserve-canonical-boundary-exclusions) |
| 135 | [115. A finite-generator test certifies upper canonical labels](../CLAIMS.md#115-a-finite-generator-test-certifies-upper-canonical-labels) |
| 136 | [71. Projective generators of canonical wide subcategories reduce rank](../CLAIMS.md#71-projective-generators-of-canonical-wide-subcategories-reduce-rank) |
| 137 | [50. Integral completeness is finite with finitely many nonconvex wall directions](../CLAIMS.md#50-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions) |
| 138 | [46. Two-sided brick approximations recover the intrinsic local algebra](../CLAIMS.md#46-two-sided-brick-approximations-recover-the-intrinsic-local-algebra) |
| 139 | [51. Generic grains characterize failure of E-finiteness](../CLAIMS.md#51-generic-grains-characterize-failure-of-e-finiteness) |
| 140 | [52. E-finiteness makes Sigma-pure-injective cosilting modules finite up to equivalence](../CLAIMS.md#52-e-finiteness-makes-sigma-pure-injective-cosilting-modules-finite-up-to-equivalence) |
| 141 | [53. E-finiteness makes every universal localization finite and finitely determined](../CLAIMS.md#53-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined) |
| 142 | [55. Critical multiplicities and finiteness of cosilting covers](../CLAIMS.md#55-critical-multiplicities-and-finiteness-of-cosilting-covers) |
| 143 | [56. All-wide approximation gives finite cosilting topology and a decomposition obstruction](../CLAIMS.md#56-all-wide-approximation-gives-finite-cosilting-topology-and-a-decomposition-obstruction) |
| 144 | [96. Bicompact cosilting boundaries are constructible and contain no generic grains](../CLAIMS.md#96-bicompact-cosilting-boundaries-are-constructible-and-contain-no-generic-grains) |
| 145 | [54. E-finiteness gives presilting generators and finite height for two-term thick subcategories](../CLAIMS.md#54-e-finiteness-gives-presilting-generators-and-finite-height-for-two-term-thick-subcategories) |
| 146 | [57. E-finiteness bounds wide projective generators and makes their collection finite](../CLAIMS.md#57-e-finiteness-bounds-wide-projective-generators-and-makes-their-collection-finite) |
| 147 | [72. All-wide approximation gives bounded stable witnesses for every large brick](../CLAIMS.md#72-all-wide-approximation-gives-bounded-stable-witnesses-for-every-large-brick) |

## Claims moved in from brick-conjectures

| Former brick-conjectures claim | Current claim here |
|---|---|
| brick-conjectures:7 | [16. Extension configurations that force infinitely many nonrigid bricks](../CLAIMS.md#16-extension-configurations-that-force-infinitely-many-nonrigid-bricks) |
| brick-conjectures:18 | [17. Stability transport for bipartite extension families](../CLAIMS.md#17-stability-transport-for-bipartite-extension-families) |
| brick-conjectures:8 | [40. A faithful open brick can have obstructed self-extensions and a faithful tau-rigid cover](../CLAIMS.md#40-a-faithful-open-brick-can-have-obstructed-self-extensions-and-a-faithful-tau-rigid-cover) |
| brick-conjectures:19 | [41. Wide subcategories with finite brick complements](../CLAIMS.md#41-wide-subcategories-with-finite-brick-complements) |
| brick-conjectures:50 | [42. Cofinite ordinary rigidity forces brick finiteness in rank two](../CLAIMS.md#42-cofinite-ordinary-rigidity-forces-brick-finiteness-in-rank-two) |
| brick-conjectures:51 | [43. Rigid semibrick pairs have finite extension categories under brick-discreteness](../CLAIMS.md#43-rigid-semibrick-pairs-have-finite-extension-categories-under-brick-discreteness) |
| brick-conjectures:16 | [47. Brick continuity and commutative generic bricks](../CLAIMS.md#47-brick-continuity-and-commutative-generic-bricks) |
| brick-conjectures:49 | [48. Vertex conditions on generic bricks force bounded families](../CLAIMS.md#48-vertex-conditions-on-generic-bricks-force-bounded-families) |
| brick-conjectures:20 | [49. Stable families from brick-finite annihilator quotients](../CLAIMS.md#49-stable-families-from-brick-finite-annihilator-quotients) |
| brick-conjectures:17 | [58. Finite-size semibrick uniqueness descends to quotients and corners](../CLAIMS.md#58-finite-size-semibrick-uniqueness-descends-to-quotients-and-corners) |
| brick-conjectures:54 | [59. Brick-finite quotients control brick dimensions and action ranks](../CLAIMS.md#59-brick-finite-quotients-control-brick-dimensions-and-action-ranks) |
| brick-conjectures:55 | [60. Bounded-rank maps give semibricks modulo a finite module](../CLAIMS.md#60-bounded-rank-maps-give-semibricks-modulo-a-finite-module) |
| brick-conjectures:56 | [61. Bounded generation controls brick chains and proper brick quotients](../CLAIMS.md#61-bounded-generation-controls-brick-chains-and-proper-brick-quotients) |
| brick-conjectures:57 | [62. Open wide loci characterize brick-discreteness and failure produces bounded semibricks](../CLAIMS.md#62-open-wide-loci-characterize-brick-discreteness-and-failure-produces-bounded-semibricks) |
| brick-conjectures:58 | [63. Corner endomorphisms control deleted top and socle multiplicities](../CLAIMS.md#63-corner-endomorphisms-control-deleted-top-and-socle-multiplicities) |
| brick-conjectures:59 | [64. Maximal semibricks reduce the finite-generator step to wide intervals](../CLAIMS.md#64-maximal-semibricks-reduce-the-finite-generator-step-to-wide-intervals) |
| brick-conjectures:60 | [65. Maximal semibricks admit finite stability and obstruction certificates](../CLAIMS.md#65-maximal-semibricks-admit-finite-stability-and-obstruction-certificates) |
| brick-conjectures:61 | [66. Left finite semibricks have Hom-perpendicular models in smaller algebras](../CLAIMS.md#66-left-finite-semibricks-have-hom-perpendicular-models-in-smaller-algebras) |

## Former CLAIMS.md (verbatim; headings demoted, links adjusted)

### Claims: infinite semibricks and bicompact torsion classes

##### 1. The claimed proof of Enomoto's conjecture was withdrawn and its cover-transfer step remains open

Status: proved/agent

Statement: Version 1 of Nasr-Isfahani, arXiv:2511.12198, claimed a proof of
Enomoto's infinite-semibrick conjecture.  Version 2 was withdrawn, and the
restored current version 3 explicitly states that the conjecture remains open.
The v1 deduction requires a transfer from an infinite family of upper covers
in the kappa order on widely generated torsion classes to an infinite family
of ordinary upper covers in the full torsion lattice.  That transfer is only
asserted in the v1 proof and is removed in v3; the current results establish
ordinary-cover and kappa-cover criteria separately, without proving the
needed implication.

Evidence:

- [`2026-08-10-103543-withdrawn-proof-and-transfer-gap.md`](2026-08-10-103543-withdrawn-proof-and-transfer-gap.md)

Dependencies: none

##### 2. Asai's conjecture is a finite-simple two-sided HRS-heart length problem

Status: proved/agent

Statement: Let `(T,F)` be a torsion pair in `mod A` and let
`H=F*T[-1]` be its intermediate HRS heart. The torsion class `T` is
bicompact if and only if `H` has finitely many isomorphism classes of simple
objects and every nonzero object of `H` has both a simple subobject and a
simple quotient. The torsion class `T` is functorially finite if and only if
`H` is a length heart. Hence Asai's bicompact-torsion conjecture is exactly
the assertion that the former three conditions force the latter for HRS
hearts in `D^b(mod A)`.

Evidence:

- [`2026-08-10-111013-hrs-heart-and-neighbor-transfer.md`](2026-08-10-111013-hrs-heart-and-neighbor-transfer.md)

Dependencies: none

##### 3. Bicompactness propagates to widely generated lower covers

Status: proved/agent

Statement: Let `T` be a bicompact torsion class and `T'` a lower cover of
`T`. Then `T'` is automatically cocompact. If `T'` is also widely generated,
then `T'` is bicompact. Dually, an upper cover of `T` is automatically
compact and is bicompact whenever its perpendicular torsion-free class is
widely cogenerated.

Evidence:

- [`2026-08-10-111013-hrs-heart-and-neighbor-transfer.md`](2026-08-10-111013-hrs-heart-and-neighbor-transfer.md)
- [`2026-08-10-114556-canonical-semibrick-pair.md`](2026-08-10-114556-canonical-semibrick-pair.md)

Dependencies: none

##### 4. Asai's conjecture is a canonical-semibrick-pair thick-generation problem

Status: proved/agent

Statement: For a bicompact torsion class `T`, let `D(T)` and `U(T)` be the
brick labels of its lower and upper covers. Then
`D(T) disjoint-union U(T)[1]` is a finite maximal semibrick pair,
`T=T(D(T))`, and `T^perp=F(U(T))`. The torsion class `T` is functorially
finite if and only if this canonical pair is a 2-term simple-minded
collection, equivalently if and only if it thickly generates `D^b(mod A)`.
Moreover, every nonzero morphism from a member of `U(T)` to a member of
`D(T)` is monic or epic.  The canonical pair is automatically a two-sided
spanning class of `D^b(mod A)`.  Hence, if it does not thickly generate, its
thick closure is a proper subcategory with zero left and right orthogonals
which is admissible on neither side.

Evidence:

- [`2026-08-10-114556-canonical-semibrick-pair.md`](2026-08-10-114556-canonical-semibrick-pair.md)
- [`2026-08-10-135815-canonical-spanning-and-nonadmissibility.md`](2026-08-10-135815-canonical-spanning-and-nonadmissibility.md)

Dependencies: none

##### 5. Asai's conjecture holds for all finite-dimensional gentle algebras

Status: proved/agent

Statement: Let `A=kQ/I` be a finite-dimensional gentle algebra over an
arbitrary field. Then every bicompact torsion class in `mod A` is
functorially finite. More precisely, the underlying confined-string torsion
set of a bicompact class is generated by finitely many confined or periodic
brick strings; its canonical maximal-noncrossing boundary is a sofic
language, so any unbounded boundary string would force a non-null periodic
one, while compactness and cocompactness together exclude all periodic band
coordinates.

Evidence:

- [`2026-08-10-132425-asai-all-gentle.md`](2026-08-10-132425-asai-all-gentle.md)
- [`2026-08-10-120216-asai-domestic-gentle.md`](2026-08-10-120216-asai-domestic-gentle.md)

Dependencies: none

##### 6. Fixed-dimension brick families yield infinite semibricks, covering biserial, generalized-standard-component, and strongly simply connected algebras

Status: proved/literature

Statement: Over an algebraically closed field, if a finite-dimensional
algebra has infinitely many bricks of one dimension, then it has an infinite
semibrick consisting of bricks of that same dimension. Consequently the
second brick-Brauer--Thrall conjecture implies Enomoto's conjecture. In
particular, Enomoto's conjecture holds for every finite-dimensional biserial
algebra, because the second brick-Brauer--Thrall conjecture is known for
biserial algebras. It also holds whenever the Auslander--Reiten quiver has a
generalized standard component. In particular, it holds for every strongly
simply connected algebra: every such algebra admits a preprojective component.

Evidence:

- [`2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md`](2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md)
- [`2026-08-11-134020-enomoto-strongly-simply-connected.md`](2026-08-11-134020-enomoto-strongly-simply-connected.md)

Dependencies: none

##### 7. A minimal Enomoto counterexample lies in the faithful irrational-accumulation regime

Status: proved/agent

Statement: Over an algebraically closed field, if Enomoto's conjecture has a
counterexample, then it has a minimal brick-infinite counterexample `B` with
all of the following properties: `B` is not strictly wild; `B` is
brick-discrete; `B` is E-finite; `B` has only finitely many tau-rigid bricks;
`B` has only finitely many unfaithful bricks; and only finitely many bricks
of `B` have projective or injective dimension at most one. Moreover, its
Auslander--Reiten quiver has no generalized standard component, every brick
orbit is dense in its brick component, and every ordered pair of
nonisomorphic modules in one irreducible module-variety component has
nonzero Hom. Thus such a `B` would simultaneously be a counterexample to the
second brick-Brauer--Thrall conjecture and to Demonet's lattice-point
conjecture.

Evidence:

- [`2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md`](2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md)

Dependencies: 6

##### 8. A bicompact counterexample is exactly obstructed by two bounded Reiten--Ringel towers

Status: proved/agent

Statement: Let `(T,F)` be a torsion pair in `mod A`, put
`I=t(_A A)` and `B=A/I`, and set `T_B=T intersect mod B`. Then
`(T_B,F)` is faithful, and passage from `A` to `B` preserves and reflects
compactness, cocompactness, bicompactness, and functorial finiteness. For a
faithful compact torsion class, functorial finiteness is equivalent to the
Reiten--Ringel condition, equivalently to the absence of an infinite strict
chain `Y_0<Y_1<...` in `F` with `Y_{i+1}/Y_i in T`. Consequently, if a
bicompact pair `(T(M),F(N))` is not functorially finite, then after faithful
reduction it has such a monomorphism ray whose nonzero cokernels are
quotients of the fixed module `M`; dually it has an epimorphism coray in `T`
whose nonzero kernels are submodules of the fixed module `N`.

Evidence:

- [`2026-08-10-145050-faithful-reduction-and-reiten-ringel-towers.md`](2026-08-10-145050-faithful-reduction-and-reiten-ringel-towers.md)

Dependencies: 2

##### 9. A bicompact counterexample is exactly obstructed by a finitely generated phantom socle

Status: proved/agent

Statement: Let `(T,F)` be a bicompact torsion pair, let `H` be its small HRS
heart, and let `G=Ind(H)` be the large HRS heart. Every simple object of `G`
is finitely presented and is one of the finitely many simple objects of `H`.
Moreover, `T` is functorially finite if and only if every nonzero finitely
generated object of `G` has a simple subobject. Thus a counterexample is
equivalent to a nonzero finitely generated socle-free object of `G`, and
dually produces a finitely cogenerated top-free object in the pro-completion
of `H`. For every simple `S`, the second socle of its injective hull in `G`
has finite length.
Writing `E` for the finite direct sum of these simple injective hulls,
`E` is an injective cogenerator and
`End_G(E)/rad = product_S End_H(S)`. Every object of H has a finite
essential G-socle, an injective hull in add E, and Hom_G(M,E) finitely
generated over End_G(E). Functorial finiteness is equivalent to E being
finitely presented. If A is in F, then E is a finendo cotilting A-module
with finitely many actual indecomposable summands. For R=End_A(E),
the natural map A -> End_R(E) is an isomorphism; every X in F is
reflexive under Hom_A(-,E) and Hom_R(-,E); and Hom_A(X,E) and
Ext^1_A(X,E) are finitely generated over R for every finite-dimensional
X. Cotilting over R is still unproved. These properties do not establish
semilocality of the canonical approximation ring End_A(C_0).

Evidence:

- [`2026-08-10-175237-phantom-socle-obstruction.md`](2026-08-10-175237-phantom-socle-obstruction.md)
- [The basic injective cogenerator and finite decompositions](2026-09-24-014612-finite-decompositions-of-bicompact-heart-injectives.md)
- [Finite approximations and the double centralizer](2026-09-24-033450-double-centralizers-in-bicompact-cotilting-hearts.md)

Dependencies: 2, 8

##### 10. Minimal numerical overlap is generically two-way Hom-orthogonal across components

Status: proved/agent

Statement: Let `(T,F)` be a numerically non-disjoint torsion pair in `mod A`,
and choose a nonzero common class of minimum total composition length. There
are `X in T` and `Y in F` representing that class with
`Hom_A(X,Y)=0=Hom_A(Y,X)`. If the field is algebraically closed and `T` is
bicompact, every irreducible component containing `X` is distinct from every
irreducible component containing `Y`, and the two-way Hom-orthogonal locus is
open dense in the product of any such two components.

Evidence:

- [`2026-08-10-191353-minimal-overlap-and-closed-points.md`](2026-08-10-191353-minimal-overlap-and-closed-points.md)

Dependencies: none

##### 11. Bicompact relative simples are bounded, with an infinite-semibrick or finite-alphabet dichotomy

Status: proved/agent

Statement: Let `(T,F)` be a bicompact torsion pair in `mod A`. Every
relative `T`-simple module is a quotient of one of the finitely many lower
brick labels, and every relative `F`-simple module is a submodule of one of
the finitely many upper brick labels. Hence both relative-simple collections
have uniformly bounded composition length. If either collection is infinite,
it contains an infinite semibrick of one fixed dimension vector. If both are
finite, then `T` and `F` are respectively the finite extension closures of
their relative-simple collections.

Evidence:

- [`2026-08-10-195008-relative-simple-dichotomy-and-cyclic-frames.md`](2026-08-10-195008-relative-simple-dichotomy-and-cyclic-frames.md)

Dependencies: 4

##### 12. Functorial finiteness is the absence of dependency cycles and infinite rays

Status: proved/agent

Statement: Let `(T,F)` be bicompact, with no finiteness assumption on its
relative-simple collections.  Embed every relative `F`-simple into an upper
label and filter its torsion cokernel by relative `T`-simples; dually map a
lower label onto every relative `T`-simple and filter its torsion-free kernel
by relative `F`-simples.  Form the locally finite-outdegree bipartite
dependency digraph from the occurring factors.  Then `T` is functorially
finite if and only if some such graph has neither a directed cycle nor a
one-sided infinite directed ray, equivalently if and only if every such
graph has neither.  If at least one relative-simple collection is finite,
an infinite ray forces a cycle, so a counterexample has a finite directed
cycle.  Every cycle, and every finite ray segment whose endpoint bricks have
the same dimension vector, gives an explicit positive `K_0` equality between
a module in `F` and a module in `T`.

Evidence:

- [`2026-08-10-200542-alternating-cycle-criterion.md`](2026-08-10-200542-alternating-cycle-criterion.md)
- [`2026-08-11-064558-global-dependency-ray-criterion.md`](2026-08-11-064558-global-dependency-ray-criterion.md)

Dependencies: 2, 4, 11

##### 13. An alternating counterexample cycle must be genuinely branched

Status: proved/agent

Statement: Assume the base field is algebraically closed.  In any alternating
dependency graph for a bicompact torsion pair, there is no directed cycle on
which every chosen upper-label cokernel and lower-label kernel has exactly
the one relative-simple factor used by the cycle.  Indeed the sums of the
upper and lower labels would then be two extensions of the same fixed module
by the same fixed module, hence would lie in one irreducible extension
family, contradicting that no irreducible component can meet both halves of
a bicompact torsion pair.  Consequently every counterexample cycle is
genuinely branched.  If every relative `F`-simple is an upper label, or every
relative `T`-simple is a lower label, the torsion pair is functorially finite.

Evidence:

- [`2026-08-10-202348-unbranched-cycle-exclusion.md`](2026-08-10-202348-unbranched-cycle-exclusion.md)
- [`2026-08-11-064558-global-dependency-ray-criterion.md`](2026-08-11-064558-global-dependency-ray-criterion.md)

Dependencies: 10, 11, 12

##### 14. Asai's conjecture holds for radical-square-zero algebras

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over an algebraically
closed field with `rad(A)^2=0`. Then every bicompact torsion class in `mod A`
is functorially finite. The proof transfers a bicompact class through Aoki's
sign-decomposition isomorphism to the faithful-torsion upper interval of a
hereditary algebra; an interval lemma for bi-algebraic lattices promotes its
relative bicompactness to global bicompactness, so Asai's hereditary theorem
applies, and Aoki's correspondence transfers functorial finiteness back.

Evidence:

- [`2026-08-10-205428-asai-radical-square-zero.md`](2026-08-10-205428-asai-radical-square-zero.md)

Dependencies: none

##### 15. Asai's conjecture holds for forms of geometrically irreducible algebras

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field `k`.
If `A tensor_k bar k` is Morita equivalent to a basic algebra whose
representation variety is irreducible for every dimension vector, then
every bicompact torsion class in `mod A` is functorially finite. In
particular this holds for `k[x]/(x^m)` and for
`A_n=k(1 -> 2, loop a at 2)/(a^n)` for every `n>=1` over every field.

Evidence:

- [`2026-08-10-210416-asai-geometrically-irreducible.md`](2026-08-10-210416-asai-geometrically-irreducible.md)
- [`2026-09-05-090643-algebraic-scalar-extension-asai.md`](2026-09-05-090643-algebraic-scalar-extension-asai.md)

Dependencies: 81

##### 16. Tau-tilting reduction preserves bicompact counterexamples

Status: proved/agent

Statement: Let `U` be a basic tau-rigid `A`-module and `C_U` its
tau-tilting reduction algebra. Jasso's lattice isomorphism from
`[Fac U, ^perp(tau U)]` to `tors(C_U)` induces a bijection between the
globally bicompact non-functorially-finite torsion classes in the interval and
the bicompact non-functorially-finite torsion classes of `C_U`. Consequently a
counterexample of minimum rank admits no nonzero `U` with
`Fac U subset T subset ^perp(tau U)`; in particular its torsion half contains
no nonzero projective and its torsion-free half contains no nonzero injective.

Evidence:

- [`2026-08-10-210857-tau-tilting-reduction-of-counterexamples.md`](2026-08-10-210857-tau-tilting-reduction-of-counterexamples.md)

Dependencies: none

##### 17. Hereditary weak generators yield compact torsion dead ends

Status: proved/agent

Statement: Let `H` be a Hom-finite hereditary abelian category with tilting
object `P`, and let `S` be a finite semibrick contained in `Gen(P)`. If `S`
is a spanning class of `D^b(H)` but is not a classical generator, then its
image `D` in `mod End(P)` generates a proper compact torsion class with no
upper neighbor, hence one which is not cocompact. Over `C`, the canonical
algebra of weight type `(2,6,6)` has such a semibrick `D` of 13 modules:
`|D|=rank K_0`, and `D` is a two-sided spanning class but not a 2-term
simple-minded collection. Thus finite global dimension, full rank, and
two-sided spanning do not approach an Asai counterexample without a
nonempty finitely generated upper boundary.

Evidence:

- [`2026-08-10-215045-canonical-algebra-spanning-dead-end.md`](2026-08-10-215045-canonical-algebra-spanning-dead-end.md)

Dependencies: 4

##### 18. Asai's conjecture holds throughout domestic and tubular weighted-projective-line type

Status: proved/agent

Statement: Let `k` be algebraically closed and let `X` be a domestic or
tubular weighted projective line. Every bounded heart in `D^b(coh X)` with
only finitely many isomorphism classes of simple objects is a length category.
Consequently every bicompact torsion class is functorially finite for every
finite-dimensional `k`-algebra derived equivalent to `coh X`. In particular,
Asai's conjecture holds for all canonical algebras of domestic or tubular
type and all finite-dimensional algebras derived equivalent to them.

Evidence:

- [`2026-08-10-220609-asai-domestic-tubular-derived.md`](2026-08-10-220609-asai-domestic-tubular-derived.md)

Dependencies: 2

##### 19. Asai's conjecture holds for piecewise-hereditary algebras of quiver type

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be a finite-dimensional
`k`-algebra derived equivalent to a finite-dimensional hereditary algebra.
Then every bicompact torsion class in `mod A` is functorially finite. More
intrinsically, every bounded heart in the derived category of a
finite-dimensional hereditary algebra is a length category whenever it has
finitely many simple objects and every nonzero object has both a simple
subobject and a simple quotient. The refined t-sequence filtration expresses
the heart as an iterated recollement of HRS hearts over hereditary module
categories; the two-sided boundary property descends to each factor, Asai's
hereditary theorem makes every factor a length heart, and length ascends
through the recollement.

Evidence:

- [`2026-08-10-222644-asai-piecewise-hereditary-quiver-type.md`](2026-08-10-222644-asai-piecewise-hereditary-quiver-type.md)

Dependencies: 2

##### 20. A weighted-projective-line counterexample has a finite cyclic quiver-like core

Status: proved/agent

Statement: Let `k` be algebraically closed, let `X` be a weighted projective
line, and let `A` be a finite-dimensional algebra derived equivalent to
`coh X`. If a bicompact torsion class of `mod A` is not functorially finite,
then the thick closure `K` of its canonical semibrick pair is equivalent to
`D^b_0(kQ)` for a finite quiver `Q` with finitely many arrows and with an
oriented cycle in at least one connected component. Moreover,
`K intersect coh X` is a quiver-like hereditary length category whose bounded
derived category embeds with image `K`. Thus an acyclic quiver-like canonical
core is impossible: it would be generated by an exceptional collection and
hence admissible, contradicting the zero-orthogonal nonadmissibility forced by
bicompactness and failure of functorial finiteness.

Evidence:

- [`2026-08-10-225603-cyclic-quiverlike-core.md`](2026-08-10-225603-cyclic-quiverlike-core.md)

Dependencies: 4, 18

##### 21. Bicompact torsion pairs on a weighted projective line are numerically disjoint

Status: proved/agent

Statement: Let `C` be a hereditary category over an algebraically closed
field satisfying Crawley--Boevey's properties `(H)`, `(T)`, and `(R)`, in
particular `C=coh X` for a weighted projective line. If a torsion pair has
both finite generators, `(T,F)=(T(M),F(N))`, then `T` and `F` are
numerically disjoint in `K_0(C)`. Indeed, any equal-class pair would lie in
one irreducible Crawley--Boevey presentation variety after choosing a common
tilting object; the two finite-generator Hom-perpendicular conditions define
nonempty open subsets whose intersection would be a nonzero object of
`T intersect F`. Moreover, an integral linear form strictly positive on
nonzero classes of `T` and strictly negative on nonzero classes of `F` makes
any associated HRS heart with simple quotients a length heart. The unresolved
weighted-line issue at this stage was existence of such a rational strict
separator; claim 22 supplies it for torsion pairs directly in `coh X`.

Evidence:

- [`2026-08-10-231618-bicompact-weighted-line-numerical-disjointness.md`](2026-08-10-231618-bicompact-weighted-line-numerical-disjointness.md)

Dependencies: none

##### 22. Direct bicompact HRS tilts of a weighted projective line are length

Status: proved/agent

Statement: Let `k` be algebraically closed, let `X` be any weighted
projective line, and let `(T,F)=(T(M),F(N))` be a torsion pair in `coh X`
generated and cogenerated by finite coherent sheaves. There is an integral
linear form on `K_0(coh X)` which is strictly positive on every nonzero class
represented in `T` and strictly negative on every nonzero class represented
in `F`. Consequently the HRS heart `F*T[-1]` is a length category. The
compact class cone is rational polyhedral. The closure of the cocompact class
cone is rational polyhedral as well, and its only genuinely missing
directions come from negative ordinary-torsion elementary modifications.
Since the compact side contains the positive ordinary-torsion class `delta`,
claim 21's numerical disjointness prevents these boundary directions from
creating a closure intersection. Thus no counterexample of wild
weighted-projective-line type can be a single HRS tilt of `coh X`; it must
use a higher-width nonadmissible cyclic core as in claim 20.

Evidence:

- [`2026-08-10-234128-weighted-line-strict-separation.md`](2026-08-10-234128-weighted-line-strict-separation.md)

Dependencies: 20, 21

##### 23. A weighted-line counterexample requires at least three vector-bundle shifts

Status: proved/agent

Statement: Let `k` be algebraically closed, let `X` be any weighted
projective line, and let `B` be a bounded heart in `D^b(coh X)` with finitely
many simple objects such that every nonzero object has both a simple
subobject and a simple quotient. If the shifts `i` for which
`vect(X)[i] intersect B` is nonzero are contained in two consecutive
integers, then `B` is a length category. Sun's arbitrary-type decomposition
expresses such a heart as a recollement of a direct HRS heart on a
smaller-weight weighted projective line and a finite Dynkin factor. The
two-sided boundary descends. A formal HRS lemma, valid without a length
hypothesis on the original heart, turns the descended finite boundary into
finite torsion and torsion-free generators; claim 22 makes that direct HRS
factor length, and length ascends through the recollement. Consequently a
bicompact counterexample derived equivalent to a weighted projective line
must contain vector bundles in at least three distinct shifts.

Evidence:

- [`2026-08-10-235316-three-shift-obstruction.md`](2026-08-10-235316-three-shift-obstruction.md)

Dependencies: 19, 22

##### 24. Minimal piecewise-hereditary counterexamples have no Ext-projectives

Status: proved/agent

Statement: Consider bounded hearts with a finite two-sided simple boundary
inside finite-rank derived categories of hereditary categories with tilting
objects. A non-length heart of minimum Grothendieck rank has no nonzero
Ext-projective in its aisle and no nonzero Ext-injective in its coaisle.
Indeed every indecomposable Ext-projective is exceptional by the
Happel--Ringel lemma; its admissible recollement peels off a `D^b(k)` factor,
while the other factor inherits the finite two-sided boundary and remains
piecewise hereditary of smaller rank. Consequently, in weighted-projective-
line type, Asai's conjecture follows from the finite-boundary case of Sun's
conjecture that every aisle without Ext-projectives is, up to shift, a direct
HRS aisle in `coh X`. Claims 22 and 23 close such an HRS heart. A surviving
wild weighted-line counterexample must therefore also violate this direction
of Sun's conjecture, while having at least three vector-bundle shifts and the
cyclic nonadmissible core of claim 20.

Evidence:

- [`2026-08-10-235825-ext-projective-free-reduction.md`](2026-08-10-235825-ext-projective-free-reduction.md)

Dependencies: 19, 20, 22, 23

##### 25. Extreme homology cores are nonadmissible quiver-like categories

Status: proved/agent

Statement: Choose a minimum-Grothendieck-rank nonlength heart with the finite
two-sided boundary in weighted-projective-line type, and let `K_i` be the
thick closure of the wide closure of the `i`-th standard-homology stratum of
its aisle. Every proper nonzero `K_i` is nonadmissible: if it were
admissible, Stanley--van Roosmalen's cutting theorem would give a compatible
recollement, and claim 19 plus minimum-rank descent would make both factor
hearts length. Elagin's classification therefore makes `K_i` quiver-like.
Claim 23 implies that the cores at the lowest and, dually, highest
vector-bundle shifts are proper nonzero cores of this kind and have nonzero
torsion-free quiver-like factors. If either core is finitely generated, its
quiver is finite and must contain an oriented cycle; Elagin's
torsion/torsion-free decomposition puts that cycle entirely among
vertex-like vector bundles. A finite preaisle/copreaisle presentation does
not formally make every homology core finitely generated; claim 54 supplies
the additional tilting-torsion argument at the two extreme cores.

Evidence:

- [`2026-08-11-002756-extreme-homology-cores.md`](2026-08-11-002756-extreme-homology-cores.md)

Dependencies: 19, 20, 23, 24

##### 26. Transported bicompact strata have a finite-perpendicular normal form

Status: proved/agent

Statement: Let `(U,V)` be the image in the bounded derived category of a
hereditary category of the HRS t-structure of a bicompact torsion pair over
a finite-dimensional algebra. There are finite objects `G,C` such that
`U=Susp(G)` and `V=Cosusp(C)`. Split them into shifted hereditary objects and
write `C_{>=r}` and `G_{<=r}` for the sums of the sheaf summands whose shifts
satisfy the indicated bounds. Then
`H_n(U)={E | Hom(E,C_{>=n+1})=0=Ext^1(E,C_{>=n+2})}` and
`H_n(V)={E | Hom(G_{<=n-1},E)=0=Ext^1(G_{<=n-2},E)}`. Hence every standard
sheaf stratum of the transported heart is an intersection of four Hom/Ext
perpendicular classes defined by finite objects. For weighted projective
lines, the remaining extreme-core problem is therefore the wide closure of
a finite-perpendicular narrow class, rather than an arbitrary subcategory.

Evidence:

- [`2026-08-11-002756-extreme-homology-cores.md`](2026-08-11-002756-extreme-homology-cores.md)

Dependencies: 2

##### 27. Extreme strata require positive-rank control from both sides

Status: proved/agent

Statement: In a minimum-rank weighted-projective-line survivor chosen
inside the finitely controlled class coming from a transported bicompact HRS
t-structure, let `a` and `b` be the lowest and highest shifts containing
vector bundles. Split finite copreaisle and preaisle generators as
`C=direct-sum C_s[d_s]` and `G=direct-sum G_t[e_t]`. Then some `C_s` has
positive rank with `d_s>=a+1`, and some `G_t` has positive rank with
`e_t<=b-1`. Indeed, if the lower controlling summands were all torsion,
claim 26's finite-perpendicular formula would make `H_a(U)` invariant under
a weighted-line twist, since twists fix torsion sheaves. Its wide closure
contains a vector bundle, so Elagin's criterion would make it big and hence
admissible, contradicting claim 25. The upper assertion is dual. Thus a
surviving higher-width heart is coupled by vector-bundle data from both
sides; torsion-only control of either extreme is impossible.

Evidence:

- [`2026-08-11-003437-extreme-positive-rank-coupling.md`](2026-08-11-003437-extreme-positive-rank-coupling.md)

Dependencies: 19, 25, 26

##### 28. The outer finite controllers contain oriented Ext-cycles

Status: proved/agent

Statement: In the setting of claim 27, decompose the finite preaisle and
copreaisle generators into indecomposable shifted sheaves. The Ext-quiver of
the sheaves in the maximum-degree slice of the copreaisle generator contains
an oriented cycle, and the Ext-quiver of the minimum-degree slice of the
preaisle generator contains an oriented cycle. For the top slice, the inverse
Serre translate of each summand cannot lie in the aisle, since it would be
Ext-projective. Claim 26 at the outermost degree then gives a nonzero
Ext-arrow into every vertex. The bottom assertion is dual and gives an arrow
out of every vertex. Finiteness forces the cycles. Each cycle is either
entirely among vector bundles or entirely inside one torsion tube; in the
latter case its thick closure contains a sphere-like torsion sheaf.

Evidence:

- [`2026-08-11-004413-outer-controller-ext-cycles.md`](2026-08-11-004413-outer-controller-ext-cycles.md)

Dependencies: 24, 26, 27

##### 29. Both outer controllers have finite vector-bundle Ext-cycles

Status: proved/agent

Statement: In a minimum-rank finitely controlled weighted-line survivor, the
maximum-degree slice of a finite copreaisle generator consists entirely of
vector bundles and contains an oriented Ext-cycle. The minimum-degree slice
of a finite preaisle generator contains an oriented vector-bundle Ext-cycle,
and its torsion subgraph is acyclic. Indeed, claim 26 puts every outer
controller summand in the heart. A torsion cycle there generates, by Sun's
tube lemma, a nonexceptional indecomposable torsion sheaf in the same heart.
Sun's width lemma would then confine all heart vector bundles to two
consecutive shifts, contradicting claim 23. Claim 28's incoming-arrow
property excludes every torsion vertex from the maximum copreaisle slice;
its outgoing-arrow property forces the minimum preaisle slice to contain a
vector-bundle cycle.

Evidence:

- [`2026-08-11-010456-outer-controller-cycles-are-vector-bundle.md`](2026-08-11-010456-outer-controller-cycles-are-vector-bundle.md)
- [`2026-08-11-005101-outer-cycle-type-localization.md`](2026-08-11-005101-outer-cycle-type-localization.md)
- [`2026-08-11-005736-torsion-controllers-equal-heart-endpoints.md`](2026-08-11-005736-torsion-controllers-equal-heart-endpoints.md)

Dependencies: 23, 26, 28

##### 30. Both extreme homology cores contain finite vector-bundle Ext-cycles

Status: proved/agent

Statement: In a minimum-rank finitely controlled weighted-line survivor, the
minimum preaisle-generator degree equals both the full lower heart endpoint
and the lowest vector-bundle shift, while the maximum copreaisle-generator
degree equals both upper endpoints. Indeed, `U=Susp(G)` and `V=Cosusp(C)`
bound the standard-homology support of the heart from below and above;
claim 26 puts every outer controller summand in the heart, giving equality,
and claim 29 supplies vector bundles at both endpoints. Consequently the
bottom and top controller cycles of claim 29 lie respectively in `H_a(U)`
and `H_b(V)`. Thus both proper nonadmissible extreme cores of claim 25
contain explicit finite vector-bundle Ext-cycles, without any
finite-generation assumption on the whole cores.

Evidence:

- [`2026-08-11-010821-controller-cycles-enter-extreme-cores.md`](2026-08-11-010821-controller-cycles-enter-extreme-cores.md)

Dependencies: 25, 26, 29

##### 31. Extreme cycle closures have a finite projection dichotomy

Status: proved/agent

Statement: Let `L` be the thick closure of either finite controller cycle in
claim 30. It is a proper finitely generated nonbig quiver-like subcategory,
equivalent to `D^b_0(kQ)` for a finite quiver with finite arrow sets. If `Q`
has an oriented cycle, then `L` is nonadmissible. If `Q` is acyclic, then
`L` is admissible and exceptional-generated, but the ambient t-structure is
not compatible with it: compatibility would contradict minimum-rank
descent. In the latter case, for a recollement projection `p=j_!j^*` onto
`L`, some summand of the finite preaisle generator has `p(G_t[e_t])` outside
the aisle. After hereditary splitting, claim 26 certifies this by a nonzero
`Hom(E,C_{>=n+1})` or `Ext^1(E,C_{>=n+2})` for one projected sheaf summand
`E[n]`. Thus the admissible branch has a finite controller-projection
obstruction to t-exactness.

Evidence:

- [`2026-08-11-011244-cycle-closure-projection-dichotomy.md`](2026-08-11-011244-cycle-closure-projection-dichotomy.md)

Dependencies: 19, 25, 26, 30

##### 32. A minimal Enomoto counterexample has quadratically large tau-rigid centralizers

Status: proved/agent

Statement: Let `A` be a minimal brick-infinite counterexample to Enomoto's
conjecture over an algebraically closed field. There are constants
`epsilon,c>0` such that every sufficiently large indecomposable tau-rigid
module `T` of projective dimension at most one satisfies
`dim End_A(T) >= epsilon ||g_T||_1^2 >= c(dim T)^2`. If
`B_T=T/(rad End_A(T))T` is its Demonet--Iyama--Jasso brick, then
`B_T` is faithful and `T(B_T)=Fac(T)`. The bricks
`B_T` obtained from pairwise nonisomorphic `T` are pairwise nonisomorphic.
Moreover, a minimum-rank nonzero endomorphism `f` of `T` satisfies `f^2=0`,
its image is a brick of dimension at most
`min(floor(dim T/2),(1-sqrt(c))dim T+1)` after choosing `0<c<=1`, and the distinct
minimum-rank image types for a fixed `T` form a semibrick. One can choose
`f` so that it factors through a brick epimorphism `B_T -> im(f)`; if this
epimorphism is proper, then `Hom_A(im(f),B_T)=0`.
Thus any counterexample forces asymptotically maximal quadratic local
centralizers and faithful DIJ brick quotients; a subquadratic
endomorphism bound for an infinite tau-rigid sequence would already prove
Enomoto's conjecture. No lower bound for `dim B_T/dim T` is presently
established.

Evidence:

- [`2026-08-11-013612-quadratic-centralizer-residual-regime.md`](2026-08-11-013612-quadratic-centralizer-residual-regime.md)
- [`2026-08-11-022651-correction-dij-size-bound.md`](2026-08-11-022651-correction-dij-size-bound.md)

Dependencies: 7

##### 33. The DIJ quotient is integrally dual to its g-vector

Status: proved/agent

Statement: In the setting of claim 32, put `E=End_A(T)`, `J=rad E`,
`R=JT`, and `B=T/R`. Then `R in Fac(T)`, the canonical epimorphism
`T -> B` is a minimal right `add(T)`-approximation, and
`Hom_A(T,B)=k=End_A(B)` while `Ext^1_A(T,B)=0`. Consequently
`g_T dot dimvec(B)=1`. A minimum-rank endomorphism can be chosen in the
two-sided socle `ann_l(J) intersect ann_r(J)`; its brick image is both a
quotient of `B` and a submodule of `R`. If that quotient is an isomorphism,
`B` itself occurs in `R`; otherwise its torsion class lies in the unique
lower cover `T(B) intersect ^perp B` of `T(B)=Fac(T)`. After normalization,
a counterexample therefore has limit vectors `gamma,beta,rho` with
`C_A gamma=beta+rho`, `beta,rho>=0`,
`gamma dot beta=0`, and
`gamma dot rho=gamma^t C_A gamma>0`: the normalized brick quotient is
asymptotically orthogonal to the g-vector, but may converge to zero, while
the positive Cartan value is stored in the radical layer.

Evidence:

- [`2026-08-11-021519-dij-projective-cover-and-cvector-constraint.md`](2026-08-11-021519-dij-projective-cover-and-cvector-constraint.md)
- [`2026-08-11-022651-correction-dij-size-bound.md`](2026-08-11-022651-correction-dij-size-bound.md)

Dependencies: 32

##### 34. Yoneda injectivity makes morphism pencils into infinite semibricks

Status: proved/agent

Statement: Let `X,Y` be bricks over an algebraically closed field with
`Hom_A(Y,X)=0` and `dim Hom_A(X,Y)>=2`. If some monomorphism `g:X->Y`
induces an injective pushout map `Ext^1(Y,X)->Ext^1(Y,Y)`, the cokernels
over a nonempty open subset of a projective line through `[g]` form an
infinite semibrick. Dually, an epimorphism inducing an injective pullback
`Ext^1(Y,X)->Ext^1(X,X)` gives such a semibrick of kernels. In particular,
`Ext^1(Y,X)=0` and one mono- or epimorphism suffice; neither endpoint
needs to be rigid. For the strict contraction `B->>I` of claims 32--33,
absence of infinite semibricks therefore forces either
`dim Hom(B,I)=1` or noninjectivity of
`f^*:Ext^1(I,B)->Ext^1(B,B)` for every nonzero `f:B->I`.

Evidence:

- [`2026-08-11-023345-rigid-morphism-pencils.md`](2026-08-11-023345-rigid-morphism-pencils.md)
- [`2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md`](2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md)

Dependencies: 32, 33

##### 35. Determinantal geometry sharpens the centralizer contraction

Status: proved/agent

Statement: In claim 32, let `d=dim T`, `m=dim End_A(T)`, and let `s` be
the minimum nonzero endomorphism rank. Then
`m<=(d-s+1)^2`, so the quadratic bound `m>=c d^2` gives
`s<=(1-sqrt(c))d+1`. Since a minimum-rank map can be chosen square-zero,
also `s<=floor(d/2)`. The projective minimum-rank locus has dimension at
least `m-(d-s)^2-1`. If `d=2s`, its brick image `I` occurs in a nonsplit
exact sequence `0 -> I -> T -> I -> 0`, so `Ext^1_A(I,I)!=0`.

Evidence:

- [`2026-08-11-024604-determinantal-minimum-rank-contraction.md`](2026-08-11-024604-determinantal-minimum-rank-contraction.md)

Dependencies: 32, 34

##### 36. Faithful tau-rigid rays have canonical primitive facet normals

Status: proved/agent

Statement: Let `A` be basic over an algebraically closed field and let `T`
be an indecomposable faithful tau-rigid module.  For
`B=T/(rad End_A(T))T` and the canonical completion
`P(Fac(T))=T direct-sum U_2 direct-sum ... direct-sum U_n`, the module
`P(Fac(T))` is a classical tilting module and
`g_T dot dimvec(B)=1`, while `g_(U_i) dot dimvec(B)=0` for every `i>=2`.
Thus `dimvec(B)` is the primitive positive integral normal to the
complementary facet of the canonical unimodular g-cone.  In rank two,
`||g_U||_1=dim_k B` and `Fac(U)` is the unique lower cover of `Fac(T)`.
Consequently a two-simple minimal Enomoto counterexample forces an infinite
descending chain of these unique covers with consecutive canonical tilting
modules `T_i direct-sum T_(i-1)`; the possible normalized-size collapse of
the DIJ brick is exactly an extreme norm drop between consecutive primitive
rays.  Faithfully balancedness does not itself bound that drop, because the
relevant matching socle multiplicity can vanish.

Evidence:

- [`2026-08-11-031923-canonical-facets-and-extension-pencils.md`](2026-08-11-031923-canonical-facets-and-extension-pencils.md)

Dependencies: 32, 33

##### 37. Multiple extensions of a semibrick pair produce an infinite semibrick

Status: proved/agent

Statement: Let `S,T` be Hom-orthogonal bricks over an infinite field with
`End_A(S)=k=End_A(T)`; in particular, let the field be algebraically closed. If
`dim Ext^1_A(S,T)>=2`, then the middle terms of a projective line of
nonsplit extensions `0 -> T -> E_[xi] -> S -> 0` form an infinite
semibrick.  Hence, over an algebraically closed field, every finite
semibrick in a counterexample to Enomoto's conjecture has a
multiplicity-free Ext-quiver: between each ordered pair of distinct
vertices there is at most one Ext-one arrow.  Single-arrow cycles are not
excluded by this argument.

Evidence:

- [`2026-08-11-031923-canonical-facets-and-extension-pencils.md`](2026-08-11-031923-canonical-facets-and-extension-pencils.md)

Dependencies: none

##### 38. Canonical boundary pencils constrain every torsion class

Status: proved/agent

Statement: Over an algebraically closed field, let `D` label a lower cover
and `U` an upper cover of an arbitrary torsion class `T`. If
`dim Hom_A(U,D)>=2`, the kernels or cokernels of a projective line of
maps `U->D` form an infinite semibrick. No compactness or functorial
finiteness is required, and all output bricks have the same dimension.
Hence brick-discreteness, or absence of infinite semibricks, forces
`dim Hom_A(U,D)<=1` at every torsion class. In the two-simple chain of
claim 36, the collection is `{B_i,B_(i+1)[1]}` and mutation gives
`0 -> B_(i+1) -> E_i -> B_(i-1) -> 0` with
`E_i in Filt(B_i)`.  Hence a counterexample has
`dim Hom(B_(i+1),B_i)=1` on every edge.  If `B_i` is
self-extension-free, then `E_i=B_i` and the exchange coefficient is one.
Two adjacent self-extension-free labels would give contradictory positive
dimension recurrences.  Thus a surviving counterexample has a
self-extending, nonperfect cover brick in every two consecutive positions.
In particular, Enomoto's conjecture holds for every two-simple minimal
brick-infinite algebra of finite global dimension.

Evidence:

- [`2026-08-11-032544-rank-two-boundary-mutation.md`](2026-08-11-032544-rank-two-boundary-mutation.md)
- [`2026-08-11-040815-derived-kronecker-boundary-pencils.md`](2026-08-11-040815-derived-kronecker-boundary-pencils.md)
- [`2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md`](2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md)

Dependencies: 4, 34, 36

##### 39. Rank-two Cartan cancellation forces two dense cross-Hom contractions

Status: proved/agent

Statement: For arbitrary modules `X,Y`, the images of all nonzero maps of
minimum rank in `Hom_A(X,Y)` are bricks, and their distinct isomorphism
types form a semibrick.  If `d=dim X`, `e=dim Y`, `h=dim Hom(X,Y)`, and the
minimum rank is `s`, then
`h<=min(e(d-s+1),d(e-s+1))`; hence `h>=alpha*d*e` gives
`s<=(1-alpha)min(d,e)+1`.  On the two-simple chain of claim 38, put
`p_i=dim Hom(T_i,T_(i-1))` and
`q_i=dim Hom(T_(i-1),T_i)`.  Cartan congruence for the tilting module
`T_i direct-sum T_(i-1)` gives
`dim End(T_i) dim End(T_(i-1))-p_i q_i=det C_A`.  Claim 32 therefore
forces both `p_i` and `q_i` to be a fixed positive fraction of
`dim(T_i)dim(T_(i-1))` on the large tail.  Both cross-Hom directions thus
admit uniform minimum-rank brick contractions.  Moreover
`Ext^1(B_i,B_i)` is the loop quotient of `rad End(T_i)` modulo its square
and maps factoring through `T_(i-1)`, so claim 38 forces genuinely
irreducible radical endomorphisms at least once every two positions.

Evidence:

- [`2026-08-11-033735-cross-hom-contractions.md`](2026-08-11-033735-cross-hom-contractions.md)

Dependencies: 32, 36, 38

##### 40. Canonical boundary pencils bound both self-extension kernels

Status: proved/agent

Statement: Let D,U be lower and upper canonical labels of any torsion
class over an algebraically closed field, with `Hom_A(U,D)=k f` and
f nonzero. If either the kernel of pullback
`Ext^1_A(D,D) -> Ext^1_A(U,D)` or the kernel of pushout
`Ext^1_A(U,U) -> Ext^1_A(U,D)` has dimension at least two, mod A has
an infinite semibrick. This holds for both monic and epic f, without
compactness or functorial finiteness. If f is monic and Z=coker f,
every nonzero map U -> Z is monic or epic and induces injective
pullback and pushout on the one-dimensional space Ext^1_A(Z,U).
On the rank-two chain of Claim 38, the
mutation target `E_i in Filt(B_i)` is indecomposable with one relative top
and one relative socle.  Its exchange coefficient `a_i` is greater than one
if and only if the unique map `B_(i+1) -> B_i` kills a nonzero
self-extension of `B_i` under pullback. Hence on every long edge of
a counterexample that pullback kernel is exactly one-dimensional, and
both self-extension kernels have dimension at most one on every edge.

Evidence:

- [`2026-08-11-041804-iterated-extension-pencils.md`](2026-08-11-041804-iterated-extension-pencils.md)
- [The first quotient and the bounds at arbitrary torsion classes](2026-09-09-075328-both-boundary-kernels-and-the-mixed-lift-obstruction.md)

Dependencies: 4, 34, 38.

##### 41. Nilpotent boundary squares with nonsimple image force infinite semibricks

Status: proved/agent

Statement: Let `D,U[1]` be a positive/negative pair in a two-term
simple-minded collection over an algebraically closed field, with
`Hom_A(U,D)=k f` and `f` monic. Let `g:U -> E` be the universal left
`Filt(D)`-approximation. If a nilpotent r in `End_A(E)` has nonzero
nonsimple image `r^2(E)` in `Filt(D)`, then `mod A` has an infinite
semibrick of dimension vector `dimvec E-2 dimvec U`. This includes
every r with nonzero cube. No rank restriction or presentation of the
endomorphism ring is required. If E is uniserial, the same criterion
applies to every quotient E_i of relative length i, with semibrick
dimension vector `dimvec E_i-2 dimvec U`.
If no infinite semibrick exists, E is uniserial and, for every i,
End(E_i) is commutative with square-zero radical or is `k[r]/(r^3)`.
Every nilpotent square has image zero or D. In the cubic case
`i=2m+1`, `ker r` has relative length m, and `r^2(E_i)=soc(E_i)=D`.
In both cases `dim End_A(E_i)<=2+floor(log_2 i)`.
In particular, if `End(E)=k[t]/(t^a)` where a is the filtration length
of E, then `a<=3`. These assertions hold in every characteristic,
with dual statements on epic right boundaries.
For every proper uniserial quotient E_i of E, the induced map
`U -> E_i` is monic and its cokernel Z_i is a brick, but
`Ext^1_A(Z_i,D)!=0`; hence `Z_i,D[1]` is not a shortened adjacent
simple-minded pair.

Evidence:

- [`2026-08-11-042800-uniserial-boundary-pencils.md`](2026-08-11-042800-uniserial-boundary-pencils.md)
- [Endomorphism pencils, the ring dichotomy, and image compression](2026-09-08-131733-one-nilpotent-endomorphism-forces-a-semibrick.md)
- [The compatibility obstruction for proper target quotients](2026-09-08-132910-proper-target-quotients-do-not-shorten-the-cover.md)
- [Top-to-socle pencils and the arbitrary-rank extension](2026-09-09-050655-top-socle-pencils-in-arbitrary-rank.md)
- [Bounded universality and the tests for every quotient](2026-09-09-060303-quotient-tests-and-a-length-four-finite-boundary.md)

Dependencies: 38, 40, 42

##### 42. Monic boundary targets are uniserial

Status: proved/agent

Statement: Let `D,U[1]` belong to a two-term simple-minded collection
over an algebraically closed field, with `Hom_A(U,D)=k f` and f monic.
Let `g:U -> E` be the universal left `Filt(D)`-approximation. Then E is
uniserial in `Filt(D)` or `mod A` contains an infinite semibrick. There
is no restriction on the number of other objects in the collection.
The k-dual assertion holds for universal right approximations on epic
boundaries. In Claim 38's rank-two chain, a non-uniserial target can
therefore occur only in the strict-local-minimum orientation
`B_(i+1) ->> B_i >--> B_(i-1)`.

Evidence:

- [`2026-08-11-044540-monic-boundary-targets-are-uniserial.md`](2026-08-11-044540-monic-boundary-targets-are-uniserial.md)
- [Proof with arbitrary additional heart simples](2026-09-09-050655-top-socle-pencils-in-arbitrary-rank.md)

Dependencies: 38, 40

##### 43. A stationary local minimum forces a two-sided singular outer pencil

Status: proved/agent

Statement: In the strict-local-minimum orientation of claim 42, write the
mutation sequence as `0 -> U --g--> E --q--> Z -> 0`, with boundary maps
`f=pg:U ->> S` and `h=qj:S >--> Z`.  If `E` has relative length `a>=4`
and `End(E)=k[r]/(r^a)` with `r^(a-1)=jp`, then
`t=qrg` and `d=q r^(a-1)g=hf` are linearly independent maps `U -> Z`,
`Hom_A(Z,U)=0`, and the cones of `t+lambda*d` form an affine line of
pairwise Hom-orthogonal derived bricks.  If this pencil has generic rank
`min(dim U,dim Z)`, its generic cokernels or shifted kernels give an
infinite semibrick in `mod A`.  Consequently, in a counterexample its
generic rank is strictly smaller than both endpoint dimensions; claim 44
also makes it strictly larger than `dim S`.  The only stationary
local-minimum residue is therefore a two-sided singular outer pencil with a
genuine rank jump away from the factor-through-`S` point.

Evidence:

- [`2026-08-11-050732-local-minimum-boundary-pencil.md`](2026-08-11-050732-local-minimum-boundary-pencil.md)

Dependencies: 41, 42

##### 44. Constant-rank image pencils force fixed-dimension brick families

Status: proved/agent

Statement: Let `U,S,Z` be bricks over an algebraically closed field, with
an epimorphism `f:U ->> S`, a monomorphism `h:S >--> Z`, and
`dim Hom_A(U,S)=1=dim Hom_A(S,Z)`.  If a projective line in
`P Hom_A(U,Z)` contains `[hf]` and has generic rank `dim_k S`, then its
images near `[hf]` contain infinitely many nonisomorphic bricks of dimension
vector `dimvec S`; hence `mod A` contains an infinite semibrick.  Applied to
claim 43, a stationary local-minimum counterexample must have outer-pencil
generic rank `rho` satisfying
`dim S < rho < min(dim U,dim Z)`.

Evidence:

- [`2026-08-11-052656-constant-rank-image-pencils.md`](2026-08-11-052656-constant-rank-image-pencils.md)

Dependencies: 6, 43

##### 45. The first rank-jump transfer is again between bricks

Status: proved/agent

Statement: In the stationary local-minimum setting of claims 43--44, put
`K=ker(U ->> S)` and `L=coker(S >--> Z)`.  Then `K` and `L` are bricks,
`Hom_A(L,K)=0`, and the induced map
`bar(t):K -> L` has rank strictly smaller than
`min(dim K,dim L)` in a counterexample.  If `bar(t)!=0`, the first rank
jump is therefore a two-sided rank-defective map between smaller bricks with
zero reverse Hom.  If `bar(t)=0`, the rank jump forces nonzero maps
`K -> S -> L`, with `Hom(S,K)=0=Hom(L,S)`; all three terms are bricks.

Evidence:

- [`2026-08-11-053927-rank-jump-descends-to-bricks.md`](2026-08-11-053927-rank-jump-descends-to-bricks.md)

Dependencies: 43, 44

##### 46. Every nonlength dependency graph has a finite second-order witness

Status: proved/agent

Statement: Assume the base field is algebraically closed.  A directed cycle
in an alternating dependency graph of a bicompact torsion pair has `F`-side
and `T`-side modules which degenerate to the same split relative-simple
graded `G`; component separation makes `G` nonregular and
`Ext^2_A(G,G)!=0`.  More sharply, every such cycle has a torsion relative
simple `C` and a torsion-free relative simple `B` on its finite support with
`Ext^2_A(C,B)!=0`: otherwise both cross-extension presentations deform over
the same endpoint components and put their middle terms in one irreducible
component, contradicting component separation.  Every nonzero such class
either has nonzero pull-push image in `Ext^2_A(D,U)` for a canonical lower
label `D` and upper label `U`, or exactness forces a nonzero same-side
`Ext^1` between relative-simple factors in the attached kernel or quotient.
A cycle-free infinite ray has a finite segment whose
endpoint bricks have the same dimension vector and lie in one irreducible
component.  Its two side modules degenerate to gradeds `H direct-sum B_0`
and `H direct-sum B_r`; direct sum with that endpoint component bridges the
two gradeds, so at least one is nonregular and has nonzero self-`Ext^2`.
Consequently every bicompact non-functorially-finite torsion pair has a
finite dependency support on which some ordered pair of relative-simple
factors `P,Q` satisfies `Ext^2_A(P,Q)!=0`; the support contains a factor of
projective dimension at least two and one of injective dimension at least
two.  If every such cycle or equal-component segment graded for one
dependency system is regular, the torsion class is functorially finite.

Evidence:

- [`2026-08-11-060502-cycle-graded-component-intersections.md`](2026-08-11-060502-cycle-graded-component-intersections.md)
- [`2026-08-11-064558-global-dependency-ray-criterion.md`](2026-08-11-064558-global-dependency-ray-criterion.md)
- [`2026-08-11-065112-ray-segments-force-component-intersections.md`](2026-08-11-065112-ray-segments-force-component-intersections.md)
- [`2026-08-11-072216-oriented-ext2-cycle-obstruction.md`](2026-08-11-072216-oriented-ext2-cycle-obstruction.md)
- [`2026-08-11-075105-ext2-propagation-to-canonical-boundary.md`](2026-08-11-075105-ext2-propagation-to-canonical-boundary.md)

Dependencies: 12

##### 47. Infinite relative simples concentrate in a fixed self-extending boundary family

Status: proved/agent

Statement: Assume that the base field is algebraically closed and that `A`
is not strictly wild.  If a bicompact torsion pair has infinitely many
relative `F`-simples, then one upper label `U` contains an infinite
fixed-dimension semibrick `{B_i}` such that the distinct `B_i` are also
pairwise `Ext^1`-orthogonal, every `B_i` has a self-extension, and every
quotient `U/B_i` belongs to `T`.  The embedding points have a
positive-dimensional irreducible closure in a quiver Grassmannian of `U`.
Dually, infinitely many relative `T`-simples occur as a fixed-dimension,
pairwise Hom--`Ext^1`-orthogonal, self-extending family of quotients of one
lower label, with all kernels in `F`.

Evidence:

- [`2026-08-11-063549-fixed-label-self-extending-families.md`](2026-08-11-063549-fixed-label-self-extending-families.md)

Dependencies: 11

##### 48. An aligned rigid two-factor dependency branch forces an extension pencil

Status: proved/agent

Statement: Let `S` be a rigid brick over an algebraically closed field.  If
`0 -> R -> Q -> S -> 0` is nonsplit and `Ext^1_A(S,Q)!=0`, then
`dim Ext^1_A(S,R)>=2`; dually, a nonsplit sequence
`0 -> S -> K -> R -> 0` with `Ext^1_A(K,S)!=0` forces
`dim Ext^1_A(R,S)>=2`.  Hence, in the propagation alternative of claim 46,
if the same-side escape meets a nonsplit relative-length-two branch whose
repeated endpoint is rigid and whose two relative-simple factors are
Hom-orthogonal, the branch produces an infinite semibrick.  The two
independent classes are the branch class and a lift of the oriented
second-extension obstruction.

Evidence:

- [`2026-08-11-082011-aligned-branch-forces-extension-pencil.md`](2026-08-11-082011-aligned-branch-forces-extension-pencil.md)

Dependencies: 37, 46

##### 49. The double-kernel Ext2 obstruction is a stable corner morphism

Status: proved/agent

Statement: For canonical label presentations
`0 -> K -> D -> C -> 0` and `0 -> B -> U -> Q -> 0`, there is a natural
exact sequence
`Hom(D,Q) direct-sum Hom(K,U) -> Hom(K,Q) -> Ext^2(C,B) ->`
`Ext^2(D,B) direct-sum Ext^2(C,U)`.  Hence the quotient of `Hom(K,Q)` by
maps extending across `K->D` and maps lifting through `U->Q` embeds in
`Ext^2(C,B)`, with image exactly the classes killed by both partial
boundary maps.  In the Verdier quotient by the canonical thick subcategory,
this is the honest-morphism branch of the identification `C=K[1]`,
`Q=B[1]`.  If a partial boundary image survives while the final canonical
image dies, claim 46 gives a one-sided same-side `Ext^1` witness.  The two
mechanisms are not disjoint: a double-kernel class may have both a corner
representative and same-side lifts.  No nonvanishing in the Verdier quotient
is asserted.

Evidence:

- [`2026-08-11-085543-corner-exact-sequence.md`](2026-08-11-085543-corner-exact-sequence.md)

Dependencies: 4, 46

##### 50. A minimum-rank stable corner is a brick-mediated Yoneda product

Status: proved/agent

Statement: In the setting of claim 49, let `phi:K->Q` represent a nonzero
stable-corner class and factor it as `K ->> M >-> Q` through its image.
Pushing `0->K->D->C->0` out to `M` gives a nonzero class in
`Ext^1_A(C,M)`, pulling `0->B->U->Q->0` back to `M` gives a nonzero class in
`Ext^1_A(M,B)`, and their Yoneda product is the original nonzero corner class
in `Ext^2_A(C,B)`.  If the corner coset meets the globally minimum-rank
locus in `Hom(K,Q)`, it can be represented by such a map whose image `M` is
a brick.  If this brick lies in `T` or `F`,
devissage gives a same-side nonzero `Ext^1` between relative-simple factors;
if it lies in neither half, its nonsplit torsion decomposition has two
nonzero proper terms.  Thus only the strict rank-floor case escapes this
brick-mediated reduction.  For every fixed mediator `N`, composition also
induces the tensor map from the two relative Hom quotients through `N` to
the stable corner, compatible with the Yoneda product.

Evidence:

- [`2026-08-11-092519-brick-mediated-corner-factorization.md`](2026-08-11-092519-brick-mediated-corner-factorization.md)

Dependencies: 39, 49

##### 51. A stable-corner rank floor is a local-radical rank jump

Status: proved/agent

Statement: In the setting of claim 49, choose a minimum-rank map outside the
stable-corner denominator and factor it as `K ->> M >-> Q`.  Then `M` is
indecomposable, and sandwiching any noninvertible endomorphism of `M` between
these two maps gives a denominator map.  Thus `M` is either a brick or every
nonzero `h in rad End_A(M)` yields an isotrivial pencil
`j(h+lambda 1_M)p` whose special member is a lower-rank denominator map and
whose nonzero-parameter members represent the scalar line of the original
corner class.  For the nonzero classes `alpha in Ext^1(C,M)` and
`beta in Ext^1(M,B)` of claim 50, every radical direction satisfies
`beta(h alpha)=(beta h)alpha=0` although `beta alpha!=0`.  Any nonzero
radical action on `alpha` or `beta` therefore gives two linearly independent
first-extension classes; the residual case is simultaneous radical
annihilation.  The fixed-mediator tensor map of claim 50 is naturally
balanced over `End_A(M)`.

Evidence:

- [`2026-08-11-093410-rank-floor-local-radical.md`](2026-08-11-093410-rank-floor-local-radical.md)

Dependencies: 49, 50

##### 52. Two-sided boundary annihilation makes the mediator radical square zero

Status: proved/agent

Statement: Let `M`, `alpha in Ext^1_A(C,M)`, and
`beta in Ext^1_A(M,B)` be the minimum-outside-rank mediator and the two
nonzero corner factors of claims 50--51.  If every
`h in rad End_A(M)` satisfies `h alpha=0=beta h`, then
`(rad End_A(M))^2=0`.  Indeed `h alpha=0` extends `hp:K->M` across the lower
label `D`, while `beta g=0` lifts `jg:M->Q` through the upper label `U`;
the composite `D->U` vanishes by canonical cross-Hom orthogonality, forcing
`gh=0` for arbitrary radical `g,h`.  Hence every nonbrick corner mediator
either has a radical direction producing two independent first-extension
classes as in claim 51, or has a local radical-square-zero endomorphism
algebra supporting a nonzero degree-two socle product.

Evidence:

- [`2026-08-11-094002-radical-annihilation-square-zero.md`](2026-08-11-094002-radical-annihilation-square-zero.md)

Dependencies: 4, 51

##### 53. A square-zero mediator descends to its endomorphism head and socle

Status: proved/agent

Statement: In the radical-square-zero mediator branch of claim 52, put
`R=rad End_A(M)`, `E=RM`, and `Z=ann_M(R)`.  Then `E subset Z` and the
sandwich construction gives a natural vector-space isomorphism
`R=Hom_A(M/Z,E)`.  Hence a radical of dimension at least two is a
multidimensional Hom problem between two strictly smaller modules, whose
minimum-rank images are bricks as in claim 39.  If `dim_k R=1`, then for a
nonzero `h in R` one has `E=im h`, `Z=ker h`, `M/Z` isomorphic to `E`, and
`End_A(E)=k`; thus `E` is a brick of dimension at most half that of `M`.
The mediator is a nonsplit self-extension of `E` when `Z=E`, and otherwise
has the sole intervening layer `Z/E` between its brick socle and the
isomorphic brick quotient.

Evidence:

- [`2026-08-11-094514-square-zero-mediator-head-socle.md`](2026-08-11-094514-square-zero-mediator-head-socle.md)

Dependencies: 39, 52

##### 54. Asai's conjecture holds for piecewise-hereditary algebras

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be a
finite-dimensional piecewise-hereditary `k`-algebra. Every bicompact torsion
class in `mod A` is functorially finite. The new wild weighted-line step is
as follows. For a minimum nonlength finite-boundary heart, its lowest
standard-homology stratum `N` is a coreflective tilting torsion class in its
wide closure `W`. The finite aisle presentation gives `N=T_W(M)` for a
finite object `M`; tilting then forces `W` to have finitely many intrinsic
simples. Coreflection of an ordinary skyscraper sheaf outside the torsion
support of `W` gives `I in N` satisfying
`<[E],[I]>=rank(E)` on `K_0(W)`. If `d_j` are the intrinsic composition
multiplicities of `I`, an arrow `i->j` in the intrinsic Ext-quiver gives
`d_i>=d_j+rank(T_i)`. Claim 25 forces an oriented cycle entirely among
positive-rank intrinsic simples, producing an impossible strict cyclic
inequality. Hence the wild weighted-line survivor does not exist. Together
with Asai's hereditary theorem and the classification of hereditary
categories with tilting objects, this covers all piecewise-hereditary
algebras at the stated field scope.

Evidence:

- [`2026-08-11-102148-asai-piecewise-hereditary.md`](2026-08-11-102148-asai-piecewise-hereditary.md)

Dependencies: 19, 22, 23, 25, 30

##### 55. A nonbrick corner mediator is an off-diagonal Massey residue

Status: proved/agent

Statement: In the simultaneous-annihilation branch of claims 51--53, let
`0->T_M->M->F_M->0` be the torsion decomposition of the nonbrick
minimum-outside-rank mediator. Then
`rad End_A(M)=Hom_A(F_M,T_M)`, embedded as the square-zero off-diagonal
endomorphisms of `M`, and
`End_A(M)=k semidirect-product Hom_A(F_M,T_M)`. Projecting the lower
boundary class and restricting the upper boundary class gives
`gamma in Ext^1_A(C,F_M)` and `delta in Ext^1_A(T_M,B)`. If either is zero,
there is a nonzero same-side first extension. Otherwise both are nonzero,
every map `a:F_M->T_M` kills `gamma` by pushout and `delta` by pullback,
and the nonzero corner product `beta alpha` is a representative of the
defined triple bracket `<delta,xi,gamma> subset Ext^2_A(C,B)`, where
`xi in Ext^1_A(F_M,T_M)` is the torsion-decomposition class. The bracket's
full indeterminacy is
`delta Ext^1_A(C,T_M)+Ext^1_A(F_M,B) gamma`; no automatic nonvanishing
modulo that larger indeterminacy is asserted.

Evidence:

- [`2026-08-11-110425-off-diagonal-mediator-and-massey-residue.md`](2026-08-11-110425-off-diagonal-mediator-and-massey-residue.md)

Dependencies: 49, 50, 51, 52, 53

##### 56. The smallest dual-number candidates have an affine-line boundary

Status: proved/agent

Statement: Over an algebraically closed field, consider right modules for
`Lambda=kQ/(x^2,ax)`, where `Q` has two arrows `a,c:1->2` and a loop
`x:2->2`. Let `D` have dimension `(1,2)`, zero `x`, and independent `a,c`,
and let `U_lambda` (`lambda in k`) have one size-two `x`-Jordan block with
`c` selecting its top and `a=lambda cx`. Then the `U_lambda` form an
affine-line semibrick of intrinsic simples in `D^perp`; a fixed finite
object of `D^perp` contains only finitely many of them. Thus the compact
torsion class `T(D)` is not cocompact. Dually, for each `mu`, all
`U_lambda` with `lambda!=mu` are intrinsic simples of `^perp U_mu`, while
a fixed object of that torsion class maps nontrivially to only finitely many
of them. Hence the cocompact class `^perp U_mu` is not compact. In
particular, the three apparent finite-boundary candidates in the bounded
`GF(2)` screen are rational-point artifacts, not bicompact counterexamples.

Evidence:

- [`2026-08-11-111818-dual-number-affine-boundary.md`](2026-08-11-111818-dual-number-affine-boundary.md)

Dependencies: none

##### 57. Enomoto's conjecture holds for two-point monomial radical-cube-zero algebras

Status: proved/agent

Statement: Let `k` be algebraically closed and let `Lambda` be a connected
two-point monomial `k`-algebra with `rad^3 Lambda=0`. If `Lambda` is
brick-infinite, then `mod Lambda` contains an infinite semibrick. Indeed,
Wang's classification gives a quotient isomorphic to the Kronecker algebra,
`Omega_3`, or `Omega_3^op`. For
`Omega_3=kQ/(beta_1^2,beta_2^2,beta_1 beta_2,beta_2 beta_1)`, with
`1--mu-->2` and the two loops at vertex 2, the modules `M_t` of dimension
vector `(1,2)` defined by `mu(1)=e_1`, `beta_1=E`, `beta_2=tE`, and
`E(e_1)=e_2`, `E(e_2)=0`, form an affine-line semibrick. The opposite
family follows by duality, the Kronecker family is standard, and quotient
inflation preserves the Hom spaces. This removes finite global dimension on
the stated non-biserial two-point class.

Evidence:

- [`2026-08-11-112608-enomoto-two-point-monomial-radical-cube-zero.md`](2026-08-11-112608-enomoto-two-point-monomial-radical-cube-zero.md)

Dependencies: none

##### 58. Enomoto's conjecture holds for Wang's `Q_1` and monomial `Q_2` classes

Status: proved/agent

Statement: Let `k` be algebraically closed. Enomoto's conjecture holds for
every algebra `kQ_1/I` with admissible `I`, where `Q_1` is `1->2` with one
loop at vertex 2, and for every monomial algebra `kQ_2/I`, where `Q_2` has
`1->2` and one loop at each vertex. Wang reduces the brick-infinite cases to
quotients `Omega_1`, `Omega_1^op`, and `Omega_2`; the last is gentle. For
`Omega_1=kQ_1/(beta^4)`, let `N` be the size-four nilpotent Jordan block and
let `M_t` have dimension vector `(2,4)`, `beta=N`, and arrow image
`span(e_1,e_2+t e_4)`. The centralizer calculation
`F=aI+bN+cN^2+dN^3` shows that `End(M_t)=k` and
`Hom(M_t,M_s)=0` for `t!=s`. Hence the `M_t` form an affine-line semibrick;
duality and quotient inflation finish both classes.

Evidence:

- [`2026-08-11-113820-enomoto-wang-q1-q2.md`](2026-08-11-113820-enomoto-wang-q1-q2.md)

Dependencies: 6

##### 59. Enomoto's conjecture holds for Wang's radical-fifth-power two-point class

Status: proved/agent

Statement: Let `k` be algebraically closed, and let `Lambda=kQ/I` be monomial
with `rad^5 Lambda=0`, where `Q` has one loop at each of two vertices and one
arrow in each direction between them. If `Lambda` is brick-infinite, then it
has an infinite semibrick. Wang's theorem reduces to quotient algebras
`Omega_1`, `Omega_2`, `Omega_5` and their opposites; claim 58 handles the
first two. For
`Omega_5=kQ'/(beta^3,beta nu,nu mu nu,nu mu beta^2)`, the modules `M_t` of
dimension `(2,3)` defined by `mu(u_i)=e_i`, `nu(e_1)=u_2`,
`beta_t(e_1)=t e_2`, and `beta_t(e_2)=e_3` form an affine-line semibrick.
Indeed, the morphism equations force a map `M_t->M_s` to be scalar when
`t=s` and zero otherwise. Duality and quotient inflation finish the class.

Evidence:

- [`2026-08-11-114400-enomoto-wang-radical-fifth-power.md`](2026-08-11-114400-enomoto-wang-radical-fifth-power.md)

Dependencies: 58

##### 60. Enomoto's conjecture holds for minimal-wild and loopless two-point algebras

Status: proved/agent

Statement: Over an algebraically closed field, Enomoto's conjecture holds
for every connected loopless two-point algebra, every minimal wild two-point
algebra in Han's complete Table W, and every model algebra in Han--Wang's
Table T. A brick-infinite loopless algebra must have multiple arrows and
hence a Kronecker quotient. Wang's classification says that precisely
`W_1,W_2,W_3,W_5` are tau-tilting infinite in Table W, and each has a
Kronecker quotient. Precisely `T_1,T_3,T_17` are tau-tilting infinite in
Table T; the first has a Kronecker quotient and the latter two have a quotient
`Lambda_5`, which is representation-infinite gentle. Claim 6 and quotient
inflation supply the required infinite semibricks. No transfer from Table-T
degeneration models to arbitrary tame two-point algebras is asserted.

Evidence:

- [`2026-08-11-114827-enomoto-minimal-wild-and-loopless-two-point.md`](2026-08-11-114827-enomoto-minimal-wild-and-loopless-two-point.md)

Dependencies: 6

##### 61. Wang's `Omega_4` has an affine-line semibrick

Status: proved/agent

Statement: Over an algebraically closed field, let
`Omega_4=kQ/(beta_1^3,beta_2^2,beta_2 beta_1,mu beta_2,beta_1^2 beta_2)`,
where `Q` is `1--mu-->2` with loops `beta_1,beta_2` at vertex 2. The modules
`M_t` of dimension `(1,3)` defined by `mu(1)=e_1`,
`beta_1(e_1)=e_2`, `beta_1(e_2)=e_3`, and
`beta_2(e_2)=t e_3` form an affine-line semibrick. Indeed, commuting with
the single `beta_1` Jordan block and preserving its framed cyclic vector
forces every morphism to be scalar, while the `beta_2` equation gives
`(t-s)a=0` for a morphism `M_t->M_s`. Together with claims 57--59, every
minimal tau-tilting-infinite algebra `Omega_1,...,Omega_5` constructed by
Wang has an explicit module-level infinite semibrick.

Evidence:

- [`2026-08-11-115354-omega4-affine-semibrick.md`](2026-08-11-115354-omega4-affine-semibrick.md)

Dependencies: none

##### 62. A quotient Grassmannian of a projective brick forces an infinite semibrick

Status: proved/agent

Statement: Let `k` be algebraically closed, let `P` be a projective brick,
and let `{N_lambda}` be infinitely many distinct submodules of `P` with one
common dimension vector. Then `{P/N_lambda}` is an infinite semibrick.
Projectivity makes `Hom(P,P/N_lambda)` a nonzero quotient of
`End(P)=k`; consequently a nonzero map
`P/N_lambda -> P/N_mu` would force `N_lambda subset N_mu`, hence equality.
Such a family exists whenever a semisimple subquotient of `P` contains `S^2`,
in particular when one radical layer repeats a simple. Dually the same holds
for an injective brick. As a corollary, a non-uniserial source projective in
a basic two-point algebra forces an infinite semibrick, removing Wang's
monomial hypothesis and unifying the `Omega_3` and `Omega_4` constructions.

Evidence:

- [`2026-08-11-115908-source-projective-projective-line-semibrick.md`](2026-08-11-115908-source-projective-projective-line-semibrick.md)
- [`2026-08-11-120620-brick-projective-quotient-grassmannian.md`](2026-08-11-120620-brick-projective-quotient-grassmannian.md)

Dependencies: none

##### 63. Enomoto's conjecture holds for radical-square-zero algebras

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be finite-dimensional
with `(rad A)^2=0`. If `A` is brick-infinite, then `mod A` contains an
infinite semibrick. Indeed, Aoki's separated-quiver criterion gives a
non-Dynkin single subquiver `R` of the separated quiver. The hereditary path
algebra `kR` is representation-infinite and hence has an infinite semibrick.
Representations of `R` embed exactly and fully faithfully into `mod A` by
placing their spaces at the selected plus/minus copy of each vertex and
letting all unselected arrows act by zero. The fixed sign pattern prevents
extra top-to-radical morphism blocks, so all Hom spaces, bricks, and
orthogonality are preserved.

Evidence:

- [`2026-08-11-121435-enomoto-radical-square-zero.md`](2026-08-11-121435-enomoto-radical-square-zero.md)

Dependencies: 6

##### 64. Central-radical reduction preserves both conjectures

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra and let `I` be an ideal
generated by central elements in `rad A`. Then `A` and `A/I` have exactly the
same bricks and inter-brick Hom spaces, so brick-infinitude and the existence
of an infinite semibrick are equivalent for the two algebras. The natural
isomorphism `tors A -> tors(A/I)` preserves compactness, cocompactness, and the
functorially finite stratum; hence Asai's conjecture holds for `A` if and only
if it holds for `A/I`. Consequently, over an algebraically closed field,
Asai's conjecture holds for every weakly symmetric radical-cube-zero algebra,
by reduction modulo its socle to claim 14.

Evidence:

- [`2026-08-11-123330-central-radical-reduction.md`](2026-08-11-123330-central-radical-reduction.md)

Dependencies: 14

##### 65. Projective-injective and self-injective socle reductions

Status: proved/agent

Statement: Let `I` be an ideal of a finite-dimensional algebra `A`, put
`B=A/I`, and assume that every indecomposable `A`-module not annihilated by
`I` is projective-injective. If Asai's conjecture holds for `B`, then it holds
for `A`. For every self-injective `A`, this applies with
`I=soc(_A A)`: every indecomposable nonprojective module is annihilated by
`I`. At the same socle quotient, brick-infinitude and existence of an infinite
semibrick are separately equivalent for `A` and `B`, so Enomoto's conjecture
is equivalent for them. Consequently, over an algebraically closed field both
conjectures hold for every self-injective radical-cube-zero algebra, by claims
14 and 63 applied to its radical-square-zero socle quotient.

Evidence:

- [`2026-08-11-124135-projective-injective-thickening.md`](2026-08-11-124135-projective-injective-thickening.md)
- [`2026-08-11-124445-selfinjective-socle-reduction.md`](2026-08-11-124445-selfinjective-socle-reduction.md)

Dependencies: 14, 63

##### 66. Enomoto's conjecture holds for all two-point radical-cube-zero algebras

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be a basic connected
two-point algebra with `(rad A)^3=0`. Then Enomoto's conjecture holds for `A`,
with arbitrary admissible relations. A nonsimple brick has disjoint top and
socle supports, hence its top is concentrated at one vertex and its socle at
the other. Every reverse cross arrow then maps the radical at its source into
the forbidden socle component and acts as zero. Infinitely many bricks
therefore factor through one fixed one-way quotient, where central reduction,
Claim 62, and the biserial theorem produce an infinite semibrick. Parallel
cross arrows instead give a Kronecker quotient.

Evidence:

- [`2026-08-11-125109-sparse-two-point-radical-cube-zero.md`](2026-08-11-125109-sparse-two-point-radical-cube-zero.md)
- [`2026-08-11-125612-one-way-two-point-radical-cube-zero.md`](2026-08-11-125612-one-way-two-point-radical-cube-zero.md)
- [`2026-08-11-130553-all-two-point-radical-cube-zero.md`](2026-08-11-130553-all-two-point-radical-cube-zero.md)

Dependencies: 6, 62, 64

##### 67. Radical-cube-zero brick-infinitude concentrates in a top--socle sign quotient

Status: proved/agent

Statement: Let `A` be a basic finite-dimensional algebra with
`(rad A)^3=0`. For disjoint vertex sets `T,S`, let `I_(T,S)` be generated by
all arrows `i->j` with `i notin T` and `j notin S`. Every nonsimple brick with
top support `T` and socle support `S` is annihilated by `I_(T,S)`. Hence, if
`A` is brick-infinite, some fixed sign quotient `A/I_(T,S)` is brick-infinite;
Enomoto for all its brick-infinite sign quotients implies Enomoto for `A`.
Indeed a nonsimple brick has disjoint top and socle supports, and a removed
arrow sends the radical at its source into the absent radical-square socle
component at its target.

Evidence:

- [`2026-08-11-131005-top-socle-sign-reduction.md`](2026-08-11-131005-top-socle-sign-reduction.md)

Dependencies: none

##### 68. The top--socle sign quotient has only top-to-socle radical square

Status: proved/agent

Statement: In Claim 67, every selected brick also annihilates each primitive
component `e_j(rad A)^2e_i` unless `i` belongs to its top support `T` and `j`
belongs to its socle support `S`. Hence radical-cube-zero brick-infinitude
concentrates in a quotient `C` whose arrows either start in `T` or end in
`S`, and whose radical square is exactly supported from `T` to `S`:
`(rad C)^2=e_S(rad C)^2e_T`. The `T`- and `S`-corner algebras have radical
square zero and the neutral corner is semisimple. A minimal brick-infinite
radical-cube-zero counterexample to Enomoto would itself have this
three-block form.

Evidence:

- [`2026-08-11-132701-radical-square-sign-refinement.md`](2026-08-11-132701-radical-square-sign-refinement.md)

Dependencies: 67

##### 69. A one-dimensional cyclic frame turns quotient Grassmannians into semibricks

Status: proved/agent

Statement: Let `k` be algebraically closed and let an `A`-module `P` be
generated by `v in e_iP`, with `e_iP=kv`. Any infinite equal-dimension family
of distinct submodules `{N_lambda}` produces an infinite semibrick
`{P/N_lambda}`. Such a family exists if any semisimple subquotient, in
particular any radical layer, of `P` repeats a simple. Dually the same holds
for a one-dimensionally coframed module. Hence, in Claim 68's three-block
normal form, every top-side framed off-diagonal module
`e_tC/e_t rad(e_TC e_T)C` and every dual socle-side framed module must have
multiplicity-free simple radical layers in a counterexample. This extends
Claim 62 without requiring `P` to be projective or already a brick.

Evidence:

- [`2026-08-11-133245-framed-cyclic-quotient-semibricks.md`](2026-08-11-133245-framed-cyclic-quotient-semibricks.md)

Dependencies: 68

##### 70. Enomoto's conjecture holds when Krull--Gabriel dimension is defined

Status: proved/agent, using proved/literature inputs

Statement: Over an algebraically closed field, Enomoto's conjecture holds for
every finite-dimensional algebra whose Krull--Gabriel dimension is defined.
If such an algebra is brick-infinite, it has an infinite semibrick whose
members all have the same dimension.

Evidence:

- [`2026-08-11-134954-krull-gabriel-and-generic-bicompact-boundary.md`](2026-08-11-134954-krull-gabriel-and-generic-bicompact-boundary.md)

Dependencies: 6; Schlegel's fixed-dimension brick theorem, with exact
scope and locator in the evidence.

##### 71. Asai's conjecture holds for every tame algebra

Status: proved/agent, using proved/literature inputs

Statement: Let A be a tame finite-dimensional algebra over an algebraically
closed field of arbitrary characteristic. Every bicompact torsion class in
mod A is functorially finite. Here tame includes finite representation type;
no Krull--Gabriel-dimension hypothesis is required.

Evidence:

- [The complete local reduction and the ordinary wide model](2026-09-09-032455-asai-for-all-tame-algebras.md)

Dependencies: 2, 4, 95, 96, 118, 120.

##### 72. A bicompact pair has a finite-point-free definable core

Status: proved/agent

Statement: For a bicompact pair
`(T,F)=(T(M),F(N))=(^perp N,M^perp)`, the class
`D(M,N)={X in Mod A | Hom_A(M,X)=0=Hom_A(X,N)}` is definable and satisfies
`D(M,N) intersect mod A=0`. If `U,U'` are the closed support `tau`- and
`tau^-`-tilting subsets corresponding to `T,F`, then
`U intersect U' subset D(M,N)`.

Evidence:

- [`2026-08-11-141759-finite-point-free-definable-core.md`](2026-08-11-141759-finite-point-free-definable-core.md)

Dependencies: Schlegel's support-subset dictionary, with scope and
locators in the evidence for 70.

##### 73. Excess thin cycle rank produces an infinite semibrick

Status: proved/agent

Statement: Let `A=kQ/I` over an algebraically closed field. Choose a connected
thin support `(V,E)`, put one-dimensional spaces on `V`, nonzero scalars on
`E`, and zero on all other arrows, and let `Z_(V,E) subset (k^*)^E` be the
relation locus. Every point of `Z_(V,E)` is a brick, and each isomorphism
orbit has dimension `|V|-1`. Hence `dim Z_(V,E)>|V|-1` gives infinitely many
fixed-dimension bricks and therefore an infinite semibrick. If the nonempty
torus locus is cut out by `r` relation equations, the sufficient numerical
condition is `|E|-|V|+1>r`. In Claim 68's radical-cube-zero normal form, a
surviving counterexample must therefore have every connected cycle-bearing
thin support either blocked by a monomial-zero length-two path or saturated
by enough independent `T`-to-`S` relation equations.

Evidence:

- [`2026-08-11-142454-thin-support-torus-criterion.md`](2026-08-11-142454-thin-support-torus-criterion.md)

Dependencies: 6, 68

##### 74. Weakly separated bicompact pairs have finite stable walls

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over an arbitrary
field, `(T,F)` a torsion pair, and `theta in K_0(proj A)_R` a weight
with `theta >= 0` on classes of `T` (no condition on `F` is needed).
Then every `theta`-stable module lies in `T` or in `F`; every `X in T`
with `theta([X])=0` is `theta`-semistable, and
`(T intersect W_theta, F intersect W_theta)` is a torsion pair in
`W_theta`.  If moreover `T=T(M)` is compact, then
`T intersect W_theta = T_{W_theta}(M_W)` for
`M_W:=M/t_{T_theta}(M)`, and the `theta`-stables in `T` are exactly
the `W_theta`-simple factors of `M_W`, at most `dim_k M` of them.
Dually with `theta <= 0` on classes of `F`: stables split, `F`-edge
classes are semistable, and if `T^perp=F(N)` the stables in `F` are
the `W_theta`-simple subobjects of the maximal `W_theta`-submodule
`N_W` of `N`.  In particular a bicompact pair admits only finitely
many `theta`-stables on every weakly separating ray (`theta >= 0` on
`T` and `<= 0` on `F` simultaneously), with the wall pair generated by
`M_W` and cogenerated by `N_W`. The sum of the dimensions of the
distinct simples of `alpha(barT_theta)` is also at most
`dim_k M+dim_k N`. Over an algebraically closed field every rational
weak separator of a bicompact pair is rigid. Consequently a bicompact
non-functorially-finite pair of minimum possible rank has no nonzero
real weak separator.

Evidence:

- [`2026-08-13-090837-weak-separation-finite-stable-walls.md`](2026-08-13-090837-weak-separation-finite-stable-walls.md)
- [`2026-08-13-093205-one-sided-wall-control.md`](2026-08-13-093205-one-sided-wall-control.md)
- [The full canonical semibrick and rational rigidity](2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md)

Dependencies: 16; the numerical wide-generation and compactness theorems
identified in the evidence.

##### 75. The wall perturbation criterion forces semistable overlap on every weak wall

Status: proved/agent

Statement: Let `(T,F)=(T(M),F(N))` be a bicompact torsion pair with a
weak separator `theta`, and let `M_W=M/t_{T_theta}(M)` and `N_W` be the
maximal `W_theta`-submodule of `N`.  If the cone generated by the
classes of nonzero factor modules of `M_W` meets the cone generated by
the classes of nonzero submodules of `N_W` only at `0`, then `T` is
functorially finite: a Gordan perturbation `theta + epsilon psi` lands
in the open set `{eta : M in T_eta, N in F_eta}`, on which
`T=T_eta=barT_eta`, so the set lies in a TF-equivalence class with
nonempty interior, which is a silting cone.  Consequently a bicompact
non-functorially-finite pair carries, on every weakly separating wall,
nonzero `X in T intersect W_theta` filtered by factors of `M_W` and
`Y in F intersect W_theta` cofiltered by submodules of `N_W` with
`[X]=[Y] != 0`.  The case `M_W=0` or `N_W=0` recovers Asai's semistable
endpoint theorem.  In rank 2 the numerical test is automatically
obstructed at interior walls; in rank at least 3 it is a genuine finite
criterion per wall.

Evidence:

- [`2026-08-13-091622-wall-perturbation-criterion.md`](2026-08-13-091622-wall-perturbation-criterion.md)

Dependencies: 74; Asai arXiv:2604.04505v1 (open factor-condition lemma,
lines 762--775; TF-classes with interior are silting cones, lines
662--704 and 740--750)

##### 76. The missing-ray wall of `Omega_1` is infinite-simple

Status: proved/agent

Statement: Let `Omega_1 = k(1 -b-> 2, loop a)/(a^4)` and
`theta = (2,-1)`, the unique non-rigid ray of its g-fan.  The
`theta`-stable modules include exactly one class `(1,2)` stable `B*`
(with `dim Ext^1(B*,B*) = 2`) and, in class `(2,4)`, exactly the
modules with `a` a full Jordan block and `im b` transverse to
`ker a^2`; the claim 58 affine line `B_t` realizes infinitely many of
these over any infinite field.  Hence `W_theta` has infinitely many
simples, and by claim 74 no torsion class weakly separated by `theta`
is bicompact.  Since a rigid weak separator would transfer a
counterexample to rank at most one via claim 16, where none exists,
every bicompact torsion class over `Omega_1` admitting a nonzero weak
separator is functorially finite; a bicompact counterexample over
`Omega_1` requires fully entangled dimension cones.  For such an
entangled pair, `S_1 in T`, `S_2 in F`, `cone T` contains no `(0,m)`
class and has all slopes strictly below `4`, and every module in `F`
has `b` acting injectively on its vertex-1 part, so all `F`-slopes are
at least `1`; the crossing region lies inside slopes `(1,4)`.

Evidence:

- [`2026-08-13-092726-omega1-missing-ray-wall-is-infinite.md`](2026-08-13-092726-omega1-missing-ray-wall-is-infinite.md)

Dependencies: 16, 58, 74

##### 77. Marked-Jordan Hom forcing separates torsion-pair slopes through depth four

Status: proved/agent

Statement: Let `A_n=k(1 -b-> 2, loop a)/(a^n)` over an arbitrary field.
For finite `k[a]/(a^n)`-modules `W,Z`,
`dim Hom(W,Z) >= (dim W)(dim Z)/n`. For an `A_n`-module `X` generated
at vertex 1, with dimensions `(m,w)`, and a module `Y` with injective
`b` and dimensions `(v,z)`,
`dim Hom_A(X,Y) >= wz/n - m(z-v)`. If `n<=4`, every torsion pair with
`S_1 in T` and `S_2 in F` admits a nonzero weak numerical separator.

Evidence:

- [`2026-08-13-094020-omega1-slope-separation-resolves-asai.md`](2026-08-13-094020-omega1-slope-separation-resolves-asai.md)
- [`2026-08-13-093717-omega1-marked-jordan-model.md`](2026-08-13-093717-omega1-marked-jordan-model.md)

Dependencies: none

##### 78. Entangled torsion pairs exist over `A_5` but the first candidate is not bicompact

Status: proved/agent

Statement: Over `A_5 = k(1 -> 2, loop a)/(a^5)` and any field, the
modules `X_1 = (J_3; g)` of class `(1,3)` and
`Y_1 = (J_5, span(g, ag))` of class `(2,5)` are two-way Hom-orthogonal
stable bricks of slopes `3 > 5/2`.  The pair `(T(X_1), X_1^perp)` with
`X_1^perp = {Y : a^3 b injective on Y_1}` admits no nonzero weak
separator: it is an entangled torsion pair with compact torsion side,
showing the claim 77 threshold `n <= 4` is sharp.  It is numerically
non-disjoint (`[X_1^2] = [Y_1 + S_2]`).  However the affine family
`Y(c) = (J_5; g, ag + c a^3 g)` consists of pairwise Hom-orthogonal
slope-`5/2` stable bricks lying in `X_1^perp`, and the edge weight
`theta_{5/2}` is `F`-compatible, so by claim 74 the class `X_1^perp`
is not cocompact over any infinite field: the pair is not bicompact.
Machine certificates over `GF(5)` and `GF(7)` accompany the field-free
arguments.

Evidence:

- [`2026-08-13-095318-a5-entangled-pair-exists-but-not-bicompact.md`](2026-08-13-095318-a5-entangled-pair-exists-but-not-bicompact.md)

Dependencies: 74, 77

##### 79. The `(4,6)`-stables over `A_5` are classified and the slope-3/2 wall is infinite

Status: proved/agent

Statement: Over `A_5 = k(1 -> 2, loop a)/(a^5)` and any field, the
`theta_{3/2}`-stables of class `(4,6)` are exactly `(Z, V)` with
`Z = J_5 + J_1`, `V + ker a = Z` a direct sum, and the canonical line
`V intersect ker a^2` meeting `aZ` trivially (chart condition
`q_4 != 0`); block types `J_4 + J_2` and `J_3 + J_3` admit no bricks
(`dim End_A >= 2`).  The explicit family
`M_t = (J_5 + J_1, span(e_1, e_2, e_3 + t e_5, e_4 + f))` is stable
and pairwise non-isomorphic (`M_s ~= M_t` iff `s = t`), so the
slope-3/2 wall over `A_5` has infinitely many simples over every
infinite field.  Kill lemma: in a torsion pair `(T(M), F)`,
`F = {Y : Hom(M,Y) = 0}` is Zariski-open under fixed-`Z` Grassmann
deformations, so one stable of non-isolated type
(`dim End_R(Z) < v(z-v)+1`) in `F` breeds infinitely many and claim 74
denies cocompactness; hence a bicompact entangled pair with edge slope
3/2 contains no `(4,6)`-stable, and its wall trace is confined to
`Filt(B_3)` plus isolated-type stables in `(2m, 3m)`, `m >= 3` (at
`(6,9)`: only `J_5 + J_3 + J_1`, `dim End_R = 19`).  Machine
certificates over `GF(7)`.

Evidence:

- [`2026-08-13-101250-46-stables-classified-slope-32-wall-infinite.md`](2026-08-13-101250-46-stables-classified-slope-32-wall-infinite.md)

Dependencies: 74, 78

##### 80. No `(6,9)`-stable of the isolated type; the odd isolation ladder

Status: proved/agent

Statement: Over `A_5` and any field, no `theta_{3/2}`-stable of class
`(6,9)` and type `J_5 + J_3 + J_1` (the unique Grassmann-isolated type
there) exists: for every chart point `V` one of four explicit
submodule constructions — `R w_5 + k f`, `R w_5 + k(g_3 + gamma f)`,
`R w_4 + R x` of type `(4,2)`, or `R W` for
`W = span(v_3, v_4, v_5, v_6)` — has `dim(V intersect S) >= 4`, a
`theta`-trivial `(4,6)`-submodule; the witness parameters are rational
in the chart coordinates.  The borderline incidence (`4 + 14 = 18 =
dim Gr(6,9)`) is dominant.  Exhaustive machine certificate: all
`2^18` GF(2) chart points, zero bricks.  Ladder enumeration for
`m <= 8`: isolated types at `(2m, 3m)` exist only for odd `m`
(`(3)`; `(5,3,1)`; `(5,5,3,1,1)`, `(5,4,4,2)`;
`(5,5,5,3,1,1,1)`, `(5,5,5,2,2,2)`, `(5,5,4,3,3,1)`), the family
`(5^a, 3, 1^a)` satisfying the equality for every `a`.  Hence the
slope-3/2 edge trace of a bicompact entangled pair has no stables in
classes `(4,6)`, `(6,9)`, `(8,12)`, `(12,18)`, `(16,24)` beyond
`Filt(B_3)`; the first open rungs are the two types at `(10,15)`.

Evidence:

- [`2026-08-13-103211-no-69-isolated-stable-and-the-odd-ladder.md`](2026-08-13-103211-no-69-isolated-stable-and-the-odd-ladder.md)

Dependencies: 74, 79

##### 81. Algebraic scalar extension preserves bicompact pairs and reflects functorial finiteness

Status: proved/agent

Statement: Let `A` be finite-dimensional over any field `k`, let `L/k`
be algebraic, and suppose `(T_A(M),F_A(N))` is a torsion pair in `mod A`.
Then `(T_{A_L}(M_L),F_{A_L}(N_L))` is a torsion pair in `mod A_L`, and
its torsion class is functorially finite if and only if `T_A(M)` is.
Here `A_L=L tensor_k A`, with the analogous notation for modules.
No separability hypothesis is required. Consequently Asai's conjecture
for all finite-dimensional algebras over algebraically closed fields
implies its full arbitrary-field formulation.

Evidence:

- [`2026-09-05-090643-algebraic-scalar-extension-asai.md`](2026-09-05-090643-algebraic-scalar-extension-asai.md)

Dependencies: none

##### 82. Quotient detection and boundary-annihilator reduction for Asai

Status: proved/agent

Statement: For any ideal `I` of a finite-dimensional algebra `A`, the
restriction of a bicompact pair `(T_A(M),F_A(N))` to `mod(A/I)` is
`(T_{A/I}(M/IM),F_{A/I}(N[I]))`, where `N[I]={n | In=0}` for
left modules. Functorial finiteness descends under the same restriction.
Every lower or upper canonical label annihilated by I remains a label
on the same boundary of the restricted pair.
If `I` annihilates both `M` and `N`, then `I subset rad A`, the
restricted pair has the same two numerical cones, and functorial
finiteness is also reflected. Thus a counterexample of minimum algebra
dimension over a fixed field satisfies
`ann_A(M) intersection ann_A(N)=0` for every choice of finite generators.
Also, in a basic counterexample to Asai's conjecture over an
algebraically closed field of minimum algebra dimension, every pair
`0!=X in T`, `0!=Y in F` of equal dimension vectors satisfies
`ann_A(X) intersection ann_A(Y)=0`.
For basic A, restriction to the vertex quotient on
`supp(M) intersection supp(N)` also preserves and reflects functorial
finiteness, without a common-annihilator assumption. Thus if Asai's
assertion holds for every proper vertex quotient, both finite generators
of any counterexample over A must be sincere.

Evidence:

- [`2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md`](2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md)
- [`2026-09-05-094813-boundary-annihilator-and-socle-reduction.md`](2026-09-05-094813-boundary-annihilator-and-socle-reduction.md)
- [Reflection through the common-support quotient](2026-09-23-000407-common-support-and-the-weyl-boundary-pool.md)
- [Survival of canonical labels under quotient restriction](2026-09-23-040809-canonical-labels-under-quotients-and-corners.md)

Dependencies: none

##### 83. Non-open geometric constituents extend semibricks over finite fields

Status: proved/agent

Statement: Let `A` be finite-dimensional over a field `k` algebraic over
a finite field. If a finite semibrick `S` contains a brick `B` such that
an indecomposable summand of `bar k tensor_k B` has a non-open orbit in
its representation variety over `bar k`, then `S` is contained in an
infinite semibrick in `mod A`. Thus, over `k=F_q`, a brick-infinite
algebra without an infinite semibrick must have only open geometric
constituents of bricks and unbounded values of
`dim_k B/[End_A(B):k]`. In particular, boundedness of this ratio for a
brick-infinite algebra over a finite field implies Enomoto's conjecture
for that algebra.

Evidence:

- [`2026-09-05-094019-frobenius-avoidance-and-infinite-semibricks.md`](2026-09-05-094019-frobenius-avoidance-and-infinite-semibricks.md)

Dependencies: none

##### 84. Faithful bricks have inverse translates with uniformly nilpotent endomorphism radical

Status: proved/agent

Statement: Let `A` be finite-dimensional over any field, `J=rad A`, and
`J^ell=0`. For every faithful noninjective right brick `B`, the module
`X=tau^(-1)B` is indecomposable of projective dimension one. Its
endomorphisms through projectives form `rad End_A(X)`, the quotient is
isomorphic to `End_A(B)`, and `(rad End_A(X))^ell=0`. More generally,
the radical identification and nilpotence bound hold for any indecomposable
nonprojective module with division stable endomorphism ring. For such a
module, the two-sided trace ideal
`I_X=sum_{f in Hom_A(X,A)} im(f)` lies in `J` and satisfies
`(rad End_A(X))X=XI_X`. Actual faithfulness and geometric openness of
`B` imply neither self-extension vanishing for `B` nor the ordinary
brick property for `tau^(-1)B`; the latter's quotient by
`(rad End_A(X))X` can also be decomposable.

Evidence:

- [`2026-09-05-102752-faithful-open-bricks-and-ar-translation.md`](2026-09-05-102752-faithful-open-bricks-and-ar-translation.md)

Dependencies: none

##### 85. E-finiteness forces a uniform quadratic Euler gap

Status: proved/agent

Statement: Over an algebraically closed field, an `E`-finite algebra
has the following property: for every projective resolution
`0 -> P_1 -> P_0 -> X -> 0`, the space `Hom_A(P_1,P_0)` has an
open orbit of injective maps with tau-rigid cokernel `T`, and
`dimvec T=dimvec X` and `chi(X,X)=dim End_A(T)`, where
`chi(X,X)=dim End_A(X)-dim Ext^1_A(X,X)`. For every `E`-finite
algebra there is `c_A>0` such that
`chi(X,X)>=c_A(dim_k X)^2` for every nonzero `X` of projective
dimension at most one, with no rigidity or indecomposability assumption.
The positive constant can be chosen using only an upper bound on
dim_k A, uniformly over all algebraically closed fields and characteristics;
the same bound applies to the dual injective-dimension inequality.
For a faithful noninjective brick `B` over an `E`-finite algebra and
`X=tau^(-1)B`, this says
`1+dim P(X,X)-dim Hom_A(X,B)>=c_A(dim_k X)^2`, where `P(X,X)`
is the space of endomorphisms through projectives. Over any algebra over
an algebraically closed field, one nonzero module of projective dimension
at most one with `chi(X,X)<=0` implies an infinite semibrick.
Failure of a positive uniform lower bound for `chi(X,X)/(dim_k X)^2`
on these modules also implies an infinite semibrick, without any
minimality hypothesis. In particular, an unbounded sequence of these
modules with `dim End_A(X)=o((dim_k X)^2)` suffices.

Evidence:

- [`2026-09-05-105120-euler-gap-for-projective-dimension-one.md`](2026-09-05-105120-euler-gap-for-projective-dimension-one.md)
- [`2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md`](2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md)
- [Uniformity in algebra dimension and transport through basic algebras](2026-09-29-002322-bounded-stable-witnesses-from-intrinsic-wide-generators.md)

Dependencies: 84, 86

##### 86. A finite quotient cone attains the minimum normalized Euler value

Status: proved/agent

Statement: Let `A` be a nonzero finite-dimensional basic algebra over an
algebraically closed field, let `C_A` have columns `dimvec P_i` for the
indecomposable right projectives, and put
`D_A={dimvec Q : DA surjects onto Q}` and
`K_A={g in R^n : g dot d>=0 for all d in D_A}`. For integral `g`,
membership in `K_A` is equivalent to the existence of an injection
`P(Ng_-) -> P(Ng_+)` for some integer `N>=1`, with the positive
and negative coordinate parts of `g` defining the projective sums.
For every nonzero real `g in K_A`, `C_A g` is nonnegative and nonzero.
Thus `Sigma_A={g in K_A : sum(C_A g)=1}` is a nonempty compact
rational polytope. The rational number
`mu_A=min_{g in Sigma_A} g^t C_A g` has a rational minimizing point
and equals the attained minimum of
`(dim End_A(X)-dim Ext^1_A(X,X))/(dim_k X)^2` over all nonzero
modules of projective dimension at most one. The field may have any
characteristic.

Evidence:

- [`2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md`](2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md)

Dependencies: none

##### 87. Minimal brick-infinitude does not force a nonpositive Euler minimum

Status: proved/agent

Statement: Over any algebraically closed field, let `A=Omega_3` be the
algebra on `1 --mu--> 2` with loops `alpha,beta` at 2 and relations
`alpha^2=alpha beta=beta alpha=beta^2=0`. It is minimal brick-infinite,
but its minimum from Claim 86 is `mu_A=1/28>0`. Every nonzero proper
quotient also has positive Euler minimum. Thus brick-infinitude does not
imply the existence of a brick-infinite quotient with nonpositive minimum.
The Cartan form of `A` is positive definite, so minimal brick-infinitude
does not imply tau-convergence either. Moreover every tau-rigid
`A`-module `T` of projective dimension at most one satisfies
`dim End(T) >= ((4-sqrt 10)/64) (dim T)^2`; with Claim 88 this refutes
the linear endomorphism bound of MP-GEOMETRY. That refutation already
follows from MP-GEOMETRY and MP-E-INFINITE and is not new. In the right-module convention
of the evidence, its g-fan misses exactly the ray R_{>0}(2,-1);
in particular this algebra is g-tame.

Evidence:

- [`2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md`](2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md)
- [Literature corroboration and missing-ray audit](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md), arXiv:2609.31417v1, TeX lines 416--442.
- [Quadratic lower bound and literature attribution](../../brick-conjectures/notes/2026-10-04-161608-linear-endomorphism-bound-follows-from-the-literature.md)

Dependencies: 85, 86

##### 88. Faithful open bricks can have inverse translates with quadratic radical

Status: proved/agent

Statement: For the algebra `Omega_3` of Claim 87, there are faithful
indecomposable tau-rigid modules `T_r`, for every `r>=1`, with
`dim T_r=5r-1` and `dim End(T_r)=r^2-r+1`. Their DIJ brick quotients
`B_r` are faithful, rigid, geometrically open, and have dimension vector
`(r,2r+1)`. For `t>=3`, the modules `X_t=tau^(-1)B_(t-2)` have
projective dimension one, dimension `4t-1`, endomorphism dimension
`2t^2+1`, and self-extension dimension `t(t-1)`. Their endomorphism
radicals are square-zero and consist exactly of maps through projectives.
Their normalized Euler values tend to `1/16`. Thus faithfulness and
openness along an unbounded brick sequence do not force subquadratic
endomorphism growth or vanishing normalized Euler values for its inverse
translates, even over a minimal brick-infinite algebra.

Evidence:

- [`2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md`](2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md)
- [`2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md`](2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md)

Dependencies: 87

##### 89. Faithful singular minimum-rank contractions occur over brick-finite algebras

Status: proved/agent

Statement: Over every algebraically closed field there is a 19-dimensional
brick-finite algebra A with a faithful indecomposable tau-rigid module T
of projective dimension one whose DIJ quotient B is faithful, rigid,
and of infinite projective dimension. Here dim T=13, dim B=11,
End(T)=k direct-sum J with dim J=2 and J^2=0, and every nonzero
radical endomorphism has the same brick image I of dimension two.
One has Hom(I,B)=0, dim Hom(B,I)=2,
dim Ext^1(I,B)=dim Ext^1(B,I)=1, and Ext^1(B,B)=Ext^1(I,I)=0.
The sequence 0 -> I -> T -> B -> 0 is nonsplit. The module I is the
unique brick quotient Q of B with Ext^1(B,Q)!=0; every nonzero B->I
is epic and induces the zero pullback on Ext^1(I,B). For every nonzero
f in J, dim Ext^1(T,ker f)=1, so T is not projective in wide(T).
The proper wide category wide(B,I) has four simples and the
12-dimensional D4 quotient as its algebra model. In that model B has
annihilator dimension five. The quotient by this annihilator is the
seven-dimensional outward D4 path algebra, where B is faithful and
tau-rigid and its nonzero extension by I is lost.
There is also a stable simple submodule R of B with Ext^1(R,B)=k
and Ext^1(I,R)=0. Every nonzero R->B is monic; R and I are minimum
submodule and quotient Ext witnesses. The intersection
I^perp intersect {}^perp R is not wide, its wide closure is mod A,
and wide(B,I,R)=mod A. Thus faithfulness, both minimum stable
witnesses and the global all-wide property do not force proper wide
descent for a single source brick.

Evidence:

- [`2026-09-05-122539-brick-finite-singular-contraction.md`](2026-09-05-122539-brick-finite-singular-contraction.md)
- [`2026-09-05-125216-faithful-brick-finite-singular-contraction.md`](2026-09-05-125216-faithful-brick-finite-singular-contraction.md)
- [The proper-quotient extension and the global finiteness criterion](2026-09-09-131608-quotient-extensions-and-the-all-wide-hypothesis.md)
- [The exact proper wide model and loss of faithfulness](2026-09-09-133440-the-proper-wide-model-of-a-faithful-witness.md)
- [Uniqueness of the quotient witness and its loss under faithful reduction](2026-09-09-134446-the-unique-witness-is-lost-under-faithful-reduction.md)
- [Failure of projectivity in the wide closure](2026-09-23-172844-wide-perpendicular-converse-and-projectivity-audit.md)
- [Both stable witnesses and the full wide closure of their perpendicular intersection](2026-09-29-004603-two-sided-stable-witnesses-do-not-give-wide-descent.md)

Dependencies: none

##### 90. Canonical wide approximations are monic or epic

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field,
(T,F) a torsion pair, and V a Serre subcategory of alpha(T). For every upper
cover brick U of T, each existing minimal left V-approximation U -> E is
monic or epic, and its cone is a nonzero brick module or a shift of one.
Dually, the corresponding assertion holds for minimal right approximations
of lower labels by Serre subcategories of beta(F). In particular, if every
wide subcategory is functorially finite, the approximations to Filt(S) exist
for every subset S of the corresponding canonical label semibrick.

Evidence:

- [Canonical approximation proof](2026-09-08-082053-canonical-wide-approximations.md)

Dependencies: canonical brick-label and wide-subcategory facts identified
in the evidence note.

##### 91. The all-wide approximation property passes to quotients, corners and wide module categories

Status: proved/agent

Statement: For a finite-dimensional algebra A over an algebraically closed
field, let P(A) mean that every wide subcategory of mod A is functorially
finite. Then P(A) implies P(A/I) for every two-sided ideal I, P(eAe)
for every idempotent e, and P(Gamma) whenever a wide subcategory of
mod A is equivalent to mod Gamma for a finite-dimensional algebra Gamma.
Under P(A), strict inclusion of wide subcategories strictly increases
their number of simple isomorphism classes, so any chain has at most
the number of ordinary A-simples strict steps. If a counterexample
exists, one may choose it basic so that every proper quotient, every
proper nonzero vertex corner, and every finite algebra model of a
proper wide subcategory is brick-finite. All but finitely many of its
bricks then have top and socle supports forming a partition of the
entire simple-type set into two nonempty parts; some fixed partition
supports infinitely many bricks of unbounded dimensions. Only finitely
many wide subcategories contain an ordinary simple. All but finitely
many bricks B satisfy wide_A(B,S_i)=mod A for every ordinary simple S_i;
equivalently e_i B wide-generates mod(e_i A e_i), where e_i deletes
vertex i. If A has at least three simple classes, none of these
restrictions e_i B is a brick. There are only finitely many nonzero
wide W with projective generator P of pd_A P<=1 or injective
cogenerator I of id_A I<=1, and each has finitely many wide
supercategories. Outside one finite exceptional set of bricks,
wide_A(W union {B})=mod A simultaneously for every such W.
Equivalently, no proper wide category containing B contains any
nonzero W of these kinds.

Evidence:

- [Quotient and wide-category reduction](2026-09-08-082806-wide-approximation-quotient-reduction.md)
- [Strict rank descent and simultaneous minimality](2026-09-08-133640-rank-descent-for-all-wide-ff.md)
- [Corner transport and the top-socle restriction](2026-09-22-223901-idempotent-corners-and-wide-approximation.md)
- [Wide intervals and generation with an ordinary simple](2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)
- [Wide supercategories and the finite perpendicular](2026-09-23-160520-wide-supercategories-are-determined-in-the-perpendicular.md)
- [Uniformly bounded generators and one simultaneous finite exception](2026-09-28-235628-e-finiteness-bounds-wide-projective-generators.md)

Dependencies: 96 for rank descent; 129 and 136 for the finite wide
intervals; 146 for finiteness of the qualifying W; 6 for
unbounded dimensions; the finite ring-epimorphism and semibrick/wide
correspondences cited in the evidence.

##### 92. Finite wide categories preserve bicompactness across covers

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field,
T a bicompact torsion class, and B the brick label of a lower or upper
cover T' of T. If Filt_A(B) is functorially finite, then T' is bicompact,
and the HRS hearts of T and T' have the same number of simple isomorphism
classes. In particular, if every wide subcategory of mod A is functorially
finite, bicompactness is preserved along every finite path in the
undirected torsion-lattice Hasse diagram.

Evidence:

- [Universal-extension and cover-transfer proof](2026-09-08-084624-bicompact-cover-transfer.md)

Dependencies: 2; finite-wide-category correspondence identified in the
evidence note.

##### 93. Finite canonical wide categories force a mixed extension cycle in a bicompact counterexample

Status: proved/agent

Statement: Let (T,F) be a bicompact torsion pair over a finite-dimensional
algebra over an algebraically closed field, with canonical label semibricks
D,U and HRS heart H=F*T[-1]. Suppose Filt_A(D) and Filt_A(U) are
functorially finite. If the Ext^1_H graph on D[-1] disjoint-union U has
no directed cycle meeting both groups, then T is functorially finite.
In particular, either Hom_A(U,D)=0 or Ext^2_A(D,U)=0 suffices. Hence a
bicompact non-functorially-finite class under the all-wide-ff hypothesis
must have such a mixed directed cycle on its finite canonical boundary.

Evidence:

- [Finite Serre block and projective-generator proof](2026-09-08-090516-finite-serre-block-gluing.md)

Dependencies: 2; universal-extension construction and finite-wide-category
correspondence audited in the evidence for 92.

##### 94. The all-wide-ff property can fail under a faithful classical cotilting equivalence

Status: proved/agent

Statement: Over every algebraically closed field, let A have vertices
1,2,3,4,5, arrows a_i:1 -> i and b_i:i -> 5 for i=2,3,4, and relations
b_i a_i=0, with composition-of-maps convention. Then A is
11-dimensional and representation-finite, so all wide subcategories of
mod A are functorially finite. For T=add(S_1), the HRS heart
H=T^perp*T[-1] is a finite module category, but its Serre subcategory
Filt_H(S_1[-1],S_5) is a three-arrow Kronecker module category. In
particular H has wide subcategories which are not functorially finite.
Moreover, this HRS realization is a derived equivalence induced by a
faithful classical cotilting module of injective dimension one; its
endomorphism model has dimension 14. Thus the all-wide-ff property is
not invariant under such equivalences, or dually under faithful classical
tilting equivalences of projective dimension one.

Evidence:

- [Representation-finite algebra and Kronecker heart subcategory](2026-09-08-092648-all-wide-ff-fails-under-hrs-tilt.md)
- [Classical cotilting module and explicit 14-dimensional algebra](2026-09-08-103557-classical-cotilting-does-not-preserve-all-wide-ff.md)

Dependencies: 2; separated-quiver and finite-wide-category correspondences
identified in the evidence note.

##### 95. The finite-length part of a bicompact heart yields an ordinary derived-spanning wide subcategory

Status: proved/agent

Statement: Let (T,F) be a torsion pair, H=F*T[-1] its HRS heart, and L
its finite-length Serre subcategory. Then W_L=thick(L) intersect mod A
is wide and thick(W_L)=thick(L). If T is bicompact, W_L has zero left
and right derived orthogonals in D^b(mod A), and T is functorially finite
if and only if W_L=mod A. Any proper such W_L cannot be a
universal-localization image.

Evidence:

- [Inverse HRS restriction and ordinary wide subcategory](2026-09-08-094239-finite-length-heart-core-is-wide.md)

Dependencies: 2, 4; HRS restriction and universal-localization argument
given in the evidence note.

##### 96. All-wide functorial finiteness is equivalent to left or right finiteness of every semibrick

Status: proved/agent

Statement: For a finite-dimensional algebra A over an algebraically closed
field, the following are equivalent: every wide subcategory of mod A is
functorially finite; every semibrick S has T(S) functorially finite; every
semibrick S has F(S) functorially finite; every wide subcategory is
tau-perpendicular. Under these conditions, any
torsion pair with either half generated by a semibrick is functorially
finite. In particular, every bicompact torsion class is functorially finite.

Evidence:

- [Reflection cone and semibrick finiteness proof](2026-09-08-095704-reflection-cone-and-left-finite-semibricks.md)
- [Tau-perpendicular formulation and audit of the unsupported finiteness converse](2026-09-23-172844-wide-perpendicular-converse-and-projectivity-audit.md)

Dependencies: 2, 95; simple-occurrence and finite-wide-category results
identified with exact source locators in the evidence; Buan--Hanson's
left-finite-to-tau-perpendicular lemma, audited in the second note.

##### 97. Coinciding compactness and cocompactness permit an infinite semidistributive lattice

Status: proved/agent

Statement: There exists an infinite complete, algebraic, dually algebraic,
completely semidistributive lattice in which the compact and cocompact
elements coincide; these are exactly the elements admitting canonical
join representations and exactly those admitting canonical meet
representations. All such representations have size at most two, and
the induced cover graph on the compact elements is connected and
2-regular. The unique remaining element has neither a lower nor an
upper cover. No realization as a finite-dimensional algebra's torsion
lattice is asserted.

Evidence:

- [Explicit infinite lattice and proof](2026-09-08-101930-compact-cocompact-infinite-polygon.md)

Dependencies: none

##### 98. Bounded generators give finite bicompact detection and fixed-algebra specialization

Status: proved/agent

Statement: Fix a finite-dimensional basic algebra A over an algebraically
closed field k and generator dimension vectors m,n. Uniform bounds exist
for the dimension of a nonzero X with Hom(M,X)=Hom(X,N)=0, whenever
one exists, and for the common dimension of nonzero U,V with equal
dimension vectors and Hom(U,N)=Hom(M,V)=0, whenever such a pair exists.
The bounds work over every algebraically closed extension of k. The
bicompact locus in rep_A(m) times rep_A(n) and its non-functorially-finite
locus are locally closed. Only finitely many bicompact torsion classes
occur there, with open-and-closed fibers. For every algebraically closed
extension K/k, Asai's assertion holds for A if and only if it holds for
A_K; any counterexample over K specializes to one over k with the same
generator dimension vectors. The bounds are existential, not effective.

Evidence:

- [Open projections, finite detection, and specialization](2026-09-08-105138-bounded-generators-and-finite-bicompact-detection.md)

Dependencies: Asai's numerical-disjointness theorem and geometric facts
identified with exact locators in the evidence note.

##### 99. Canonical and finite wide categories have open loci, and their simples have open orbits

Status: proved/agent

Statement: Over an algebraically closed field, every lower and upper
canonical brick label of a bicompact torsion class has an open orbit in
its fixed-dimension reduced representation variety. For each dimension
vector there are only finitely many possible such labels across all
bicompact pairs. There are at most countably many canonical labels and
bicompact torsion classes in total. Open orbit here does not imply
vanishing of self-Ext^1.
For every subset S of the lower canonical semibrick of a bicompact
pair, Filt_A(S) has open membership locus in every fixed-dimension
reduced representation variety. The same assertion holds for every
subset of its upper canonical semibrick.
For any functorially finite wide subcategory W, its membership locus
in each fixed-dimension reduced representation variety is open, and
every simple object of W has an open A-orbit. Consequently a brick
with non-open orbit has non-functorially-finite extension closure.
There are at most countably many functorially finite wide subcategories
of mod A, regardless of the cardinality of the algebraically closed field.

Evidence:

- [Hom detection and the open-orbit proof](2026-09-08-110730-bicompact-labels-have-open-orbits.md)
- [Finite epimorphisms and open membership loci](2026-09-08-134838-finite-wide-categories-have-open-membership-loci.md)
- [Proper map incidences and openness for every canonical subset](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md)

Dependencies: 2, 4 for bicompact labels; the finite-wide-category
correspondence identified in the second evidence note for open loci.

##### 100. An open brick can have a non-functorially-finite homogeneous wide category

Status: proved/agent

Statement: Let A have arrows e_1,x_1,y_1:1 -> 2 and e_2,x_2,y_2:2 -> 3,
with relations x_2 e_1=e_2 x_1, y_2 e_1=e_2 y_1, x_2 x_1=y_2 y_1=0.
Over every algebraically closed field, A has dimension 14 and radical
cube zero. The (1,1,1)-dimensional brick B with e_1=e_2=1 and all
other arrows zero has an open orbit and self-Ext^1 of dimension two,
but Filt_A(B) has no finite generator and is not functorially finite.
The wide subcategory L defined by invertible e_1,e_2 has open membership
loci in every dimension, but has an infinite semibrick of simple objects
of dimension (2,2,2) and is not functorially finite. Its one-simple Serre
subcategory Filt_A(B) already has non-open membership locus in dimension
(2,2,2), despite its open locus in dimension (1,1,1).

Evidence:

- [Open brick, unbounded extensions, and the upper-label family](2026-09-08-112049-open-brick-with-infinite-extension-category.md)
- [Open wide loci and the doubled-dimension family](2026-09-08-135845-open-wide-loci-and-the-first-doubled-dimension-obstruction.md)

Dependencies: finite-wide-category correspondence audited
in the evidence for 94.

##### 101. One self-extension direction at an open brick gives finite extension type

Status: proved/agent

Statement: Let B be a brick over a finite-dimensional algebra over an
algebraically closed field. If its orbit is open and
dim Ext^1_A(B,B)<=1, then Filt_A(B) has finitely many indecomposables
and is functorially finite. If I is the nilradical of the local ring
of the representation scheme at B and I^N=0, there is at most one
indecomposable of each Filt(B)-length, and every such length is at most
N. Hence a canonical brick of a bicompact torsion class whose homogeneous
wide category is not functorially finite has self-Ext^1 dimension at
least two. Covers with label of self-Ext^1 dimension at most one preserve
bicompactness when starting from a bicompact class.

Evidence:

- [Uniserial deformations and the local nilradical bound](2026-09-08-114446-one-self-extension-direction-and-open-orbits.md)

Dependencies: 92, 99 for the bicompact corollaries; Eriksen's uniserial
classification, with exact source locators in the evidence note.

##### 102. Uniserial subsets of canonical heart simples have finite extension type

Status: proved/agent

Statement: Let T be a bicompact torsion class over a finite-dimensional
algebra over an algebraically closed field, and H=T^perp*T[-1]. Let S
be any subset of the simples of H. If every row and column sum of
(dim Ext^1_H(B,C))_(B,C in S) is at most one, including its diagonal,
then Filt_H(S) has finitely many indecomposables. No restriction on
extensions to simples outside S is needed. When S is on one canonical
side, its underlying ordinary wide category is functorially finite.
When S is the full set of heart simples, H has finite representation
type and T is functorially finite. More generally, T is functorially
finite if the row-and-column condition holds separately within every
strongly connected component of the heart's Ext^1 quiver. Thus an Asai
counterexample requires internal incoming or outgoing Ext^1 total
multiplicity at least two in some strongly connected component.

Evidence:

- [Rigid cover contractions of unbounded uniserial cycles](2026-09-08-115804-uniserial-canonical-heart-blocks-are-finite.md)

Dependencies: 2, 4, 92, 93, 99, 101; Eriksen's classification audited in the
evidence for 101.

##### 103. Weyl injectivity and its finite strengthenings exclude bicompactness

Status: proved/agent

Statement: For the four-vertex Neeman–Ranicki–Schofield Weyl-localization
algebra, let F consist of modules on which e_1,e_2,e_3 are injective.
Over every infinite field, F contains an affine-line semibrick X_lambda
of dimension (1,2,2,3) with
sum_lambda dim Hom(X_lambda,N)<=dim N_1 for every N in F.
Consequently F is not generated as a torsion-free class by any finite
module, and T(M_0) is not cocompact, where
M_0=direct-sum_i coker(P_(i+1) --e_i--> P_i).
In characteristic zero let G have the Weyl fraction division ring at
each vertex, with identity e-arrows and the indicated Weyl generators
on the other arrows. For any finite M with Hom(M,G)=0 and any N in F,
all but finitely many X_lambda satisfy
Hom(M,X_lambda)=Hom(X_lambda,N)=0. Hence every finite M satisfying
T(M_0) contained in T(M) and Hom(M,G)=0 generates a compact torsion
class that is not cocompact.
The e-injectivity hypothesis cannot be removed from the fixed-family
conclusion, even for an open, rigid brick N with Hom(G,N)=0.

Evidence:

- [Polynomial flags and the uniform Hom bound](2026-09-08-122150-weyl-injectivity-class-has-no-finite-cogenerator.md)
- [Finite strengthenings retaining the Weyl division-ring module](2026-09-09-023312-finite-strengthenings-of-weyl-injectivity.md)

Dependencies: none; the exact algebra presentation and its source locator
are in the evidence note.

##### 104. Rigid contraction need not preserve the failure of a finite generator

Status: proved/agent

Statement: In the length category L of finite-dimensional nilpotent
representations of the two-vertex algebra with arrows a,b:1 -> 2,
c,d:2 -> 1 and relations ca+db=ac+bd=0, both simples are rigid and
L has no finite generator. Tilting at add(S_2) gives simples S_2[1]
and the universal extension E of S_1 by S_2^2; Filt(E)=add(E) is
semisimple. Thus a finite removed homogeneous category and a finite
remaining new-simple category do not force a finite generator for L.
The assertion holds over every field and concerns an infinite-dimensional
algebra, not an Asai counterexample in the campaign's finite-algebra scope.

Evidence:

- [Nilpotent two-cycle modules and the rigid universal extension](2026-09-08-123140-rigid-contraction-does-not-preserve-generator-failure.md)

Dependencies: the abstract heart lemma in the evidence for 92.

##### 105. Ambient second extensions can be arbitrarily larger than those of a bicompact heart

Status: proved/agent

Statement: For any heart H in a triangulated category D, the canonical
comparison Ext^2_H(X,Y) -> Hom_D(X,Y[2]) is injective. It need not be
surjective even for a semisimple bicompact HRS heart of a finite-dimensional
hereditary algebra. For the m-arrow Kronecker algebra, T=add(S_2) has
heart H=add(S_1 direct-sum S_2[-1]), with intrinsic Ext^2 zero but
Hom_(D^b(mod A))(S_1,S_2[-1][2])=k^m. The lower-cover move to 0
turns this space into Ext^1 in mod A. Thus the whole intrinsic heart
does not determine the extension directions of its next cover heart.

Evidence:

- [Second-extension comparison and the Kronecker family](2026-09-08-124503-ambient-second-extensions-survive-a-semisimple-heart.md)

Dependencies: none.

##### 106. Two-simple bicompact hearts admit a conditional dimension descent

Status: proved/agent

Statement: In a bicompact HRS heart with two simples U,D[-1], crossing
a smaller underlying label of dimension s through a functorially finite
homogeneous category changes the total dimension s+l to s+|l-a s|,
where a is the filtration length of the approximation object. The
move preserves functorial finiteness in both directions. If a=0 it
reaches an extreme heart; if 0<a s<2l it strictly decreases dimension.
Thus a sequence whose chosen labels are rigid and whose cross-Hom
dimensions are at most two proves functorial finiteness after finitely
many moves. At a minimum-dimension non-functorially-finite state in
such a cover component, two rigid labels would require
dim Hom_A(U,D)>=3. If both homogeneous label categories at the minimum
are functorially finite, both labels are sincere. Approximation
coefficients are unbounded even with cross-Hom dimension one in
functorially finite examples. No persistence of rigidity or of the Hom
bound under mutation is asserted.

Evidence:

- [Exchange dimensions and the finite descent criterion](2026-09-08-125118-two-simple-bicompact-dimension-descent.md)
- [Sincere minima and sharp large coefficients](2026-09-08-125758-sincere-minima-and-large-exchange-coefficients.md)

Dependencies: 4, 92; 99 and 101 for the non-finite homogeneous-category
alternative recorded in the evidence note.

##### 107. A one-simple open wide category can fail both approximation properties

Status: proved/agent

Statement: Over C there is a 21-dimensional acyclic radical-cube-zero
algebra A and a brick B with dim Ext^1_A(B,B)=3 such that W=Filt_A(B)
has open membership loci in every fixed-dimension representation variety
and has B as its only brick, but has neither a finite generator nor a
finite cogenerator and is neither covariantly nor contravariantly finite
in mod A. Its compact torsion class T(B) is not cocompact.
B is also a canonical lower label of the cocompact class where both
e-arrows are surjective. That class is not compact: it has a punctured-line
family X_t of canonical lower labels of dimension (1,1,0), with
sum_t dim Hom(M,X_t)<=dim M_2 for every M in the class.

Evidence:

- [Sklyanin modules and the finite-dimensional encoding](2026-09-08-141219-a-one-simple-open-wide-category-without-approximations.md)
- [The cocompact surjectivity class and its infinite lower boundary](2026-09-08-142551-sklyanin-surjectivity-has-an-infinite-lower-boundary.md)

Dependencies: Walton, arXiv:1107.2953v2, exact hypotheses and source
locators in the evidence; 82 and 99 for failure of cocompactness.

##### 108. Linear arrow fibres give a brick-orbit or infinite-semibrick dichotomy

Status: proved/agent

Statement: For A of Claim 107 and C=A/(e_1,e_2), fix a C-module R
and put L(R)=Hom_(3-Kronecker)(R_12,R_23), r=dim End_C(R), and
h=dim L(R). If L(R) contains a brick A-lift, then h>=r-1.
Equality gives a unique brick isomorphism class in that fibre;
strict inequality gives an infinite semibrick through each brick
lift, with all members restricting to R. Every open A-brick has
h=r-1. The e-zero lift is open over A if and only if R is open
over C and L(R)=0. In particular, a nonsincere e-zero brick with
open A-orbit is a vertex simple.

Evidence:

- [Linear lift spaces, orbit dimensions, and the zero section](2026-09-08-150117-linear-arrow-fibres-and-open-canonical-labels.md)

Dependencies: the presentation in 107; 99 for the application to
bicompact canonical labels.

##### 109. Point-summand lifts are interval bricks and cannot be bicompact labels

Status: proved/agent

Statement: For A and C of Claim 107, every A-brick whose underlying
C-module is a finite direct sum of objects R_p in Filt_C(Z_p)
has every R_p semisimple and is uniquely an interval I(p,n), n>=1,
with underlying module
direct-sum_(i=0)^(n-1) Z_(rho^(-i)p), each summand occurring once;
rho is the point correspondence R_(a,b)(p)q=0. All consecutive
e-links are nonzero. Each I(p,n) has dimension (n,n,n), has a
non-open A-orbit, and belongs to an infinite semibrick of such
intervals of the same length. None is a canonical bicompact label.

Evidence:

- [Nonperiodic point chains and the interval classification](2026-09-08-150857-point-summand-lifts-are-intervals-and-never-open.md)
- [Point extensions and the endomorphism of homogeneous thickenings](2026-09-08-151845-homogeneous-point-thickenings-cannot-create-brick-lifts.md)

Dependencies: 107 for the algebra and the audited Sklyanin nilpotence
theorem; 108 for the fibre dimension bound; 99 for the label exclusion;
Eriksen's one-simple uniserial classification, audited in the evidence.

##### 110. Every point-filtered brick lift belongs to a fixed-dimension infinite semibrick

Status: proved/agent

Statement: Let P_C be the extension closure of all C-point modules
Z_p for the algebras of Claim 107. Every A-brick restricting to
P_C belongs to an algebraic curve of pairwise nonisomorphic bricks
and to an infinite semibrick, both in its fixed dimension vector.
Its orbit is not open, its homogeneous wide category is not
functorially finite, and it is not a canonical bicompact label.
Its underlying C-module is a finite direct sum of the unique
objects J(p,n) uniserial in P_C with successive P_C-factors
Z_p,Z_(rho^(-3)p),...,Z_(rho^(-3(n-1))p), each once. More
generally P_C has, after compatible choices of formal coordinates,
a natural nilpotent parameter preserved by every e-lift; the
subcategory killed by it is equivalent to finite-support
representations of the disjoint oriented chains on rho^3-orbits.
There is an exact autoequivalence Sigma of P_C with
Sigma Z_p=Z_(rho p) and a natural identification
L(R)=Hom_C(R,Sigma R) for every R in P_C.

Evidence:

- [Local extension complexes and the compatible parameter](2026-09-08-153527-mixed-point-extensions-have-a-compatible-nilpotent-parameter.md)
- [Exact point shift and deformations of every e-gluing](2026-09-08-155158-point-filtered-lifts-cannot-be-bicompact-labels.md)

Dependencies: 107--109 for the algebra, point correspondence, and
homogeneous jet and point-resolution calculations; 99 for the
homogeneous-wide and canonical-label consequences of non-openness.

##### 111. Open Sklyanin bricks with simple top have an explicit finite list

Status: proved/agent

Statement: For A and B of Claim 107, write P_i and I_i for the
indecomposable A-projectives and A-injectives, and set
Q_12=P_1/rad^2(P_1). The complete list of open A-bricks with
simple top is S_1,S_2,S_3,P_1,P_2,Q_12,B. The only sincere
members are P_1 and B; dually the only sincere open bricks
with simple socle are I_3 and B.

Evidence:

- [The complete simple-top classification](2026-09-08-170248-open-bricks-with-simple-top-in-the-sklyanin-encoding.md)

Dependencies: 107 for A, B and the audited Sklyanin point curve
and relation-rank properties.

##### 112. Graded Sklyanin tails are rigid and have exact Hom formulas

Status: proved/agent

Statement: For A, B and S of Claim 107, put R=S[e] with e central,
deg e=deg x=deg y=deg z=1, and let M_n=(R_n,R_(n+1),R_(n+2))
with arrows acting by left multiplication. Set h_j=binomial(j+3,3)
for j>=0 and h_j=0 otherwise. For n,m>=0,
dim Hom_A(M_n,M_m)=h_(m-n) and Ext^1_A(M_n,M_m)=0.
Every M_n is a rigid open brick, is generated at vertex 1 and
cogenerated at vertex 3, and satisfies Hom(B,M_n)=Ext^1(B,M_n)=0
and dim Hom(M_n,B)=1; its nonzero map to B is epic. For n>=1,
pd_A M_n=id_A M_n=2. In any torsion pair (T,F) with B simple
in alpha(T), every M_n and every A-projective lie in F, and
all A-injectives lie in T. Each M_n embeds into a finite module
in Filt(B). If N embeds into such a module and Hom(B,N)=0,
then Hom(M_n,N)=0 for all sufficiently large n.

Evidence:

- [The graded tails and their Hom and Ext calculations](2026-09-08-201329-graded-sklyanin-tails-force-a-persistent-upper-label.md)
- [The placement statement and eventual Hom vanishing inside B-filtered modules](2026-09-08-210208-open-free-tail-lifts-and-the-persistent-upper-boundary.md)

Dependencies: 107 for A, B and its Hom complex;
Nevins--Stafford, arXiv:math-0310045v2, for the Koszul and AS
Gorenstein properties, with exact locators in the evidence.

##### 113. Open gradable free-tail lifts embed into B-filtered modules

Status: proved/agent

Statement: For A, B, C and S of Claim 107, set
P_i^C=(S_i,S_(i+1),S_(i+2)) for i>=-2, using left multiplication
and S_d=0 for d<0. Let N be an A-lift of a finite sum P of P_i^C.
If N is gradable with deg xyz=1 and deg e=0, and its Aut_C(P)-orbit
is open in the full space of e-arrow lifts, then N embeds into
a finite module in Filt(B).

Evidence:

- [Free-tail localization and the finite B-filtered embedding](2026-09-08-210208-open-free-tail-lifts-and-the-persistent-upper-boundary.md)

Dependencies: 107--108 for the algebras and linear lift fibres;
112 for the graded-tail algebra input.

##### 114. Open modules in the Hom--Ext perpendicular impose graded nilpotence

Status: proved/agent

Statement: Let A_m, B and S be as in Claim 115, put H=S^op,
and suppose Hom(B,U)=Ext^1(B,U)=0. There is a functorial graded
H-module Q_U, generated and related in degrees at most m-1, whose
degrees zero through m are the dual and vertex reversal of U.
Its e-lift space is Hom_H^gr(Q_U,Q_U(1)), with degree-one maps.
For M_n=(S[e]_n,...,S[e]_(n+m)), with regular multiplication arrows,
Hom_(A_m)(M_n,U)=D(Q_U)_(n+m). Thus U receives every M_n,
n>=0, exactly when Q_U is infinite-dimensional. If U is open,
every such degree-one endomorphism F satisfies F^b=0, where
b=sum_(j=2)^(m+1) dim U_j. If U is open and S_1 has a nonnilpotent
element, Q_U is generated in degrees at most m-2 and the combined
S_1-column U_2 -> U_3^(dim S_1) is injective.
If B is a lower canonical label of a bicompact pair (T,F),
every module supported on vertices m,m+1 with spaces k^d,k,
coordinate x-arrows and arbitrary e-arrow belongs to F,
where d=dim S_1>=1.
If {s in S:S_1 s=0}=0, every M_n belongs to F and some canonical
upper label has infinite-dimensional Q_U satisfying the same nilpotence
identity. Claim 115 excludes the canonical case whenever S is
infinite-dimensional.
For a canonical upper label U, the stronger identity F^(br)=0 holds
for every r-by-r matrix of degree-one endomorphisms of Q_U, for every
r>=1. Every finite product of degree-one endomorphisms has b-th power
zero as well.
For open U in the Sklyanin setting of Claim 107, m=2, U|C is
additionally cogenerated at vertex 3 and has no summand
(D S_j,D S_(j-1),D S_(j-2)), j>=0, with dual right-regular
S-action; if also U!=0, then 2<=pd_H Q_U<=3.

Evidence:

- [The canonical presentation, cofree Hom calculation and nilpotence on every lift](2026-09-08-211744-upper-sklyanin-labels-force-nilpotent-graded-endomorphisms.md)
- [Free graded summands, the final xyz-column and all dual-tail summands](2026-09-08-212635-nilpotence-forces-the-middle-simple-to-be-torsion.md)
- [Arbitrary relation degree, forced placements, and the failure of the quadratic witness in longer windows](2026-09-23-021543-graded-prolongation-in-arbitrary-relation-degree.md)
- [The stronger matrix identity and a checked generic cubic input](2026-09-23-023558-a-generic-cubic-sklyanin-augmentation-input.md)

Dependencies: 4 and 99 for canonical generation and openness;
107 and 112 for the additional Sklyanin conclusions;
Amiot--Oppermann, arXiv:1010.1129v1, for gradability,
with exact locators in the evidence.

##### 115. Canonical augmentation models are finite with matrix bounds

Status: proved/agent

Statement: Let k be algebraically closed and S be a connected graded
algebra with finitely many degree-one generators and a finite homogeneous
presentation. Let m>=2 bound the degrees of its defining relations,
and let A_m be the Beilinson truncation of S[e], with e central,
on m+1 vertices: its path space from i to j is S[e]_(j-i).
Let B have one-dimensional vertex spaces, identity e-arrows and zero
other arrows. If B is a lower or upper canonical label of a bicompact
torsion class, S is finite-dimensional. Moreover some integer b>=1
satisfies L^(br)=0 for all r>=1 and all L in M_r(S_1). Every product
of elements of S_1 has b-th power zero.
For a lower label B one can take b=sum_(j=2)^(m+1) dim U_j for any
canonical upper label U receiving rad B; use the dual bound for an upper B.
For d=dim_k S_1 and N>=br, the dual of S_N embeds into the space of
degree-N polynomial identities in d variables for M_r(k).
These conclusions have no quadratic or characteristic restriction.
Finiteness of S and existence of these bounds also hold if B is
replaced by its restriction to any vertex corner
containing both endpoints of A_m, or by the inflation of that restricted
brick along a surjection from another finite-dimensional algebra onto
the corner.
The finiteness conclusion also survives any finite sequence of the
projective source coinductions and injective sink inductions of Claim 132.

Evidence:

- [Open section orbits force finite graph algebras and exclude every infinite input](2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
- [The proper augmentation tail and the explicit matrix bound](2026-09-23-030924-the-proper-augmentation-tail-excludes-noetherian-inputs.md)
- [Endpoint corners, quotient transport and the quadraticized cubic encoding](2026-09-23-040809-canonical-labels-under-quotients-and-corners.md)
- [The graded dual obstruction from fixed-variable matrix identities](2026-09-23-054339-matrix-identities-forced-by-canonical-augmentation-inputs.md)

Dependencies: 4, 82, 99, 114, 129, 130, 132.

##### 116. A cubic augmentation brick has no approximations and cannot be a bicompact canonical label

Status: proved/agent

Statement: Over every algebraically closed field, let
S=k<x,y>/(x^3,y^3,x^2 y+x y x+y x^2,x y^2+y x y+y^2 x).
Every element of S_1 has cube zero, but S is infinite-dimensional.
Let A be the four-degree Beilinson truncation of S[e], with e central,
and let B have dimension (1,1,1,1), identity e-arrows and zero x,y-arrows.
Then dim A=38, B has an open orbit, dim Ext^1(B,B)=2 and
dim Ext^2(B,B)=4. The wide category Filt_A(B) is equivalent to
finite-dimensional augmentation-nilpotent S-modules and is neither
covariantly nor contravariantly finite. Its membership locus is not
open at B^3 in dimension (3,3,3,3). The brick B is neither a lower
nor an upper canonical label of any bicompact torsion pair,
regardless of the other labels or their dimensions.

Evidence:

- [The cubic construction and its projective-quotient boundary](2026-09-08-222411-a-cubic-augmentation-example-and-its-first-completion.md)
- [The deformation at B cubed and exclusion of every bicompact completion](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md)

Dependencies: 99 for open canonical wide loci, or 4 for the direct
finite-Hom-detection obstruction in the evidence.

##### 117. Two rigid controllers force the cubic relation map to be surjective

Status: proved/agent

Statement: For A and B of Claim 116, let D have dimension (0,2,1,2),
zero e-arrows, x_2,y_2 the coordinate projections, and x_3,y_3 the
coordinate inclusions. Let J have dimension (0,0,3,1), with the last
e,x,y arrows the coordinate projections. Then {B,D,J} is a semibrick
and D,J are rigid open bricks. Every U with
Hom(D direct-sum J,U)=Ext^1(D direct-sum J,U)=0 satisfies
Ext^2(B,U)=0 and (dim U_2,dim U_3,dim U_4)=s(31,16,6) for an
integer s>=0. If also Hom(B,U)=Ext^1(B,U)=0, then
dim U=s(38,31,16,6), and a nonzero such U has no open orbit.
These assertions hold over every algebraically closed field.

Evidence:

- [The joint perpendicular, coefficient-map surjectivity, and negative dimension form](2026-09-08-224859-two-rigid-cubic-controllers-force-a-negative-dimension-form.md)
- [Extraction of the homological statement without B-perpendicularity](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md)

Dependencies: 116 for A and B.

##### 118. Central and polynomial-identity criteria for finite canonical models

Status: proved/agent

Statement: Let k be algebraically closed and A finite-dimensional.
If Lambda is finite over a central commutative complete Noetherian local
k-algebra with residue field k, and E:fl Lambda -> mod A is exact and
fully faithful, let S be its simple images. Open membership of Filt_A(S)
at every object of add(S) in the reduced representation varieties forces
Lambda finite-dimensional. The same conclusion holds for such E into a
bicompact HRS heart H, if E sends simples to H-simples.
For a bicompact pair with canonical semibricks D,U, let C be either
Filt_A(S) for S contained in D or U, the finite-length part of H, or an
ordinary wide category with finitely many simples containing D and U.
Then C has a unique complete basic algebra model Gamma with finite radical
quotients. Every continuous PI quotient of Gamma is finite-dimensional;
so is every continuous quotient presented by a finite completed quiver
with finitely many monomial path relations. Gamma itself is finite-dimensional
if it is PI or has a monomial presentation. In the first case for C this
makes C functorially finite; in either of the other two cases it makes T
functorially finite. In the ordinary wide case containing D and U, one
also has C=mod A. No Noetherian assumption on Gamma is needed.

Evidence:

- [The central lattice, formal family, and quotient obstruction](2026-09-08-234848-central-finiteness-forces-finite-canonical-wide-categories.md)
- [The derived limit and the entire bicompact heart](2026-09-09-000718-central-finiteness-controls-the-whole-bicompact-heart.md)
- [The prime quotient and the polynomial-identity criterion](2026-09-09-004110-polynomial-identities-force-finite-canonical-models.md)
- [Existence and uniqueness of the exact complete basic models](2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md)
- [Finite relation spaces and removal of the monomial finite-list hypothesis](2026-09-09-011233-ambient-second-extensions-bound-complete-model-relations.md)
- [Finite canonical generators control any ordinary wide category containing them](2026-09-09-032455-asai-for-all-tame-algebras.md)

Dependencies: 2, 4 for the canonical HRS heart and simple occurrence;
93 for finite projective generation detecting the entire heart;
96 for reflection from a finite ordinary wide model;
99 for open canonical wide loci; 119 for finite presentation of the models;
Stacks Project, Lemma 10.160.11,
Tag 032D, for the central parameter; Rowen, *On Rings with Central
Polynomials* (1974), Theorem 2.10, for intersection with the center,
and Simson, *Coalgebras, comodules, pseudocompact algebras and tame
comodule type* (2001), for realization, with exact scope and locators
in the evidence.

##### 119. Ambient second extensions bound the relations in complete semibrick models

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field,
H a heart in D^b(mod A), S={S_1,...,S_r} a finite semibrick in H, and
C=Filt_H(S). Its complete basic algebra model Gamma has a presentation
Gamma=k[[Q]]/I, with Q finite, I closed and contained in the square of the
arrow ideal. With right-module path conventions, I has a minimal
topological generating set of uniform formal relations, with exactly
dim Ext^2_C(S_i,S_j) relations from i to j. This number is at most
dim Hom_(D^b(mod A))(S_i,S_j[2]). Thus Gamma is topologically finitely
presented. If its presentation is monomial, its set of minimal forbidden
paths is finite.

Evidence:

- [The relation-space calculation, finite-length comparison and ambient bound](2026-09-09-011233-ambient-second-extensions-bound-complete-model-relations.md)
- [Existence of the complete basic model](2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md)

Dependencies: 105 for the ambient degree-two injection; Simson,
*Coalgebras, comodules, pseudocompact algebras and tame comodule type*
(2001), Theorem 4.3 and Proposition 5.9, for duality and realization,
with exact locators in the evidence.

##### 120. Infinite complete algebras have PI quotients or small wild corner quotients

Status: proved/agent, using proved/literature inputs

Statement: Let k be algebraically closed, of arbitrary characteristic,
and Gamma an infinite complete basic k-algebra with finitely many simples
and finite-dimensional radical quotients. If Gamma has no infinite
continuous PI quotient, it has an infinite continuous prime quotient
Lambda whose nonzero closed ideals are cofinite and whose every nonzero
primitive corner has a continuous wild local quotient of dimension four
or five, with radical cube zero. Each such quotient factors through a
corner of some finite radical quotient of Lambda.
If every Gamma/J(Gamma)^n is tame, Gamma instead has an infinite continuous
prime PI quotient and an infinite continuous quotient finite free of
positive rank over a central k[[t]], with t in its radical. No Noetherian
or finite-presentation hypothesis is imposed on Gamma.

Evidence:

- [The prime quotient, complete corner, and Ringel classification argument](2026-09-09-032455-asai-for-all-tame-algebras.md)
- [The explicit small wild quotients in every surviving primitive corner](2026-09-09-042803-small-wild-quotients-in-every-prime-corner.md)

Dependencies: the algebraic prime-quotient and central-parameter reduction
in the evidence for 118; Ringel, *The representation type of local algebras*
(1975), Theorems (1.2), (1.4), with exact scope and locators in the evidence.

##### 121. Tau-tilting-finite algebras have monic targets of lengths four and five

Status: proved/agent, using checked literature inputs

Statement: Over every algebraically closed field there are two-simple,
tau-tilting-finite algebras with `D,U[1]` in a two-term simple-minded
collection, `Hom_A(U,D)=k f` with f monic, and universal left
`Filt(D)`-approximations `U -> E` of the following types:
a 19-dimensional algebra with relative length four and
`End(E)=k[epsilon]/(epsilon^2)`; and a 37-dimensional algebra with
relative length five and `End(E)=k[r]/(r^3)`. In the second case the
endomorphism rings of the successive relative quotients are k,
the dual numbers, the dual numbers, `k[r,s]/(r,s)^2`, and `k[r]/(r^3)`.
Thus the simultaneous quotient tests in Claim 41 do not imply a
filtration-length bound of four.

Evidence:

- [The algebra family, complete brick classification and canonical approximation](2026-09-09-060303-quotient-tests-and-a-length-four-finite-boundary.md)
- [The alternating family, string classification and orbit inequality](2026-09-09-063831-an-alternating-length-five-finite-boundary.md)

Dependencies: 4 for the canonical-label interpretation; Wang,
*Tau-tilting finiteness of two-point algebras II*, arXiv:2206.00239v2,
for the one-arrow finiteness criterion; Butler–Ringel, *Auslander-Reiten
sequences with few middle terms and applications to string algebras*
(1987), for the string classification, with exact locators in the evidence.

##### 122. Monic boundary evaluation transfers bricks from a one-point extension

Status: proved/agent

Statement: Let D,U be lower and upper canonical labels of a torsion pair
over an algebraically closed field, with `Hom_A(U,D)=k f` and f monic.
For every `X in C=Filt(D)`, evaluation `U tensor_k Hom_A(U,X) -> X`
is monic. If C is functorially finite, identify it with `mod Gamma`
and let E represent `Hom_A(U,-)` there. For the one-point extension
`B=Gamma[E]` with new source simple S, there is an exact fully faithful
functor `S^perp -> mod A`, where `S^perp={M:Hom_B(S,M)=0}`.
All B-bricks except S belong to this subcategory. Hence an infinite
semibrick in mod B gives one in mod A, and brick finiteness of A implies
brick finiteness of B. Replacing Gamma by `Gamma/ann_Gamma(E)` preserves
all B-bricks and their Hom spaces. If E is uniserial of length a,
the resulting one-point extension has dimension at most `2+a(a+1)/2`.
No closure under ambient A-extensions or all-wide-ff transfer is asserted.

Evidence:

- [Evaluation, the exact embedding and the faithful local reduction](2026-09-09-064040-monic-evaluation-and-one-point-brick-transfer.md)

Dependencies: 4, 90.

##### 123. Rigid upper labels bound the relations of a canonical approximation

Status: proved/agent

Statement: In Claim 122's setting with C functorially finite, put
`r=dim Ext^1_Gamma(E,D)` and `h=dim Ext^1_A(U,U)`. If pushout along
`f:U -> D` is injective on `Ext^1_A(U,U)` and `r>=h+2`, mod A has an
infinite semibrick of dimension vector dimvec D. In particular, if U is
rigid and mod A has no infinite semibrick, the kernel of the
Gamma-projective cover of E is cyclic or zero. In that case E is
uniserial, Gamma has at most two loops if E is nonsimple, and at most
one loop if E is simple. These assertions hold over every algebraically
closed field and have dual versions at epic right boundaries.

Evidence:

- [The first quotient, the relation-space injection and the loop bound](2026-09-09-071910-approximation-relations-and-rigid-upper-labels.md)

Dependencies: 4, 37, 90, 122.

##### 124. Canonical auxiliary algebras are brick-finite at unbounded target length

Status: proved/agent

Statement: Over every algebraically closed field and for every a>=2,
the local algebra Gamma_a of upper triangular a by a matrices with
constant diagonal has a faithful uniserial natural module E_a of length a.
Its one-point extension Gamma_a[E_a] has exactly a+2 bricks and dimension
`2+a(a+1)/2`. Every quotient of E_a of length at least two has dual-number
endomorphism ring, while `dim Ext^1_Gamma_a(E_a,k)=a-2`. These data occur
as a monic canonical approximation with rigid upper label in an algebra
A_a of dimension `3+2(a-1)^2`. For every a>=4, A_a has an infinite
semibrick of dimension vector (1,1). Thus brick finiteness of the
auxiliary algebra, even for actual canonical data, neither bounds the
target length nor implies ambient brick finiteness.

Evidence:

- [The complete brick classification, canonical realization and certificate](2026-09-09-072024-unbounded-brick-finite-auxiliary-models.md)

Dependencies: 4 for canonical-label terminology; the DIJ brick-finiteness
criterion for the equivalent tau-tilting-finiteness assertion in the evidence.

##### 125. Mixed self-extensions force pencils and constrain long approximations

Status: proved/agent

Statement: Let D,U be lower and upper canonical labels over an
algebraically closed field, with `Hom_A(U,D)=k f` and f monic. Choose
nonzero self-extensions xi of D and zeta of U with `f^*xi=0=f_*zeta`,
represented by `0 -> D -> E_D -> D -> 0` and
`0 -> U -> E_U -> U -> 0`. There is a well-defined obstruction
`omega(xi,zeta) in Ext^1_A(U,D)`, vanishing exactly when a map
H:E_U -> E_D induces f from the subobject U to the quotient D.
If it vanishes, mod A has an infinite semibrick of dimension vector
`2 dimvec D-2 dimvec U`. In particular Ext^1_A(U,D)=0 suffices.
The dual assertion holds for epic f. A tau-tilting-finite algebra of
dimension eleven realizes both killed kernels with dimension one and
a nonzero omega spanning Ext^1_A(U,D). Its next canonical mutation label
is rigid; the following label has self-extension dimension two. The
segment has exchange coefficients 2,1,3. Thus neither simultaneous
nonvanishing of the killed kernels nor monotonic propagation of label
self-extension dimensions gives an infinite-semibrick criterion.
In Claim 38's rank-two chain, absence of an infinite semibrick and two
adjacent exchange coefficients greater than one force a nonzero such
class and hence Ext^1_A(U,D)!=0.
More generally, for either type of f, let E in Filt(D) have simple
relative top D, length greater than one, and top projection p. Any
g:U -> E with p g=f has `Ext^1(U,U) -> Ext^1(U,E)` injective unless
an infinite semibrick exists. This applies to all nonsimple relative
quotients of E. If g is a monic universal left approximation with
cokernel W and no infinite semibrick exists, then
`End(E)/(k 1_E) -> Hom(U,W)`, `[a] -> q a g`, is a vector-space
isomorphism. On Claim 38's chain, every coefficient a_i>1 therefore gives
`dim Hom(B_(i+1),B_(i-1))=dim End(E_i)-1`; pullback also injects
`Ext^1(B_(i-1),B_(i-1))` into `Ext^1(E_i,B_(i-1))`.
For monic f and a uniserial universal target E, the same vector-space
isomorphism holds for every nonsimple quotient E_i and its cone C_i;
in particular dim Hom(U,C_2)=1. All assertions hold in every characteristic.

Evidence:

- [The obstruction, compatible-lift pencil and finite countermodel](2026-09-09-075328-both-boundary-kernels-and-the-mixed-lift-obstruction.md)
- [The first-quotient formula and long-approximation injections](2026-09-09-124853-long-approximations-preserve-self-extensions.md)
- [The finite mutation segment and failure of self-extension propagation](2026-09-09-125543-mixed-obstruction-through-a-rigid-mutation.md)
- [Two-layer detection and all nonsimple quotient targets](2026-09-09-130154-two-layer-detection-of-extension-loss.md)

Dependencies: 4, 38, 40 for the chain consequence; the finite-family
classification in the evidence for 121 to certify tau-tilting finiteness
of the eleven-dimensional example.

##### 126. Brick quotients of one copy detect tau-rigidity

Status: proved/agent

Statement: For any finite-dimensional algebra A over an algebraically
closed field and module M, M is tau-rigid if and only if
Ext^1(M,I)=0 for every stable brick quotient I of M. If M is not
tau-rigid, the least dimension of a quotient Q with Ext^1(M,Q)!=0
equals the least positive rank of a map M->tau M. The quotients
attaining this minimum form a semibrick and are stable for integral
weights. If M is ordinarily rigid, they are annihilated by soc(A_A)
and have dimension at most max_I dim_k(I/soc I), over indecomposable
right injectives I. Thus a finite set of stable bricks detects failure
of tau-rigidity for all rigid modules whenever A is brick-discrete or
A/soc(A_A) is brick-finite. These assertions use finite right modules
and hold in arbitrary characteristic. For a rigid non-tau-rigid brick
B, a minimum witness I is a proper quotient, with Hom(I,B)=0. Over an
algebraically closed field, absence of an infinite semibrick and
`dim Hom(B,I)>=2` then force Ext^1(I,B)!=0 as well.
The quotients I of M with Ext^1(M,I)!=0 and zero Ext^1 from M to
every proper quotient of I form a monobrick: every nonzero morphism
between them is monic. Pushout along such a morphism is surjective on
Ext^1(M,-). If no infinite semibrick exists, this monobrick is finite;
its minimal members under embeddings form a semibrick and every member
receives a monomorphism from one of them.

Evidence:

- [Single-copy reduction and the minimal-witness proof](2026-09-09-132301-brick-quotients-detect-tau-rigidity.md)
- [Quotient-minimal monobricks and their minimal semibricks](2026-09-09-135351-minimal-witness-monobricks-and-universal-extensions.md)
- [Stable minimum witnesses, the uniform bound and the socle quotient](2026-09-28-182124-bounded-stable-quotients-detect-failure-of-tau-rigidity.md)

Dependencies: 34 for the reverse-extension consequence;
[brick-conjectures:52](../../brick-conjectures/CLAIMS.md#52-minimum-images-of-maps-to-the-auslander--reiten-translate-are-stable-bricks);
the standard
Ext/Fac criterion with an exact source locator in the evidence note.

##### 127. Universal quotient extensions give exact covering-module tests and size bounds

Status: proved/agent

Statement: Let B be a brick over an algebraically closed field and let
Sigma={I_j} be a finite semibrick of proper brick quotients of B, with
r_j=dim Ext^1(B,I_j)>0. Put N=direct-sum I_j^(r_j), and let
0 -> N -> E -> B -> 0 represent bases of these extension spaces.
Then E is indecomposable, End(E)=k direct-sum Hom(B,N) with square-zero
radical, and (rad End(E))E=N. It is tau-rigid exactly when, for every
brick quotient Q of B, pushout Hom(N,Q) -> Ext^1(B,Q) is surjective
and Yoneda multiplication Ext^1(N,Q) -> Ext^2(B,Q) is injective.
If tau-rigid, E has DIJ brick B. In a minimal Enomoto counterexample,
for any infinite family of such tau-rigid E with distinct faithful B,
there is epsilon>0 such that dim B and dim N are both at least
epsilon dim E outside a finite set. This also applies to minimal AHS
counterexamples. The construction is not asserted to produce every
DIJ covering module.
The two tests are independently necessary even for algebras with exactly
three bricks. There are two-simple tau-tilting-finite algebras with a
rigid B and a unique detecting proper brick quotient I for which all
first tests hold but second-extension injectivity fails. Iterating
universal extensions by I can require arbitrarily many steps as the
algebra varies while its number of bricks remains three.
Separately, an 11-dimensional algebra has a faithful stable rigid brick
B whose unique minimum witness I is stable, yet its universal extension
E has pd E=1, Ext^1(E,I)=0 and Ext^1(E,B)=Ext^1(E,E)=k. These module
assertions hold over every field. Over an algebraically closed field,
that algebra has infinitely many nonrigid stable bricks of one dimension,
so this faithful obstruction
does not settle the extension test under E-finiteness or cofinite rigidity.

Evidence:

- [Endomorphisms, exact extension tests and the quadratic size restriction](2026-09-09-135351-minimal-witness-monobricks-and-universal-extensions.md)
- [Independent failures of the tests and the necessary filtered kernels](2026-09-09-141035-both-universal-extension-tests-are-essential.md)
- [Failure for a faithful stable rigid source and its minimum stable witness](2026-09-28-191702-faithful-stable-bricks-do-not-repair-universal-extension.md)

Dependencies: 32–33, 91 for the counterexample size restriction; 126 for
the reduction of the Ext tests to brick quotients.

##### 128. Algebraically closed scalar extension preserves all-wide approximation

Status: proved/agent

Statement: Let K/k be an extension of algebraically closed fields and A a
finite-dimensional k-algebra. Every wide subcategory of mod A is
functorially finite if and only if the same holds for mod A_K. Existence
of an infinite semibrick and brick-finiteness are also invariant. If A has
finitely many bricks in each dimension, scalar extension gives bijections
on bricks and semibricks and an order isomorphism on wide subcategories,
preserving and reflecting functorial finiteness. Thus the Enomoto and AHS
assertions for a fixed algebra are invariant under K/k.

Evidence:

- [Orbit descent and finite projective generators](2026-09-22-215841-algebraically-closed-extension-and-wide-approximation.md)

Dependencies: 6 for the fixed-dimension semibrick theorem; the finite
ring-epimorphism correspondence cited in the evidence.

##### 129. Idempotent inverse images preserve approximation and bicompactness

Status: proved/agent

Statement: Let A be finite-dimensional over any field, e an idempotent,
B=eAe and E(X)=eX on finite left modules. For every full replete additive
subcategory C of mod B, C and E^{-1}(C) have equivalent covariant,
contravariant and functorial finiteness. Inverse images of wide categories
are wide, and E^{-1} identifies the wide subcategories of mod B with
those of mod A containing all modules killed by e. Its inverse is
W->E(W). On torsion classes, E^{-1} preserves and reflects compactness,
cocompactness and functorial finiteness. If (T,F)=(T_B(M),F_B(N)), the
lifted pair has finite generators Ae tensor_B M direct-sum A/AeA and
Hom_B(eA,N). Thus an Asai counterexample in a corner gives one over A.
For a semibrick S, basic A and a vertex idempotent e, the simple objects
of E^{-1}(Filt_B S) are the intermediate extensions c(S) together with
the ordinary simples killed by e, where
c=image(Ae tensor_B - -> Hom_B(eA,-)).
If T is bicompact with canonical semibricks D,U, the canonical boundaries
of E^{-1}(T) are c(D) union the ordinary simples killed by e, and R(U),
where R=Hom_B(eA,-). Dually, the lift defined by E^{-1}(T^perp) has
canonical boundaries L(D) and c(U) union those ordinary simples,
where L=Ae tensor_B -.

Evidence:

- [Pushout and pullback approximations, torsion controllers and simple objects](2026-09-22-223901-idempotent-corners-and-wide-approximation.md)
- [The exact two canonical boundaries of each lift](2026-09-23-040809-canonical-labels-under-quotients-and-corners.md)
- [The interval correspondence above the Serre kernel](2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)

Dependencies: 4 for the canonical-semibrick identification; adjunction
and intermediate-extension arguments are included in the evidence.

##### 130. Open source-brick boundary models have finite graph coefficients

Status: proved/agent

Statement: Let A be finite-dimensional and basic over an algebraically
closed field, with a loopless source 1. Let B=P_1/K be a brick with
dim B_1=1, put V=rad B, and let C be the algebra deleting vertex 1.
Suppose Filt_A(B) is k-linearly and exactly equivalent to the finite-length
continuous modules over a separated radical-adically complete local
algebra Lambda with residue field k and finite-dimensional radical quotients.
For every module U with an open orbit and Hom_A(B,U)=Ext_A^1(B,U)=0, put L=U|_C,
H=Hom_C(K,L), W=Hom_C(V,L), h=dim H and w=dim W. Its natural Hom
embedding has graph matrix X in Mat_(h by w)(rad Lambda), whose entry
span I satisfies I^2 subset I, dim I<=hw and I^(hw+1)=0. The linear
coefficient of X along q in Ext_A^1(B,B)=Hom_C(K,V) is precomposition
i_q:W->H. If q |-> i_q is injective, Lambda=k+I and dim Lambda<=1+hw.
If j!=1, dim B_j=1 and a path p:1->j acts nontrivially on B, normalize
that fibre by p. For every path or path combination q:1->j write
q_N(n)=p_N(n lambda_q) on the filtered model. If some f in W has
f_j!=0, every such lambda_q belongs to k+I; in particular
(lambda_q-B(q)/B(p))^(hw+1)=0.
If every scalar nilpotent in Lambda has zero radical-linear part,
all i_q vanish; this includes models without nonzero nilpotents and
left noetherian models of finite left global dimension.
Consequently, if V!=0, Lambda is infinite-dimensional and every nonzero
K->V is epic, B cannot be a canonical lower label of a bicompact class.
One epimorphism suffices under the scalar-nilpotent condition instead.
There is a dual upper assertion. Both localized cubic and singular
elliptic encodings have no bicompact completion retaining B on either side.
Independently, if C is hereditary and Ext_C^1(V,L)=0, all i_q vanish
without a hypothesis on nilpotents in Lambda. With K->V epic, an open
receiving U therefore cannot have injective dimension at most one.

Evidence:

- [The finite graph algebra, tangent detection, and canonical consequences](2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
- [The natural action over the completion and the checked scalar trace theorem](2026-09-23-083202-regular-completions-exclude-localized-augmentation-labels.md)
- [Hom and Ext actions with equal linear traces over a hereditary tail](2026-09-23-092114-hereditary-tail-euler-traces.md)
- [Extension from open bricks to arbitrary open modules](2026-09-23-101640-projective-source-reflections-preserve-boundary-exclusions.md)
- [Full formal path ratios, including higher-order terms](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)

Dependencies: 4 for cross Hom--Ext vanishing and the proper-submodule
condition; 99 for open canonical orbits; Lenzing's Satz 5 for the
noetherian finite-global-dimension consequence, as checked in the evidence.

##### 131. Singular elliptic domains supply augmentation inputs with nonzero nilpotent traces

Status: proved/agent

Statement: Over C there is an explicit connected graded quadratic
noetherian domain R, with dim R_n=4n for n>=1 and only the augmentation
finite-dimensional simple, whose augmentation completion Lambda has a
two-by-two square-zero matrix with nonzero trace in rad Lambda/(rad Lambda)^2.
Lambda is a noetherian domain of infinite left and right global dimension.
The two localized finite encodings in the evidence, of dimensions 37 and
36, have an augmentation brick B with Ext^1(B,B)=C^4. Its open wide category
Filt(B) is equivalent to the finite-length continuous modules over Lambda
and is not functorially finite. Claim 130 excludes bicompact completions
retaining B on either canonical boundary.

Evidence:

- [The quadratic elliptic presentation, finite-simple proof and square-zero matrix](2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md)
- [Finite QPA input checks over Q](../../../results/brick-semibrick-bicompact/singular-elliptic-input.md)
- [The obstruction to bicompact completion](2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)

Dependencies: 130; the checked elliptic translation in the evidence;
Polishchuk's quadraticity theorem and the sigma-ample tails theorem, with
exact versions and hypotheses checked in the proof; Lenzing's theorem
as checked in the evidence for 130.

##### 132. Projective source reflections preserve bicompact boundaries

Status: proved/agent

Statement: Let C be finite-dimensional over any field, P a finite-dimensional
projective right C-module, P*=Hom_C(P,C), E(N)=Hom_C(P,N), and
A_+=[[k,P],[0,C]], A_-=[[C,P*],[0,k]]. Let S,S' be their new simples.
Derived source reflection gives a bijection between torsion pairs over A_+
with S in the torsion half and pairs over A_- with S' in the torsion-free
half. It preserves and reflects bicompactness and functorial finiteness.
Writing r(M) for the reflected module when the combined source map of M
is injective, its canonical boundaries satisfy
D'={r(B):B in D, B!=S} and
U'={r(U_0):U_0 in U} union ({S'} if S in D, otherwise empty).
For every C-brick B, a bicompact completion retaining the coinduced
R(B)=(E(B),B,id) over A_+ on either boundary implies one retaining B
over C on that same boundary. The dual implication holds for the
induced L(B)=(B,E(B),id) over A_-. Thus nonexistence of such a completion
survives any finite sequence of these projective source coinductions
and injective sink inductions, including free identity prefixes or suffixes
of the excluded augmentation bricks.

Evidence:

- [The cone reflection, heart transport, and quotient-label argument](2026-09-23-101640-projective-source-reflections-preserve-boundary-exclusions.md)

Dependencies: 2 and 4 for the intrinsic heart and canonical-label criteria;
82 for bicompact quotient restriction retaining supported labels.

##### 133. Multiplicity-free uniserial canonical labels have trivial reduced models

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field
of arbitrary characteristic. Let B be uniserial with pairwise distinct
simple composition factors, and suppose Filt_A(B) is k-linearly and
exactly equivalent to finite-length continuous modules over a separated
radical-adically complete local algebra Lambda with residue k and
finite-dimensional radical quotients. If Lambda has no nonzero nilpotent
elements and B is a canonical lower or upper label of a bicompact torsion
pair, then Lambda=k and Ext_A^1(B,B)=0. No initial source condition,
noetherianity or finite-global-dimension assumption is required.

Evidence:

- [Formal path ratios, faithful reduction and successive finite arrow contractions](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)

Dependencies: 130; 4 and 99 for canonical perpendicularity and openness;
82 for bicompact restriction to the annihilator quotient.

##### 134. Projective-injective prefixes preserve canonical boundary exclusions

Status: proved/agent

Statement: Let H,C be finite-dimensional bound-quiver algebras over any
field. Let s,t be distinct source and sink vertices of H with
e_s H isomorphic to D(H e_t), and choose any vertex z of C. Glue t to z,
retaining both presentations and imposing no further mixed relations, to
obtain A. For a C-module N, define Delta(N) by its C-part N and H-part
N_z tensor_k e_s H. This functor is exact, fully faithful and
extension-closed. If Delta(B) is a canonical lower or upper label of
a bicompact pair over A, B is a label on the same boundary of a
bicompact pair over C. For a nonzero path p:s->t, the wide subcategory
where p is invertible is equivalent to mod C x mod(H/H(e_s+e_t)H).
The theorem applies in particular to incidence prefixes of arbitrary
finite posets having a least and a greatest element.

Evidence:

- [The perfect path pairings, finite product category and torsion restriction](2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md)

Dependencies: 4 for canonical-label properties; 82 for the zero-component
quotient case. The finite-adjoint restriction argument is recalled in the evidence.

##### 135. A finite-generator test certifies upper canonical labels

Status: proved/agent

Statement: Let A be finite-dimensional over any field, M a finite module,
T=T(M), and U a brick. If Hom_A(M,U)=Ext_A^1(M,U)=0 and every nonzero
proper quotient of U belongs to T, then U is an upper canonical label
of T. When U has simple socle S, it suffices to check U/S in T.
An infinite family of nonisomorphic bricks meeting this criterion for
one M proves that T(M) is not cocompact. Dually, if F=F(N),
Hom_A(U,N)=Ext_A^1(U,N)=0 and every nonzero proper submodule of
the brick U belongs to F, then U is a lower canonical label of
^perp N. With simple top, it suffices to check rad U in F.

Evidence:

- [The torsion-radical proof and an explicit infinite upper-label family](2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md)

Dependencies: 4 for finiteness of the upper boundary of a bicompact
pair; the minimal-extending characterization is identified in the evidence.

##### 136. Projective generators of canonical wide subcategories reduce rank

Status: proved/agent

Statement: Let A be finite-dimensional over k with n simple isomorphism
classes. Let a nonzero wide W have r simple objects and a finite
intrinsic projective generator P. Put F={X:Hom(P,X)=0} and
E={X:Hom(P,X)=Ext^1(P,X)=0}. Without a projective-dimension bound,
E has a finite reflector L with dim L(M)<=c(P) dim M, where
c(P)=1+(dim P)(dim Omega P). On F its unit is monic, with quotient
Phi(Ext^1(P,X)), for the exact equivalence Phi:mod End(P)^op->W.
It is fully faithful on the two-sided Hom perpendicular to W.
With its inherited exact structure, E always has the finite
projective generator G=L(A); Hom(G,-) identifies it with a full
resolving subcategory of a finite module category, and
dim End(G)=dim G<=c(P) dim A.
For 0->X->Y->Z->0 in F, the reflected sequence is left exact
with cokernel Phi(im[Ext^1(P,Z)->Ext^2(P,X)]).
E is wide exactly when reflection is exact on F. In that case
T_A(W) is functorially finite and E is exactly equivalent to
mod Gamma for a finite-dimensional Gamma with n-r simple classes.
If a finite semibrick D contains the simple objects D_0 of W, the
pair with T=T_A(D) restricts to E, preserving and reflecting both
bicompactness and functorial finiteness whenever E is wide. Its lower
labels are the universal extensions R^+ by W of R in D outside D_0;
its upper labels
are unchanged when bicompact. Exactness also gives injection on first
extensions on the two-sided Hom perpendicular. The dual uses a finite
intrinsic injective cogenerator and its left Hom--Ext perpendicular.
A minimum-rank Asai counterexample has no such nonempty canonical
wide block with wide perpendicular. The conditions pd_A P<=1, or
id_A I<=1 dually, suffice but are not necessary. Under pd_A P<=1,
intersection V->V intersect E also order-embeds the wide subcategories
containing W into wide(E), with V=wide_A(W union (V intersect E));
brick-finiteness of Gamma then makes this interval finite.
Faithfulness of P does not ensure abelianness or a rank drop:
over every algebraically closed field the 19-dimensional brick-finite
algebra of Claim 89 has W=add(B) with B faithful and rigid, but E
is not abelian and K_0(E)->K_0(mod A) is surjective for its inherited
exact structure. The module assertions hold over every field.
Maximality does not suffice either: in characteristic zero, two or
three, the same algebra has a maximal three-element rigid semibrick
with faithful sum whose Hom--Ext perpendicular is nonabelian and
whose exact Grothendieck-group image has rank four, exceeding n-r=3.

Evidence:

- [Perpendicular transport and exclusion of the tail-injective enlargement](2026-09-23-122910-exceptional-perpendicular-transport-and-the-tail-injective.md)
- [Automatic finite models, exact rank drop and approximation equivalence](2026-09-23-125020-exceptional-reduction-preserves-approximation-and-drops-rank.md)
- [Finite canonical wide subcategories and their projective generators](2026-09-23-130504-removing-finite-canonical-wide-subcategories.md)
- [Reconstruction of every wide supercategory in the perpendicular](2026-09-23-160520-wide-supercategories-are-determined-in-the-perpendicular.md)
- [Finite reflection, its exact defect and rank drop whenever the perpendicular is wide](2026-09-29-022547-finite-wide-reflections-without-projective-dimension-bounds.md)
- [Finite exact generators and a faithful nonabelian perpendicular retaining every ambient rank](2026-09-29-030151-faithful-wide-generators-can-have-nonabelian-perpendiculars.md)
- [A maximal rigid semibrick with nonabelian perpendicular and excessive Grothendieck rank](2026-09-29-043006-maximal-semibricks-can-have-nonabelian-perpendiculars.md)

Dependencies: 4 for the finite canonical semibricks and their cross
Hom--Ext vanishings; the Asai dictionaries identified in the new
evidence note; 89 for the faithful brick-finite algebra. The earlier
individual-label exclusions also use 99.

##### 137. Integral completeness is finite with finitely many nonconvex wall directions

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field
of arbitrary characteristic. Suppose the walls whose exchange triangles
have at least three indecomposable middle summands, counting multiplicities,
span only finitely many distinct hyperplanes. If the g-fan contains every
integral point of K_0(proj A), then A is brick-finite. Thus Demonet, Enomoto
and the all-wide approximation implication hold in this class, including
all pairwise g-convex algebras. Integral completeness and the finite
hyperplane condition each pass to every Jasso reduction.
Under the finite-hyperplane condition, brick infinitude yields a generic
grain and a generic brick, and infinitely many pairwise Hom-orthogonal,
ordinarily nonrigid bricks of one dimension vector stable for one
integral weight, without a tameness hypothesis.
Consequently cofinite ordinary rigidity forces brick finiteness for
all algebras with at most three simple classes. No unrestricted
campaign target is resolved.

Evidence:

- [Integral reduction, continuity at missing directions and the convex-height proof](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md)
- [Finitely many exceptional directions and the rank-three rigidity consequence](2026-09-23-184522-finitely-many-nonconvex-wall-directions.md)
- [E-tame brick families, generic grains and ordinary rigidity in rank three](2026-09-24-045613-e-tame-rank-three-rigidity-and-brick-families.md)
- [Generic-grain extraction without E-tameness](2026-09-24-053738-free-division-rings-produce-generic-grains.md)
- [Removing E-tameness using the audited stable-family theorem](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)

Dependencies: the source results identified in the evidence; 7 for the
previously audited infinite-semibrick implication; 139 for extraction from
any nonrigid integral class; the mutation formula in
[brick-conjectures:50](../../brick-conjectures/CLAIMS.md#50-cofinite-ordinary-rigidity-forces-brick-finiteness-in-rank-two);
[brick-conjectures:53](../../brick-conjectures/CLAIMS.md#53-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).

##### 138. Two-sided brick approximations recover the intrinsic local algebra

Status: proved/agent

Statement: Let B be a brick over a finite-dimensional algebra over an
algebraically closed field of arbitrary characteristic. Suppose T_A(B)
and F_A(B) are functorially finite, with respective indecomposable
tau-rigid and tau-inverse-rigid generators M and N. The reflection
M->P into W=Filt(B) is epic onto its projective cover of B, and the
coreflection I->N is monic from its injective hull. They induce
surjections End(M)->End_W(P) and End(N)->End_W(I), and composition
identifies Hom_A(M,N) with Hom_W(P,I), hence with D Gamma for
Gamma=End_W(P). Both actions factor through these surjections and
are faithful over the target algebras. The End(M)-action is faithful
exactly when M belongs to W; dually for N. If B is ordinarily rigid,
Hom(M,N)=k and both endomorphism radicals annihilate it. No ambient
projective- or injective-dimension assumption is required.

Evidence:

- [Factorization, endomorphism quotients and the faithful rigid boundary check](2026-09-23-192212-two-sided-brick-approximations-and-the-intrinsic-algebra.md)

Dependencies: the source results identified in the evidence; 89 only for
the boundary example and 96 only for application to the all-wide hypothesis.

##### 139. Generic grains characterize failure of E-finiteness

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field
of arbitrary characteristic. Failure of E-finiteness is equivalent to
existence of a generic grain, an infinite Sigma-pure-injective grain, or
an infinite grain with no dense pp-subgroup chain. A grain is an
indecomposable pure-injective N with Ext^1_A(cogen N,N)=0. Each condition
implies an infinite semibrick of one dimension vector stable for one
integral weight, and a generic brick, without tameness or central
finiteness. Brick infinitude has not been shown to force them.

For every integral gamma, F_gamma=cogen N for an endofinite cogen-rigid
N of rank at most dim_k nu P_-(gamma) over a free division ring D, with
P_- the reduced negative projective term. If gamma is nonrigid, N
has a generic grain summand G with a generic brick S of endolength at
most endolength(G)<=dim_k nu P_-. There is a nonzero A,D-subquotient H
of N, of rank at most dim_k nu P_-, whose A-module is a sum of copies
of S and End_(A,D)(H) is a division ring. Thus S has a finite rational
scalar model after multiplicity; cogen-rigidity of H is not asserted.

Conversely, for a generic grain N, put B=A/ann_A N and E=End_A N. The
integral functional theta(M)=length_E Ext^1_B(M,N)-length_E Hom_B(M,N)
has numerical torsion pair (bar T_theta,F_theta)=({}^perp N,cogen N).
It is nonrigid over B, and every lift to K_0(proj A) is nonrigid.
The all-wide approximation hypothesis therefore excludes generic grains.

An infinite grain with no dense pp chain has a generic grain in its
Ziegler closure. Over E-finite A every infinite grain has dense pp chains
and k-dimension at least dim_k(k^N)>=2^aleph_0, so none is countably generated.

A generic N with id_B N<=1 and Ext^1_B(N,N)=0 is a grain. The dimension
condition is essential: in every characteristic a faithful generic brick
over a 15-dimensional algebra has End=k(x,y) and vanishing self-Ext^1,
but Ext^1(X,N)!=0 for a finite submodule X.

If the Euler class theta is tame, in particular if B or A is E-tame,
a generic grain also yields infinitely many pairwise Hom-orthogonal
bricks of one fixed dimension, at most (dim_k B)^2 length_E N for
basic A. Separately, let N be cogen-rigid of right D-dimension d, where
D is a scalar division k-algebra with [D:Z(D)]=s^2. If N is not in
Add of any finite A-module, A has infinitely many bricks in one dimension
e<=d s. Otherwise N=M tensor_k D as an A,D-bimodule for finite cogen-rigid
M of dimension d. For commutative D the bound is d.

Evidence:

- [Euler functional, faithful reduction and the generic-extraction obstruction](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
- [Generic extraction from scattered pp subgroups](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
- [Fixed-dimension families under E-tameness](2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md)
- [Generic grains from tame nonrigid presentation classes](2026-09-23-214309-tame-nonrigid-presentation-classes-produce-generic-grains.md)
- [Free division rings and extraction from every nonrigid integral class](2026-09-24-053738-free-division-rings-produce-generic-grains.md)
- [Retaining scalar actions in models of the extracted generic brick](2026-09-24-064742-scalar-models-for-extracted-generic-bricks.md)
- [Centrally finite scalar actions and bounded brick families](2026-09-24-060939-centrally-finite-scalar-actions-force-brick-families.md)
- [Ordinary rigidity, the injective-dimension test and its boundary](2026-09-24-023802-ordinary-rigidity-and-generic-grain-detection.md)
- [Countable pure-injectives and the dimension bound for grains](2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)
- [Stable families without E-tameness](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)

Dependencies: brick-conjectures:16,53 and the cosilting, numerical torsion-pair,
infinite-semibrick and division-ring results identified in the evidence.

##### 140. E-finiteness makes Sigma-pure-injective cosilting modules finite up to equivalence

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over an algebraically
closed field of arbitrary characteristic, with n simple classes. If A
is E-finite and C is Sigma-pure-injective with Ext^1_A(cogen C,C)=0,
then Add C=Add M and Prod C=Prod M for a finite-dimensional
tau-inverse-rigid M with at most n indecomposable summand types.
In particular every Sigma-pure-injective cosilting module is equivalent
to a finite-dimensional one. Every locally noetherian 1-cotilting HRS
heart over A is equivalent to Mod Gamma for a finite-dimensional Gamma.
The conclusions for C also hold when C is pure-injective of countable
k-dimension, or more generally of k-dimension below dim_k(k^N).
If A -> S is a ring epimorphism, S is left noetherian, and D(S_A)
is cogen-rigid over A, then S is finite-dimensional. This includes the
epimorphisms inducing minimal left cotilting modules; a Tor_1-vanishing
hypothesis alone is not asserted to suffice.

Evidence:

- [Finite summand types, noetherian hearts and ring epimorphisms](2026-09-23-221848-sigma-pure-injective-cosilting-and-noetherian-hearts.md)
- [Countable pure-injectivity as a sufficient chain condition](2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)

Dependencies: 139 and the decomposition, tau-rigidity and cotilting-heart
theorems identified in the evidence.

##### 141. E-finiteness makes every universal localization finite and finitely determined

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over an algebraically
closed field of arbitrary characteristic, with n simple classes, and
assume A is E-finite. For every set Sigma of maps between finitely
generated projective modules,
the universal localization A_Sigma is finite-dimensional and is
equivalent to A_(Sigma_0) for some subset Sigma_0 of Sigma of size at
most n. Its restriction image is the filtered-colimit closure of its
finite-dimensional part, which is tau-perpendicular; its target is
Morita equivalent to an E-finite Jasso reduction algebra. These finite
images are exactly the tau-perpendicular wide subcategories. If every
wide subcategory of mod A is functorially finite, the hypothesis holds
and epiclasses of all universal localizations correspond bijectively to
all wide subcategories, and coincide with epiclasses of finite-dimensional
Tor_1-vanishing ring epimorphisms.
This does not classify arbitrary coproduct-closed large wide categories
or arbitrary Tor_1-vanishing epimorphisms. In particular, a generic
brick under these hypotheses would correspond to a simple Artinian
ring epimorphism that is not a universal localization. Ordinary
self-Ext vanishing is equivalent to Tor_1 vanishing for this epimorphism.

Evidence:

- [E-finite presilting generators, the rank bound and large restriction images](2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md)
- [Finite torsion generators, finite detection and the bound on localization maps](2026-09-23-225422-all-wide-approximation-makes-universal-localizations-finite.md)
- [Generic bricks, simple Artinian targets and the extension condition](2026-09-24-030655-generic-bricks-and-simple-artinian-epimorphisms.md)

Dependencies: 96, 145 and the ring-epimorphism and large-torsion-class
theorems identified in the evidence.

##### 142. Critical multiplicities and finiteness of cosilting covers

Status: proved/agent

Statement: Let A be finite-dimensional over any field and let p:C_0->DA
be the minimal cover by a nonzero definable torsionfree class F. Set
E=End_A(C_0). The module B=ann_(C_0)(rad E) is nonzero, belongs to
beta(F), and contains every simple type of beta(F). If E is semilocal,
then B is finite-dimensional and f=F intersect mod A is generated as a
torsionfree class by its finite semibrick of large almost-torsion simples.
For every simple S of beta(F), put Delta=End_A(S) and kappa=dim_Delta D(S).
The injective envelope I_S of the entire S-isotypic heart socle S^(kappa)
is a summand of C_0, and End_Delta(D(S)) is a direct factor of E/rad E.
For its critical envelope N_S, N_S^m is a summand of C_0 exactly when
m<=kappa, for positive integers m. Infinite-dimensional S forces
I_S isomorphic to I_S direct-sum I_S and C_0 isomorphic to each of
C_0 direct-sum I_S and C_0 direct-sum N_S. These absorptions occur at
every proper locally maximal small torsion class, without assuming P(A).
Moreover dim_k C_0>=dim_k D(S) for every such S; an infinite S forces
dim_k C_0>=dim_k(k^N)>=2^aleph_0. Thus C_0 is never countably generated
at a proper locally maximal small torsion class.
Under the all-wide hypothesis over an algebraically closed field,
f is functorially finite if and only if C_0 is finite-dimensional,
if and only if E is semilocal, if and only if C_0 is a finite direct
sum of indecomposables, if and only if E is directly finite, if and
only if C_0 has no proper summand isomorphic to itself. Separately,
if E is right noetherian and C_0
is infinite-dimensional over an algebraically closed field, A has a
generic grain, a missing integral weight and an infinite semibrick;
thus E-finiteness forces such C_0 to be finite-dimensional.

Evidence:

- [Dual finiteness, the endomorphism socle and the locally maximal obstruction](2026-09-23-234457-noetherian-cosilting-covers-detect-finite-wide-objects.md)
- [Semilocality, critical multiplicities and the all-wide equivalence](2026-09-24-004129-semilocal-cosilting-covers-and-critical-multiplicities.md)
- [The full isotypic envelope, absorption and direct finiteness](2026-09-24-011703-infinite-large-simples-force-absorption-in-cosilting-covers.md)
- [The dimension obstruction to a countable canonical cover](2026-09-24-043536-large-simples-force-large-cosilting-covers.md)

Dependencies: 96 for the all-wide equivalence, 139 for the generic-grain
consequence, and the cosilting-cover and heart results identified in
the evidence.

##### 143. All-wide approximation gives finite cosilting topology and a decomposition obstruction

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field,
with n simple classes, and assume every wide subcategory of mod A is
functorially finite. Every closed cogen-rigid subset of Zg A, and every
closed rigid set in the two-term cosilting correspondence, has at most n
topological indistinguishability classes and at most 2^n closed subsets.
Every associated small HRS heart has at most 2^n Serre subcategories,
with at most n strict steps in a chain. The closure of any infinite grain
contains a minimal nonempty closed set K of infinite grains. Either K has
distinct indistinguishable points, or K={G} and Prod G contains a nonzero
superdecomposable pure-injective cogen-rigid module. Consequently the
all-wide implication holds if Zg A is T_0 and Mod A has no nonzero
superdecomposable pure-injective modules. Neither extra condition is
deduced from the all-wide hypothesis.

Evidence:

- [The interval-height proof, topological bound and product-summand alternative](2026-09-24-001529-all-wide-approximation-bounds-cosilting-topology.md)

Dependencies: 91 for strict wide-rank descent and 139 for excluding a
generic grain; the cosilting correspondences and Krause's closed-point
criterion checked in the evidence.

##### 144. Bicompact cosilting boundaries are constructible and contain no generic grains

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field,
in arbitrary characteristic, and (t,f)=(T(M),F(N)) bicompact. Its closed
cosilting set contains no generic module. Every infinite grain in that
set has a dense pp-subgroup chain and k-dimension at least dim_k(k^N).
After faithful reduction to B=A/ann(f), with M replaced by M/(ann(f))M,
let S_B be the sum of the simple B-modules. The constructible category
defined by Hom_B(M,X)=Ext^1_B(N,X)=Ext^2_B(S_B,X)=0 has as its
pure-injectives exactly the Ext-injectives of lim f. If the pair is not
functorially finite, deleting its finitely many finite-dimensional
Ziegler points defines a nonzero constructible category with no nonzero
finite-dimensional or endofinite objects. Every nonzero pure-injective
in it has k-dimension at least dim_k(k^N). These categories can also
be inflated to Mod A; their nonexistence is not proved.

Evidence:

- [Rational separators, generic exclusion and finite coherent conditions](2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md)

Dependencies: 8, 74, 139; the coherent-functor and generic-extraction
inputs identified in the evidence.

##### 145. E-finiteness gives presilting generators and finite height for two-term thick subcategories

Status: proved/agent

Statement: Let A be an E-finite finite-dimensional algebra over an
algebraically closed field of arbitrary characteristic, with n simple
classes. In K^{[-1,0]}(proj A), every nonzero extension- and
summand-closed full additive subcategory contains a nonzero presilting
object. For every thick subcategory H and every basic presilting U in
H, there is a basic presilting V containing U with H=thick2(V), where
thick2 uses two-out-of-three for triangles staying in the two-term
category. The rational span of the classes in H has dimension equal
to the number of indecomposable summands of V, and this dimension
strictly increases under proper inclusion of thick subcategories.
Thus chains have at most n strict steps, and every family of objects
has a subfamily of at most n members with the same thick2 closure.
Finiteness of the collection of thick subcategories is not asserted.

Evidence:

- [Degeneration, reduction, presilting completion and the rank argument](2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md)

Dependencies: 137 for E-finiteness under Jasso reduction; Garcia's
two-term reduction and the Jensen--Su--Zimmermann degeneration theorem
as checked in the evidence.

##### 146. E-finiteness bounds wide projective generators and makes their collection finite

Status: proved/agent

Statement: Let A be an E-finite finite-dimensional algebra over an
algebraically closed field of arbitrary characteristic, and let c_A>0
be the Euler-gap constant of Claim 85. Every nonzero wide subcategory
with a finite projective generator of ambient projective dimension at
most one has basic generator P satisfying
dim End_A(P)<=dim P<=1/c_A. There are only finitely many such wide
subcategories. Dually, there are finitely many wide subcategories with
a finite injective cogenerator of ambient injective dimension at most
one, whose basic cogenerators have dimension at most 1/c_(A^op).
Equivalently on the projective side, there are finitely many epiclasses
of finite-dimensional ring epimorphisms A->S with Tor_1^A(S,S)=0 and
pd_A(S_A)<=1; their targets satisfy dim_k S<=1/c_A.
Over an arbitrary A in this field scope, infinitely many distinct wide
subcategories of either kind force E-infinitude and an infinite
semibrick of one dimension vector stable for one integral weight.

Evidence:

- [Intrinsic length, the Euler bound, and the simultaneous all-wide reduction](2026-09-28-235628-e-finiteness-bounds-wide-projective-generators.md)

Dependencies: 85 for the uniform Euler gap;
[brick-conjectures:53](../../brick-conjectures/CLAIMS.md#53-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)
for the E-infinite conclusion; the g-vector injectivity theorem
identified in the evidence.

##### 147. All-wide approximation gives bounded stable witnesses for every large brick

Status: proved/agent

Statement: For every d>=1 there is an integer N_d, independent of the
algebraically closed field and its characteristic, with the following
property. If dim_k A<=d and every wide subcategory of mod A is
functorially finite, every brick B with dim_k B>N_d has a proper
submodule R and proper quotient Q, both stable for integral weights
and of dimension at most d, with Ext_A^1(R,B)!=0 and
Ext_A^1(B,Q)!=0. Every nonzero R->B is monic, every nonzero B->Q
is epic, and Hom(Q,B)=Hom(B,R)=Hom(Q,R)=0.
For fixed A, R and Q can be selected from one finite set of stable
bricks. The weights may differ, and no ordinary rigidity of B is
assumed. The threshold is existential. An infinite brick family under
the hypothesis therefore has an infinite subfamily sharing one pair
R,Q; finiteness of the source family for that pair is not established.

Evidence:

- [Uniform Euler bound, intrinsic generators, and bounded witnesses](2026-09-29-002322-bounded-stable-witnesses-from-intrinsic-wide-generators.md)

Dependencies: 85--86 for the Euler gap and its finite integer data;
91 for quotient inheritance; 126 for witnesses of rigid modules;
6 for finiteness of bounded brick sets under the hypothesis.


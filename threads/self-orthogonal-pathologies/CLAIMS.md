# Durable claims: self-orthogonal pathologies

For the status of a numbered SOP question, see the [question-by-question answers](STATUS.md). For the smallest examples recorded over ℚ and ℂ, see the [frontier tables](FRONTIERS.md).

- [Examples over finite and infinite fields](#examples-over-finite-and-infinite-fields) (1–13)
- [Maximal families and their sizes](#maximal-families-and-their-sizes) (14–26)
- [Summand bounds for ordinary modules](#summand-bounds-for-ordinary-modules) (27–48)
- [Global dimension three and four](#global-dimension-three-and-four) (49–59)
- [Presilting complexes and cohomology](#presilting-complexes-and-cohomology) (60–77)
- [Tilting and generation](#tilting-and-generation) (78–90)
- [Perpendicular categories and localization](#perpendicular-categories-and-localization) (91–105)
- [Endomorphism algebras and triangular constructions](#endomorphism-algebras-and-triangular-constructions) (106–113)
- [Approximations and first extensions](#approximations-and-first-extensions) (114–122)
- [Relative projectives and injectives](#relative-projectives-and-injectives) (123–132)
- [Incidence algebras and local systems](#incidence-algebras-and-local-systems) (133–145)
- [Derived equivalence, embeddings and geometry](#derived-equivalence-embeddings-and-geometry) (146–157)

## Examples over finite and infinite fields

### 1. Infinite self-orthogonal families over every field and six-simple brick families

Status: proved/agent

Statement: Over every field a split algebra with 24 simple types and global dimension at most four admits an infinite mutually self-orthogonal family of absolutely scalar bricks with one-dimensional Hom for every ordered pair. Its dimension is 1,642. A different split algebra realizes the same conclusion in dimension 1,208 and global dimension five. Over infinite fields nine simple types suffice for an infinite brick family in global dimension at most four, and eight suffice for scalar bricks in characteristic zero.

Over ℂ an infinite such family in global dimension four has projective dimension three and zero composites of cross maps. For each r≥2 over any infinite field, a six-simple split basic algebra of global dimension four has r such bricks of one dimension vector and one simple top. Their duals have projective dimension four. In positive characteristic a fixed 24-simple algebra of dimension at most 114,584 admits arbitrarily large families of absolutely scalar bricks of a common vector as that vector varies. The graded interval construction over fields of positive transcendence degree in characteristic p gives an infinite self-orthogonal family on 1,592 simple types in global dimension at most 198.

Over each field a fixed 120-simple algebra of global dimension at most eight admits basic self-orthogonal modules of every prescribed positive summand excess, all containing the same faithful projective summand. Over ℂ a fixed algebra realizes all these excesses with projective dimension exactly three.

Evidence: [The disk transfer and the fixed-algebra count](notes/2026-12-06-110426-prescribed-excess-on-one-algebra-and-the-happel-preprint.md) · [Global dimension four over every field](notes/2026-12-05-084442-infinite-brick-families-in-global-dimension-at-most-four-over-every-field.md) · [Uniform common-vector bound](notes/2026-12-05-084442-a-uniform-24-simple-bound-for-unbounded-common-vector-multiplicities.md) · [24 simple types over every field](notes/2026-12-05-081427-infinite-absolutely-scalar-bricks-on-24-simples-over-every-field.md) · [Nine simples over every infinite field](notes/2026-12-05-053004-infinite-brick-families-on-nine-simples-over-every-infinite-field.md) · [Infinite brick family](notes/2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md) · [Global dimension at most four](notes/2026-12-04-023244-global-dimension-four-for-the-infinite-brick-family.md) · [Fourth Ext and the triangulation](notes/2026-12-04-045055-fourth-extensions-in-the-weighted-trace-construction.md) · [Six-simple construction](notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) · [Simple tops and projective dimension three](notes/2026-12-04-053553-local-bricks-of-projective-dimension-three.md) · [Graded resolution, stable morphisms and the 199-level interval](notes/2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md) · [Truncated Lie cochains and the finite directed realization](notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md) · [Projective dimension three](notes/2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) · [Exact dimensions and field coverage](notes/2026-12-05-033554-dimensions-and-trace-obstructions-for-families-of-bricks.md).

Dependencies: [Negative-degree calculation and symmetric transfer over the original field](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md).

### 2. Linear growth with projective and injective dimension three in global dimension four

Status: proved/agent

Statement: One complex algebra of global dimension four admits mutually self-orthogonal indecomposables of projective and injective dimension three with dimension vector n·v for every n≥2 and a fixed nonzero vector v. In particular, one family realizes total dimensions cm for every m≥1 and a fixed c>0. Only one sink simple receives nonzero fourth extensions from simples. Fourth Hochschild cohomology vanishes, and the opposite algebra has infinitely many indecomposable third-syzygy summand types.

Every quotient retaining even one of these disk modules still has global dimension four. Deleting the four positive colored sites lowers global dimension to three and preserves derived Hom from the marked second-block restrictions, but each full restricted module acquires a first self-extension. Replacing the sink by a quotient of its restricted injective to reach global dimension at most three also forces a positive self-extension on every nontrivial label. A tilting generator supported summand by summand on disk levels and carrying a mark to an ordinary module by anti-Yoneda has endomorphism algebra of global dimension at least four.

Evidence: [All tilting choices on individual disk levels](notes/2026-12-05-174336-a-fourth-extension-for-all-tilting-generators-on-individual-disk-levels.md) · [A dimension-three corner and its first extensions](notes/2026-12-05-172705-a-dimension-three-corner-preserving-the-second-block-of-the-disk-family.md) · [Both dimensions are three](notes/2026-12-05-164951-simultaneous-projective-and-injective-dimension-three-in-the-disk-family.md) · [The three Betti numbers and fourth Hochschild cohomology](notes/2026-12-05-162821-the-three-fourth-extension-groups-and-their-vertical-factor.md) · [Ordinary quotients and the terminal cochains](notes/2026-12-05-162821-sink-replacements-and-quotients-preserving-the-disk-modules.md) · [Admissible site changes](notes/2026-12-05-163035-changing-levels-and-cancelling-generators-in-the-two-vertex-dg-model.md) · [The third syzygies and the common last factor](notes/2026-12-05-155756-third-syzygies-and-the-injective-at-the-unique-fourth-extension-target.md) · [Deleting or reflecting terminal disks](notes/2026-12-05-155756-deleting-terminal-disks-and-reflecting-the-two-top-vertices.md) · [Four-term resolutions and the convex rectangle](notes/2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md) · [Truncated Lie cochains and the finite directed realization](notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md) · [Projective dimension three](notes/2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md).

Dependencies: none.

### 3. Infinite all-degree self-orthogonal families over finite fields

Status: proved/agent

Statement: Over every finite field k, one finite-dimensional algebra of finite global dimension admits an infinite mutually self-orthogonal family of indecomposable finite modules for which the degrees over k of the endomorphism division fields are unbounded. In any finite-field finite-global-dimension example an infinite subsequence has nonzero Hom in both directions, and the ranks of all nonzero cross maps tend to infinity along its tails. Scalar Kronecker bricks realize this rank condition with nonzero first extensions.

Evidence: [Infinite families in every prime characteristic](notes/2026-12-04-125415-infinite-families-on-posets-in-positive-characteristic.md) · [Heisenberg representations, truncated cellular cochains and finite-field descent](notes/2026-12-04-014920-infinite-self-orthogonal-families-over-finite-fields.md) · [Truncated Lie cochains and the finite directed realization](notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md) · [Projective dimension three](notes/2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) · [Finite-field high-rank maps](notes/2026-12-05-045022-finite-field-semibricks-and-high-rank-maps-between-bricks.md) · [All infinite fields and finite-field rank restriction](notes/2026-12-05-040609-infinite-self-orthogonal-bricks-over-every-infinite-field.md).

Dependencies: none.

### 4. Oversized indecomposable families of one dimension vector

Status: proved/agent

Statement: For every characteristic-zero field k and every integer L ≥ 1, some connected finite-dimensional k-algebra A of finite global dimension has infinitely many distinct dimension vectors each shared by more than L·n(A) pairwise nonisomorphic indecomposable modules. All positive Ext groups vanish between every ordered pair of the chosen modules, including pairs with different vectors. On a single split 16-simple algebra of dimension 102,400 in every characteristic-zero field, one self-orthogonal semibrick has unbounded multiplicities of individual dimension vectors as the vector varies. One split 12-simple algebra over ℚ of dimension 692 and global dimension four realizes unbounded finite multiplicities of common-vector scalar bricks, and the same holds after extending scalars to ℂ.

Evidence: [Rational paths](notes/2026-12-05-095147-rational-paths-and-unbounded-common-vector-multiplicities-in-dimension-692.md) · [Bounded individual fibres and the tensor semibrick](notes/2026-12-05-023521-rigid-modules-of-one-dimension-finite-but-unbounded-fibres.md) · [Even and odd permutations, equality of classes and the simple count](notes/2026-12-03-153508-indecomposable-self-orthogonal-modules-of-one-dimension-vector.md).

Dependencies: [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension), [boundedness-counterexample:107](../boundedness-counterexample/CLAIMS.md#107-integral-obstructions-to-tilting-completion-on-pairs-of-summands).

### 5. Small split algebras supporting self-orthogonal semibricks

Status: proved/agent

Statement: Over every field a split three-simple algebra of dimension at most 5,004 admits four mutually self-orthogonal bricks of one dimension vector with zero Hom between distinct members. In characteristic zero dimension 121 realizes vector (2,2,0), and an example of dimension 100 gives four scalar bricks maximal even among general indecomposables. With m marked pairs the m+1 scalar bricks are maximal in dimension (2m+4)². Over any field a split algebra supports an oversized self-orthogonal semibrick of absolutely scalar bricks of one vector. Over every characteristic-zero field a split four-simple algebra of dimension 320 has an infinite self-orthogonal semibrick with one member of vector (j,j,j,j) for every j≥1 except 2 and 4.

Over ℚ and ℂ a four-simple algebra of dimension 4m+8(a+b)+4 carries m such scalar bricks of vector (1,1,1,1) for positive a,b and 1≤m≤ab. Five occur in dimension 64 and six in dimension 68. In dimension 228 a four-simple algebra admits an infinite self-orthogonal semibrick on all positive odd labels. An oversized self-orthogonal semibrick requires dimension at least nine over these fields. At a two-vertex triangular algebra with a division corner and a local radical-cube-zero corner every self-orthogonal semibrick has size at most two. Over every field an infinite semibrick can instead have all cross Ext zero and its only positive self-Ext in any prescribed odd degree. Degree three occurs on 15 simples in dimension 504.

Evidence: [Five equal-vector bricks in dimension 64](notes/2026-12-05-115317-five-equal-vector-self-orthogonal-bricks-in-dimension-64.md) · [Infinite family in dimension 228](notes/2026-12-05-115317-a-228-dimensional-infinite-semibrick-and-smaller-integer-comparisons.md) · [Small algebras and short local corners](notes/2026-12-05-111051-an-oversized-self-orthogonal-semibrick-needs-algebra-dimension-nine.md) · [Maximality in dimension 100](notes/2026-12-05-105358-four-scalar-bricks-form-a-maximal-family-in-dimension-one-hundred.md) · [A single positive self-extension](notes/2026-12-05-081427-ordinary-semibricks-with-a-single-positive-self-extension-in-any-odd-degree.md) · [Brick exclusions on two-simple Green algebras](notes/2026-12-05-081427-ordinary-bricks-on-generalized-green-algebras-and-full-count-in-global-dimension-three.md) · [Green algebras and the outer-brick obstruction](notes/2026-12-05-074942-exceptional-objects-on-two-simple-green-algebras-and-the-two-outer-bricks.md) · [Split small-field witnesses and absolute scalar bricks](notes/2026-12-05-055945-split-algebras-and-absolutely-scalar-semibricks-over-small-finite-fields.md) · [Four bricks and finite maximality](notes/2026-12-05-033554-four-bricks-in-dimension-100-and-a-five-simple-maximal-family.md) · [Three-simple finite family in all characteristics](notes/2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md) · [Four-simple family in characteristic zero](notes/2026-12-05-020524-a-four-simple-infinite-self-orthogonal-semibrick.md).

Dependencies: [enomoto-questions:19](../enomoto-questions/CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra).

### 6. Mutual maps and rational rigid components at common dimension vectors

Status: proved/agent

Statement: Every infinite mutually positive-Ext-orthogonal family of finite-projective-dimension modules over a finite-dimensional algebra contains an infinite subfamily with nonzero ordinary Hom in both directions for every pair. At an unbounded sequence of common dimension vectors, one fixed incidence algebra, one fixed Boolean lattice, and a 12-simple dimension-692 algebra each have at least exponentially many geometrically rational components in total dimension whose dense orbits are mutually positive-Ext-orthogonal scalar bricks over ℚ and ℂ.

Evidence: [Hyperplanes, open orbits and the binary labels](notes/2026-12-05-145132-mutual-maps-and-components-of-the-variety-of-modules.md).

Dependencies: [133](#133-homological-embeddings-of-ordinary-directed-modules-in-incidence-algebras) for the poset and Boolean common vectors.

### 7. The rank of morphisms vanishing at a common vertex

Status: proved/agent

Statement: Suppose r pairwise nonisomorphic mutually self-orthogonal indecomposables over a split finite-global-dimension algebra are one-dimensional at a vertex, and their classes span a space of dimension s. The matrix of dimensions of maps vanishing at that vertex has rational rank at least r−s. On two oriented cycles with shared vertices, thin modules obtained by cutting one edge in each cycle satisfy the ordinary vertex-count bound for every acyclic orientation and every set of relations through which they factor.

Evidence: [Evaluation, ranks and cut positions](notes/2026-12-05-174416-maps-vanishing-at-one-vertex-and-two-cuts-of-a-thin-module.md).

Dependencies: none.

### 8. Arbitrarily large self-orthogonal uniserial families in infinite projective dimension

Status: proved/agent

Statement: For every m≥3 in characteristic zero over a field containing the mth roots of unity, a four-simple algebra of global dimension three has m length-four uniserial bricks of the same ordered composition factors with zero derived Hom between different members and with self-Hom only in degrees zero and three, one-dimensional in each. Inflating through a five-simple algebra keeps these modules uniserial and gives mutually vanishing positive Ext in every degree. Each marked module has infinite projective dimension, and they are the only inflated indecomposables with zero second self-extension. Over an algebraically closed field of characteristic zero the four-simple quotient satisfies the sharp bound four, and the finite-projective-dimension sector of the five-simple algebra satisfies the sharp bound five.

Evidence: [Length-four uniserial families](notes/2026-12-04-074147-uniserial-families-from-two-polygons.md) · [The inflated and finite-projective-dimension families](notes/2026-12-04-150942-self-orthogonal-modules-in-the-five-simple-lens-algebras.md) · [Ordinary realization of third Hochschild-class cancellation](../enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md#2-a-finite-ordinary-algebra-realizing-the-crossed-extension).

Dependencies: none.

### 9. Bounds for short uniserial modules and local modules on acyclic quivers

Status: proved/agent

Statement: Over any finite-dimensional algebra, a mutually self-orthogonal family of indecomposables of composition length at most two and finite projective dimension has at most n(A) distinct members. At full count its direct sum is classical tilting. With finite projective and injective dimensions over a split algebra, each directed cycle of top-to-socle edges is an isolated component. Over a split algebra with acyclic ordinary quiver, simple tops alone give the summand bound in arbitrary composition length.

Evidence: [Short modules at full count](notes/2026-12-05-031809-finite-projective-dimension-at-full-summand-count.md) · [Short uniserials and acyclic quivers](notes/2026-12-04-054541-short-uniserial-summands-and-acyclic-quivers.md).

Dependencies: none.

### 10. An infinite self-orthogonal family in one translation orbit

Status: proved/agent

Statement: Over every field of characteristic zero there is a finite-dimensional algebra Γ of finite global dimension with pairwise nonisomorphic indecomposable forward translates Vⱼ=τʲV for j≥0. Among them the only nonzero positive extension groups are Ext¹(Vⱼ,Vⱼ₊₁) and Ext²(Vⱼ,Vⱼ₊₁), each one-dimensional. Thus every second translate belongs to one infinite mutually self-orthogonal family in a single ordinary Auslander–Reiten component.

Evidence: [Infinite family in one translation orbit](notes/2026-12-04-061702-an-infinite-self-orthogonal-family-in-one-translation-orbit.md). [Extensions between consecutive translates](notes/2026-12-04-062225-extensions-between-consecutive-auslander-reiten-translates.md).

Dependencies: [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension) for the graded syzygies and [trivial-extension transfer](../auslander-reiten-counterexample/notes/2026-11-28-141957-cyclic-covers-and-simultaneous-tachikawa-witnesses.md#simultaneous-gluing).

### 11. Self-orthogonal families in translation orbits of self-injective algebras

Status: proved/agent

Statement: Over a finite-dimensional self-injective algebra and for a nonprojective rigid indecomposable X, its orbit under the Nakayama functor has finite size m. Any self-orthogonal subcategory contains at most m isomorphism classes from the Auslander–Reiten translation orbit of X. Over an algebraically closed field every ordinary component contains finitely many family members. Over a symmetric algebra each stable Auslander–Reiten component contains at most one nonprojective member, and all but finitely many members are in pairwise distinct ordinary components.

Evidence: [Rigidity and syzygies of translates](notes/2026-12-04-012635-self-orthogonality-for-group-algebras-and-translation-orbits.md#a-bound-on-a-single-auslanderreiten-orbit). [Stable components and their thick subcategories](notes/2026-12-04-030705-stable-auslander-reiten-components-of-symmetric-algebras.md). [Self-injective component theorem](notes/2026-12-04-035934-finite-intersection-with-stable-components-over-self-injective-algebras.md).

Dependencies: none.

### 12. Self-orthogonality in the stable quiver of a special biserial algebra

Status: proved/agent

Statement: Over an algebraically closed field, every self-orthogonal module over a finite-dimensional self-injective special biserial algebra is projective. More generally a nonprojective indecomposable self-orthogonal module over a self-injective algebra cannot lie on a stable tube or in a stable component covered by the two-dimensional integer grid with east and north arrows and ordinary meshes.

Evidence: [Stable mesh inequalities and the special biserial classification](notes/2026-12-04-034421-self-orthogonality-for-special-biserial-gentle-and-tubular-algebras.md#self-injective-special-biserial-algebras).

Dependencies: [11](#11-self-orthogonal-families-in-translation-orbits-of-self-injective-algebras) for the finite Nakayama orbit of a rigid module.

### 13. Transfer of self-orthogonal families under flat deformation

Status: proved/agent

Statement: For an algebra finite free over a complete discrete valuation ring with finite-global-dimension special fiber, all members of a mutually self-orthogonal family admit simultaneous ordinary free lifts preserving Hom dimensions and positive vanishing on the generic fiber. Infinitely many scalar bricks with distinct vectors at lifted idempotents stay distinct. Infinitely many generic indecomposable types also follow if the special endomorphism dimensions are subquadratic in the module dimensions along an unbounded subsequence.

Evidence: [Module lifting, summand estimates and interval cohomology](notes/2026-12-05-155954-lifting-self-orthogonal-families-and-the-global-dimension-of-incidence-algebras.md).

Dependencies: none.

## Maximal families and their sizes

### 14. Unbounded finite self-orthogonal families without an infinite family

Status: proved/agent

Statement: Over every field one split algebra has unbounded finite self-orthogonal families and no infinite such family, and a different split algebra of global dimension at most four has finite maximal self-orthogonal families of unbounded sizes. In characteristic zero the first phenomenon is realized on nine simples or in dimension 4,058, and the second on eight simples or in dimension 453. Over every field of positive characteristic the respective simple-count upper bounds are 27 and 25, with 26 for the second if the global-dimension bound four is required. Over ℚ and ℂ one fixed rational algebra after base change has no infinite family and has a maximal family of every cardinality at least six. On another such rational algebra the maximal families are precisely the projectives, the injectives, or five specified modules together with a maximal antichain in the product order on positive pairs. Among maximal families containing one fixed module, a separate finite-global-dimension rational algebra similarly realizes all maximal antichains and all sufficiently large sizes.

Evidence: [All maximal families in the integer grid](notes/2026-12-05-142441-finite-maximal-self-orthogonal-families-and-staircases-in-the-integer-grid.md) · [The highest-weight comparison in degrees two and three](notes/2026-12-05-142441-the-highest-weight-line-detects-product-order-in-finite-global-dimension.md) · [Cyclotomic counts in global dimension at most four](notes/2026-12-05-143259-cyclotomic-conductors-count-finite-maximal-families-in-global-dimension-four.md) · [All fields and global dimension four](notes/2026-12-05-065801-unbounded-finite-self-orthogonal-families-over-every-field.md) · [Smaller fixed dimensions](notes/2026-12-05-055945-smaller-fixed-algebras-for-unbounded-finite-self-orthogonal-families.md) · [Eight- and ten-simple realizations](notes/2026-12-05-033554-unbounded-finite-families-on-eight-and-ten-simple-algebras.md) · [Quantum coefficients in positive characteristic](notes/2026-12-05-033554-unbounded-finite-families-over-fields-with-an-infinite-order-unit.md) · [Unbounded finite families with no infinite family](notes/2026-12-04-172332-unbounded-finite-self-orthogonal-families-with-no-infinite-family.md) · [Dimensions 453 and 4,058](notes/2026-12-05-115317-a-228-dimensional-infinite-semibrick-and-smaller-integer-comparisons.md) · [Truncated Lie cochains and ordinary realization](notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md).

Dependencies: [2](#2-linear-growth-with-projective-and-injective-dimension-three-in-global-dimension-four) and [97](#97-realizing-finite-derived-tests-on-self-orthogonal-families).

### 15. A globally prescribed spectrum of finite maximal sizes with no infinite family

Status: proved/agent

Statement: Over ℚ and ℂ some split 28-simple algebra has no infinite self-orthogonal family and exactly one maximal family at every finite size from five except 28, where it has three. A split 22-simple algebra has no infinite family and its complete maximal-size spectrum is {4+18^ℓ : ℓ≥0}. Each word family has its entire two-sided positive perpendicular equal to its additive closure.

Evidence: [The two loop tests on finite paths](notes/2026-12-05-155427-every-finite-maximal-size-and-a-sparse-spectrum-with-no-infinite-family.md).

Dependencies: [18](#18-path-lengths-and-finite-maximal-positive-perpendiculars-in-global-dimension-at-most-four).

### 16. Finite self-orthogonal maxima of every positive excess

Status: proved/agent

Statement: Over every field, for each integer h≥1 there is a connected algebra with 66 simple types and exact finite self-orthogonal maximum 66+h. The examples have infinite global dimension. More generally a positive left or right ordinary Ext test on compatible families over C is realized globally by an enlargement with one new simple whenever Dᵇ(mod C)=thick(C⊕DₖC). The enlargement preserves this condition and carries actual infinite families in both directions. Two such extensions convert the maximality of a finite oversized module into an exact count.

Evidence: [An exact finite maximum on 66 simples](notes/2026-12-04-171807-an-exact-finite-self-orthogonal-maximum-with-arbitrary-excess.md).

Dependencies: [17](#17-finite-maximal-self-orthogonal-modules-of-unbounded-excess).

### 17. Finite maximal self-orthogonal modules of unbounded excess

Status: proved/agent

Statement: Over every field, connected algebras with twelve simple types and global dimension four admit finite maximal self-orthogonal modules with arbitrarily many summands as the algebra varies. They are split over infinite fields. Over every characteristic-zero field a six-simple algebra of dimension 240 already has a seven-member maximal family. More generally a self-orthogonal M over an algebra of global dimension d gives a finite maximal self-orthogonal module with |M|+3 summands on an algebra with (2d+2)n(A)+4 simple types and finite global dimension. Maximality is in the ordinary finite module category. When M is part of an infinite presilting family, the resulting maximal module still belongs to an infinite presilting family of perfect complexes. After adding two sources there is a pretilting object of the same excess maximal among arbitrary-amplitude pretilting complexes. This gives every positive finite excess on 66 simple types in global dimension at most 17.

Evidence: [Small maximal families](notes/2026-12-05-020442-maximal-oversized-families-on-small-algebras.md) · [Finite maximal self-orthogonal modules](notes/2026-12-04-141436-finite-maximal-oversized-self-orthogonal-modules.md) · [Extension in the perfect category](notes/2026-12-04-143005-perfect-extensions-of-finite-maximal-ordinary-modules.md) · [Finite maximal pretilting complexes](notes/2026-12-04-182528-finite-maximal-oversized-pretilting-complexes.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) for the six-simple seed.

### 18. Path lengths and finite maximal positive perpendiculars in global dimension at most four

Status: proved/agent

Statement: Over ℚ and ℂ one split 22-simple algebra of global dimension at most four has a self-orthogonal family of size d+2 for each d≥1 whose entire two-sided positive perpendicular is its additive closure. The maximal families containing two fixed modules are these levels and one further triple from the isolated root. Another infinite self-orthogonal family exists away from them. On 16 simples the same property holds with 2^(d−1) common-vector scalar bricks and two fixed modules at each level.

Evidence: [Source reflection of one pencil](notes/2026-12-05-155427-a-single-pencil-and-its-source-reflection-detect-the-length-of-a-path.md) · [The optional turn, binary labels and the ordinary pencil](notes/2026-12-05-152004-maximal-self-orthogonal-families-from-paths-with-one-optional-turn.md).

Dependencies: none.

### 19. Two-flag intervals and antichains of families containing two fixed modules

Status: proved/agent

Statement: Over ℚ and ℂ a split 19-simple algebra of global dimension at most four has two fixed modules such that the mutually self-orthogonal families containing both, after removal of those two modules, are exactly the finite antichains of ordered pairs of nonnegative integers. Its maximal families include every finite size from three onwards.

Evidence: [Classification at the two fixed modules](notes/2026-12-05-162259-two-flags-and-the-antichains-of-maximal-self-orthogonal-rectangles.md).

Dependencies: none.

### 20. Independent binary choices for maximal infinite families

Status: proved/agent

Statement: A single split 19-simple algebra of global dimension at most four has exactly continuum many maximal infinite self-orthogonal families over ℚ and ℂ. On 16 simple types, a finite directed loopless multigraph can be prescribed as the support of the positive extensions among equal-vector scalar bricks in global dimension at most five.

Evidence: [Centered intervals and marked pencils](notes/2026-12-05-161253-independent-interval-choices-and-prescribed-extensions-on-equal-vector-bricks.md).

Dependencies: none.

### 21. A finite oversized additive closure as its own positive perpendicular

Status: proved/agent

Statement: Over ℚ and ℂ, for every r≥3 some ten-simple algebra of global dimension at most five has a self-orthogonal module with r+2 indecomposable summands whose two-sided positive perpendicular in the whole module category equals its additive closure. Taking r=9 gives eleven maximally compatible summands.

Evidence: [Three arrows and the two evaluations](notes/2026-12-05-145423-a-maximal-positive-perpendicular-on-ten-simple-types-in-finite-global-dimension.md).

Dependencies: none.

### 22. Complete perpendiculars of oversized maximal families with prescribed first self-extension degree

Status: proved/agent

Statement: Over ℚ and ℂ and for any t≥2, a connected algebra on 10+t·2ᵗ simples of global dimension at most max(5,t) has an oversized maximal family whose complete two-sided perpendicular contains a scalar brick with self-Ext only in degrees 0,t and every nonzero object in the perpendicular has nonzero tth self-Ext. Its complete perpendicular consists of finite graded modules over the specified localization of a t-variable polynomial algebra. Separately one can prescribe the complete perpendicular to be all finite H[z,z⁻¹]-modules for any split finite-global-dimension H.

Evidence: [Cyclic grading and the identity in top degree](notes/2026-12-05-151732-a-maximal-oversized-family-whose-orthogonal-brick-first-fails-in-any-prescribed-degree.md) · [The four arrows and arbitrary coefficients H](notes/2026-12-05-151040-a-maximal-pair-of-simples-and-the-regular-kronecker-modules-in-its-perpendicular.md).

Dependencies: none.

### 23. A full-count maximal module can generate only three ambient classes

Status: proved/agent

Statement: Over ℚ and ℂ one twenty-simple algebra of global dimension at most four has a twenty-summand self-orthogonal module T such that its whole two-sided positive perpendicular is add T and the map from the Grothendieck group of thick(T) to the ambient group has rank at most three. The eighteen path summands are scalar bricks of a common vector. The difference between the ambient rank and the image rank can be arbitrarily large in such full-count examples.

Evidence: [One-step words and their dimension vectors](notes/2026-12-05-154931-a-maximal-full-count-module-generating-only-three-independent-dimension-vectors.md).

Dependencies: [18](#18-path-lengths-and-finite-maximal-positive-perpendiculars-in-global-dimension-at-most-four).

### 24. Cyclic local systems give finite maximal families on eight simple types

Status: proved/agent

Statement: For each N≥3 a split eight-simple rational algebra attached to the lens space L(N,1) has a maximal self-orthogonal family of τ(N)+2 finite modules over ℚ and N+2 over ℂ, where τ(N) counts the positive divisors of N. At N=24 the sizes are ten and twenty-six. The respective families consist of all simple local systems for the cyclic deck group, with two auxiliary modules. At cyclic order 24 its eight-simple algebra has dimension 2,970 and each basic maximal sum has dimension 98; both are semibricks.

Evidence: [Orientation detection and the two fixed modules](notes/2026-12-05-131919-maximal-families-from-the-cyclic-characters-of-a-lens-space.md) · [Counting the algebra and its modules](notes/2026-12-05-151250-cyclic-characters-lens-space-dimensions-and-an-invisible-rigid-brick.md).

Dependencies: [138](#138-removing-the-orientation-class-of-a-three-manifold-in-ordinary-module-categories).

### 25. Unbounded finite compatible sets in the ordinary part of a thick subcategory

Status: proved/agent

Statement: In the bounded derived category of a connected complex algebra of global dimension at most six there is a thick subcategory whose intersection with the ordinary module heart has as its positive-Ext compatibility graph the disjoint union of complete graphs of orders 1,2,3,… on its indecomposable objects. Sizes are unbounded there although every mutually self-orthogonal family in the intersection is finite.

Evidence: [The ordinary part of the thick subcategory](notes/2026-12-04-141253-unbounded-finite-compatibility-components-in-a-thick-subcategory.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) for the self-orthogonal bricks.

### 26. Undersized maximal presilting modules in global dimension two

Status: proved/agent

Statement: Over every field there is an indecomposable module over a three-simple algebra of global dimension two that is maximal presilting in the perfect category. For every r ≥ 1 one connected split basic quadratic monomial algebra with radical cube zero, global dimension two and 3r+1 simple types admits, for every s = 0,…,r, a basic module with 3r+1−2s indecomposable summands that is maximal presilting in the perfect category. These modules are maximal self-orthogonal among finite modules. Global dimension two is minimal for either form of undersized maximality.

Evidence: [Liu–Zhou, Proposition 1.4 and Remark 1.5 over an algebraically closed field](https://arxiv.org/pdf/2302.12502v2#page=5) · [Descent, connected examples and the hereditary boundary](notes/2026-12-03-195138-undersized-maximal-presilting-modules.md).

Dependencies: none.

## Summand bounds for ordinary modules

### 27. The sharp self-orthogonal summand bound for all monomial algebras

Status: proved/agent

Statement: Every finite-dimensional monomial algebra R=kQ/I over any field is an idempotent corner of a finite-dimensional split algebra of global dimension at most two whose simple types are indexed by the admissible paths of R. Every self-orthogonal family over R has at most n(R) indecomposable types, and its projectives attain equality. In finite global dimension the ordinary simple-multiplicity vectors of the family are primitively independent. In any global dimension the same is true for every finite set of distinct translates of their graded dimension vectors.

Evidence: [Monomial algebras as corners in global dimension two](notes/2026-12-04-162956-all-monomial-algebras-are-corners-in-global-dimension-two.md).

Dependencies: [33](#33-the-summand-bound-for-positively-graded-torsionless-finite-algebras) and [28](#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two).

### 28. Self-orthogonal summand bounds over corners in global dimension two

Status: proved/agent

Statement: For every corner R=eAe of a finite-dimensional algebra A of global dimension at most two, any family of mutually self-orthogonal R-modules has at most n(A) indecomposable types. It also has at most n(R) plus the dimension of the intersection of the two rational Cartan kernels of R. For finite-global-dimension R the ordinary simple-multiplicity vectors of the family are primitively independent over the integers, giving the sharp bound n(R). In every such corner the matrix of dimensions of Ext in degrees at least three, with the degrees allowed to vary by target column, has nonnegative integral factorization rank at most n(A)−n(R). An ordinary gluing of hereditary H and J has such a corner realization when its crossing factors over an intermediate algebra of global dimension at most two with both incident modules projective over that algebra. This includes every crossing whose right H-module has no preinjective summands when H is split Euclidean hereditary over an algebraically closed field.

Evidence: [Kernel-closed classes and a middle algebra of global dimension two](notes/2026-12-05-181705-kernel-closed-classes-and-gluings-of-hereditary-algebras.md) · [Inserting a hereditary algebra](notes/2026-12-05-112540-summand-bounds-for-hereditary-gluings-and-ordinary-trace-diagrams-in-global-dimension-three.md) · [Corners in global dimension two](notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) and [36](#36-symmetry-and-torsionless-finiteness-at-small-representation-dimension).

### 29. Two-degree bounds and primitive independence for quadratic monomial algebras

Status: proved/agent

Statement: For a split finite-dimensional quadratic monomial algebra over any field, vanishing of Ext¹ and Ext² in both directions for all members of a family, including self-pairs, makes the vectors of vertex dimensions and arrow ranks of its nonisomorphic indecomposables primitively independent. The family has at most as many indecomposable types as vertices plus arrows. If all positive extensions vanish and the quiver of forbidden transitions is acyclic, the ordinary dimension vectors are primitively independent. Relations of arbitrary lengths overlapping only in individual arrows which are never internal to any relation give a finite two-degree bound by vertices plus overlap arrows.

Evidence: [Arrow ranks and quadratic monomial relations](notes/2026-12-04-150905-counting-orthogonal-modules-by-vertices-and-arrow-ranks.md) · [Sharp bound for quadratic monomial algebras](notes/2026-12-04-153000-the-sharp-bound-for-quadratic-monomial-algebras.md) · [Long relations with one-arrow overlaps](notes/2026-12-04-155133-monomial-relations-with-one-arrow-overlaps.md) · [Right and left syzygy ideals](notes/2026-12-04-161753-right-and-left-path-ideals-in-self-orthogonal-resolutions.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) and [33](#33-the-summand-bound-for-positively-graded-torsionless-finite-algebras).

### 30. The summand bound for special biserial algebras on one-cycle quivers

Status: proved/agent

Statement: Over an algebraically closed field, a finite-dimensional special biserial algebra whose underlying quiver has at most one independent undirected cycle per component satisfies |M|≤n(A) for every finite self-orthogonal module. Over every field the signed covering gives the bound for split string algebras on arbitrary quivers.

Evidence: [Signed coverings of string algebras](notes/2026-12-04-131418-signed-coverings-and-the-summand-bound-for-string-algebras.md) · [Thin subtrees, cyclic translates and the special biserial reduction](notes/2026-12-04-083112-self-orthogonal-strings-on-trees-and-one-cycle-quivers.md).

Dependencies: none.

### 31. Bounds from socle relations for domestic special biserial algebras

Status: proved/agent

Statement: Every split domestic special biserial algebra satisfies the sharp simple-count bound over any field. The same conclusion holds if the arrows in its socle-binomial relations support no band of the common-socle string quotient. Any split special biserial algebra failing the bound yields a triangular one failing it. Finite full convex subcategories of the repetitive algebra of a finite-global-dimension gentle algebra also satisfy the sharp bound.

Evidence: [Socle relations and domestic special biserial algebras](notes/2026-12-04-213747-socle-relations-and-domestic-special-biserial-algebras.md) · [The sharp bound for domestic special biserial algebras](notes/2026-12-04-220601-summand-boundedness-for-all-domestic-special-biserial-algebras.md) · [Brauer graph corners and convex repetitive subcategories](notes/2026-12-04-220601-triangular-special-biserial-corners-and-convex-repetitive-subcategories.md).

Dependencies: [33](#33-the-summand-bound-for-positively-graded-torsionless-finite-algebras), [30](#30-the-summand-bound-for-special-biserial-algebras-on-one-cycle-quivers).

### 32. Sharp bounds from torsionless-finite cores and first-syzygy layers

Status: proved/agent

Statement: An arbitrary extension by new source vertices of a right torsionless-finite algebra, and a monomial algebra modulo additional source-to-sink relations, are corners in global dimension at most two. Split special biserial algebras with all socle binomials at sources or all at sinks over an algebraically closed field satisfy the sharp bound. Every split special biserial algebra with radical cube zero does so over any field, as does every split radical-cube-zero algebra whose separated quiver has only Dynkin and two-arrow Kronecker components. A split two-simple special biserial algebra of finite global dimension has a monomial presentation.

Evidence: [Boundary relations and one-point extensions](notes/2026-12-04-165216-one-point-extensions-of-torsionless-finite-algebras-and-boundary-relations.md) · [First syzygies in radical cube zero](notes/2026-12-04-165741-first-syzygies-for-special-biserial-algebras-with-radical-cube-zero.md).

Dependencies: [33](#33-the-summand-bound-for-positively-graded-torsionless-finite-algebras), [28](#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two), [27](#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras) and [37](#37-a-cartan-bound-from-the-first-syzygies-of-a-self-orthogonal-family).

### 33. The summand bound for positively graded torsionless-finite algebras

Status: proved/agent

Statement: Over any field a positively graded split finite-dimensional torsionless-finite algebra satisfies |M|≤n(A) for all finite self-orthogonal modules, in particular every truncated path algebra.

Evidence: [Graded interval covers and torsionless finiteness](notes/2026-12-04-144842-positive-gradings-torsionless-finiteness-and-monomial-covers.md).

Dependencies: [36](#36-symmetry-and-torsionless-finiteness-at-small-representation-dimension) for the finite-global-dimension bound; [boundedness-counterexample:84](../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field) for the interval construction.

### 34. Adding sources and sinks to a torsionless-finite core

Status: proved/agent

Statement: For a finite-dimensional split algebra formed by adding sources, sinks, arrows and arbitrary source-to-sink relations to a torsionless-finite core of finite global dimension, the ordinary dimension vectors of mutually self-orthogonal indecomposable modules are primitively independent. More generally it suffices that restriction of the source projectives to the core is projective, induction from the core is exact, and only finitely many torsionless core types have vanishing positive Ext into the restricted family.

Evidence: [Sources and sinks around a finite core](notes/2026-12-04-155133-adjoining-sources-and-sinks-to-a-torsionless-finite-core.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) and [36](#36-symmetry-and-torsionless-finiteness-at-small-representation-dimension).

### 35. Primitive module bounds with a Euclidean hereditary middle

Status: proved/agent

Statement: Attach independent sources to a split Euclidean hereditary path algebra by modules with only regular and preprojective summands over the algebraic closure, then attach independent sinks by arbitrary coextensions. The result is a corner in global dimension at most two, so ordinary self-orthogonal summands have primitively independent simple-multiplicity vectors. For a representation-finite core of finite global dimension both sets of attachments may be arbitrary. This bounds the full four-vertex Kronecker-middle construction by four.

Evidence: [Source and sink extensions of Euclidean quivers](notes/2026-12-04-182437-self-orthogonal-modules-in-source-and-sink-extensions-of-euclidean-quivers.md).

Dependencies: [28](#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two) and [32](#32-sharp-bounds-from-torsionless-finite-cores-and-first-syzygy-layers).

### 36. Symmetry and torsionless finiteness at small representation dimension

Status: proved/agent

Statement: For a self-injective finite-dimensional A and a nonprojective indecomposable self-orthogonal module X, eventual vanishing of Extᵖ(X,νX) forces representation dimension at least four, where ν is the Nakayama functor. In particular, at representation dimension at most three all self-orthogonal modules over a symmetric algebra are projective. A finite self-orthogonal M of finite injective dimension satisfies |M|≤n(A) whenever its left perpendicular contains only finitely many indecomposable types embedding into finite projectives. In arbitrary homological dimensions the same local finiteness gives |M|≤n(A)+dimℚ(ker C∩ker Cᵀ) for the projective Hom-dimension Cartan matrix C. For torsionless-finite A the sharp bound also holds for M of finite projective dimension.

Evidence: [Symmetric and torsionless-finite cases](notes/2026-12-04-131418-self-orthogonality-at-small-representation-dimension.md) · [The Cartan bound](notes/2026-12-04-143005-torsionless-modules-and-the-two-cartan-kernels.md).

Dependencies: [auslander-questions:40](../auslander-questions/CLAIMS.md#40-representation-dimension-at-most-three-bounds-rigid-families), [resolving-pic:45](../resolving-pic/CLAIMS.md#45-finitely-many-torsionless-types-imply-counting).

### 37. A Cartan bound from the first syzygies of a self-orthogonal family

Status: proved/agent

Statement: For a basic finite self-orthogonal module W over a split algebra of finite global dimension, the deficit in rank of its summands' ordinary dimension vectors is at most the rational Cartan nullity of End(A⊕ΩW), taken up to Morita equivalence. When the quiver is acyclic the excess over n(A) is at most the number of distinct indecomposable first-syzygy types with nonsimple top, and dually at most the number of first-cosyzygy types with nonsimple socle. In global dimension three this Cartan nullity is unbounded even for a single simple injective of projective dimension three. One eleven-dimensional algebra on four simples has a simple injective such that iteratively adjoining the second kernels of minimal approximations, starting with A⊕Ω²M, leaves its coinduced projective dimension exactly three at every finite stage.

Evidence: [The infinite sequence of second kernels](notes/2026-12-05-183252-a-four-simple-algebra-with-an-infinite-sequence-of-second-approximation-kernels.md) · [Cartan nullity for one simple injective](notes/2026-12-05-183252-unbounded-cartan-nullity-for-the-first-syzygy-of-one-simple-injective.md) · [First syzygies and their Cartan matrix](notes/2026-12-04-162956-first-syzygies-and-the-cartan-matrix-of-their-generator.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes).

### 38. Dimension relations and the Euler form of an Auslander generator

Status: proved/agent

Statement: Let G be a generator-cogenerator with gl.dim End_A(G)≤3 and m indecomposable types beyond the regular module. For a finite-pd self-orthogonal family of size r and rank s in perfect K₀, its r−s dimensional relation space embeds as a totally isotropic subspace of the Euler form on the m extra coordinates. Hence 2(r−s)≤m+nullity(C_A) where C_A denotes the Cartan matrix. A finite-global-dimension algebra with at most one such extra type satisfies the sharp ordinary bound.

Evidence: [The Euler form on the extra summands of an Auslander generator](notes/2026-12-04-213747-the-euler-form-on-the-extra-summands-of-an-auslander-generator.md).

Dependencies: none.

### 39. A uniform bound on rigid families from their radicals

Status: proved/agent

Statement: For any two-sided ideal I in a finite-dimensional algebra, a pairwise Ext¹-orthogonal family of indecomposable modules X has at most s+b types if the quotients X/XI and the submodules XI use s and b indecomposable summand types, respectively. The dual estimate also holds. Taking I to be the radical gives a uniform finite bound for every tame algebra over an algebraically closed field. A square-zero ideal with representation-finite quotient gives a uniform bound of twice the quotient’s indecomposable count.

Evidence: [Radical sequences and tame algebras](notes/2026-12-04-135431-rigid-families-over-tame-algebras-and-their-radical-layers.md) · [Chen–Chen–Wen–Xia, Theorem B and its radical-category refinement](https://arxiv.org/abs/2611.41684v1) · [Higher Auslander representatives](notes/2026-12-04-143005-rigid-family-bounds-for-type-a-higher-auslander-derived-classes.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for the presilting bound.

### 40. Rigid families in small algebra dimension

Status: proved/agent

Statement: For every finite-dimensional algebra of dimension at most six over any field, there is a bound on the sizes of all pairwise mutually Ext¹-orthogonal families of distinct indecomposable finite modules, including self-extensions. The bound may depend on the algebra. An oversized self-orthogonal family requires algebra dimension at least six, and at least seven whenever the algebra has two or more simple types, and at least eight if its members are bricks. In a local algebra with radical cube zero and nonzero radical square, eventual Ext vanishing between an infinite-projective-dimension source and an infinite-injective-dimension target forces positive integers a,b with radical-layer lengths (1,a+b,ab). Every finite module of finite projective dimension over an algebra of dimension at most six has projective dimension at most two. Full-count finite-pd non-tilting requires dimension at least eight. Unequal relative projective and injective counts require dimension at least five, and cannot occur in a split local algebra with square-zero radical. The uniform bound for mutually Ext¹-orthogonal families also holds for nonlocal algebras through dimension seven; an infinite brick family therefore requires dimension at least eight. Over ℚ and ℂ every algebra of dimension at most seven bounds the sizes of its all-positive-degree self-orthogonal families.

Evidence: [All positive degrees through dimension seven](notes/2026-12-05-102649-uniform-bounds-through-dimension-seven-for-positive-degree-self-orthogonal-families.md) · [Nonlocal seven-dimensional algebras](notes/2026-12-05-073005-rigid-families-on-nonlocal-algebras-through-dimension-seven.md) · [Nonlocal dimension-six theorem](notes/2026-12-05-065801-the-sharp-summand-bound-on-nonlocal-algebras-through-dimension-six.md) · [Equal relative counts in dimension four](notes/2026-12-05-055945-equal-finite-relative-counts-in-algebra-dimension-four.md) · [Rigid families through dimension six](notes/2026-12-05-042717-uniform-bounds-for-mutually-rigid-families-through-dimension-six.md) · [Dimension five and finitistic dimension through six](notes/2026-12-05-035315-oversized-families-require-six-dimensions-and-full-count-nontilting-requires-seven.md) · [Local radical layers and eventual vanishing](notes/2026-12-05-033554-eventual-extension-vanishing-on-local-algebras-of-radical-cube-zero.md) · [Sharp-count exclusions for small dimensions](notes/2026-12-05-025819-lower-dimension-bounds-for-oversized-bricks-and-relative-counts.md) · [Rigid families on small algebras](notes/2026-12-05-023521-dimension-five-bounds-rigid-families.md).

Dependencies: none.

### 41. Three rigid summands on two-simple algebras of global dimension two

Status: proved/agent

Statement: Over any field, a finite-dimensional algebra with two simple module types and global dimension at most two has at most three distinct indecomposable summands in any module with zero first self-extension. The bound is attained over every field.

Evidence: [Rigid families at two simple types](notes/2026-12-05-021638-rigid-families-on-two-simple-algebras-of-global-dimension-two.md).

Dependencies: none.

### 42. Two-simple algebras with radical cube zero

Status: proved/agent

Statement: A split basic two-simple algebra with radical cube zero and finite global dimension is hereditary or is presented by arrows in both directions with exactly all length-two paths based at one vertex set to zero. In the latter case its global dimension is two. In arbitrary global dimension, a loopless split two-simple algebra of radical cube zero admits at most two summands in any self-orthogonal module of finite projective dimension or with isotypic top.

Evidence: [Two simples and radical cube zero](notes/2026-12-04-074556-two-simple-algebras-with-radical-cube-zero.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for independence in projective dimension at most two.

### 43. Integer Betti growth forced by a two-simple radical-cube-zero excess

Status: proved/agent

Statement: For a split loopless two-simple algebra with radical cube zero, let a,b count its two arrow directions and u,v the dimensions of the respective quadratic return spaces. An oversized self-orthogonal module requires a,b≥2, u,v>0, and two positive integer roots of D²−(ab−u−v)D+uv. These are the two-step projective and injective growth factors. Some summand must have both simple types in its top and some summand both types in its socle.

Evidence: [Alternating syzygies on two vertices](notes/2026-12-04-204039-alternating-syzygies-and-integral-growth-in-two-simple-algebras.md).

Dependencies: the radical-cube-zero Kronecker case of claim [32](#32-sharp-bounds-from-torsionless-finite-cores-and-first-syzygy-layers).

### 44. Corner and Euler restrictions on rank-two families

Status: proved/agent

Statement: A split two-simple algebra of finite global dimension with representation-finite vertex corners has a uniform finite bound on self-orthogonal family sizes. Coincident top and socle labels with representation-finite common corner give the sharp bound two; a family containing a simple also satisfies that bound. When the Cartan determinant is +1, any fixed nonzero self-orthogonal X forces dim End(Y)≥c_X(dim Y)² for every compatible self-orthogonal Y with a constant c_X>0. For two dual-number diagonal blocks and any finite arrow bimodule the sharp bound two follows from vanishing of Ext¹ and Ext² alone. Every ordinary self-orthogonal family over a triangular algebra with an artinian commutative local complete intersection and a division corner has at most two types, with arbitrary crossing.

Evidence: [Complete intersections](notes/2026-12-05-112540-ordinary-summand-bounds-for-a-complete-intersection-with-a-semisimple-corner.md) · [Top, socle and corner restrictions](notes/2026-12-04-141253-two-simple-algebras-with-prescribed-tops-and-socles.md) · [Euler growth](notes/2026-12-04-141253-quadratic-endomorphism-growth-in-rank-two.md) · [Two dual-number vertices](notes/2026-12-04-155133-two-dual-number-vertices-and-an-arbitrary-arrow-bimodule.md).

Dependencies: [70](#70-rigid-families-in-diagrams-over-an-acyclic-quiver) for the diagram bound.

### 45. Self-orthogonal families survive deleting one branch at a node

Status: proved/agent

Statement: For a split bound quiver algebra with a node, every finite or infinite self-orthogonal family admits an injection of indecomposable types into a self-orthogonal family over one common branch deletion, which has the same number of vertices. The transfer preserves finite projective dimension when present. Both branch deletions have global dimension at most the original value, and in finite global dimension the chosen deletion preserves all integral relations among the family’s dimension vectors. Thus Ringel’s wild τ-tilting finite examples, and their quotients, satisfy the sharp bound in arbitrarily high global dimension.

Evidence: [Node splitting and the two branch deletions](notes/2026-12-04-135750-self-orthogonal-families-at-a-node.md) · [Exact global dimension and the integral hyperplane](notes/2026-12-05-152830-global-dimension-and-dimension-vectors-after-separating-a-node.md).

Dependencies: none.

### 46. Deleting compatible simple modules without losing other summands

Status: proved/agent

Statement: Deleting any set of mutually self-orthogonal simples from a self-orthogonal family, by restriction to the complementary corner, preserves all remaining indecomposable types and positive Ext vanishing. On the additive family it quotients ordinary Hom by maps factoring through the deleted simples. Thus a connected two-simple oversized or infinite family containing a simple exists exactly when the same pathology occurs over a local algebra.

Evidence: [Deleting compatible simples](notes/2026-12-04-204039-deleting-simple-summands-of-self-orthogonal-families.md).

Dependencies: none.

### 47. Extension groups and the simple count after identifying vertices

Status: proved/agent

Statement: For a split basic algebra C, identify arbitrary sets of vertices to obtain A with the same radical. Extension groups of restricted modules split by ordered lists of jumps between distinct old vertices in one color and are tensor products of ordinary extension groups over C at these cuts. If A has finite global dimension or C has acyclic ordinary quiver, every restricted self-orthogonal family that lifts to C gives a presilting object upstairs with at least its restricted count plus n(C)−n(A) types, by adjoining shifts of old simples. In two colors, finite global dimension and an acyclic original quiver force C hereditary, A quadratic monomial and gl.dim A≤3, with equality attainable. The sharp bound then holds for every A-module family.

Evidence: [Extensions after identifying vertices](notes/2026-12-04-210903-extensions-and-presilting-summands-after-identifying-vertices.md) · [Two simple types and a directed radical extension](notes/2026-12-04-213747-two-simple-algebras-with-a-radical-embedding-into-a-directed-algebra.md).

Dependencies: none.

### 48. Diagonal resolutions and extension series over monomial corners

Status: proved/agent

Statement: Every finite-dimensional monomial algebra has a three-term resolution of its diagonal by exterior products of left and right path ideals. Its bounded derived category has Rouquier dimension at most two, and in finite global dimension its perfect category has diagonal dimension at most two. For any corner of an algebra of global dimension at most two with m complementary simple types, one nonnegative integral m by m matrix gives every Ext dimension sequence from degree three by its powers. Eventual Ext vanishing implies vanishing above m+2, and fixed-dimensional module pairs over an algebraically closed field admit a finite stratification by their entire Ext dimension sequence. A basic self-injective algebra has such a realization exactly in finite representation type, when the minimum ambient simple count is its number of indecomposable module types.

Evidence: [Diagonals, extension series and minimal realizations](notes/2026-12-04-230611-diagonals-and-extension-series-over-monomial-corners.md).

Dependencies: [28](#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two) and [27](#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras).

## Global dimension three and four

### 49. A hereditary model for third extensions on four vertex levels

Status: proved/agent

Statement: For a split basic bound quiver algebra A whose quiver has no directed walk of length four, exact functors F,G to a bipartite hereditary quiver give Ext³_A(X,Y)≅Ext¹(FX,GY) for all modules. If the total third-extension dimension between simples is at most one, every self-orthogonal sum has projective or injective dimension at most two and satisfies the sharp summand bound. The latter result also holds for split basic quadratic Koszul algebras of global dimension three with one such class.

Evidence: [The two functors and the top differential](notes/2026-12-05-171521-third-extensions-as-first-extensions-of-a-bipartite-quiver.md).

Dependencies: none.

### 50. Perfect source Hom complexes in hereditary gluings

Status: proved/agent

Statement: Let A be a triangular gluing of split hereditary path algebras H and J over any field. For a basic self-orthogonal sum M with endomorphism algebra E and total source X, its summand classes are rationally independent if RHom_H(Xᵢ,X) is E-perfect for each source restriction Xᵢ. Finite E-projective dimension of every source vertex evaluation suffices, as does finite E-injective dimension of every target evaluation.

Over arbitrary hereditary algebras, the classes are primitively independent if the crossing is injective on either side, or if its dual on one side belongs to the additive closure of one directing indecomposable.

Evidence: [Interpolation over a hereditary path algebra](notes/2026-12-05-145639-perfect-source-hom-complexes-and-independence-in-hereditary-gluings.md) · [Separation on one side](notes/2026-12-05-171521-self-orthogonal-families-separated-by-a-hereditary-crossing.md).

Dependencies: none.

### 51. A summand bound from the submodules generated by one triangular block

Status: proved/agent

Statement: Let A be a triangular gluing of a finite-global-dimension source H and a hereditary target J over a field. A self-orthogonal family has rationally independent ordinary classes if the endomorphism algebra of the sum of its source-generated parts has nonsingular rational Cartan matrix, applied to each finite subfamily. This holds when the nonzero source restrictions are bricks whose distinct types admit an ordering with no backward maps, allowing repetitions. In that case vanishing of all source Euler pairings bounds the family by n(J), including members supported solely on J.

Evidence: [Generated submodules and a lift of projective dimension one](notes/2026-12-05-140124-generated-submodules-and-the-summand-bound-for-triangular-algebras.md).

Dependencies: none.

### 52. Finite Euler tests on the second differentials

Status: proved/agent

Statement: For a finite self-orthogonal module M of projective dimension at most three, finiteness of the diagonal Euler test for a simple top of End(M) is equivalent to termination of repeated evaluation by M on a specified submodule of its second differential in the first tilted heart. At most n(A) tests can terminate. In global dimension three a nonzero coefficient in a relation among the summand classes forces nontermination for that index on both sides. The unrestricted derived-orthogonal torsion core can already be nonzero for a single self-orthogonal module of projective and ambient dimension three. First-heart evaluations can continue indefinitely on finite ordinary torsion objects; an explicit five-summand realization of the same submodule at the required second differential terminates after two evaluations.

Evidence: [Nontermination on a torsion object and the second differential in the Kronecker example](notes/2026-12-05-182036-a-nonterminating-kronecker-evaluation-and-the-kernel-of-a-second-differential.md) · [Opposite first tilts, finite evaluations and a nonzero core](notes/2026-12-05-174416-opposing-hearts-and-one-termination-test-for-each-simple-top.md).

Dependencies: none.

### 53. Three-dimensional APR reflections at a Serre pair of endpoints

Status: proved/agent

Statement: Let C be split of global dimension at most two and let νU≅V[2] with U,V ordinary and End(V)=k. Attach one source with old radical U and one sink with old injective V, using any subspace of Hom(U,V) as dual endpoint path space. The only indecomposable pair with nonzero fourth Ext is the source and sink simples. Reflecting either endpoint lowers the global dimension to at most three and preserves the ordinary self-orthogonal families omitting that simple. The same assertions hold for bounded face posets of closed connected surfaces with a fundamental class over the field.

Evidence: [Serre duality and the two one-point extensions](notes/2026-12-05-162821-a-three-dimensional-reflection-of-source-and-sink-extensions-related-by-serre-duality.md) · [The surface bar complex and the projective plane](notes/2026-12-05-162821-reflecting-an-endpoint-in-the-bounded-face-poset-of-a-surface.md) · [Stable Auslander functors, representable summands and thin coefficients](notes/2026-12-05-170206-representable-summands-for-reflected-auslander-endpoints.md).

Dependencies: none.

### 54. Minimum global dimension for the six- and eight-simple trace algebras

Status: proved/agent

Statement: For the six-simple algebra carrying r mutually self-orthogonal bricks, r≥2, and its opposite, fourth Hochschild cohomology has dimension at least r(r−1) over any field containing r distinct nonzero elements. The eight-simple centered-interval algebra has nonzero fourth Hochschild cohomology. Over an algebraically closed field of the indicated characteristic the minimum global dimension in these derived classes is four. Every complete-discrete-valuation-ring flat deformation of either trace algebra has generic global dimension four. Over a coefficient B of global dimension two with T=Ext²_B(DB,−) and T^q=0, a mutually Ext¹-orthogonal semibrick has size at most q n(B)−1 for q≥2. In global dimension at most three the usual two-branch trace heart with an identity branch has at most 2n(B)−1 unshifted ordinary labelled graphs under the ordinary-label assumptions.

Evidence: [Exceptional pairs in flat deformations and the centered-interval Hochschild class](notes/2026-12-05-155756-fourth-extensions-through-flat-deformations-of-the-six-and-eight-simple-algebras.md) · [Top inverse Serre functor](notes/2026-12-05-112540-summand-bounds-for-hereditary-gluings-and-ordinary-trace-diagrams-in-global-dimension-three.md) · [Fourth Hochschild cohomology of the six-simple examples](notes/2026-12-04-063510-fourth-hochschild-cohomology-of-the-six-simple-algebras.md) · [Six-simple construction and coefficient modules](notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md).

Dependencies: none.

### 55. Fourth extensions and third syzygies over the six-simple algebras

Status: proved/agent

Statement: In the two-branch trace heart over a multi-source extension of a hereditary coefficient H, every fourth extension group is a single first extension over H between an explicit kernel on the source side and the highest target cohomology restricted to H. For r≥4 distinct nonzero ground-field labels in the six-simple example there are exactly r nonprojective third-syzygy summand types. Their stable endomorphism algebra is kʳ, and the maximum matrix rank of fourth-extension dimensions is r. Adjoining any proper subset of these types, or any finite set of ordinary pure target modules, to the regular generator still gives endomorphism-algebra global dimension at least four.

Evidence: [Exact third-syzygy types and target enlargements](notes/2026-12-05-045022-third-syzygies-at-the-marked-kronecker-slopes.md) · [Fourth extensions over the hereditary subquiver](notes/2026-12-04-210903-fourth-extensions-and-third-syzygies-in-the-six-simple-trace-algebras.md).

Dependencies: the six-simple trace construction of claim [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families).

### 56. Rank of fourth extensions after one exceptional-simple deletion

Status: proved/agent

Statement: Let Γ be split basic of global dimension at most three and let e delete an exceptional simple. If the corner eΓe has global dimension four, every matrix of fourth-extension dimensions between two finite lists of corner modules has rank at most one. This excludes the six-simple weighted-trace algebras with at least four marks as such corners.

Evidence: [The evaluation triangle and the two outer factors](notes/2026-12-05-152830-fourth-extensions-after-exceptional-simple-deletion-and-a-five-simple-test.md).

Dependencies: cartan-determinant-counterexample:19.

### 57. Testing global dimension with an auxiliary algebra of morphisms

Status: proved/agent

Statement: Let A have global dimension at most four. Adjoin modules of projective dimension at most one without projective summands to the projectives by pulling back their stable endomorphisms along a basic algebra K of global dimension at most three. Write T for their Auslander–Reiten translate and W_P=Hom_A(P,T) for old projectives P. The new algebra has global dimension at most three exactly when all W_P have K-projective dimension at most one, all cones of P→RHom_K(W_P,T) have A-injective dimension at most two, and RHom_K(DK,T) has A-injective dimension at most four.

Evidence: [Coefficients of global dimension up to three](notes/2026-12-05-152830-testing-global-dimension-with-an-auxiliary-algebra-of-dimension-at-most-three.md) · [Hereditary test and the evaluation morphism](notes/2026-12-05-150215-testing-global-dimension-three-after-adjoining-a-hereditary-algebra-of-morphisms.md) · [Two Kronecker tests on the six-simple algebra](notes/2026-12-05-150215-a-third-extension-obstruction-for-two-kronecker-tests-on-the-six-simple-algebra.md).

Dependencies: none.

### 58. Third extensions on the four-level homogenized sl₂ algebra

Status: proved/agent

Statement: On the 56-dimensional complex sl₂ algebra, if the first t-arrow of M is injective and the last t-arrow of N is surjective, Ext³(M,N) is dual to Lie Hom from the largest genuine Lie quotient of the last pencil of N to the largest genuine Lie subspace of the first pencil of M. When the middle t-arrow is invertible and the last t-kernel is a line, first-extension rigidity forces honest middle Lie operators. Every mutually self-orthogonal family of such indecomposables has at most four members.

Evidence: [The dual top differential, flags and deformation of the operators](notes/2026-12-05-155756-third-extensions-and-boundary-subspaces-on-the-four-level-sl2-algebra.md).

Dependencies: enomoto-questions:16, enomoto-questions:32.

### 59. Target injective dimension for a common dual-number source

Status: proved/agent

Statement: In an ordinary gluing of two finite-dimensional hereditary algebras H and J, let r≥3 self-orthogonal family members have the same source X with End_H(X)=k[t]/(t²) and Ext¹_H(X,X)≠0. Suppose source restriction identifies every diagonal endomorphism space with k·1 and every off-diagonal Hom space with k·t. Then the sum of the target restrictions has infinite injective dimension as a left module over the endomorphism algebra of the family. For the two-arrow Kronecker target over an algebraically closed field, self-orthogonal scalar bricks with one fixed source of endomorphism dimension one or two have primitive independent classes and number at most three for arbitrary attachments. At a length-two homogeneous Kronecker source the maximum is two. The split path-algebra version holds over every field.

Evidence: [The bound at a fixed source with arbitrary attaching maps](notes/2026-12-05-183252-three-bricks-at-a-common-source-for-an-arbitrary-kronecker-crossing.md) · [Comparison over the family endomorphism algebra and a four-vertex exclusion](notes/2026-12-05-142654-a-common-dual-number-source-and-extensions-over-the-family-endomorphism-algebra.md).

Dependencies: none.

## Presilting complexes and cohomology

### 60. Three-term presilting complexes and primitive summand classes

Status: proved/agent

Statement: Over any field, the distinct indecomposable summand classes of a presilting complex in the three-term window of any silting complex form a basis of a direct summand of K₀(per A). The same holds in the standard four-term window when the torsion class generated by the top cohomology module is functorially finite, in particular over every τ-tilting finite algebra. In both cases full rank characterizes silting. For a self-orthogonal module of projective dimension at most two, full rank thus characterizes classical tilting and implies faithfulness. For triangular gluings of two hereditary blocks with one of finite representation type, ordinary self-orthogonal summands give primitive classes and full count gives classical tilting. A four-vertex acyclic counterexample to either statement needs two arrows at each adjacent step. All split acyclic algebras of dimension at most eleven satisfy the ordinary sharp bound.

Evidence: [Hereditary blocks and small directed algebras](notes/2026-12-05-091436-four-vertex-gluings-and-the-sharp-bound-for-directed-algebras-through-dimension-eleven.md) · [Three- and four-term windows](notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md) · [Tilting at full rank in projective dimension two](notes/2026-12-04-130806-tilting-at-full-rank-in-projective-dimension-two.md) · [Integral Euler tests over every field](notes/2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md).

Dependencies: [boundedness-counterexample:85](../boundedness-counterexample/CLAIMS.md#85-independence-for-self-orthogonal-modules-of-projective-dimension-at-most-two).

### 61. Cohomology determines rigid complexes through projective dimension three

Status: proved/agent

Statement: Over any field, rigid bounded complexes of finite modules over a finite-dimensional algebra with degreewise isomorphic cohomology of projective dimension at most three are isomorphic. In any pairwise shift-one-rigid family with this projective-dimension bound, the graded cohomology multiplicity vectors of its indecomposable types are integrally independent. In ambient global dimension at most two the cohomology modules in each degree are also pairwise Ext¹-orthogonal. For presilting families there, the Laurent polynomials of split cohomology multiplicities are independent over F(t) for every field F. All finite lists of their distinct translates are primitively independent over the integers. The total number of available cohomology types consequently bounds presilting families in arbitrary amplitude. For pretilting families twice the maximum ordinary Ext¹-rigid family size suffices. An infinite pretilting family forces an infinite ordinary Ext¹-rigid family in the cohomologies of a single parity.

Evidence: [Rigidity through projective dimension three](notes/2026-12-04-123903-rigid-complexes-with-cohomology-of-projective-dimension-three.md) · [Postnikov classes, the open orbit and descent](notes/2026-12-04-084630-cohomology-determines-rigid-complexes-in-global-dimension-two.md) · [Laurent independence of cohomology](notes/2026-12-04-161753-laurent-independence-of-presilting-cohomology.md).

Dependencies: none.

### 62. Recognizing rigid, presilting and silting complexes from their cohomology

Status: proved/agent

Statement: For a finite-dimensional algebra of global dimension at most two over any field, generic ranks of the adjacent degree-two Postnikov differentials and ordinary first Ext groups characterize which bounded graded modules occur as cohomology of a rigid or presilting complex. The generic endomorphism algebra on cohomology determines its indecomposable summand multiplicities. For presilting cohomology in degrees u through v, a generation test takes v−u+3 finite evaluations. Mixed rank tests recover the order on the basic silting complexes.

Evidence: [Recognizing complexes from their cohomology](notes/2026-12-04-133940-recognizing-silting-complexes-from-their-cohomology.md).

Dependencies: [61](#61-cohomology-determines-rigid-complexes-through-projective-dimension-three) for uniqueness over the ground field.

### 63. Presilting bounds for graded radical-square-zero algebras and exceptional pairs

Status: proved/agent

Statement: In the perfect category of a finite-dimensional split basic graded algebra with homogeneous radical of square zero and zero differential, every presilting object has at most as many indecomposable summands as vertices, for arbitrary arrow degrees. This includes arbitrary amplitude in an algebraic category generated by a full exceptional pair with finite-dimensional total Hom. The arbitrary-amplitude bound also holds for a pair of semiorthogonal division objects over any field, hence for every two-simple algebra of global dimension at most two. A two-simple finite-global-dimension algebra over an algebraically closed field with an oversized self-orthogonal module must therefore be derived simple. Every bounded complex of finite modules over an ordinary split radical-square-zero algebra with no positive shifted self-maps satisfies the same sharp bound, in arbitrary global dimension. It therefore holds in every derived-equivalent module heart, including for modules of infinite projective dimension. In the category generated by a full split exceptional pair with finite total crossing space, every presilting pair of distinct indecomposables is silting. Over any finite-dimensional algebra a full-count presilting object is silting if all but one of its summands already belong to a single silting object. For every ordinary radical-square-zero algebra, allowing nonsplit vertices over an arbitrary field, full-count perfect presilting objects generate in any amplitude.

Evidence: [Full count forces generation](notes/2026-12-05-084442-full-count-perfect-presilting-generates-over-radical-square-zero-algebras.md) · [Generation at full count](notes/2026-12-05-031809-finite-projective-dimension-at-full-summand-count.md) · [Bipartite graded quivers and the hereditary cover](notes/2026-12-04-141253-presilting-complexes-for-bipartite-graded-quivers.md) · [Graded radical-square-zero algebras](notes/2026-12-04-144842-presilting-complexes-over-graded-square-zero-algebras.md) · [Two division vertices](notes/2026-12-04-155133-presilting-complexes-with-two-division-vertices.md) · [The entire bounded derived category in radical square zero](notes/2026-12-04-204039-positive-orthogonality-in-the-entire-bounded-derived-category-of-a-radical-square-zero-algebra.md).

Dependencies: none.

### 64. Uniform presilting bounds from the torsionless indecomposables

Status: proved/agent

Statement: Over every finite-dimensional algebra with b indecomposable torsionless module types and n simple types, every basic perfect presilting complex has at most 2b−n summands when b is finite. More locally the bound is the number of boundary types plus the number of cycle types minus n, counting the n indecomposable projectives in each list. Both estimates are independent of amplitude and global dimension.

Evidence: [Arbitrary-amplitude presilting over torsionless-finite algebras](notes/2026-12-04-174557-arbitrary-amplitude-presilting-over-torsionless-finite-algebras.md).

Dependencies: [65](#65-uniform-bounds-for-rigid-families-in-derived-categories-of-representation-finite-algebras) and Jasso's τ-tilting reduction.

### 65. Uniform bounds for rigid families in derived categories of representation-finite algebras

Status: proved/agent

Statement: Let R be a finite-dimensional algebra over any field with b indecomposable finite module types. In Dᵇ(mod R), a pairwise shift-one-rigid family in cohomological degrees a through d has at most (2(d−a)+1)b indecomposable types. Consequently every algebra derived equivalent to R has a uniform finite bound for Ext¹-rigid families of finite modules. This includes all derived representatives of the classical Auslander algebra of a linearly oriented Dynkin quiver of type A.

Evidence: [Splittings of complexes, cycles and boundaries](notes/2026-12-04-083724-rigid-families-in-derived-categories-of-representation-finite-algebras.md) · [Higher Auslander representatives](notes/2026-12-04-143005-rigid-family-bounds-for-type-a-higher-auslander-derived-classes.md) · [Endomorphism algebras of rigid modules in finite type](notes/2026-12-04-144842-rigid-families-over-endomorphism-algebras-in-finite-type.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for the presilting summand bound.

### 66. Presilting families of shifts of modules in global dimension two

Status: proved/agent

Statement: Over any finite-dimensional algebra of finite global dimension and n simple types, a presilting family of shifts of pairwise distinct indecomposable modules of projective dimension at most two has at most ⌊(n+2)²/8⌋ members. With at most two occupied shifts, or for n≤4, it has at most n. For n=5, excess requires three pairs at three different shifts and each pair has singular ordinary Hom dimension matrix. In global dimension two an infinite presilting family must have infinitely many members with standard cohomology in more than one degree.

Evidence: [Shifted modules in global dimension two](notes/2026-12-04-064523-presilting-families-of-shifted-modules-in-global-dimension-two.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for independence of module classes in projective dimension at most two.

### 67. Representing presilting objects in their cohomological width

Status: proved/agent

Statement: Over an algebra of finite global dimension, let P be presilting with ordinary cohomology in [−w,0]. If the finite modules X satisfying Hom(X,P[i])=0 for all i>0 are contravariantly finite, some classical tilting module T gives a model for P in add T supported in [−w,0]. For w≤2 the summand classes are primitively independent with silting at full rank. The hypothesis holds in finite representation type.

Evidence: [Cohomological width and resolving approximations](notes/2026-12-04-174557-cohomological-width-and-contravariantly-finite-resolving-subcategories.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for the three-weight conclusion.

### 68. Restrictions on the ends and semiorthogonal decompositions of presilting complexes

Status: proved/agent

Statement: In global dimension at most two, the bottom cohomology of a nonstalk indecomposable and the top cohomology of another such member of the same presilting family share no indecomposable type whenever the bottom degree is at most the top degree. Gluings of two finite pretilting families with vanishing graded Hom in one direction give a bound by the total number of endpoint types, even with arbitrary translates. For ordinary self-orthogonal endpoint families in global dimension two this gives the simple-count bound.

Evidence: [The two end cohomologies](notes/2026-12-04-165216-the-end-cohomologies-of-presilting-complexes-in-global-dimension-two.md) · [Presilting complexes from two pretilting subcategories](notes/2026-12-04-165741-presilting-complexes-glued-from-two-pretilting-subcategories.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) and [62](#62-recognizing-rigid-presilting-and-silting-complexes-from-their-cohomology).

### 69. Laurent independence of restrictions to two dg blocks

Status: proved/agent

Statement: If a presilting family's two projections in a proper dg gluing involve altogether b indecomposable types up to shift, it has at most b types when the blocks have no nonzero shift-periodic objects. Their split restriction vectors are independent over F(t) for every field F. Two Dynkin blocks give the sum of their positive-root counts as a uniform bound. For two projective lines over an algebraically closed field glued by shifted point evaluations, each side with m distinct marked points contributes at most m+max(2,m) to the bound. Any finite-support coherent crossing complex between two domestic weighted projective lines in algebraically closed characteristic zero gives a uniform whole-category bound, allowing thickened support and arbitrary differentials. For two unweighted projective lines in any algebraically closed field an ordinary finite-global-dimension heart has uniformly bounded self-orthogonal families whenever the torsion in the cohomology sheaves of the gluing kernel has no curve dominating both factors. For a line-bundle kernel on a smooth geometrically integral genus-one correspondence with both projections finite flat of degree two, every presilting family has at most four summands over any field.

Evidence: [Genus-one correspondence](notes/2026-12-05-042717-presilting-summands-for-a-genus-one-correspondence-of-bidegree-two-two.md) · [Bounds for two projective lines](notes/2026-12-05-033554-bounds-for-two-projective-lines-glued-by-a-kernel.md) · [Presilting in two-block dg gluings](notes/2026-12-04-182437-presilting-summand-bounds-for-dg-gluings-and-marked-projective-lines.md) · [Finite-support gluings of domestic weighted lines](notes/2026-12-04-194051-presilting-bounds-for-finite-support-gluings-of-domestic-weighted-lines.md).

Dependencies: [62](#62-recognizing-rigid-presilting-and-silting-complexes-from-their-cohomology) for ordered independence.

### 70. Rigid families in diagrams over an acyclic quiver

Status: proved/agent

Statement: For diagrams over a finite acyclic quiver with finite-dimensional vertex algebras and arrow bimodules and no further path relations, a pairwise Ext¹-orthogonal family has at most Σᵥ |Gᵥ| indecomposable types if every vertex entry at v and every incident incoming arrow-functor image there belongs to add Gᵥ. In the bipartite case with all arrows from sources to sinks, the vertex entries alone suffice and their signed split multiplicity vectors form a primitive independent family. Representation-finite vertex algebras give a uniform bound by their total indecomposable count over every field.

Evidence: [Relative projective presentations and the bound](notes/2026-12-04-081940-rigid-families-in-quiver-diagrams.md#the-relative-projective-presentation) · [Vertex restrictions](notes/2026-12-04-143005-vertex-restrictions-in-bipartite-diagrams.md) · [Periodic vertex modules](notes/2026-12-04-144842-self-orthogonal-diagrams-over-periodic-vertex-algebras.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for the presilting summand bound.

### 71. Silting reduction for acyclic dg quivers with degree-minus-one relation arrows

Status: proved/agent

Statement: The perfect category of a free finite acyclic dg quiver with arrows of degrees zero and minus one is a silting reduction of an ordinary algebra of global dimension at most two. A presilting family lifts on adjoining one new projective for each negative arrow. Its numerical excess is preserved, and an infinite presilting family also lifts.

Evidence: [Silting reduction for relation arrows](notes/2026-12-04-165216-silting-reduction-for-quivers-with-degree-minus-one-relation-arrows.md). The proof uses Iyama–Yang silting reduction.

Dependencies: none.

### 72. Radical-cube-zero module excess transfers to presilting in global dimension two

Status: proved/agent

Statement: Every split basic algebra with radical cube zero and an oversized ordinary self-orthogonal family yields a finite-dimensional algebra of global dimension at most two over the same field with an oversized perfect presilting complex. An actual infinite family also transfers to one such algebra when the widths of its graded lifts are bounded.

Evidence: [From radical cube zero to global dimension two](notes/2026-12-04-174557-radical-cube-zero-excess-and-presilting-in-global-dimension-two.md).

Dependencies: [33](#33-the-summand-bound-for-positively-graded-torsionless-finite-algebras) and [71](#71-silting-reduction-for-acyclic-dg-quivers-with-degree-minus-one-relation-arrows).

### 73. Rank-one boundary bands for presilting complexes on rectangular grids

Status: proved/agent

Statement: Over an algebraically closed field every indecomposable presilting complex on a finite product of two chains, in arbitrary amplitude, restricts modulo xy to a single multiplicity-one graded homotopy band. Its word fixes its scalar monodromy up to the sign convention. The complete boundary word with its gradings distinguishes compatible indecomposables. On a three-dimensional grid a self-orthogonal indecomposable local system on a connected convex support exists exactly when its order complex is contractible, in which case it is the constant line.

Evidence: [Rank-one boundary bands on rectangular grids](notes/2026-12-04-220601-rank-one-boundary-bands-for-presilting-complexes-on-rectangular-grids.md) · [Local systems on convex grid supports](notes/2026-12-04-220601-self-orthogonal-local-systems-on-convex-grid-supports.md). The proof uses graded Serre duality in dimension two and the Bekkert–Merklen classification for finite gentle algebras.

Dependencies: none.

### 74. Counting self-orthogonal line diagrams over bimodule-periodic algebras

Status: proved/agent

Statement: For a bimodule-periodic algebra R and the radical-square-zero line D on N+1 vertices, N≥1, so(R⊗D)=N n(R)+p_N(R), where p_N(R) counts the supremum of sizes of presilting objects supported in degrees 0 through N. After adjoining the N n(R) projective disks, maximal sums correspond to presilting sums maximal in that interval, and infinite compatible families correspond in both directions.

Evidence: [Self-orthogonal line diagrams and the finite-global-dimension implication](notes/2026-12-04-075734-self-orthogonal-line-diagrams-over-periodic-algebras.md) · [Finite-interval disk calculation](../boundedness-counterexample/notes/2026-08-24-124452-oversized-presilting-transfer.md).

Dependencies: none.

### 75. Pretilting complexes in no heart

Status: proved/agent

Statement: One finite-dimensional complex algebra of finite global dimension has an infinite family of mutually pretilting, pairwise nonisomorphic indecomposable four-term projective complexes, each of which lies in no heart of a t-structure on its bounded derived category. Their classes are the successive multiples m·v for m≥2 of a single nonzero integral Grothendieck class v.

Evidence: [Serre duality and the heart obstruction](notes/2026-12-04-042515-pretilting-complexes-in-no-heart.md) · [Truncated Lie cochains and the finite directed realization](notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md) · [Projective dimension three](notes/2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md).

Dependencies: none.

### 76. Indecomposable presilting complexes of class zero

Status: proved/agent

Statement: For every field k and integer b ≥ 1, a connected finite-dimensional k-algebra A of finite global dimension admits b perfect complexes of zero class in integral K₀(per A). Each has endomorphism ring k and nonzero self-Hom in degree −1. Degree-zero Hom between distinct members and all positive Hom between any two members vanish. One A admits an infinite such family if k has characteristic zero or positive transcendence degree over 𝔽ₚ in characteristic p. In characteristic zero one can take gl.dim A ≤ 138.

Evidence: [Construction, field ranges and geometric realization over ℂ](notes/2026-12-03-205530-indecomposable-presilting-complexes-of-class-zero.md) · [Graded resolution, stable morphisms and the 199-level interval](notes/2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md).

Dependencies: [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension), [boundedness-counterexample:107](../boundedness-counterexample/CLAIMS.md#107-integral-obstructions-to-tilting-completion-on-pairs-of-summands).

### 77. An infinite-rank thick subcategory with only indecomposable basic presilting objects

Status: proved/agent

Statement: In the perfect category of a finite-dimensional complex algebra of global dimension two there is a thick subcategory with countably infinite free Grothendieck group whose nonzero basic presilting objects are exactly the shifts of the individual members of a countable exceptional family.

Evidence: [Presilting classification for the marked local systems](notes/2026-12-04-043530-presilting-in-the-thick-subcategory-of-the-marked-local-systems.md) · [Marked local systems and their mutual Ext](notes/2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#marking-the-fixed-line).

Dependencies: none.

## Tilting and generation

### 78. The whole derived perpendicular of a faithful full-basis module

Status: proved/agent

Statement: Three quiver representations give a faithful pretilting module whose summand classes form an integral basis and whose thick closure is proper on a 21-simple algebra of dimension 325 and global dimension eight, with the Liu–Shen category as its entire right perpendicular. On the split 130-simple rational algebra of dimension 1,995 the faithful non-tilting full-basis module detects every nonzero ordinary module by Hom or higher Ext on each side. Its entire right derived perpendicular is Krah’s nonzero phantom category supported at the last position of the nine-arrow line, and the left perpendicular is the opposite-side surface phantom at its first position. Each nonzero perpendicular object has cohomology of both parities. Every rational point of the surface supplies a distinct such complex with graded self-Hom dimensions 1,14,92,139,60. This holds over ℚ and ℂ.

Evidence: [The three quiver modules](notes/2026-12-05-175513-three-quiver-representations-give-a-faithful-nongenerating-integral-basis.md) · [Endpoint adjunctions and ordinary detection](notes/2026-12-05-173947-both-derived-perpendiculars-of-the-faithful-full-basis-module.md) · [Projected point complexes](notes/2026-12-05-175008-projected-rational-points-in-the-perpendicular-of-the-ordinary-full-basis-module.md).

Dependencies: [79](#79-a-faithful-non-generating-integral-basis-over-the-rationals-and-complexes).

### 79. A faithful non-generating integral basis over the rationals and complexes

Status: proved/agent

Statement: One rational split directed algebra with 130 simples, dimension 1,995 and global dimension at most twelve has infinitely many faithful noncompletable pretilting modules of full summand count whose classes form integral bases of K₀. They share precisely 117 projective summands. The last line of one basis has forty sixth extensions to the first line of the next. The assertions also hold over ℂ.

Evidence: [The geometric divisors and ordinary modules](notes/2026-12-05-171141-a-faithful-nontilting-module-whose-classes-form-an-integral-basis.md) · [The 32 interpolation determinants at the ten rational points](../../results/self-orthogonal-pathologies/krah-ten-rational-points.md). The proof uses Krah's exceptional collection and Chang–Tang's ordinary Ext comparison.

Dependencies: none.

### 80. An ordinary Boolean incidence module can fail tilting with a full integral basis

Status: proved/agent

Statement: The Boolean incidence algebra of rank 2³⁴⁸ over ℚ and ℂ has a faithful, finite-projective-dimension self-orthogonal module whose summands form an integral basis and which has no tilting completion. Its whole right perpendicular is the Liu–Shen phantom, already realized by a collection of complexes on a 335-point poset. The derived embedding of a split directed algebra in a Boolean incidence algebra can be given an exceptional complement. Elementary face modules transfer a nonfull presilting basis to ordinary modules, with the entire right perpendicular equal to the original surface phantom at the last cube corner. For the weaker faithful full-count conclusion rank 23 suffices, and a 115-point finite poset admits 115 scalar-brick summands with Euler matrix of rank two.

Evidence: [Exceptional complements](notes/2026-12-05-173947-exceptional-complements-for-the-ordinary-poset-and-boolean-embeddings.md) · [The ordinary Boolean modules](notes/2026-12-05-173947-ordinary-faithful-full-basis-modules-on-a-boolean-lattice.md) · [The explicit Boolean rank](notes/2026-12-05-175128-a-335-point-poset-and-a-counted-boolean-rank-for-a-nongenerating-integral-basis.md) · [The signed cube complex](notes/2026-12-05-175008-a-signed-cube-complex-detects-the-missing-surface-category.md) · [The rank-23 example and 115-point poset](notes/2026-12-05-173947-faithful-full-count-modules-on-the-rank-23-boolean-lattice-and-a-115-point-poset.md).

Dependencies: [79](#79-a-faithful-non-generating-integral-basis-over-the-rationals-and-complexes), [133](#133-homological-embeddings-of-ordinary-directed-modules-in-incidence-algebras), [134](#134-ordinary-incidence-modules-embed-on-the-boolean-lattice-of-subsets).

### 81. Five full-count nontilting summands over every field

Status: proved/agent

Statement: Over every field the same integral construction gives a split algebra of dimension 35 with five simple types and global dimension four and a faithful basic self-orthogonal finite module of finite projective dimension with five distinct indecomposable summands whose thick closure is proper in the perfect category. An ambient dimension of at least eight is necessary over every field.

Evidence: [Dimension-eight lower bound](notes/2026-12-05-091436-full-count-tilting-through-algebra-dimension-seven.md) · [Dimension 35 and faithfulness](notes/2026-12-05-062953-a-faithful-five-summand-nontilting-module-in-dimension-35.md) · [Five-simple construction and all-field certificate](notes/2026-12-05-053004-a-five-simple-42-dimensional-full-count-nontilting-module-over-every-field.md).

Dependencies: none.

### 82. Arbitrarily wide complete perpendiculars on both sides of an oversized module

Status: proved/agent

Statement: In split finite global dimension one can preserve the excess of a finite self-orthogonal module while requiring every nonzero object of either complete derived perpendicular to have cohomological width at least any prescribed t. A perfect presilting partner of width less than t must have its cohomological interval meet degree zero. This excludes all nonzero shifts of ordinary modules other than shift zero.

Evidence: [Width of both complete perpendiculars](notes/2026-12-04-192033-wide-complete-perpendiculars-of-oversized-self-orthogonal-modules.md).

Dependencies: none.

### 83. Countable big tilting completions of self-orthogonal families

Status: proved/agent

Statement: Over a finite-dimensional algebra of finite global dimension and any field, the large right perpendicular of a self-orthogonal subcategory W of finite modules has a tilting generator of at most countable k-dimension. Every member of its tilting kernel splits into summands of at most countable k-dimension. Every pure-injective member is Σ-pure-injective, splits into indecomposables and has only finitely many finite-dimensional indecomposable summand types. An infinite self-orthogonal family has no pure-injective representative. For any countable set of finite tests, even in infinite projective dimension, the cotorsion kernel has a countable-dimensional additive generator and the same pure-injective conclusions. In the infinite or oversized case every tilting representative has a countably infinite-dimensional summand and none is pure projective. When the finite kernel has finite type, all finite summands can be split off simultaneously. If the class is presented by first extensions from a semibrick, every nonclassical tilting representative has an infinite-dimensional indecomposable summand, countably dimensional for the self-orthogonal classes here. Over a hereditary algebra every finite list of first-Ext tests admits a finite semibrick presentation.

Evidence: [Countable tilting modules and pure projectivity](notes/2026-12-04-130212-countable-big-tilting-completions-and-pure-projectivity.md) · [Pure-injective summands and finite hulls](notes/2026-12-04-142452-pure-injective-summands-of-tilting-completions.md) · [Finite summands and filtration depth](notes/2026-12-04-153516-finite-summands-of-pure-injective-tilting-kernels.md) · [Semibricks and indecomposable tilting summands](notes/2026-12-04-210903-relative-injective-envelopes-of-semibricks-and-indecomposable-tilting-summands.md) · [Finite first-extension tests over hereditary algebras](notes/2026-12-04-210903-semibrick-presentations-of-finite-first-extension-tests-over-hereditary-algebras.md).

Dependencies: [114](#114-one-sided-approximations-and-loewy-length).

### 84. Compulsory Prüfer and Leavitt summands in a tilting class

Status: proved/agent

Statement: Over every field a connected ten-simple algebra of global dimension four has an oversized self-orthogonal test of projective dimension three such that every big tilting representative contains a countably infinite-dimensional indecomposable and a countably infinite-dimensional module whose nonzero direct summands are all isomorphic to itself and decomposable. No representative of this class admits a decomposition into indecomposables. The same pair of summands is forced by one simple injective over a three-simple algebra of global dimension two.

Evidence: [Prüfer and Leavitt summands](notes/2026-12-04-150227-pruefer-and-leavitt-summands-in-every-tilting-completion.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) for the oversized family and [92](#92-finite-right-perpendiculars-do-not-determine-finite-tilting-kernels) for the simple-injective reduction.

### 85. Infinite indecomposable summands in seven-simple tilting examples

Status: proved/agent

Statement: For each r≥7 a connected seven-simple algebra of global dimension at most five admits a self-orthogonal test with r+1 summands such that every big tilting representative of its class contains both a localized polynomial module and a Prüfer module as infinite-dimensional indecomposable summands.

Evidence: [Pure-block partners of the six-simple family and a seven-simple tilting completion](notes/2026-12-04-225306-the-pure-block-kernel-of-the-six-simple-family-and-a-seven-simple-completion.md).

Dependencies: [86](#86-maps-between-an-oversized-finite-test-and-any-big-tilting-completion) and [87](#87-the-lukas-right-class-as-an-inverse-image-of-a-class-of-self-orthogonal-tests).

### 86. Maps between an oversized finite test and any big tilting completion

Status: proved/agent

Statement: In finite global dimension, for every oversized finite U in the tilting kernel Add(T), the two modules Hom(U,T) and Hom(T,U) over End(U) on their respective sides have infinite projective and injective dimension. For maximal finite U, the complement with no finite-dimensional summands still has infinite projective dimension on both Hom sides. If the finite kernel has finite type, the large kernel modulo its finite summands detects and lifts indecomposable summands from the derived quotient. The Lukas tilting class of the Kronecker algebra has no nonzero indecomposables in its kernel; it is tested by all preprojectives, outside the self-orthogonal hypothesis.

Evidence: [Maps to and from an oversized tilting summand](notes/2026-12-04-213747-homological-dimensions-of-maps-to-and-from-an-oversized-tilting-summand.md) · [The tilting kernel modulo its finite summands](notes/2026-12-04-213747-the-large-tilting-kernel-in-the-derived-quotient-by-its-finite-summands.md) · [The Lukas tilting module](notes/2026-12-04-213747-indecomposable-summands-and-the-lukas-tilting-module.md).

Dependencies: [102](#102-hom-finiteness-of-perfect-quotients-by-presilting-objects) and [83](#83-countable-big-tilting-completions-of-self-orthogonal-families).

### 87. The Lukas right class as an inverse image of a class of self-orthogonal tests

Status: proved/agent

Statement: There is a finite bimodule sending the actual mapping-torus self-orthogonal bricks over a complex algebra of finite global dimension to all Kronecker preprojectives of dimension (a,a+1) for a≥1. Its exact right adjoint pulls their right class back to the Lukas class. The adjoint of a Lukas generator has nonzero reverse second extensions with every mark, and therefore lies outside the kernel. In either pure block two-sided positive orthogonality to two or more marks already forces complete perpendicularity between the corresponding coefficients.

Evidence: [The Kronecker preprojectives from the mapping-torus bricks](notes/2026-12-04-220601-a-finite-bimodule-from-self-orthogonal-bricks-to-kronecker-preprojectives.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) and [86](#86-maps-between-an-oversized-finite-test-and-any-big-tilting-completion).

### 88. Finite-rank maps under tilting from a τ-tilting finite algebra

Status: proved/agent

Statement: For a module of infinite dimension κ over a τ-tilting finite algebra, removing a submodule of dimension less than κ and restricting the target by codimension less than κ still allows a map with nonzero finite brick image. Under a classical derived equivalence from this algebra, an infinite module without nonzero finite-rank endomorphisms has its largest inverse cohomology dimension in at least two degrees. For every d≥2 the first top-Ext tilt of a representation-finite algebra of global dimension d at a self-orthogonal simple of projective dimension d can contain the whole Kronecker module category.

Evidence: [Dominant cohomology and the first top-Ext tilt](notes/2026-12-04-135750-finite-rank-endomorphisms-and-loss-of-brick-finiteness-after-tilting.md).

Dependencies: [89](#89-lowering-projective-dimension-by-a-torsion-class) for the top-Ext tilt.

### 89. Lowering projective dimension by a torsion class

Status: proved/agent

Statement: Let M be self-orthogonal of projective dimension at most d≥1. A left approximation of the regular module by the modules X with Extᵈ(M,X)=0 gives a classical tilting equivalence taking M to an ordinary module of projective dimension at most d−1. Consequently over every τ-tilting finite algebra the summand classes are a basis of an integral direct summand through projective dimension three. At full rank in projective dimension two a rigid first syzygy suffices for tilting. In finite global dimension d, it suffices that the quotient supported on projectives of injective dimension d be τ-tilting finite.

Evidence: [Support of the top extension](notes/2026-12-05-062953-the-support-of-the-top-extension-as-a-finiteness-test.md) · [Tilting and the highest Ext group](notes/2026-12-04-055135-lowering-projective-dimension-by-a-torsion-class.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for the integral summand bound in projective dimension two.

### 90. Brick labels and large torsion fibers at the top Ext degree

Status: proved/agent

Statement: For a finite right module M of projective dimension d≥1, put E=Extᵈ_A(M,A). The upper cover labels of its top-Ext torsion class are the duals of the distinct summands of Ringel's iterated endotop of E. Its large fiber ranges from directed unions of finite modules killed by −⊗_A E to all modules killed by that functor. At every non-functorially-finite cut the core has a projective generator of countably infinite k-dimension for its inherited exact structure. A finite stage of iterated universal extensions detects every positive instance of left approximation of A. Every finite left Hom-perpendicular defined by one nonzero finite module and containing the injectives occurs by restriction from the top-Ext class of a simple injective of any prescribed projective dimension d≥2, preserving upper labels and embedding its fiber. Over algebraically closed k, connected eleven-simple algebras of global dimension four have oversized examples in projective dimension three with unbounded finite upper cover counts, exactly |k| lower covers, and fibers containing a power set of every cardinal. Split generalized Kronecker algebras and finite products of these with silting-discrete factors admit successive top-Ext tilts to projective dimension zero over every field.

Evidence: [Brick labels, realization by sources and Kronecker tilts](notes/2026-12-04-120332-bricks-and-large-torsion-classes-at-a-top-ext-wall.md) · [The countable generator and the finite-stage approximation test](notes/2026-12-04-121408-a-countable-projective-generator-at-the-top-ext-wall.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families), [89](#89-lowering-projective-dimension-by-a-torsion-class) and large-torsion-fibers:1, 2, 6.

## Perpendicular categories and localization

### 91. Order and finiteness of self-orthogonal perpendiculars

Status: proved/agent

Statement: Let P(A) consist of the positive right Ext-perpendiculars in finite modules of all self-orthogonal families. For connected hereditary A it is a lattice exactly in finite representation type or with at most two simple types, and it is finite exactly in finite representation type. For self-injective A finiteness, either chain condition, and projectivity of all finite self-orthogonal modules are equivalent. For arbitrary A, finiteness is equivalent to bounded rank over 𝔽₂ of the finite matrices indicating nonzero positive Ext from indecomposable self-orthogonal modules into arbitrary finite indecomposables. Finiteness is equivalent to finiteness of all indecomposable self-orthogonal types if the regular right module has finite injective dimension, or if each compatible family has finite type. Each nonprojective finite-pd indecomposable test is distinguished by its singleton perpendicular. Distinct nonprojective indecomposable tests with the same perpendicular must have unbounded Ext into the regular module and must have Ext height either zero or infinite on every finite target. With a finite presenter M for a perpendicular C, its relative projectives generated by M⊕G for any G in C are exactly the summands of finite sums of M and the relatively projective summands of G. An infinite family with identical singleton perpendiculars therefore embeds an entire power set in the poset of quotient-closed additive subcategories, even after adjoining all injectives. Finite examples fail semidistributivity and the usual torsion-class brick labeling.

Evidence: [The poset of self-orthogonal perpendiculars](notes/2026-12-04-132031-the-poset-of-self-orthogonal-perpendiculars.md) · [Quotient generation and the last nonzero Ext](notes/2026-12-04-161753-finite-generators-and-relative-projectives-in-a-perpendicular.md) · [Distinguishing indecomposable tests](notes/2026-12-04-194051-distinguishing-indecomposable-tests-by-the-last-nonzero-extension.md).

Dependencies: none.

### 92. Finite right perpendiculars do not determine finite tilting kernels

Status: proved/agent

Statement: Over every field there is a seven-simple algebra of global dimension three, a simple injective S and an indecomposable finite module Y of projective dimension one such that S⊕Y is self-orthogonal and S and S⊕Y have the same positive right Ext-perpendicular in finite modules. The finite module Y belongs to the large kernel for S⊕Y and lies outside the one for S. In general the finite kernel is the intersection of the small perpendicular with the resolving closure of the tests. Its greatest possible value for a fixed small perpendicular is the category of relative projectives. For a single finite test of arbitrary projective dimension, an infinite finite-part kernel precludes every additive generator that is a direct sum of indecomposables. In finite projective dimension it also requires unbounded extension depth in the finite syzygy and projective generators.

Evidence: [Equal small perpendiculars with different finite kernels](notes/2026-12-04-133453-finite-perpendiculars-do-not-determine-the-tilting-kernel.md) · [Detecting perpendiculars and computing the finite kernel](notes/2026-12-04-143809-detecting-perpendiculars-and-the-finite-kernel.md) · [Finite summands and filtration depth](notes/2026-12-04-153516-finite-summands-of-pure-injective-tilting-kernels.md) · [Two finite inputs for the cotorsion kernel](notes/2026-12-04-174557-two-finite-inputs-for-the-large-cotorsion-kernel.md).

Dependencies: [83](#83-countable-big-tilting-completions-of-self-orthogonal-families) for the bounded-depth conclusion.

### 93. Many indecomposable tests with the same maximal proper perpendicular

Status: proved/agent

Statement: Over every fixed field, one finite poset of positive perpendiculars occurs on connected algebras on 66 simples with arbitrarily many distinct indecomposable nonprojective tests for the same unique maximal proper element. Each algebra has only finitely many indecomposable self-orthogonal types. Some algebra has infinitely many indecomposable tests defining one class if and only if some finite test on some algebra has infinitely many relative projectives in its finite positive right perpendicular.

Evidence: [Many indecomposable tests for one perpendicular](notes/2026-12-04-201239-many-indecomposable-tests-for-one-maximal-proper-perpendicular.md).

Dependencies: [91](#91-order-and-finiteness-of-self-orthogonal-perpendiculars), [16](#16-finite-self-orthogonal-maxima-of-every-positive-excess).

### 94. Finite detectors for an infinite family of nonorthogonal bricks

Status: proved/agent

Statement: The positive right perpendiculars in finite modules of a single complex algebra of global dimension four contain an order-reversing copy of the power set of the positive integers. All pairs of its presenting bricks have one-dimensional ordinary Hom. An individual finite detector has positive Ext from exactly its own brick, in degrees one and two. A further single finite test accepts all the presenting bricks and rejects all these detectors.

Evidence: [Detectors in global dimension four](notes/2026-12-04-201239-detecting-subfamilies-of-the-mapping-torus-bricks-in-global-dimension-four.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) and [boundedness-counterexample:110](../boundedness-counterexample/CLAIMS.md#110-prescribed-relative-projectives-and-inequivalent-large-tilting-classes) for the earlier power-set realization.

### 95. Subsets of a self-orthogonal family and their thick closures

Status: proved/agent

Statement: For a set W of pairwise nonisomorphic mutually self-orthogonal indecomposable finite A-modules and any S⊆W, totalization identifies Kᵇ(add S) with thick(S) in Dᵇ(mod A). The assignment preserves unions as joins and nonempty intersections as meets. Its Grothendieck group at S is free on S. If W is infinite and consists of perfect modules, even thick(W) is a proper subcategory of per A. Among more than n(A) mutually self-orthogonal perfect modules any choice of n(A) is nontilting.

Evidence: [Minimal complexes and their indecomposable terms](notes/2026-12-05-124736-a-self-orthogonal-family-and-the-thick-subcategories-of-its-subsets.md).

Dependencies: none.

### 96. A perfect positive test isolating any finite list of the six-simple bricks

Status: proved/agent

Statement: For any finite selection M of the six-simple weighted-trace bricks, one perfect complex L has precisely add M as its positive right perpendicular among ordinary modules. Any finite-type resolving category containing a finite-pd self-orthogonal W forces a classical tilting completion with its same positive right perpendicular; the dual holds for finite injective dimension and a coresolving category.

Evidence: [One perfect test on ordinary modules](notes/2026-12-04-165216-one-perfect-positive-test-for-a-finite-list-of-self-orthogonal-bricks.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families), [17](#17-finite-maximal-self-orthogonal-modules-of-unbounded-excess) and resolving-pic:2.

### 97. Realizing finite derived tests on self-orthogonal families

Status: proved/agent

Statement: For any finite-dimensional algebra, finitely many positive right tests by bounded projective complexes and positive left tests by bounded injective complexes on ordinary modules can be realized in the whole module category of a finite enlargement. Each tested self-orthogonal family lifts in full. Every self-orthogonal family of the enlargement, up to a uniformly bounded number of indecomposable types, restricts to a tested self-orthogonal family. Unbounded finite size and existence of an actual infinite family both transfer in either direction.

Evidence: [Realizing finite derived tests](notes/2026-12-04-172131-realizing-finite-derived-tests-on-ordinary-self-orthogonal-families.md).

Dependencies: [17](#17-finite-maximal-self-orthogonal-modules-of-unbounded-excess) and [16](#16-finite-self-orthogonal-maxima-of-every-positive-excess).

### 98. Realizing partial tilting and cotilting tests in finite global dimension

Status: proved/agent

Statement: Over a split basic algebra of finite global dimension let S and R be self-orthogonal with pd S≤1, id R≤1, and Ext¹(S,R)=0. A finite-global-dimension enlargement lifts every ordinary compatible family satisfying Ext¹(S,−)=Ext¹(−,R)=0; the supremum for the whole enlargement is bounded by that for the tested families plus a fixed constant. Existence of an actual infinite family transfers both ways. Either test may be omitted.

Evidence: [Partial tilting and cotilting tests in finite global dimension](notes/2026-12-04-182437-realizing-partial-tilting-and-cotilting-tests-in-finite-global-dimension.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes) for the auxiliary projective-dimension-two bound.

### 99. Relative injectives admitting actual or projectively stabilized filtrations

Status: proved/agent

Statement: For a finite list F in a summand-closed extension-closed finite-module category, at most |F| indecomposable relative injectives admit a filtration by add F, of any length. Here |F| counts the different indecomposable summands. In the resolving closure of a finite module R, every finite-pd object admits a filtration by the syzygies of R and projectives after adjoining a finite projective summand. For R of finite pd, an infinite finite cotorsion kernel would require this stabilization for all but finitely many indecomposables.

Evidence: [Relative injectives and projective complements](notes/2026-12-04-184929-relative-injectives-with-filtrations-and-projective-complements.md).

Dependencies: [92](#92-finite-right-perpendiculars-do-not-determine-finite-tilting-kernels) for the finite resolving calculation.

### 100. Simple quotients attached to the finite cotorsion kernel

Status: proved/agent

Statement: In finite global dimension, each indecomposable Q in the finite cotorsion kernel for a finite test R yields a distinct simple object in the derived heart generated by D(A⊕R). It has compact projective cover DQ and compact injective envelope νDQ. At most n(A) of the simples have entirely finite-dimensional standard cohomology. An oversized kernel therefore precludes restriction of this t-structure to the bounded finite derived category, and an infinite kernel requires infinitely many simple objects with infinite-dimensional cohomology in strictly interior degrees.

Evidence: [Simple quotients in the heart of a finite test](notes/2026-12-04-194051-simple-quotients-in-the-heart-of-a-finite-cotorsion-test.md).

Dependencies: [92](#92-finite-right-perpendiculars-do-not-determine-finite-tilting-kernels) for the finite resolving formula.

### 101. Affine labels and inflated finite tests over the crossed enveloping algebra

Status: proved/agent

Statement: Three finite boundary tests over the five-simple crossed enveloping algebra have exactly the finite direct sums of affine labels as their inflated finite targets. For every finite tester, allowing its fifth vertex to act, only finitely many of these labels can be small relative projectives. For every other accepted label its ordinary Auslander–Reiten translate passes the tester and has a nonzero first extension from the label.

Evidence: [Boundary subquotients](notes/2026-12-04-213747-ordinary-subquotients-and-boundary-tests-in-the-crossed-enveloping-algebra.md) · [Period cones on finite cosyzygies](notes/2026-12-04-213747-finite-period-cones-detect-the-crossed-labels-for-inflated-tests.md) · [Arbitrary finite tests for the affine labels](notes/2026-12-04-220601-arbitrary-finite-tests-for-affine-labels-in-the-crossed-enveloping-algebra.md).

Dependencies: enomoto-questions:19.

### 102. Hom-finiteness of perfect quotients by presilting objects

Status: proved/agent

Statement: For every finite-dimensional algebra A and presilting object P of per A, the Verdier quotient per A / thick(P) is Hom-finite. If P is a finite self-orthogonal module of finite projective dimension, then for every fixed X,Y in the quotient, Hom(X,Y[i]) vanishes for all sufficiently large positive i. If A has finite global dimension and P is oversized, the images of A and DA have nonzero Hom in arbitrarily negative degrees.

Evidence: [Silting reduction, localization and the two shift bounds](notes/2026-12-03-223515-hom-finite-quotients-and-smashing-subcategories.md#hom-in-the-perfect-quotient).

Dependencies: [boundedness-counterexample:89](../boundedness-counterexample/CLAIMS.md#89-endomorphism-side-self-extensions-and-the-derived-quotient) for the negative degrees.

### 103. A telescope counterexample in global dimension two

Status: proved/agent

Statement: Over every field k, a connected split basic algebra of dimension 18 with three simples and global dimension two admits a homological epimorphism to M₃(k[t,t⁻¹]) whose smashing kernel in the unbounded derived category is not generated by perfect complexes. In characteristic p > 0 the Telescope Conjecture also fails for a connected incidence algebra of global dimension two with 12p+4 simples. Over each such field a connected algebra A of finite global dimension admits an oversized self-orthogonal module M such that Loc(M) contains a proper subcategory smashing in D(Mod A) that is not generated by perfect complexes. For k of positive transcendence degree in characteristic p one can take gl.dim A ≤ 200 and include all indecomposable summands of M in one infinite self-orthogonal family.

Evidence: [Three-simple algebra over every field](notes/2026-12-04-111204-three-simple-telescope-counterexample-over-every-field.md) · [Independent audit of the three-simple example](notes/2026-12-04-113208-audit-of-the-three-simple-telescope-counterexample.md) · [Positive-characteristic incidence algebra](notes/2026-12-03-223515-hom-finite-quotients-and-smashing-subcategories.md#a-homological-epimorphism-of-group-algebras) · [Smashing subcategory inside Loc(M)](notes/2026-12-03-223515-hom-finite-quotients-and-smashing-subcategories.md#the-smashing-subcategory-inside-locm) · [Graded resolution, stable morphisms and the 199-level interval](notes/2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md).

Dependencies: [boundedness-counterexample:84](../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field) for the self-orthogonal families.

### 104. Infinitely many finite projective blocks after a finite universal localization

Status: proved/agent

Statement: Over a characteristic-zero field there are a finite-dimensional algebra C and a localization at finitely many maps of finite projectives whose countably dimensional regular module has infinitely many pairwise nonisomorphic finite split matrix-block summands. Each indicated finite simple block module has zero positive Ext over C into every local module, of arbitrary dimension. This gives a finite localization analogue of the infinite finite-type hull problem.

Evidence: [A finite localization with infinitely many finite matrix blocks](notes/2026-12-04-182437-finite-localization-with-infinitely-many-finite-projective-blocks.md).

Dependencies: enomoto-questions:19 for the Hochschild realization.

### 105. Euler obstruction for finite projectives of arbitrary localization rings

Status: proved/agent

Statement: For pairwise nonisomorphic finite-dimensional indecomposable projectives over any unital k-algebra, each column in their Hom table has finite support. An infinite such full Hom table cannot occur among mutually self-orthogonal finite-pd modules over a finite-dimensional algebra. The finite matrix blocks of claim [104](#104-infinitely-many-finite-projective-blocks-after-a-finite-universal-localization) split from the localized regular object in the large derived localization, and only finitely many can belong to the finite cotorsion kernel of any one inflated finite seed module.

Evidence: [Local projectives and triangulated filtrations](notes/2026-12-04-192033-local-projective-summands-and-triangulated-generation-of-hulls.md) · [Finite tests for the Cherednik blocks](notes/2026-12-04-192033-finite-tests-for-the-localized-cherednik-blocks.md).

Dependencies: [104](#104-infinitely-many-finite-projective-blocks-after-a-finite-universal-localization) for the Cherednik application.

## Endomorphism algebras and triangular constructions

### 106. Finite finitistic dimension for oversized endomorphism algebras

Status: proved/agent

Statement: For every even m≥6, one finite-dimensional complex algebra of finite global dimension has self-orthogonal modules with arbitrarily many distinct indecomposable summands whose endomorphism algebras have dominant dimension and left and right self-injective dimension equal to m+1. They have finite left and right little finitistic dimension.

Evidence: [Periodic complexes, precluster tilting and realization of the ordinary maps](notes/2026-12-04-031710-iwanaga-gorenstein-endomorphism-algebras-of-oversized-modules.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) for the bounded complexes used in the construction.

### 107. Arbitrary excess with a tame radical-square-zero endomorphism algebra

Status: proved/agent

Statement: For each g≥1 over an algebraically closed field, a connected algebra of global dimension four on 2g+4 simple types admits 3g mutually self-orthogonal bricks. Their endomorphism algebra is a product of g radical-square-zero algebras with separated quiver an alternating six-cycle, hence is tame. Any finite list over a split Euclidean hereditary algebra, or over a split radical-square-zero algebra with Dynkin and Euclidean separated quiver, is contained in a generator-cogenerator of endomorphism global dimension at most three. Finite relative Hom tests there give uniform bounds on Ext¹-rigid family sizes. For any coefficient algebra with a generator-cogenerator G of endomorphism global dimension ≤3 containing its evaluation modules, all full-coefficient intermediate-image rigid families have at most |G|+2 members. A tilting choice gives a faithfully balanced oversized family whose endomorphism algebra is quadratic monomial and torsionless-finite. A second choice makes both derived block restrictions of every intermediate image ordinary and of finite additive type.

Evidence: [Tame endomorphism algebras and relative rigidity](notes/2026-12-04-192033-tame-endomorphism-algebras-of-oversized-families-and-relative-euclidean-rigidity.md) · [Exactness tests on the endpoint Kronecker quiver](notes/2026-12-04-192033-kronecker-tests-for-exactness-of-intermediate-images.md) · [Coefficient approximations for endpoint matrices](notes/2026-12-04-194051-coefficient-approximations-and-rigid-endpoint-matrices.md) · [Submodules of triple marks and the regular module](notes/2026-12-04-194051-submodules-of-the-triple-marks-and-the-regular-module.md) · [Tilting the coefficient generator](notes/2026-12-04-201239-tilting-the-coefficient-generator-for-the-triple-mark-families.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) and [35](#35-primitive-module-bounds-with-a-euclidean-hereditary-middle).

### 108. Socle images for self-injective endomorphism algebras

Status: proved/agent

Statement: Over an algebraically closed field, if a basic module M has self-injective endomorphism algebra E, its r socle maps have image modules Uᵢ forming a semibrick, with Hom(Mⱼ,Uᵢ) and Hom(Uᵢ,Mⱼ) giving the identity and Nakayama permutation matrices of dimensions. For self-orthogonal M in finite global dimension with r>n(A), at least r−n(A) images have nonzero Extᵖ(M,Uᵢ) for some 0<p<pd M, and dually on the other side. Such an M is nonprojective over E on the left and fails the double centralizer property. Weak symmetry is impossible for an oversized finite-pd family of bricks.

Evidence: [Socle images and the double centralizer](notes/2026-12-04-071011-socle-images-for-self-injective-endomorphism-algebras.md).

Dependencies: none.

### 109. Double centralizers and simultaneous endpoint tests

Status: proved/agent

Statement: On the source and sink enlargement with faithful coefficient N, the generated and cogenerated classes are defined by compatible pd-one and id-one tests exactly when C=End_E(N), where E is generated by the source-to-sink coefficient space containing 1 and of dimension at least two. For modules whose old restriction belongs to the additive closure of an Ext¹-orthogonal scalar semibrick, the endpoint diagrams form an extension-closed abelian subcategory equivalent to a module category in global dimension at most two. Fixed split multiplicities and endpoint dimensions allow at most one indecomposable type in a self-orthogonal family. For arbitrary modules in the source and sink enlargement, the cones of the source action and the sink coaction give a comparison triangle from the endpoint quiver to the old algebra. Over a hereditary old algebra, third Ext identifies with first Ext from the source kernel to the sink cokernel. Any finite self-orthogonal family in finite global dimension can be made faithfully balanced with a loss of at most two in its excess, adding just four simple types. For the six-simple bricks the new marked endomorphism algebra has radical cube zero and all second syzygies semisimple.

Evidence: [Semibricks on three levels](notes/2026-12-05-174508-a-three-level-algebra-for-semibricks-between-two-endpoints.md) · [Two endpoint cones](notes/2026-12-05-172705-two-endpoint-comparisons-for-arbitrary-modules-on-a-source-and-sink-enlargement.md) · [Intermediate images and faithfully balanced modules](notes/2026-12-04-184929-self-orthogonal-intermediate-images-and-faithfully-balanced-modules.md) · [Double centralizers and compatible endpoint tests](notes/2026-12-04-184929-double-centralizers-and-compatible-endpoint-tests.md).

Dependencies: [98](#98-realizing-partial-tilting-and-cotilting-tests-in-finite-global-dimension) for whole-algebra transfer, [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) for the six-simple example.

### 110. All higher extensions for faithfully balanced intermediate images

Status: proved/agent

Statement: For a faithfully balanced endpoint coefficient N, with matrix space containing 1 and generating End(N), the Kronecker category with short exact sequences preserving the evaluated matrix ranks maps fully faithfully on all extension groups into the ambient module category by intermediate extension. It has enough relative projectives, explicitly given by ordinary endpoint projectives and the kernel tests at old vertices. A projective-injective presentation of a self-orthogonal coefficient also gives a finite-global-dimension node in which both branches map to self-orthogonal old modules by pushout or pullback. Over an algebraically closed field, for the full matrix space End(N), the size of a compatible family is at most the number of types in its module cokernels plus twice the number of simples of End(N). In finite global dimension the completed presentations give a presilting family over End(E⊕N) for E=End(N), bounding the original size up to 3n(E).

Evidence: [Relative extensions of balanced intermediate images](notes/2026-12-04-204039-all-relative-extensions-in-a-balanced-intermediate-image-category.md) · [A node from a projective-injective presentation](notes/2026-12-04-204039-a-finite-global-dimension-node-from-a-projective-injective-presentation.md) · [Scalar orbits and completed projective presentations](notes/2026-12-04-210903-scalar-orbits-of-endpoint-matrices-and-their-completed-projective-presentations.md).

Dependencies: [98](#98-realizing-partial-tilting-and-cotilting-tests-in-finite-global-dimension), [109](#109-double-centralizers-and-simultaneous-endpoint-tests) and [107](#107-arbitrary-excess-with-a-tame-radical-square-zero-endomorphism-algebra).

### 111. A uniform bound on the intermediate images of the six-simple bricks

Status: proved/agent

Statement: For the full source and sink enlargement of the r six-simple bricks, the subcategory of modules generated by the source projective and cogenerated by the sink injective contains r mutually self-orthogonal indecomposables and admits at most 4r+3 in any self-orthogonal family. The purely radical sector has bound r+3. The enlarged algebra has eight simples and finite global dimension over fields with r distinct nonzero elements.

Evidence: [A finite bound for the marked intermediate images](notes/2026-12-04-184929-a-uniform-bound-for-intermediate-images-of-six-simple-bricks.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families), [109](#109-double-centralizers-and-simultaneous-endpoint-tests) and boundedness-counterexample:85.

### 112. Ordinary diagrams of complexes for a two-block extension problem

Status: proved/agent

Statement: For split finite-dimensional algebras A,B of finite global dimensions a,b and a projective B–A bimodule complex G in degrees −d through zero, the ordinary diagrams (X,Z,Z→G⊗X) form a triangular module category of global dimension at most max(a,b+d+1). Suitable ordinary short exact sequences in it realize all derived morphisms between two-block diagrams with crossing G[−1] and ordinary endpoints. The rational pencil gives sixteen equal-vector self-orthogonal scalar bricks on fifteen simples in dimension 9,947; the centered intervals give infinitely many on twenty simples in dimension 1,097.

Evidence: [Explicit final differentials and the triangular algebra](notes/2026-12-05-144840-an-ordinary-quiver-of-complexes-for-the-finite-global-dimension-bricks.md).

Dependencies: none.

### 113. Positive-Ext families after adjoining a socle arrow between separated endpoints

Status: proved/agent

Statement: Let E be a finite-dimensional split basic algebra of finite global dimension, v a source and w a distinct sink. Adjoin w→v annihilated on both sides by the radical. Every mutually positive-Ext-orthogonal family after deletion of the new projective-injective is precisely an E-family in one of the two complete perpendiculars to the endpoint simples, on the left of S_w or on the right of S_v. The new algebra has finite global dimension exactly if RHom_E(S_v,S_w)=0, in which case it is at most twice the old global dimension plus one.

Evidence: [Decomposition of modules and split bar calculation](notes/2026-12-05-142929-a-socle-arrow-from-a-sink-to-a-source-and-the-two-orthogonal-classes.md).

Dependencies: none.

## Approximations and first extensions

### 114. One-sided approximations and Loewy length

Status: proved/agent

Statement: In an Ext-finite idempotent-complete k-linear exact category, fix an object G and an additive summand-closed subcategory W admitting right or left approximations. If Extᵖ(W,W)=0 for 1≤p≤t, only finitely many indecomposables of W admit a filtration by at most t objects in add G. This holds also in a Hom-finite Krull–Schmidt Frobenius extriangulated category with finitely many indecomposable projective-injectives, and in bounded extended module hearts. In particular, over a finite-dimensional algebra only finitely many such indecomposables have Loewy length at most t.

Evidence: [Finite layer generators](notes/2026-12-04-125630-one-sided-approximations-from-finite-layer-objects.md) · [Module approximation theorem](notes/2026-12-04-044323-one-sided-approximations-and-loewy-length.md).

Dependencies: none.

### 115. Functorially finite families with prescribed Ext vanishing over every field

Status: proved/agent

Statement: Over every field and for each integer t ≥ 2 a split algebra of global dimension at most 2t admits an infinite functorially finite family of finite modules with mutual Ext vanishing in degrees 1 through t−1. One may take the t-fold tensor power of a tubular canonical algebra of dimension 16 outside characteristic two and 25 in characteristic two. Among split algebras with acyclic quiver the least dimension for exactly one approximation side is twelve. Over ℚ and ℂ the absolute least dimension for an infinite mutually Ext¹-orthogonal family is seven, already attained on a split local algebra with left approximations and no right approximations. With both approximation sides a split local algebra of dimension fourteen works over both fields, and over both ℚ and ℂ at least eight dimensions are required. Over every field the t-fold tensor power of the two-arrow Kronecker algebra has an infinite family with exactly one approximation side, zero Ext in degrees 1 through t−1 and nonzero Ext in degree t. For Ext¹ over any field a two-simple example with exactly one approximation side has dimension 11. With both sides dimensions 32 outside characteristic two and 50 in characteristic two suffice. On three simples in global dimension two the corresponding bounds are 12, 33 and 51.

Evidence: [Kronecker powers](notes/2026-12-05-124736-diagonal-tensor-powers-of-kronecker-preprojectives.md) · [Two-sided rational lower bound](notes/2026-12-05-105358-two-sided-first-extension-orthogonality-requires-eight-dimensions-over-the-rationals.md) · [Dimension seven](notes/2026-12-05-102649-a-seven-dimensional-local-algebra-with-an-infinite-first-extension-orthogonal-family.md) · [Complex two-sided lower bound](notes/2026-12-05-102649-complex-two-sided-rigid-approximations-require-eight-dimensions.md) · [Local dimension fourteen](notes/2026-12-05-102649-a-split-local-algebra-of-dimension-fourteen-for-relative-counts-and-two-sided-rigidity.md) · [Acyclic minimum](notes/2026-12-05-084442-the-least-dimension-for-infinite-rigid-families-on-directed-algebras.md) · [Tubular powers, simultaneous approximations and finite-field descent](notes/2026-12-04-003255-tubular-tensor-powers-over-finite-fields.md) · [Exterior Beilinson and the least dimension in its derived class](notes/2026-12-05-081427-one-sided-rigid-approximations-in-dimension-eleven-and-the-smallest-plane-algebra.md) · [Small section algebras and the two-vertex construction](notes/2026-12-05-024821-small-section-algebras-for-one-and-two-sided-rigid-approximations.md) · [One-sided approximations and a single choice of labels for every field of each characteristic](notes/2026-12-05-013741-one-and-two-sided-rigid-approximations-over-arbitrary-fields.md).

Dependencies: [auslander-questions:80](../auslander-questions/CLAIMS.md#80-a-functorially-finite-rigid-subcategory-can-have-infinite-type) for the two-factor approximation construction.

### 116. The approximation sides of arbitrary exterior products of Kronecker pencils

Status: proved/agent

Statement: Over ℚ or ℂ consider any collection of products of indecomposable preprojective or preinjective modules in a fixed tensor power of the two-arrow Kronecker algebra. Its additive closure has left approximations precisely when all occurring preinjective indices are bounded, and right approximations precisely when all occurring preprojective indices are bounded. Every infinite mutually Ext¹-orthogonal family of indecomposable exterior products therefore fails at least one side. In two factors a mutually Ext¹-orthogonal family contains only finitely many products of mixed type; any infinite preprojective-product part obstructs right approximation even after arbitrary mutually rigid enlargement, and dually for preinjectives.

Evidence: [One-coordinate testers, the polynomial module of maps and the two-factor enlargement proof](notes/2026-12-05-175008-approximation-sides-for-arbitrary-products-of-kronecker-pencils.md).

Dependencies: none.

### 117. The point test for right approximations by Kronecker tensor powers

Status: proved/agent

Statement: For t≥2 the additive closure of P_n to the external tth tensor power over the product of t Kronecker algebras admits a right approximation to a finite module Y if and only if every tth Ext from Y to a product of t geometric regular simples vanishes after base change to an algebraic closure. Left approximations exist for every Y; the family has vanishing in degrees 1 through t−1. Over ℚ and ℂ no enlargement with the same mutual vanishing of any infinite subsequence can give a right approximation to a rational point tester. The exactly one-sided square family also occurs on a 16-point poset of dimension 64 and global dimension two and on the rank-six Boolean lattice.

Evidence: [Incidence modules on crowns and the Boolean lattice](notes/2026-12-05-153413-kronecker-arrows-on-a-crown-and-on-the-six-dimensional-boolean-lattice.md) · [Binary polynomial matrices and top Ext](notes/2026-12-05-150031-which-modules-have-a-right-approximation-by-kronecker-squares.md).

Dependencies: none.

### 118. Two-sided rigid approximations uniform for modules of bounded dimension

Status: proved/agent

Statement: On the tensor square of the split tubular canonical algebra of type (2,2,2,2) over ℚ an infinite collection of mutually Ext¹-orthogonal scalar bricks is determined by the continued fraction [m;2!,3!,4!,…] for m sufficiently large. For each D one finite subcollection supplies both left and right approximations for every module of total dimension at most D. These assertions hold for the same rational family after scalar extension to ℂ. For each t≥2, on the t-fold tensor power of the same canonical algebra another such family is the union of disjoint classical tilting modules with 6ᵗ summands each. A single explicit rational sequence of tilting slices works for all t, with uniform approximations in bounded dimension and vanishing of every mixed Extʲ for 1≤j<t. Over the tensor square of the three-arrow Kronecker algebra, an infinite additive summand-closed family generated by rigid indecomposable external products always fails at least one approximation side. The explicit slope sequence can branch at every level. Every prefix-closed subtree gives ordinary evaluation approximations and the branches yield continuum many infinite such subcategories with pairwise finite intersections. The complete-tilting-module construction also occurs over the incidence algebra of the square of V×Vᵒᵖ, where V is a three-point fork, and the resulting family with both approximations embeds in the Boolean lattice of rank eight.

Evidence: [An explicit sequence independent of the tensor power](notes/2026-12-05-153413-a-single-sequence-of-tilting-bundles-for-two-sided-approximations-in-all-tensor-powers.md) · [Four three-point forks](notes/2026-12-05-142441-rigid-two-sided-approximations-on-a-product-of-four-three-point-forks.md) · [Tests at quadratic irrational slopes](notes/2026-12-05-143259-a-tubular-test-for-two-sided-families-at-quadratic-irrational-slopes.md) · [Whole tilting modules and rational-slope testers](notes/2026-12-05-140638-a-functorially-finite-rigid-union-of-classical-tilting-modules.md) · [A regular tester for the three-arrow Kronecker alternative](notes/2026-12-05-132240-a-regular-tester-for-external-products-over-the-wild-kronecker-algebra.md) · [Continued fractions and the slope bound on kernels](notes/2026-12-05-130439-continued-fraction-approximations-on-a-product-of-tubular-weighted-lines.md).

Dependencies: [115](#115-functorially-finite-families-with-prescribed-ext-vanishing-over-every-field).

### 119. Four approximation behaviors inside one infinite rigid family

Status: proved/agent

Statement: Over ℚ and ℂ, a single infinite Ext¹-orthogonal functorially finite family over a 36-simple algebra of dimension 256 and global dimension four has infinite subfamilies with each possible combination of approximation sides. A single ordinary module can lose both approximations upon restriction. Independently the Kronecker squares of the preprojectives, the preinjectives and their union give exactly left, exactly right and neither on four simples in global dimension two.

Evidence: [Tilting slices and the slope tester](notes/2026-12-05-165255-which-halves-of-a-tubular-tilting-sequence-give-each-approximation.md) · [Two halves of the Kronecker family](notes/2026-12-05-164903-the-two-kronecker-directions-and-graded-exterior-syzygies-test-approximation-sides.md).

Dependencies: none.

### 120. Two-sided rigid approximations by modules of one period on a symmetric algebra

Status: proved/agent

Statement: The symmetric trivial extension of the tensor square of the split tubular canonical algebra of type (2,2,2,2), with 36 simples and dimension 512, has an infinite functorially finite mutually Ext¹-orthogonal family containing all projectives. Its nonprojective members have exact syzygy period six and first positive self-extension in degree five. Inside it occur all four approximation behaviors while retaining every projective. The third tensor power gives pairwise Ext¹ and Ext² vanishing with period eight on 216 simples in dimension 8,192 over ℚ and ℂ.

Evidence: [The trivial-extension triangle and the periodic table](notes/2026-12-05-172127-a-symmetric-algebra-retains-a-prescribed-initial-range-of-extensions-and-approximations.md).

Dependencies: none.

### 121. Two-sided rigid approximations over the projective plane

Status: proved/agent

Statement: Over every complex finite-dimensional algebra derived equivalent to the projective plane, a functorially finite mutually Ext¹-orthogonal subcategory of finite modules has finite type. The conclusion also holds on identifying the two end vertices of either the 12- or the 15-dimensional Beilinson algebra.

Evidence: [Exterior Beilinson example](notes/2026-12-05-081427-one-sided-rigid-approximations-in-dimension-eleven-and-the-smallest-plane-algebra.md) · [Cohomology, slope bounds and the identification of vertices](notes/2026-12-05-055945-two-sided-rigid-approximations-over-the-complex-projective-plane.md). The proof uses the rigid-sheaf theorem of Drézet on the complex projective plane and the cohomology spectral sequence on a smooth surface.

Dependencies: none.

### 122. An infinite approximating family of length four in a four-simple category

Status: proved/agent

Statement: Over ℚ a Hom-finite abelian length category with four simple types admits a contravariantly finite all-degree self-orthogonal subcategory with infinitely many indecomposables of composition length four. Every object of the ambient category has at most four semisimple layers. The opposite category gives the covariant version.

Evidence: [Four-simple counterexample](notes/2026-12-04-125630-an-infinite-approximating-family-of-length-four-with-four-simples.md).

Dependencies: none.

## Relative projectives and injectives

### 123. Independent relative projective and injective counts and their homological dimensions

Status: proved/agent

Statement: Over ℚ and ℂ, one three-simple algebra of global dimension two has connected extension- and summand-closed subcategories with enough relative projectives and injectives. For every finite or countably infinite a,b the two lists are disjoint and have sizes 96+a and 96+b respectively. Exactly 96 relative injectives have relative projective dimension one and the other b have infinite relative projective dimension. Dually, 96 projectives have relative injective dimension one and the other a have infinite relative injective dimension. In a second fixed algebra of this size in simples and global dimension, two complete power sets of labels vary the two counts from 100 upwards by coordinatewise inclusion, meets and joins.

Evidence: [Pointwise higher extensions and the interval classification](notes/2026-12-05-170150-higher-relative-extensions-and-independent-projective-and-injective-counts.md) · [The triangular diagram category](notes/2026-12-05-162200-independent-counts-of-projectives-and-injectives-in-one-connected-exact-category.md).

Dependencies: none.

### 124. Equal relative counts over hereditary algebras and in resolving subcategories

Status: proved/agent

Statement: Let ℰ be a full extension- and summand-closed subcategory of finite modules over a finite-dimensional algebra A, with enough relative projectives and injectives. If `gl.dim A ≤ 1`, its numbers of indecomposable relative projective and injective types agree as cardinals. If A has finite global dimension and ℰ is resolving, both numbers equal the number of simple A-modules. Every two-simple algebra of global dimension at most two also has equal relative counts for all extension- and summand-closed full subcategories with enough projectives and injectives, over every field. Over ℚ and ℂ the relative counts are equal and finite whenever all simple modules omitted by the subcategory correspond to vertices at which every path of length two vanishes. This includes every radical-square-zero algebra. A nonlocal algebra of dimension at most five also has equal counts.

Evidence: [Separating the omitted nodes](notes/2026-12-05-105358-relative-projective-and-injective-counts-agree-after-separating-missing-nodes.md) · [Two simple types in global dimension two](notes/2026-12-05-031308-equal-relative-counts-at-two-simples-in-global-dimension-two.md) · [Finite resolutions and the two split Grothendieck groups](notes/2026-12-03-141113-relative-projective-and-injective-counts-in-global-dimension-two.md#the-hereditary-and-resolving-cases).

Dependencies: none.

### 125. Unequal relative projective and injective counts in global dimension two

Status: proved/agent

Statement: Over `𝔽₂(q,H₁,H₂)` there is a connected split basic three-simple algebra of global dimension two and radical cube zero with an extension- and summand-closed subcategory of finite modules having enough relative projectives and injectives and exactly nine indecomposable projective types and eight indecomposable injective types. Over every characteristic-zero field one such algebra realizes counts `(50,50+r)` for every integer `r ≥ 0` and `(50,ℵ₀)`, with enough of both in each subcategory.

Evidence: [Three-simple realization and the two source examples](notes/2026-12-03-141113-relative-projective-and-injective-counts-in-global-dimension-two.md).

Dependencies: [auslander-questions:34](../auslander-questions/CLAIMS.md#34-three-layer-algebras-retain-the-full-relative-finiteness-question), [openai-homological-counterexample-audit:1](../openai-homological-counterexample-audit/CLAIMS.md#1-split-arc-and-gorenstein-projective-counterexample), [enomoto-questions:38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra).

### 126. Small ambient algebras for exact categories over rational algebras

Status: proved/agent

Statement: There is one split three-simple rational algebra A of dimension 27 and global dimension two such that, for every finitely presented rational algebra B and characteristic-zero field k, the category of finite-dimensional modules over B⊗k is equivalent to a full extension-, kernel- and cokernel-closed subcategory of mod(A⊗k). One such A realizes relative projective and injective counts (50,51) and (50,ℵ₀), with enough of both, after every such base change. Both relative counts can also be realized on a single two-simple algebra of dimension 26 or a single split local algebra of dimension 14 in every characteristic-zero field. Over every positive-characteristic field of positive transcendence degree the counts (72,73) and (72,ℵ₀) occur on one split three-simple algebra of dimension at most 55 and global dimension two, one two-simple algebra of dimension at most 54, or one split local algebra of dimension at most 81. Finite unequal counts over a locally finite field descend to a finite subfield without dimension change, and to the prime field after restriction. An infinite-injective example with finite support in a projective-generator coresolution realizes every sufficiently large finite injective count over the same ambient algebra. Over ℚ and ℂ a three-simple algebra of dimension 22 in global dimension two, or its two-simple fold of dimension 21, realizes both relative counting examples and the infinite two-sided first-extension family.

Evidence: [Dimension 22 in global dimension two](notes/2026-12-05-115317-a-three-simple-algebra-of-dimension-22-for-relative-counts-and-two-sided-approximations.md) · [Three simples in dimension 27](notes/2026-12-05-102649-a-three-simple-rational-algebra-of-dimension-27-for-unequal-relative-counts.md) · [Local dimension fourteen](notes/2026-12-05-102649-a-split-local-algebra-of-dimension-fourteen-for-relative-counts-and-two-sided-rigidity.md) · [Descent and finite injective counts](notes/2026-12-05-091436-finite-field-descent-of-relative-counts-and-injective-coresolutions.md) · [Split local dimensions 67 and 81](notes/2026-12-05-084442-smaller-split-local-realizations-by-using-a-nilpotent-generator.md) · [Four ports at one weight](notes/2026-12-05-074942-relative-projective-and-injective-counts-in-dimension-55-in-positive-characteristic.md) · [Two-simple realization](notes/2026-12-05-031308-two-simple-ambient-algebras-for-unequal-relative-counts.md) · [Small ambient algebras for unequal relative counts](notes/2026-12-05-021638-a-small-ambient-algebra-for-unequal-relative-counts.md).

Dependencies: [enomoto-questions:38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra).

### 127. Relative projectives among the injectives and the Auslander–Reiten condition

Status: proved/agent

Statement: For a field k, p a positive integer and r a nonzero cardinal, an extension- and summand-closed exact category of finite modules over a finite-dimensional k-algebra with enough of both types, p indecomposable projectives all injective and r additional indecomposable injectives exists exactly when a p-simple algebra B has r pairwise nonisomorphic nonprojective indecomposables mutually positive-Ext-orthogonal and positive-Ext-orthogonal into B. The exact category can always be realized in a three-simple algebra of global dimension two. Counts (6,7) occur over ℚ and ℂ there in dimension 1,563. Tensoring any single such nonprojective witness with a finite-global-dimension self-orthogonal family and taking a common high syzygy produces mutually orthogonal witnesses, one per label. This gives counts (48,48+r) for each positive integer r and (48,ℵ₀) in ambient global dimension two over ℚ and ℂ.

Evidence: [Projective presentations and resolving closure](notes/2026-12-05-141905-relative-projectives-inside-the-injectives-and-the-auslander-reiten-condition.md) · [Tensor products and common syzygies](notes/2026-12-05-145423-one-auslander-reiten-witness-gives-infinitely-many-relative-injectives.md).

Dependencies: [131](#131-a-finite-chain-realizing-the-first-extensions-of-any-algebra).

### 128. Unequal relative counts with disjoint projectives and injectives

Status: proved/agent

Statement: Over any field two parallel arrows on an exact subcategory of finite modules with enough projectives and injectives of respective counts p,i give another such category with counts 2p,2i and no nonzero common projective-injective. Over ℚ and ℂ this realizes (12,14) inside a three-simple algebra of dimension 6,243 and global dimension two, and (96,ℵ₀) also occurs in global dimension two.

Evidence: [The inclusions and projections at the two vertices](notes/2026-12-05-153413-two-parallel-arrows-separate-the-relative-projectives-and-injectives.md).

Dependencies: none.

### 129. Syzygy intervals for an exact category with unequal relative counts

Status: proved/agent

Statement: One split rational algebra Λ with 50 simples has resolving subcategories indexed by subsets J of a countable set, over ℚ and ℂ. Their projective types are the 50 ambient ones, and their injective types are these together with one extra for each label of J. The remaining classification consists, for each label, of all nonprojective indecomposables I[a,b] with 0≤a≤b and a≡b modulo 2. Their relative injective dimension is b, their relative projective dimension is infinite, and syzygy acts by I[a,b]↦I[a+1,b+1] up to projectives.

Evidence: [Classification of intervals and explicit injective embeddings](notes/2026-12-05-130439-syzygy-intervals-and-unequal-counts-of-relative-injectives-and-projectives.md).

Dependencies: [enomoto-questions:38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra).

### 130. Presilting families and relative injectives over infinite-order fields

Status: proved/agent

Statement: Given one nonprojective Gorenstein-projective self-orthogonal module over S and any mutually presilting family of distinct indecomposable perfect B-complexes over the same field, S⊗B has that many pairwise nonisomorphic nonprojective Gorenstein-projectives mutually orthogonal in positive extensions. Over every field with an infinite-order unit, one algebra with 88 simple types realizes relative projective and injective counts (88,88+r) for every finite r≥0 and (88,ℵ₀).

Evidence: [Complete resolutions and relative counts](notes/2026-12-05-032447-tensoring-a-complete-resolution-to-obtain-unequal-relative-counts.md).

Dependencies: [1](#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families), [eno:15](../enomoto-questions/CLAIMS.md#15-self-orthogonal-families-realize-prescribed-relative-injectives), [the Gorenstein-projective input](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md).

### 131. A finite chain realizing the first extensions of any algebra

Status: proved/agent

Statement: For any finite-dimensional unital algebra B of dimension greater than one over a field and m≥2, the triangular algebra with scalar diagonals and one copy of B in every strict triangular entry on m+1 vertices has global dimension m. The constant diagram of a finite B-module with arrows acting by their labels defines a fully faithful exact embedding with both adjoints on finite modules. It preserves kernels, cokernels, extension closure, and Ext in all degrees below m. Every nonzero object in the image has ambient projective dimension m.

Evidence: [The resolution by successive kernels of the action map](notes/2026-12-05-134519-a-finite-chain-of-multiplication-tables-preserves-truncated-extensions.md).

Dependencies: none.

### 132. Point and line diagrams for finitely presented rational algebras

Status: proved/agent

Statement: For every finitely presented rational unital algebra R there is a finite three-level poset P with a maximum and incidence algebra of global dimension two. Over every characteristic-zero field k, finite R⊗ℚk-modules embed fully faithfully and exactly in P-diagrams, with wide, extension- and summand-closed image. On finite modules the embedding has both adjoints if R is finite dimensional. The relative counts (50,51) and (50,ℵ₀), an infinite Ext¹-orthogonal family with exactly one approximation side, and one with both sides occur on a common such poset and on a common Boolean lattice over ℚ and ℂ.

Evidence: [Three coordinate axes, arithmetic on graphs, and the dual numbers on seventeen vertices](notes/2026-12-05-135754-point-and-line-incidences-realize-exact-categories-in-global-dimension-two.md).

Dependencies: [115](#115-functorially-finite-families-with-prescribed-ext-vanishing-over-every-field), [134](#134-ordinary-incidence-modules-embed-on-the-boolean-lattice-of-subsets), [129](#129-syzygy-intervals-for-an-exact-category-with-unequal-relative-counts), [118](#118-two-sided-rigid-approximations-uniform-for-modules-of-bounded-dimension).

## Incidence algebras and local systems

### 133. Homological embeddings of ordinary directed modules in incidence algebras

Status: proved/agent

Statement: Every split basic rational finite-dimensional algebra with acyclic quiver admits an exact fully faithful embedding of its finite modules in the finite modules of a finite incidence algebra, preserving all Ext, over ℚ and all characteristic-zero extensions. One fixed incidence algebra and one fixed Boolean lattice admit an infinite mutually positive-Ext-orthogonal family of ordinary scalar bricks with all ordered Homs one-dimensional, containing finite subfamilies of arbitrarily large size of a common dimension vector. The counted 113-point example already has the scalar and ordered-Hom properties. A direct two-dimensional construction on a fixed poset of height at most thirteen gives at least 3ʲ members of one vector for each j≥1. An explicit rank-39 Boolean lattice carries such an infinite ordinary scalar-brick family with one-dimensional ordered Hom, and a separate direct construction on subsets gives rank 53. The equal-vector growth assertion uses its separately specified lattice.

Evidence: [Prescribing one new sink and the 113-point modules](notes/2026-12-05-142441-ordinary-modules-of-rational-directed-algebras-embed-homologically-in-incidence-modules.md) · [Ordinary mixed diagrams and common vectors](notes/2026-12-05-143239-ordinary-poset-extensions-and-unbounded-multiplicities-of-equal-vector-bricks.md) · [Direct two-dimensional realization](notes/2026-12-05-145423-two-marked-edges-and-ordinary-incidence-modules.md) · [Common vectors on the two-loop graph](notes/2026-12-05-145423-many-rigid-orbits-at-one-dimension-vector-on-a-poset-of-height-thirteen.md) · [Direct Boolean modules](notes/2026-12-05-152004-marked-cycles-on-the-fifty-three-letter-boolean-lattice.md).

Dependencies: [134](#134-ordinary-incidence-modules-embed-on-the-boolean-lattice-of-subsets).

### 134. Ordinary incidence modules embed on the Boolean lattice of subsets

Status: proved/agent

Statement: For any finite poset P over any field, its category of finite incidence modules admits an exact fully faithful functor into modules on the Boolean lattice of all subsets of P, inducing isomorphisms on all Ext groups. It is given on covariant diagrams by X(max S) on nonempty chains S and zero elsewhere. Hence an infinite self-orthogonal family transfers directly between ordinary module categories. For a finite directed category the last-object pullback to the poset of its nondegenerate strings also preserves all Ext. Composing the two embeddings then gives ordinary Boolean modules.

Evidence: [Subdivision in the presence of parallel arrows](notes/2026-12-05-130439-an-ordinary-fork-category-realizing-two-traces-and-an-incidence-family.md) · [Pullback to chains and extension by zero](notes/2026-12-05-124736-ordinary-poset-modules-inside-the-boolean-lattice-of-chains-and-subsets.md).

Dependencies: none.

### 135. Infinite self-orthogonal families over incidence algebras

Status: proved/agent

Statement: Over every field the incidence algebra of a single connected poset with 1,885 points and 606,511 intervals has an infinite self-orthogonal family of indecomposable finite modules in global dimension at most nine. A second uniform example uses 2,512 points and 379,566 intervals. In global dimension at most eight the corresponding pairs are (2,287, 965,789) and (3,048, 690,516). In characteristic zero 113 points and 1,982 intervals suffice in global dimension four. A finite oversized witness needs at least eleven points and 43 intervals over every field, and at least 44 intervals over ℚ and ℂ. An infinite witness needs at least twelve points over every field and at least 49 intervals over ℚ and ℂ. All bounded standard examples satisfy the sharp ordinary summand bound.

Evidence: [Three-level modules as short exact sequences](notes/2026-12-05-131919-ordinary-incidence-modules-from-a-single-extension-of-a-second-syzygy.md) · [Two cycle lengths and an ordinary fork category](notes/2026-12-05-130439-an-ordinary-fork-category-realizing-two-traces-and-an-incidence-family.md) · [113 points and 1,982 intervals](notes/2026-12-05-112540-a-113-point-incidence-algebra-with-1982-intervals.md) · [44 intervals for oversized families](notes/2026-12-05-111051-44-intervals-are-necessary-for-an-oversized-self-orthogonal-incidence-family.md) · [49 intervals in characteristic zero](notes/2026-12-05-102649-49-intervals-are-necessary-for-an-infinite-self-orthogonal-incidence-family.md) · [Uniform global dimension eight](notes/2026-12-05-091436-an-incidence-algebra-of-global-dimension-at-most-eight-over-every-field.md) · [Two small uniform posets](notes/2026-12-05-081427-a-1885-point-incidence-poset-and-boolean-rank-34-over-every-field.md) · [43 and 45 intervals](notes/2026-12-05-073005-43-intervals-for-oversized-incidence-families-and-45-for-infinite-ones.md) · [Sharp ten-point theorem](notes/2026-12-05-055945-the-sharp-ordinary-summand-bound-on-the-ten-point-standard-example.md).

Dependencies: [137](#137-directed-rational-algebras-in-derived-categories-of-finite-posets), [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension).

### 136. Infinite self-orthogonal families on Boolean lattices and higher Auslander algebras

Status: proved/agent

Statement: For each characteristic there is an integer d ≥ 4 such that over every field k of that characteristic both the incidence algebra of the d-dimensional Boolean lattice and the type A higher Auslander algebra A_{2d,d} admit infinite families of pairwise nonisomorphic indecomposable finite modules with vanishing positive Ext between every ordered pair. The Boolean algebra has S³ ≅ [d] for its Serre functor. The higher Auslander algebra has global and dominant dimensions both equal to d. For the Boolean assertion, rank 23 works in characteristic zero, and rank 28 works over every field simultaneously. Every finite oversized or infinite family needs rank at least five. Over every field the rank-four maximum for ordinary modules is sixteen, and every self-orthogonal sum there has primitively independent summand classes. For presilting complexes of arbitrary amplitude at rank four, there is the separate bound 48. For the Boolean lattice of rank five over every field, the maximum is 32 among the 23,218 constant-line connected convex indicators that factor over a nontrivial coordinate partition.

Evidence: [Rank 23](notes/2026-12-05-113711-the-rank-23-boolean-lattice-over-the-rationals-and-complex-numbers.md) · [Five-cube product indicators](notes/2026-12-05-111051-the-sharp-bound-for-factorizable-convex-indicators-on-the-five-cube.md) · [Rank 28 uniformly](notes/2026-12-05-084442-the-rank-28-boolean-lattice-over-every-field.md) · [All ordinary modules on the four-cube](notes/2026-12-05-060039-the-sharp-summand-bound-for-all-modules-on-the-rank-four-boolean-lattice.md) · [General four-cube bound](notes/2026-12-05-045022-forty-eight-presilting-summands-on-the-four-cube.md) · [Boolean quotient and higher Auslander interval](notes/2026-12-04-000321-boolean-lattices-and-type-a-higher-auslander-algebras.md).

Dependencies: [135](#135-infinite-self-orthogonal-families-over-incidence-algebras).

### 137. Directed rational algebras in derived categories of finite posets

Status: proved/agent

Statement: For every nonzero finite-dimensional split basic ℚ-algebra R with acyclic quiver there are a finite connected poset P and a bounded projective complex T over ℚP with End(T) ≅ R and Hom(T,T[h]) = 0 for all h ≠ 0 in the homotopy category. Over every characteristic-zero field k, the scalar extension of T induces a fully faithful exact functor per (R ⊗ℚ k) → per kP.

Evidence: [Rational chains and the one-point construction](notes/2026-12-03-234201-self-orthogonal-modules-over-incidence-algebras.md#rational-chains-of-a-diagram-of-subcomplexes) · [Induction on the source vertices](notes/2026-12-03-234201-self-orthogonal-modules-over-incidence-algebras.md#directed-rational-algebras-in-finite-posets).

Dependencies: none.

### 138. Removing the orientation class of a three-manifold in ordinary module categories

Status: proved/agent

Statement: A connected closed oriented triangulated three-manifold X determines a finite-dimensional rational algebra. Over ℚ or ℂ its inflation of any semibrick of finite local systems preserves Hom. For each ordered pair U,V and r≥0, Ext in degree 2r+1 identifies with H¹(X;Hom(U,V)), and Ext in degree 2r+2 with the dual of H¹(X;Hom(V,U)). A fixed quotient of a torus bundle supplies an infinite self-orthogonal semibrick over both fields. For an arbitrary finite B-diagram inflated to this algebra, vanishing of its second self-extension already characterizes finite sums from semibricks of local systems with pairwise vanishing first cohomology. More generally a common odd Hochschild class of degree d≥3 identifying each brick's identity and its sole positive self-extension degree in a pairwise fully orthogonal family can be removed by one ordinary algebra in characteristic zero.

Evidence: [Detection by the second self-extension](notes/2026-12-05-131919-maximal-families-from-the-cyclic-characters-of-a-lens-space.md#one-second-self-extension-detects-every-positive-degree-on-the-old-vertices) · [Hyperbolic symmetric powers over ℂ](notes/2026-12-05-131611-symmetric-powers-of-hyperbolic-holonomy-and-ordinary-self-orthogonality.md) · [The one-flag algebra, its bar calculation and the odd-degree realization](notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md) · [The torus bundle and its Fourier local systems](notes/2026-12-05-130554-spherical-local-systems-on-an-explicit-torus-semi-bundle.md).

Dependencies: none.

### 139. Finite-image representations as ordinary modules and their positive extensions

Status: proved/agent

Statement: For a finitely presented group Γ, one finite-dimensional rational algebra realizes its finite-image rational representations as ordinary modules with group-algebra Hom. In every positive odd degree their Ext is group-algebra Ext¹ in the same order, and in every positive even degree it is dual to group-algebra Ext¹ in the reverse order. The construction and formula extend to ℂ. The construction uses a closed oriented three-manifold with a surjection of its fundamental group onto Γ. Each cover induced by a finite-index subgroup H≤Γ has first rational cohomology naturally isomorphic to that of H. For SL₃(ℤ) this embeds all finite-image rational or complex representations as an all-degree orthogonal semisimple category, including the reduced projective-plane permutation modules. For SL₃(ℤ) × SL₃(ℤ), one infinite semibrick contains arbitrarily many absolutely scalar bricks of one common vector.

Evidence: [One orientation class and four cohomology rows](notes/2026-12-05-154931-finite-projective-planes-give-an-infinite-self-orthogonal-semibrick.md).

Dependencies: [138](#138-removing-the-orientation-class-of-a-three-manifold-in-ordinary-module-categories).

### 140. Punctured three-manifolds give explicit Hom spaces on an ordinary incidence algebra

Status: proved/agent

Statement: For any closed oriented rational homology three-sphere with simple finite-image local systems whose pairwise first cohomology of Hom coefficients vanishes, a single finite poset of height at most ten carries ordinary indecomposable modules with vanishing positive Ext, with Hom dimension the product of the two stalk ranks and a square-zero ideal quotient recovering all intertwiner spaces. Over ℚ and ℂ the projective-plane representations give an infinite example with full endomorphism quivers having rᵢrⱼ−δᵢⱼ arrows and radical square zero on every finite list.

Evidence: [The boundary sphere, its cochains and the modules](notes/2026-12-05-155427-a-punctured-three-manifold-and-the-extension-groups-of-ordinary-poset-modules.md).

Dependencies: none.

### 141. Equal-vector semibricks from rational and complex deck representations

Status: proved/agent

Statement: Six rational self-orthogonal semibrick members of vector (12,12,12,12,0) occur on a split five-simple lens algebra, and its complex scalar extension has six of vector (1,1,1,1,0). On a fixed algebra arising from a torus semi-bundle the degrees of the abelian Galois endomorphism fields of rational self-orthogonal bricks are unbounded. The tensor square of that algebra has arbitrarily large finite self-orthogonal semibricks of one dimension vector over ℚ. There are also one-flag algebras from closed three-manifolds with arbitrarily large excesses realized by rank-one rational sign local systems, with one at every old point and zero at the auxiliary vertex. These sign families remain scalar semibricks over ℂ.

Evidence: [Cyclotomic labels, tensor decomposition, and sign characters](notes/2026-12-05-131919-equal-dimension-vectors-from-cyclotomic-fields-and-rational-sign-characters.md).

Dependencies: [138](#138-removing-the-orientation-class-of-a-three-manifold-in-ordinary-module-categories).

### 142. Prescribed positive compatibility between equal-vector bricks on a poset

Status: proved/agent

Statement: Given a finite loopless undirected multigraph there is one ordinary incidence algebra of height at most twelve over ℚ and ℂ, with self-orthogonal scalar bricks of one vector labeled by the vertices. For distinct vertices joined by m edges, the Ext dimensions in degrees zero through four are 1+m, m, m(m+1), 2m(m+1), m(m+1), with all higher groups zero. Independently, rational reduced permutation modules on finite projective lines yield a single infinite incidence family with arbitrarily many members of a common vector.

Evidence: [Finite signs and the full Ext table](notes/2026-12-05-171615-signs-and-the-extension-graph-of-equal-vector-incidence-bricks.md) · [Finite projective lines and the common mark](notes/2026-12-05-171615-balanced-presentations-and-projective-lines-as-ordinary-poset-modules.md).

Dependencies: none.

### 143. Centered Jordan blocks and independently chosen signs on ordinary incidence algebras

Status: proved/agent

Statement: Over ℚ and ℂ, odd-dimensional centered Jordan blocks with a marked middle vector give an infinite self-orthogonal family of scalar bricks with every ordered Hom one-dimensional, on one finite poset and on the Boolean lattice of rank 53. An ordinary diamond construction gives exactly continuum many maximal infinite self-orthogonal families on one finite poset of global dimension at most eleven and on one Boolean lattice.

Evidence: [Centered Jordan blocks](notes/2026-12-05-165429-centered-and-oppositely-signed-jordan-blocks-as-ordinary-poset-modules.md) · [Diamond of posets](notes/2026-12-05-164053-a-diamond-of-posets-detects-incompatibility-at-each-label.md).

Dependencies: none.

### 144. Equal-vector incidence bricks from signs on a balanced presentation

Status: proved/agent

Statement: For each h≥1 an ordinary finite connected poset with polynomially many points in h supports 2ʰ distinct scalar bricks on one dimension vector, with one-dimensional Hom and vanishing positive Ext in every order, over ℚ and ℂ. Over every characteristic-zero field a split algebra on six simple types, of dimension polynomial in h and global dimension four, has such a family and a fourth-extension dimension matrix of rank 2ʰ. Its three-vertex quadratic coefficient has 2ʰ exceptional modules of the same vector. With s independent scalar sources attached, any self-orthogonal family restricting to sums of the old labels has at most s+1 members, and at most s if two different labels occur.

Evidence: [A transitive orbit on quadratic labels](notes/2026-12-05-174603-a-transitive-quadratic-orbit-and-bounds-on-partial-character-orbits.md) · [Independent sources and extension matrices](notes/2026-12-05-174508-extension-matrices-bound-marked-families-at-independent-sources.md) · [Six simple types](notes/2026-12-05-174416-exponentially-many-rational-sign-labels-on-six-simple-types.md) · [The balanced presentation and the two traces](notes/2026-12-05-162259-equal-vector-incidence-bricks-from-signed-loops-and-two-traces.md) · [Quadratic signs and fourth extensions](notes/2026-12-05-170206-exponentially-many-quadratic-sign-labels-and-the-rank-of-the-fourth-extensions.md).

Dependencies: none.

### 145. Exponentially many sincere equal-vector bricks on seven simple types

Status: proved/agent

Statement: A rational split algebra with seven simple types, dimension 681 and global dimension four has eight mutually self-orthogonal scalar bricks, all with vector (1,1,1,7,21,46,7). One free arrow evaluates the binary sum of three signs. The seven-simple construction for h sign coordinates gives 2ʰ scalar bricks of a common sincere vector. The same assertions hold over ℂ.

Evidence: [One weighted sum of signs and the seven-simple ordinary algebra](notes/2026-12-05-172959-eight-sincere-sign-bricks-on-seven-simple-types.md) · [The quadratic sign coefficient](notes/2026-12-05-170206-exponentially-many-quadratic-sign-labels-and-the-rank-of-the-fourth-extensions.md).

Dependencies: none.

## Derived equivalence, embeddings and geometry

### 146. Derived equivalence can change module Boundedness and existence of an infinite family

Status: proved/agent

Statement: In every characteristic-zero field there are connected split basic derived-equivalent Iwanaga–Gorenstein algebras of infinite global dimension A,A′ with so(A)=n(A) and an infinite mutually self-orthogonal family of distinct indecomposable finite-pd modules over A′. Every self-orthogonal A-module has projective dimension at most one. For algebras without semisimple factors a stable equivalence of Morita type preserves so(A)−n(A) and existence of an infinite family. In particular an iterated almost Nakayama-stable derived equivalence preserves both module properties.

Evidence: [Derived-equivalent algebras with different self-orthogonal families](notes/2026-12-04-075201-derived-equivalent-algebras-with-different-self-orthogonal-families.md) · [Stable equivalence and two-degree transfer](notes/2026-12-04-144842-stable-equivalences-and-self-orthogonal-summand-counts.md) · [Boolean-lattice family and fractional Calabi–Yau property](notes/2026-12-04-000321-boolean-lattices-and-type-a-higher-auslander-algebras.md); [periodic trivial extension theorem](https://arxiv.org/abs/2012.11927v4).

Dependencies: none.

### 147. Homological embeddings and self-orthogonal families of linear Koszul modules

Status: proved/agent

Statement: Let R be a split basic finite-dimensional algebra with acyclic quiver and vertex heights 0 ≤ h(i) ≤ d strictly increasing along arrows. There is a split basic Koszul algebra B with Σᵢ(h(i)+1) simple types and global dimension at most d, connected if R is connected, and an exact fully faithful embedding mod R → mod B preserving Ext in every degree. Every image has a grading generated in degree zero with a linear projective resolution. Its projective dimension equals the maximum number of successive nonzero off-diagonal vertex spaces in a walk starting on the module's support. Conversely, the linear modules of projective dimension at most d over any split basic Koszul algebra have an ordinary model on d+1 levels of global dimension at most d, reversing morphisms and preserving all internally degree-zero extension spaces.

Over every characteristic-zero field a connected split basic Koszul algebra with 2,556 simple types and global dimension at most 34 has infinitely many pairwise nonisomorphic indecomposable linear modules with vanishing positive ungraded Ext between every ordered pair. In positive characteristic an infinite family exists over every field of positive transcendence degree over its prime field, with at most 159,200 simple types and global dimension at most 198. Under these latter bounds, over every field of positive characteristic the finite family size can exceed any prescribed multiple of the simple count as the connected algebra varies.

Evidence: [The corner, coinduction and linear resolutions](notes/2026-12-03-191955-self-orthogonal-families-of-linear-modules-over-koszul-algebras.md#embedding-a-directed-algebra) · [The projective dimension and the Koszul dual interval](notes/2026-12-05-172705-linear-resolutions-of-length-three-and-the-four-levels-of-the-koszul-dual.md) · [Infinite families](notes/2026-12-03-191955-self-orthogonal-families-of-linear-modules-over-koszul-algebras.md#the-infinite-families) · [finite families over every field](notes/2026-12-03-191955-self-orthogonal-families-of-linear-modules-over-koszul-algebras.md#finite-families-over-every-field) · [Graded resolution, stable morphisms and the 199-level interval](notes/2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md).

Dependencies: [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension).

### 148. Module categories and infinite self-orthogonal families at one stability phase

Status: proved/agent

Statement: For any nonzero finite-dimensional k-algebra R of finite global dimension d, mod R embeds homologically as the entire King-semistable category and Bridgeland phase 1/2 over a connected algebra A with n(R)+1 simple types and global dimension max(1,d). The integral weight is primitive and nonzero on every simple. Every exact k-linear homological full embedding of mod R into finite modules over a finite-dimensional algebra of finite global dimension induces a split injection on integral K₀, so n(R)+1 is minimal for a realization at a nonzero weight.

A single nonzero King weight and a single Bridgeland phase contain infinitely many pairwise nonisomorphic strictly semistable indecomposable finite modules with all positive Ext groups zero between every ordered pair. A connected ambient algebra with 143 simple types and global dimension at most 34 suffices over each characteristic-zero field, and one with 1,593 simple types and global dimension at most 198 suffices over each positive-characteristic field of positive transcendence degree over its prime field. Over every field finite families at one such phase attain arbitrarily large excess over the simple count as the connected ambient algebra varies.

Evidence: [One-point extension, stability condition and rank bound](notes/2026-12-03-151240-self-orthogonal-families-at-one-stability-phase.md) · [Infinite and finite families in the semistable category](notes/2026-12-03-151240-self-orthogonal-families-at-one-stability-phase.md#the-families) · [Graded resolution, stable morphisms and the 199-level interval](notes/2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md).

Dependencies: [boundedness-counterexample:84](../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field), [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension).

### 149. Hochschild-rigid algebras with infinite self-orthogonal families

Status: proved/agent

Statement: Every finite-dimensional split basic ℚ-algebra with acyclic quiver occurs as a corner of a connected split basic ℚ-algebra A with acyclic quiver and HH²(A,A) = 0. Extension by zero embeds right modules fully faithfully and preserves projective resolutions, also after every characteristic-zero scalar extension. One such A admits infinitely many pairwise nonisomorphic indecomposable modules of projective dimension 17 with mutually vanishing positive Ext over each such field. Over ℂ, Boundedness therefore fails on the dense open orbit of an irreducible component of the variety of algebra laws.

Evidence: [Rational subspace configurations, triangular algebra and open orbit](notes/2026-12-03-220805-hochschild-rigid-algebras-with-infinite-self-orthogonal-families.md).

Dependencies: [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension).

### 150. Second syzygies obstruct both forms of homological universality

Status: proved/agent

Statement: If the second syzygies of finite modules over A have only finitely many indecomposable summand types, perfect complexes are generated in three steps inside Dᵇ(mod A) by a single finite module, and matrices of dimensions of third or higher Ext between two lists of modules have uniformly bounded rank. The split directed four-vertex Beilinson algebra of projective three-space over any field embeds in no such target with all perfect morphisms preserved, or with the third Ext spaces of modules preserved. This includes every monomial algebra in arbitrary global dimension and every 2-representation-infinite algebra.

Evidence: [Third Ext and derived dimension](notes/2026-12-04-155133-monomial-algebras-and-the-beilinson-algebra-of-projective-three-space.md).

Dependencies: none.

### 151. A lifting obstruction for derived embeddings over prime fields

Status: proved/agent

Statement: If a finite-dimensional 𝔽ₚ-algebra R admits a fully faithful exact embedding of its perfect category into that of a finite 𝔽ₚ-poset, R lifts to an algebra finite free over the p-adic integers. For every prime p a split basic directed 𝔽ₚ-algebra obtained from the point-line incidence of PG(2,p) has no such lift.

Evidence: [Projective-plane obstruction](notes/2026-12-04-125415-a-prime-characteristic-obstruction-to-universal-poset-embeddings.md).

Dependencies: none.

### 152. Rigid families under modular group actions and local tensor factors

Status: proved/agent

Statement: Over an algebraically closed field of characteristic p, passage to a skew group algebra for a finite p-group identifies its self-orthogonal families with invariant compatible families downstairs, counting one member per orbit. This also holds for presilting families of arbitrary amplitude. Tensoring with any finite split local Hopf algebra preserves and reflects the full indecomposable rigidity and self-orthogonality relations in finite modules. Every constant split local algebra factor preserves the presilting families in all amplitudes.

Evidence: [Modular group actions and constant local extensions](notes/2026-12-04-201239-rigid-families-under-modular-group-actions-and-constant-local-extensions.md).

Dependencies: none.

### 153. Self-orthogonal vector bundles on smooth projective rational varieties

Status: proved/agent

Statement: A smooth projective rational variety over ℚ with a full exceptional collection has an infinite family of pairwise nonisomorphic absolutely indecomposable vector bundles with zero positive Ext between all ordered pairs. Their classes lie in a rank-three direct summand of integral K₀, and the conclusions persist after every scalar extension. An infinite such family exists on a smooth projective rational variety of finite Grothendieck rank over each field of positive transcendence degree over 𝔽ₚ. Over every field and for every integer L ≥ 1 some smooth projective rational variety X admits a self-orthogonal vector bundle with more than L·rank K₀(X) pairwise nonisomorphic indecomposable summands over that field.

Evidence: [Geometric realization, integral classes, specialization and descent](notes/2026-12-03-202918-self-orthogonal-vector-bundles-on-rational-varieties.md) · [Graded resolution, stable morphisms and the 199-level interval](notes/2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md).

Dependencies: [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension), [boundedness-counterexample:107](../boundedness-counterexample/CLAIMS.md#107-integral-obstructions-to-tilting-completion-on-pairs-of-summands).

### 154. Numerical independence from restriction to elliptic curves and homogeneous tubes

Status: proved/agent

Statement: On every smooth projective surface, a finite self-orthogonal coherent sheaf has primitively independent indecomposable classes in numerical K₀. At full count it generates if the surface has a tilting bundle inducing a finite-global-dimension module equivalence, including every smooth projective rational surface over an algebraically closed field. On a smooth projective surface with a smooth geometrically connected anticanonical curve having a rational point, the Euler matrix on the indecomposable summands of any basic presilting complex is nonsingular. In particular the Beilinson algebra of the projective plane has presilting summand bound three in all amplitudes over every field, with equality attained. Over an algebraically closed field of any characteristic its indecomposable presilting objects correspond to shifted exceptional vector bundles. The sharp bound also holds for endomorphism algebras of finite sums in coherent sheaves on an elliptic curve with a rational point or in a homogeneous tube at a rational point. For the Auslander algebra of k[t]/(t^ℓ) the classes even span a primitive integral subgroup for every ℓ.

Evidence: [Coherent sheaves on arbitrary surfaces](notes/2026-12-05-173939-numerical-classes-of-self-orthogonal-coherent-sheaves-on-surfaces.md) · [Anticanonical restriction and the Beilinson algebra](notes/2026-12-04-150905-presilting-complexes-over-the-beilinson-algebra.md) · [Auslander algebras of truncated polynomial rings](notes/2026-12-04-153000-presilting-over-endomorphism-algebras-in-an-elliptic-curve-or-tube.md).

Dependencies: none.

### 155. Pure sheaves supported on prime divisors of a smooth threefold

Status: proved/agent

Statement: Over any field, distinct mutually self-orthogonal pure two-dimensional scalar bricks on a smooth projective threefold, each with irreducible support, give primitively independent integral numerical classes. At most two lie on any one prime divisor. The blowup of projective three-space along a line attains two and admits a tilting bundle with endomorphism algebra of global dimension three.

Evidence: [Riemann–Roch, morphisms on each prime divisor, and the blowup example](notes/2026-12-05-180303-self-orthogonal-sheaves-on-divisors-of-smooth-projective-threefolds.md).

Dependencies: none.

### 156. Finite equivariant modules on three-dimensional affine charts

Status: proved/agent

Statement: Let G be a finite group of graded linear automorphisms of complex polynomial or quantum affine three-space and n its number of irreducible representations. A mutually positive-Ext-orthogonal family of distinct finite indecomposable equivariant modules with simple heads has at most n members, as does one with simple socles. The same bounds hold for enveloping algebras of positively graded three-dimensional Lie algebras with grading-preserving action. When G preserves each coordinate line in polynomial or diagonal quantum space, at most 3n family members can each be annihilated by some coordinate. The four-level homogenization preserves all Ext. More than n such compatible affine modules, with arbitrary heads and socles, suffice for a finite-dimensional oversized example of global dimension at most three. For a diagonal abelian action on polynomial or diagonal quantum three-space the finite algebra can be the incidence algebra of a product of three chains. Bicharacter twists preserve the sizes and group dimension vectors of compatible families of rigid modules under a multigrading preserved by the group, when graded resolutions have finitely generated terms. For graded down–up algebras over ℂ with both roots nonzero and a finite group preserving the two generator lines, the group dimension vectors in a self-orthogonal family are independent if the product character has order at most three or one fixed root normal element kills the family. In a finite graded interval with three-dimensional top Ext duality given by an upward shift ℓ and a site permutation, the sharp bound holds for at most ℓ+1 consecutive levels, provided interval Ext agrees with graded Ext.

Evidence: [The shortest intervals with third extensions](notes/2026-12-05-193504-the-shortest-graded-threefold-intervals-with-third-extensions.md) · [Restrictions to a parabolic nilradical](notes/2026-12-05-191533-self-orthogonal-restrictions-to-a-parabolic-nilradical.md) · [Multigraded twists and the two normal elements](notes/2026-12-05-184818-bicharacter-twists-and-equivariant-modules-over-graded-down-up-algebras.md) · [Weight restrictions and a central Heisenberg quotient](notes/2026-12-05-183252-nilpotent-weight-operators-and-the-central-quotient-of-the-heisenberg-algebra.md) · [Finite graded intervals and rectangular grids](notes/2026-12-05-182036-affine-chart-families-in-finite-graded-intervals-and-rectangular-grids.md) · [A pair using three operators](notes/2026-12-05-182036-three-commuting-operators-on-a-pair-of-self-orthogonal-bricks.md) · [Gradings, the two-variable calculation, and Lie weight modules](notes/2026-12-05-180303-finite-group-weights-and-self-orthogonal-modules-in-three-dimensional-affine-charts.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes).

### 157. A nonzero presilting object in a geometric phantom

Status: proved/agent

Statement: Some smooth projective complex variety has an admissible subcategory with zero integral Grothendieck group and zero Hochschild homology which contains a presilting object with endomorphism algebra ℂ.

Evidence: [Bimodule approximation and the cone in the geometric gluing](notes/2026-12-04-032119-a-presilting-object-in-a-geometric-phantom.md).

Dependencies: [boundedness-counterexample:62](../boundedness-counterexample/CLAIMS.md#62-mxy-wall-bricks-and-positive-square-zero-cells) for the input object.

### 158. The number of compatible external products over hereditary algebras

Status: proved/agent

Statement: Over an algebraically closed field, a mutually self-orthogonal family of indecomposable external tensor products over hereditary path algebras with nₐ vertices in factor a has at most ∏ₐ binom(nₐ+1,2) members. The exact maximum is ∏ₐ nₐ whenever every factor is Dynkin, an acyclic affine A quiver, or a generalized Kronecker quiver.

Evidence: [Euler pairings and finite path covers](notes/2026-12-05-183622-counting-external-products-over-hereditary-algebras.md).

Dependencies: the hereditary monomorphism-or-epimorphism lemma and the string description for affine A.

### 159. Ordinary self-orthogonality in higher cluster categories

Status: proved/agent

Statement: Let A have finite global dimension d, and let its Serre orbit identify the Serre functor with shift m. For m>d and m≥p+q, a self-orthogonal family of ordinary indecomposables of projective dimension at most p and injective dimension at most q retains its distinct indecomposables and has zero morphisms in shifts 1 through m−1 in the orbit. In global dimension three this holds uniformly for m≥6. For m=3,4,5 even an exceptional brick can acquire a first self-extension in a Hom-finite orbit. For every m≥6 a Hom-finite m-Calabi–Yau cluster category with a finite cluster-tilting object has an infinite family of distinct indecomposables with zero morphisms in those shifts.

Evidence: [Recovering ordinary modules from a six-Calabi–Yau category](notes/2026-12-05-190832-recovering-ordinary-modules-from-a-six-calabi-yau-category.md) · [Four forced projective replacements](notes/2026-12-05-190832-a-four-projective-obstruction-in-the-six-calabi-yau-disk-category.md) · [Sharp orbit estimates and the disk family](notes/2026-12-05-184917-self-orthogonal-modules-in-higher-cluster-categories.md).

Dependencies: [2](#2-linear-growth-with-projective-and-injective-dimension-three-in-global-dimension-four).

### 160. Multiplicity and extension matrices for independent sources

Status: proved/agent

Statement: Attach independent scalar sources to any finite-dimensional algebra B. For each member of a finite self-orthogonal family of distinct indecomposables, concatenate its vector of source dimensions with its multiplicities of indecomposable old summands. These columns generate a free direct summand with the displayed basis. If W is the source matrix, V the rational span of the old columns, and Hᵖ the matrix of dimensions of Extᵖ between the old indecomposable types, the family has at most rank W + dim(V ∩ ⋂_{p≥1} ker((Hᵖ)ᵗ)) members.

In finite global dimension a single scalar source supports at most one member with nonzero old restriction X satisfying SX≅X[2] for the derived Serre functor S. Its attachment is a split projection from the source radical.

Evidence: [Source attachments and Serre translates](notes/2026-12-05-190832-source-attachments-detected-by-shifted-serre-translates.md) · [Complementary regular pencils](notes/2026-12-05-190832-complementary-pencils-and-the-ranks-of-induced-extension-maps.md) · [Arbitrary old restrictions](notes/2026-12-05-185933-extension-matrices-for-arbitrary-restrictions-at-independent-sources.md) · [Two marks in a stable tube](notes/2026-12-05-185933-a-source-map-detects-the-position-of-a-module-in-a-tube.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes).

### 161. Factoring third extensions and testing kernels in arrow categories

Status: proved/agent

Statement: Let M be self-orthogonal with pd M≤3. Suppose pd S≤2, Extⁱ(S,S⊕M)=0 for i>0, Extⁱ(M,S)=0 for i≥2, and the Yoneda products through Ext¹(M,S) span Ext³(M,N) for each simple N. Then the distinct summand classes of M form a basis of a direct summand of the perfect Grothendieck group. For arrows fᵢ:Xᵢ→Yᵢ over B of global dimension at most two, this conclusion holds if some injective I with Extⁱ(I,Yⱼ)=0 for i>0 leaves, in each ker fᵢ, a common kernel of all maps to I of projective dimension at most one.

Evidence: [Universal extensions and the third Ext between two arrows](notes/2026-12-05-190105-factoring-third-extensions-and-testing-kernels-in-arrow-categories.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes).

### 162. A scalar stratifying vertex with a prescribed second extension

Status: proved/agent

Statement: For finite-dimensional R of finite global dimension, finite R-modules U,V and any η∈Ext²_R(V,U), there is an algebra A with one new scalar vertex e and homological quotient R in which U→Pₑ→Iₑ→V realizes η as a two-extension. Its global dimension is the maximum of gl.dim R, 1+pd U, 1+id V and 2+i for each i with Extⁱ_R(U,V)≠0, omitting terms for zero modules. In particular for gl.dim R≤2, the necessary and sufficient condition for gl.dim A≤3 is Ext²_R(U,V)=0.

If R is hereditary and dim Ext¹_R(U,V)≤1, every self-orthogonal family satisfies the sharp summand bound n(A).

Evidence: [The two derived restrictions](notes/2026-12-05-193504-comparing-left-and-right-restrictions-at-a-scalar-vertex.md) · [The square-zero extension and a full-rank exchange](notes/2026-12-05-192210-a-scalar-vertex-for-a-prescribed-second-extension.md).

Dependencies: none.

### 163. Rigid Beilinson modules and shifted brick sheaves on projective three-space

Status: proved/agent

Statement: Every geometric cohomology sheaf of a rigid ordinary module over the Beilinson algebra of complex projective three-space is locally free. A presilting family of distinct shifts of coherent sheaves with scalar endomorphisms has at most four members, and their classes span a primitive sublattice. The bound is attained in shift zero. There is an indecomposable rank-110 vector bundle F on complex projective three-space with Ext¹(F,F)=0, nonscalar endomorphisms and dim Ext²(F,F)≥224. This refutes Happel–Zacharia, Theorem 1.5.

Evidence: [A family including a rank-89 example](notes/2026-12-05-194217-a-family-of-rigid-bundles-with-nonscalar-endomorphisms.md) · [The rank-110 bundle](notes/2026-12-05-193118-a-rigid-rank-110-bundle-with-nonscalar-endomorphisms-on-projective-three-space.md) · [Changing the evaluation degrees and twists](notes/2026-12-05-193118-higher-extensions-between-evaluation-bundles-on-projective-three-space.md) · [Transitivity, stability and the scope of the rigidity transfer](notes/2026-12-05-192210-rigid-modules-on-projective-three-space-and-the-two-degree-truncation-test.md).

Dependencies: Polishchuk, Theorem 2.2, for stability of exceptional sheaves.

### 164. Arbitrarily large semibricks with one cross-extension on three simple types

Status: proved/agent

Statement: For each m≥3 there is a finite-dimensional algebra over ℚ with three simple types and global dimension three admitting m distinct exceptional bricks of the same dimension vector, all of projective and injective dimension three. Between any two distinct members the only nonzero Hom or extension group is a one-dimensional Ext² in each direction.

Evidence: [Four-simple mixed marks with one ordinary map and no third extensions](notes/2026-12-05-203855-a-common-ordinary-map-and-vanishing-third-extensions-on-four-simple-types.md) · [The complementary Yoneda map and its ordinary maps](notes/2026-12-05-200222-ordinary-maps-and-the-complementary-second-extension.md) · [The two induced compositions on a ruled surface](notes/2026-12-05-195136-incidence-correspondences-on-a-ruled-surface.md) · [The corresponding nonzero two-extension over four simple types](notes/2026-12-05-194217-a-nonzero-second-extension-on-the-kronecker-incidence-family.md) · [Modules and the full table of morphisms and extensions](notes/2026-12-05-193504-arbitrary-semibricks-with-one-cross-extension-on-three-simple-types.md).

Dependencies: [162](#162-a-scalar-stratifying-vertex-with-a-prescribed-second-extension).

### 165. Scalar projective and injective pairs from complexes in two degrees

Status: proved/agent

Statement: Let R have global dimension at most two. Let r nonzero complexes in cohomological degrees −1,0 be pairwise orthogonal in degree zero with scalar endomorphisms and mutually orthogonal in all positive shifts. Suppose s distinct mutually self-orthogonal indecomposable modules N satisfy Hom(H,N[p])=0 for p>0 and Hom(N,H[q])=0 for q≥0 for every one of these complexes H. An algebra of global dimension at most three with n(R)+r simple types then has a mutually self-orthogonal family of 2r+s indecomposable modules. The new projective and injective associated with H have equal classes exactly when [H]=0.

Evidence: [The class-zero criterion, a double-star calculation and the localization obstruction](notes/2026-12-05-200552-yoneda-products-for-a-two-cohomology-complex-of-class-zero.md) · [Realization and comparison of extensions](notes/2026-12-05-195136-projective-and-injective-pairs-from-two-cohomology-complexes.md).

Dependencies: [162](#162-a-scalar-stratifying-vertex-with-a-prescribed-second-extension).

### 166. The graded preprojective window in type A

Status: proved/agent

Statement: For type Aₙ, n≥3, fix one parity sector in the graded preprojective algebra with all arrows of degree one. Its interval A on degrees 0,…,n+1 has global dimension three. Passing to the stable category sends each self-orthogonal family to a four-term presilting family over the interval C on degrees 2,…,n, of global dimension at most two, losing at most n(A)−n(C) members. For type A₅ over ℂ the two sharp ordinary bounds are 18 and 17 in the respective parity sectors.

Evidence: [Stable transfer and the hereditary cover in type A₅](notes/2026-12-05-195136-graded-preprojective-windows-and-four-term-complexes.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes).

### 167. Regular simples in a generator over a Frobenius local algebra

Status: proved/agent

Statement: Let R be split local Frobenius with radical layer dimensions 1,2,1. Via the two-arrow Kronecker description take the preprojectives P_j of dimensions (j,j+1) and r distinct rational regular simples L_i. For s≥1 form G=R⊕P₀⊕⋯⊕P_s⊕L₁⊕⋯⊕L_r. The global dimension of End_R(G) is exactly three for s≥r−2 and exactly four for s<r−2.

Evidence: [Approximations and modules attaining the two bounds](notes/2026-12-05-200222-regular-simples-in-a-generator-over-a-frobenius-local-algebra.md).

Dependencies: the matrix-pencil classification of the Kronecker quiver.

### 168. Scalar marks over a hereditary path algebra

Status: proved/agent

Statement: Let A be a split scalar stratifying extension of the path algebra of a finite acyclic quiver over any field, with arbitrary incoming and outgoing coefficient modules. The dimension vectors of a mutually self-orthogonal family of distinct indecomposables are independent when each new-vertex dimension is at most one, when both Hom-dimension matrices on the respective kernel and image configurations are nonsingular, or when both configurations are subspaces in multiplicity spaces of old semibricks.

Evidence: [Universal evaluation flags and the middle extensions](notes/2026-12-05-205727-universal-evaluation-flags-and-extensions-in-a-regular-tube.md) · [All modules over generalized Kronecker coefficients](notes/2026-12-05-204802-the-sharp-summand-bound-for-scalar-extensions-of-all-generalized-kronecker-quivers.md) · [The two configuration matrices and the separate semibrick test](notes/2026-12-05-203855-two-subspace-configurations-over-a-hereditary-path-algebra.md) · [The two flags, their incidence graph and the common family of representations](notes/2026-12-05-202401-scalar-marks-and-their-middle-cohomology-over-a-hereditary-quiver.md).

Dependencies: [162](#162-a-scalar-stratifying-vertex-with-a-prescribed-second-extension).

### 169. Projective and stable representable summands over an Auslander generator

Status: proved/agent

Statement: Suppose R is finite dimensional over a field, G is a basic generator-cogenerator and Γ=End_R(G) has global dimension at most three. Among the projective Γ-modules and the functors Hom_R(G,X) modulo maps through projectives for indecomposable nonprojective Gorenstein-projective summands X of G, each mutually self-orthogonal family has at most n(Γ) members.

Evidence: [Reduction to a family of projective dimension at most one](notes/2026-12-05-202401-projectives-and-stable-representable-functors-over-an-auslander-generator.md).

Dependencies: none.

### 170. Primitive independence after restriction through a ring epimorphism

Status: proved/agent

Statement: Let A→C be a ring epimorphism over a field with A finite dimensional. Suppose distinct finite-dimensional indecomposable C-modules Nᵢ of projective dimension at most two restrict to mutually self-orthogonal A-modules Mᵢ of projective dimension at most three, and Tor₁ᴬ(C,Mᵢ)=0. Their classes freely span a direct summand of K₀(proj A). The target C may be infinite dimensional. For a dependent mutually self-orthogonal family in global dimension three, its smallest extension-, kernel- and cokernel-closed full subcategory must contain a nonzero third-extension test on each side.

Evidence: [Removing the two-term defect and constructing integral Euler tests](notes/2026-12-05-202626-integral-euler-tests-after-restriction-through-a-ring-epimorphism.md).

Dependencies: none.

### 171. Reducing projective dimension at the projective covers

Status: proved/agent

Statement: Partition a finite self-orthogonal family of projective dimension at most three into modules Y of projective dimension at most two and nonprojective modules X. Suppose every positive Ext from the family to the projective covers P_X vanishes and all maps Y→X lift to P_X. The classes are primitively independent, and full count gives classical tilting. The same conclusion holds if every member has projective dimension at most one or its first two projective terms are injective. This includes arbitrary mixtures of Hom(G,U) and D Hom(W,G) for a generator-cogenerator G whose endomorphism algebra has global dimension at most three.

Evidence: [Universal extensions after two projective-injective terms](notes/2026-12-05-204802-universal-extensions-for-families-with-two-projective-injective-terms.md) · [The extension groups over a generator-cogenerator](notes/2026-12-05-204802-extension-groups-between-the-two-functors-of-a-generator-cogenerator.md) · [Syzygy replacement and the inverse approximation](notes/2026-12-05-203855-lowering-projective-dimension-at-the-covers-of-a-self-orthogonal-family.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes).

### 172. Higher extensions on four levels of a filtered algebra

Status: proved/agent

Statement: Let C be a finite-dimensional split basic filtered algebra with F₀C its vertex algebra and gr C generated in degree one with quadratic relations. For modules M,N with zero positive extensions, their constant diagrams in the four-level Rees algebra preserve Hom and Ext¹. Their Ext² and Ext³ are the kernel and cokernel of Hom_C(σ,N), where σ maps the weight-three generators of the third term of the specialized Rees resolution of M[t] to its third syzygy. These criteria apply to old modules of projective dimension three.

Evidence: [The finite complex for vertex-dependent heights](notes/2026-12-05-211014-computing-extensions-from-vertex-dependent-heights-in-four-level-charts.md) · [Filtered projective resolutions, the window formula and the five ranks of the disk algebra](notes/2026-12-05-203855-higher-extensions-in-four-level-charts-of-filtered-algebras.md).

Dependencies: none.

### 173. Gluing bound quivers at one scalar vertex

Status: proved/agent

Statement: Identify one vertex e with corner k in each of finitely many finite-dimensional bound quiver algebras and retain exactly the relations in the individual parts. For self-orthogonal families with e-dimensions at most one, independence and primitive independence of ordinary dimension vectors each pass from all the parts to the glued algebra. If r members have a line at e and their restrictions give sₗ distinct types in each part, then r≤1+∑ₗ(sₗ−1) whenever r>0.

Evidence: [The componentwise criterion in arbitrary scalar dimensions for scalar stratifying extensions](notes/2026-12-05-205727-componentwise-restriction-at-a-shared-scalar-vertex.md) · [Restriction of extensions and the integral incidence matrix](notes/2026-12-05-204802-self-orthogonal-families-after-gluing-algebras-at-a-scalar-vertex.md).

Dependencies: none.

### 174. A scalar idempotent with hereditary quotient in global dimension three

Status: proved/agent

Statement: Let A be split basic of global dimension at most three over any field and let e be primitive with eAe=k. If A has three simple types and A/AeA is hereditary, the dimension vectors of every mutually self-orthogonal family of distinct indecomposables are independent. The sharp bound is three. The result also holds for central residue division algebras and a division corner eAe. For any number of old vertices, the global dimension test in terms of the multiplication kernel and the two incident modules extends to every scalar deletion with vanishing ternary multiplication class. This includes every quotient of global dimension at most two, even for a nonsplit ordinary deletion.

Evidence: [The dimension test for formal derived quotients](notes/2026-12-05-211256-global-dimension-at-a-scalar-vertex-with-formal-derived-quotient.md) · [The derived criterion and the three-simple theorem](notes/2026-12-05-205727-scalar-idempotents-with-hereditary-quotient-in-global-dimension-three.md) · [Classification of the nonzero multiplication kernels](notes/2026-12-05-205727-the-three-square-zero-bimodules-of-projective-dimension-one-over-a-kronecker-quiver.md) · [The case of injective multiplication](notes/2026-12-05-204802-the-sharp-summand-bound-for-scalar-extensions-of-all-generalized-kronecker-quivers.md).

Dependencies: [32](#32-sharp-bounds-from-torsionless-finite-cores-and-first-syzygy-layers), [168](#168-scalar-marks-over-a-hereditary-path-algebra).

### 175. Higher translates and the regular modules of hereditary products

Status: proved/agent

Statement: A self-orthogonal family among the higher preprojective and preinjective modules of a d-representation-infinite algebra with n simples has at most n⌊(n+1)/2⌋ members, and at most n for an acyclic quiver or a nonnegative grading with semisimple degree zero. An oversized or infinite ordinary family on a product of d finite acyclic path algebras yields such a family of d-regular modules on a connected product. For H=(μ_m)³ acting coordinatewise on complex affine three-space, an oversized or infinite family at the origin exists exactly when one exists among the ordinary 3-regular modules on the cube of the bipartite affine quiver with 2m vertices. The two finite thresholds are m³ and 8m³, respectively.

Evidence: [Higher translates and the regular embedding](notes/2026-12-05-211014-higher-translates-and-regular-modules-over-products-of-hereditary-quivers.md) · [The eight affine charts and finite abelian groups](notes/2026-12-05-211014-equivariant-modules-on-the-eight-affine-charts-of-a-hereditary-product.md).

Dependencies: none.

### 176. Self-orthogonal modules of unbounded dimension with a nondiagonalizable weight operator

Status: proved/agent

Statement: Over ℂ let [h,e]=e, [h,f]=−f and [e,f]=0. Let μ_m scale e,f equally and let an involution interchange them and negate h. For fixed m≥7 the four-level algebra on 8m simple types has infinitely many individually self-orthogonal indecomposables from two reflected weight strings, of dimensions 16L+8 after the four-level embedding. Their weight operator has nonzero square-zero nilpotent part. The radii are exactly those with L modulo m/gcd(m,2) between 2 and m/gcd(m,2)−2. At most 2m of these modules are mutually self-orthogonal. For an arbitrary finite group acting on this Lie algebra with determinant character of order at most two, the weight operator on every self-orthogonal finite equivariant module is diagonalizable.

Evidence: [The modules, their extensions and the simultaneous count](notes/2026-12-05-211014-self-orthogonal-reflected-weight-modules-of-unbounded-dimension.md) · [The deformation to sl₂](notes/2026-12-05-211014-deforming-a-reflected-solvable-lie-algebra-to-sl2.md).

Dependencies: [156](#156-finite-equivariant-modules-on-three-dimensional-affine-charts).

### 177. Three simples with the dual-numbers Auslander quotient

Status: proved/agent

Statement: Let A be split basic of global dimension at most three, let eAe=k for a primitive idempotent, and suppose A/AeA is the Auslander algebra of k[x]/(x²). If multiplication Ae⊗ₖeA→A is injective, there are at most eight distinct indecomposables in a self-orthogonal family, and the sharp bound is three when the ordinary corner projection splits. For nonzero kernel there are just two bimodule types up to multiplicity, and a different scalar vertex has injective multiplication.

Evidence: [Bimodule types, the second vertex and the eight-summand bound](notes/2026-12-05-212444-counting-self-orthogonal-modules-with-dual-numbers-auslander-quotient.md).

Dependencies: [27](#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras), [69](#69-laurent-independence-of-restrictions-to-two-dg-blocks), [174](#174-a-scalar-idempotent-with-hereditary-quotient-in-global-dimension-three).

### 178. A brick on the three-sign chart has no distinct compatible partner

Status: proved/agent

Statement: For (μ₂)³ acting by independent signs on complex affine three-space, a mutually self-orthogonal family of finite-length indecomposables containing a brick consists of that brick alone. An indecomposable member annihilated by a diagonal quadratic form involving at least two variables is a brick and has no distinct compatible partner. Every self-orthogonal module on this chart is annihilated by xyz, x²y², y²z² and z²x². For a proper subgroup of the independent sign group there are no finite self-orthogonal equivariant bricks. On the tensor cube of the four-vertex bipartite affine A quiver the sharp bound on compatible ordinary 3-regular bricks is eight, on 64 simple types.

Evidence: [Deforming two coordinates and retaining a hereditary category](notes/2026-12-05-212946-two-coordinate-koszul-deformation-on-the-three-sign-chart.md) · [Deformation to sl₂, the Casimir identity and the eight regular bricks](notes/2026-12-05-212444-a-brick-has-no-distinct-self-orthogonal-partner-on-the-three-sign-chart.md) · [Homology of the deformed Koszul complex](notes/2026-12-05-212444-koszul-cochains-on-a-sign-chart-with-a-common-quadratic-relation.md) · [A reduction to the polynomial plane for arbitrary finite orthogonal groups](notes/2026-12-05-212444-lifting-orthogonal-group-modules-on-a-quadric-to-the-polynomial-plane.md).

Dependencies: [175](#175-higher-translates-and-the-regular-modules-of-hereditary-products).

### 179. Rigid families under purely inseparable field extensions and restricted derivations

Status: proved/agent

Statement: For a finite-dimensional algebra E in characteristic p, a derivation d with dᵖ=0 and s in the ground field, E and E[u;d]/(uᵖ−s) have the same number of simple types and the same little finitistic dimension. Induction and restriction up to multiplicity identify their indecomposable rigid modules, preserving projective and injective dimensions and every ordered positive-Ext vanishing relation. The same conclusions hold for every finite purely inseparable scalar extension.

Evidence: [The two filtrations and the correspondence](notes/2026-12-05-215426-rigid-families-under-purely-inseparable-and-differential-extensions.md).

Dependencies: none.

### 180. Integral summand tests at the syzygies of a simple endomorphism module

Status: proved/agent

Statement: Let M be a basic self-orthogonal module of projective dimension at most three over any finite-dimensional algebra. At any syzygy index j≥2 of each simple End(M)-module, vanishing of Ext² from M to the torsion radical of the lifted kernel, or finite termination of its evaluation sequence in the first tilted heart, supplies an integral Euler functional dual to the corresponding summand. If gl.dim A≤3, any dependence forces sequences of ordinary modules of unbounded indecomposable dimension on both sides, with bounded Hom on the indicated side and with all second and third extensions from the left sequence to the right zero.

Evidence: [Full argument](notes/2026-12-05-215534-third-tilt-tests-at-endomorphism-syzygies.md).

Dependencies: [60](#60-three-term-presilting-complexes-and-primitive-summand-classes).

### 181. Equivariant truncations of points and fat points on the Sklyanin plane

Status: proved/agent

Statement: Let S be a quadratic three-dimensional complex Sklyanin algebra with smooth elliptic point curve and G a finite group of graded linear automorphisms. A self-orthogonal family of indecomposable S⋊G-modules whose restrictions are direct sums of normalized point or fat-point section truncations has at most |Irr G| members. If the elliptic translation has infinite order or order at least four, a normalized truncation to at least two degrees of a nonzero equivariant finite-length sheaf supported on the point curve has a positive self-extension.

Evidence: [Full argument](notes/2026-12-05-215534-sklyanin-point-and-fat-point-truncations.md).

Dependencies: none.

### 182. A section of the terminal differential in global dimension three

Status: proved/agent

Statement: Adjoining a right inverse to the arrow of a terminal full single-arrow subquiver preserves the number of simple types and all Ext groups between lifted modules in degrees at least two. In the collapsed disk this gives a finite-dimensional complex algebra of global dimension exactly three and infinitely many distinct indecomposables of projective dimension three with pairwise vanishing Ext in degrees at least two. At weight four every quotient retaining the chosen lifts Lᵢ,Lⱼ has dim Ext¹(Lᵢ,Lⱼ)≥159ij, and the freely adjoined section gives at least 1638ij. Reflecting the terminal arrow instead gives global dimension three with the original ordinary Hom spaces; each of Ext¹ and Ext² has dimension exactly 1641ij at weight four and all higher groups vanish. Every complete discrete valuation ring deformation of the original disk with finite free underlying module has generic global dimension four.

Evidence: [Reflection and the two nonzero groups](notes/2026-12-05-232339-reflecting-the-terminal-arrow-and-its-two-positive-extension-groups.md) · [Division and split deformations of the completed arrow](notes/2026-12-05-232339-division-and-split-deformations-of-the-completed-terminal-arrow.md) · [Adjunction for the kernel fold](notes/2026-12-05-232339-the-kernel-fold-of-a-terminal-arrow-and-the-incoming-row-comparison.md) · [The lower bound in every quotient](notes/2026-12-05-220728-relations-on-the-section-of-the-terminal-disk.md) · [Comparison, the first-extension obstruction and the convex rectangle](notes/2026-12-05-215843-adjoining-a-section-to-the-terminal-disk-differential.md).

Dependencies: [2](#2-linear-growth-with-projective-and-injective-dimension-three-in-global-dimension-four).

### 183. Counting families in a triangular gluing with a hereditary target

Status: proved/agent

Statement: For an ordinary triangular gluing of finite-dimensional hereditary blocks over an algebraically closed field, compatible indecomposables have primitively independent classes if their target restrictions are filtered by a semibrick each of whose used members is a quotient of some target restriction. For the two-arrow Kronecker target, dependence requires both regular and preinjective target summands, no preprojective target summand, and some regular summand in the first crossing Tor, with regular supports disjoint. With fixed preprojective source and preinjective target summands, adding one homogeneous regular summand of fixed length on each side yields at most one compatible isomorphism type as the two labels vary. Allowing both lengths to vary yields at most two different labels in either block. Over every field, evaluation of the Kronecker tilting bundle on any effective divisor of degree at least two on the projective line gives a two-block gluing of global dimension three with sharp bound four.

Evidence: [Ordinary crossings from transverse points and arbitrary effective divisors](notes/2026-12-05-231249-ordinary-kronecker-gluings-from-point-and-divisor-evaluations.md) · [The variable-length estimate](notes/2026-12-05-221713-variable-lengths-in-the-two-kronecker-blocks.md) · [The wide category, tubes and the comparison of lengths](notes/2026-12-05-221216-two-embedded-tubes-in-a-hereditary-gluing.md) · [Kronecker reduction, a mixed example and moving summands](notes/2026-12-05-221216-ordinary-kronecker-target-and-a-mixed-obstruction.md).

Dependencies: [170](#170-primitive-independence-after-restriction-through-a-ring-epimorphism).

### 184. Four directed levels with dual-number corners in characteristic two

Status: proved/agent

Statement: Over an algebraically closed field of characteristic two let E have four directed levels, with each corner either scalar or dual numbers, and a vertex-fixing square-zero derivation sending each loop generator to its vertex. If E has a compatible parity grading for which the derivation is odd, every self-orthogonal family transfers without loss of cardinality to a finite-dimensional algebra of global dimension at most three over a field extension, with the same number of simple types. At any finite number of levels, if the full scalar-vertex corner is a hereditary path algebra on which the derivation vanishes, the passive homology vectors of compatible indecomposables with square-zero connections and nonzero passive homology are rationally independent. Every compatible family of scalar bricks satisfies these hypotheses and has at most as many members as scalar vertices.

Evidence: [Directed relations encoded when the derivation is nonzero](notes/2026-12-05-230249-directed-relations-in-a-differential-hereditary-path-algebra.md) · [Lifting a common deformation of two disjoint sums](notes/2026-12-05-225644-independence-of-passive-homology-over-a-hereditary-path-algebra.md) · [Deforming two complementary pairs of four-subspace representations](notes/2026-12-05-225049-smoothing-complementary-pairs-in-the-four-subspace-quiver.md) · [The graded cover, its descent and the Dynkin argument](notes/2026-12-05-221713-modular-species-slice-and-graded-cover.md).

Dependencies: none.

### 185. Counting diagrams with isolated singularities on a closed manifold

Status: proved/agent

Statement: On the face poset of a closed connected k-oriented triangulated PL manifold of dimension d≥3, fix a set P of vertices. A family of distinct indecomposable incidence modules locally constant off P and mutually Ext-orthogonal in degrees d−1 and d has at most |P| members. The bound is attained even on a k-homology sphere by modules with a common nonzero rank-one local system off P. Each member with nonzero restriction off P has scalar endomorphisms and a unique exceptional point, where its stalk embeds in the surrounding local system with codimension one. In odd dimension the same conclusions hold without orientability over an algebraically closed field for semisimple complementary local systems and mutual vanishing in all positive degrees.

Evidence: [Boundary cohomology and recovery of all ordinary maps](notes/2026-12-05-222843-self-orthogonal-incidence-modules-with-isolated-point-singularities.md).

Dependencies: none.

### 186. Third syzygies and endomorphism algebras of the four-dimensional disk

Status: proved/agent

Statement: At weight four let D be the collapsed disk and U the direct sum of the third syzygies of its three simples of projective dimension four. Coinduction lifts the infinite self-orthogonal family to End_D(D⊕U), but that algebra has a nonzero fourth extension. In the opposite disk a fourth extension survives adjoining the third syzygy of its unique such simple, or all colored syzygies of order three minus opposite vertex rank at the sites of rank at most three. In the original disk no single nonprojective indecomposable of projective dimension one, nor any finite family of such additions with split semisimple stable endomorphism algebra, lowers global dimension to three. Adding the full Bongartz completion at the terminal differential together with all old projectives yields a fourth extension of dimension at least 162 between two simples.

Evidence: [The full Bongartz completion](notes/2026-12-05-224032-the-old-projectives-and-the-bongartz-completion-at-the-terminal-differential.md) · [Approximation of a specified old module](notes/2026-12-05-223632-an-old-module-obstructs-the-three-disk-syzygies.md) · [Interacting additions](notes/2026-12-05-223632-interacting-third-syzygies-and-the-hereditary-star.md) · [The two terminal relation maps](notes/2026-12-05-223632-terminal-auxiliaries-with-two-injective-relation-rows.md) · [One opposite syzygy](notes/2026-12-05-223632-the-third-syzygy-at-the-sole-opposite-disk-source.md) · [All colored syzygies](notes/2026-12-05-223632-all-colored-syzygies-in-the-opposite-disk.md) · [Reflected projectives](notes/2026-12-05-223632-the-reflected-projectives-in-the-opposite-disk-coefficient.md) · [Independent additions](notes/2026-12-05-221713-independent-auxiliary-modules-at-the-terminal-disk.md) · [Changing the colored weights](notes/2026-12-05-223632-a-fourth-extension-after-delaying-the-colored-generators.md).

Dependencies: [2](#2-linear-growth-with-projective-and-injective-dimension-three-in-global-dimension-four).

### 187. Counting diagrams with graph singularities in dimension three

Status: proved/agent

Statement: Let G be a graph subcomplex of a finite triangulation of a closed connected k-oriented PL three-manifold X. A self-orthogonal family of indecomposable face diagrams whose restrictions off G extend to local systems on X has linearly independent dimension vectors and at most the number of vertices plus edges of G members. The bound is attained. Extendibility holds for every complementary local system if G is a forest, and for every rigid diagram of complementary rank at most one on any G. If G is a link, vanishing of first self-extensions forces all meridians to be unipotent, and trivial in ranks at most three. Vanishing of all positive self-extensions forces trivial meridians in any rank for a semisimple exterior system. On every closed three-manifold of positive rational first Betti number, including every closed nonorientable three-manifold, any rigid diagram locally constant off G is supported on G, over every field.

Evidence: [Unipotent meridians and semisimple exterior systems](notes/2026-12-05-231249-unipotent-meridians-on-a-link-with-semisimple-exterior-system.md) · [Integral characters and positive-rank monodromy](notes/2026-12-05-230249-integral-character-twists-of-rigid-face-diagrams.md) · [Boundary deformations on a link](notes/2026-12-05-225644-nonunipotent-link-meridians-give-first-self-extensions.md) · [Duality, the hereditary graph and meridian deformations](notes/2026-12-05-225049-counting-diagrams-with-singularities-on-an-embedded-graph.md).

Dependencies: none.

### 188. The two maps between compatible bricks of the same dimension vector

Status: proved/agent

Statement: Over any field, let X,Y be nonisomorphic scalar bricks with the same composition multiplicities and mutually vanishing positive Ext over a finite-dimensional algebra of global dimension at most three. If f:X→Y and g:Y→X generate their one-dimensional Hom spaces, then ker(f)/im(g) and ker(g)/im(f) have the same strictly smaller nonzero composition vector and remain nonisomorphic after scalar extension to the algebraic closure. If they lie on a common geometric irreducible component K of the module variety, at least one cross Ext³ dimension exceeds the generic value on K×K.

Evidence: [Extension ranks and the generic component test](notes/2026-12-05-231249-extension-ranks-and-components-of-the-homology-of-two-cross-maps.md) · [A simultaneous ordinary realization of reciprocal two-extensions](notes/2026-12-05-231249-realizing-the-two-reciprocal-kronecker-extensions-by-ordinary-maps.md) · [Two-periodic complexes with prescribed homology](notes/2026-12-05-225644-homology-of-the-two-maps-between-compatible-equal-vector-bricks.md).

Dependencies: none.

### 189. Primitive independence under extension of the ground field

Status: proved/agent

Statement: For a finite family of distinct indecomposable modules over a split basic finite-dimensional algebra, the composition vectors form a basis of a direct summand of the integral vertex lattice if and only if the vectors of all distinct indecomposable constituents after a given field extension do so. In either case the original modules are absolutely indecomposable and their endomorphism rings have residue field equal to the ground field.

Evidence: [Vertex multiplicities and residue division algebras](notes/2026-12-05-231249-primitive-independence-over-arbitrary-field-extensions-of-split-algebras.md).

Dependencies: none.

### 190. Terminal path rows for the dimension-four disk family

Status: proved/agent

Statement: At weight four a deformation of the terminal horizontal row O makes its derived tensor with every restricted disk mark vanish over ℂ((t)). In the rank-preserving reflected gluing this leaves positive first extensions from the complementary algebra B. At every weight R≥4 no submodule P⊆O of projective dimension at most two makes (O/P)⊗ᴸ_B Yᵢ vanish even for a single i≥2. If the terminal row differential C_q→C_x factors through E with C_q⊗_B Yᵢ→E⊗_B Yᵢ invertible at any i≥2, then E→C_x vanishes on its three-dimensional column at the first plain site (R,0). At weight four a fixed single scalar or dual-number crossing of rank 2490i, or a fixed monomorphism of rows with Tor-flat first row and reflected multiplicities 849i and 1641i, gives a positive first or second self-extension for all sufficiently large original B-marks.

Evidence: [Row deformation](notes/2026-12-05-233221-a-deformation-cancelling-both-tor-groups-of-the-terminal-row.md) · [Submodules of the horizontal row](notes/2026-12-05-234023-low-projective-dimension-submodules-of-the-terminal-horizontal-row.md) · [Factorizations of the terminal differential](notes/2026-12-05-235420-factorizations-of-the-terminal-differential-on-an-ordinary-row.md) · [Closed-word perturbations](notes/2026-12-05-234023-partial-tor-cancellation-by-closed-horizontal-words.md) · [Tor growth for fixed crossings](notes/2026-12-05-233221-single-sink-attachments-and-linear-tor-growth-on-the-disk.md) · [A quotient retaining the last plain column](notes/2026-12-05-234023-the-terminal-row-quotient-on-the-second-original-vertex.md) · [Extension ranks in flat families](notes/2026-12-05-234023-source-extension-ranks-in-flat-deformations-of-the-reflected-gluing.md) · [Maps to the deformed row](notes/2026-12-05-233221-maps-to-the-deformed-terminal-row-vanish-on-the-plain-column.md).

Dependencies: [182](#182-a-section-of-the-terminal-differential-in-global-dimension-three).

### 191. Scalar sinks on the restricted disk marks

Status: proved/agent

Statement: For any mutually self-orthogonal collection of indecomposable one-sink lifts of the restricted weight-four disk marks Yᵢ, the sink dimension divided by i is constant. If this ratio is integral, it belongs to {1,3,283,849} and every lift is induced from the complementary algebra B. The same integral-ratio conclusion holds for a single self-orthogonal lift. For induced lifts, Ext¹ and Ext² are the kernel and cokernel of the Yoneda pushout map tested against the dual of the incoming row. A row of projective dimension one attains the required tensor and first Tor dimensions 849i and i on every mark, with zero pushout map. Every B-module surjecting onto Yⱼ has injective dimension three. The scalar sink dual to Y₁ gives global dimension four and only its first induced mark is self-orthogonal.

Evidence: [The slope and pushout criterion](notes/2026-12-05-234513-scalar-sink-lifts-of-the-restricted-disk-marks.md) · [A third extension of dimension 39j and the pushout calculation](notes/2026-12-05-234513-evaluation-against-the-first-restricted-disk-mark.md) · [Matching dimensions and all extensions of the three constituent rows](notes/2026-12-05-235658-ordinary-sink-rows-with-the-required-tensor-and-tor-dimensions.md).

Dependencies: [190](#190-terminal-path-rows-for-the-dimension-four-disk-family).

### 192. Detection of first extensions by a single module of injective dimension two or less

Status: proved/agent

Statement: For any nonempty finite set J of restricted weight-four disk marks, a single B-module of injective dimension at most two detects every first extension from any Yᵢ to any Yⱼ in J by pushout. Its induced scalar-sink lifts Fᵢ over an algebra of global dimension three preserve ordinary Hom, with Ext¹(Fᵢ,Fⱼ)=0 and dim Ext²(Fᵢ,Fⱼ)≥849(s²−1)ij for j∈J, where s is the sum of the target indices. For fixed l the Auslander–Reiten translate τYₗ has injective dimension at most two and detects all first extensions with source Yₗ, but its scalar-sink comparison fails to be an isomorphism for every ordered pair of marks.

Evidence: [An injective enlargement on two ranks and the transpose calculation](notes/2026-12-05-235420-low-injective-dimension-tests-for-first-extensions-of-the-disk-marks.md).

Dependencies: [191](#191-scalar-sinks-on-the-restricted-disk-marks).

### 193. The derived double centralizer tests generation in a sharp finite range

Status: proved/agent

Statement: For a self-orthogonal finite A-module M with E=End_A(M), the dual of RHom(A,DA) in Dᵇ(A)/thick(M) is the fiber of A→RHom_E(M,M). If the left regular injective dimension is g≥1, then A belongs to thick(M) exactly when A→End_E(M) is an isomorphism and Ext_E^i(M,M)=0 for 1≤i≤g−1. For g=0 faithfulness suffices. The bound is sharp over every field for every g≥2, even when M is projective and faithfully balanced.

Evidence: [The quotient pairing, injective coresolution and cycle examples](notes/2026-12-06-153909-testing-generation-by-the-derived-double-centralizer.md).

Dependencies: none.

### 194. Quotienting by an orthogonal family detects its size and its simple modules

Status: proved/agent

Statement: For pairwise derived-orthogonal finite bricks with division endomorphisms, the small derived quotient by their thick closure is degreewise Hom-finite exactly for finite families. Its regular and coregular images both lie in some heart exactly when every marked brick is an ordinary simple. The negative comparison is the kernel of the matrix-coefficient map. For irreducible reductive coefficient systems in the oriented manifold presentations with sole regular degree δ>1, deleting all such marks gives the coordinate ring of G as the degree δ−1 morphisms between two old representables.

Evidence: [The semisimple bar and the coordinate functions of monodromy](notes/2026-12-06-153909-testing-generation-by-the-derived-double-centralizer.md).

Dependencies: [Comparison with regular-coefficient cochains, Euler pairings and tensor tests](../auslander-reiten-counterexample/notes/2026-12-06-112408-relative-cochains-and-orthogonality-for-reductive-local-systems.md), [Factorization of evaluation, the costar calculation and the dimension shift](../auslander-reiten-counterexample/notes/2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md).

### 195. Four strata realize all representations of any finite group with fixed homological bounds

Status: proved/agent

Statement: For every finite G and characteristic-zero field k, a split basic finite algebra with at most seven simples admits an exact embedding of mod kG preserving derived Hom and realizing the intertwiners in singular degrees zero and one alone. Nonzero images have highest regular Ext degree two and dimension vector (dim U,dim U,dim U,dim U,0,…). For G=(ℤ/2)ʳ this gives 2ʳ four-dimensional, mutually orthogonal bricks on one algebra for each r, even over ℚ, with algebra dimension polynomial in r. The construction uses a directed enriched presentation of any finite connected d-complex on d+1 objects.

Evidence: [Finite three-complexes, the four strata, and their ordinary, regular and singular maps](notes/2026-12-06-164050-four-strata-realizing-the-representations-of-every-finite-group.md).

Dependencies: [The path categories of the charts, simultaneous ordinary realization, and the two-stage criterion](../auslander-reiten-counterexample/notes/2026-12-06-105455-finite-ordinary-algebras-for-local-systems-on-homotopy-colimits-and-fibers.md), [Factorization of evaluation, the costar calculation and the dimension shift](../auslander-reiten-counterexample/notes/2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md), [The universal evaluation and loop duality](../auslander-reiten-counterexample/notes/2026-12-06-153609-duality-and-singular-extensions-for-path-fibers-over-nonformal-bases.md).

# Durable claims: corner global dimension

<!--
This file is a compact present-facing prerequisite catalog. Keep only the
strongest current non-subsumed reusable claims. Each entry contains only its
current identifier/title, status, exact statement, evidence links, and
dependencies. Identifiers are catalog coordinates rather than archival keys
and are renumbered after curation; notes and Git preserve superseded history.
Make the assertion unambiguous, but put every proof sketch, computation detail,
census, witness, verification narrative, and route history in the linked note
or result.
-->

### 1. Generation and syzygies over corners

Status: proved/agent

Statement: If R=eBe and gl.dim B≤d, then dim Dᵇ(mod R)≤d. For d≥2 every second syzygy has a resolution of length at most d−2 by add(Be), or by Add(Be) for arbitrary modules. In particular dim D_sg(R)≤d−2 when this category is nonzero.

Evidence: [Proof and sources](notes/2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)

Dependencies: none.

### 2. Exact corner dimensions in unbounded families

Status: proved/agent

Statement: Over any field the exterior algebra on n≥1 generators and the commutative square-zero-power complete intersection on n generators both have c.gldim=n+1. Every commutative Artinian local complete intersection of positive embedding dimension n has c.gldim≥n+1. The Beilinson algebra of projective n-space has c.gldim=n.

Evidence: [Proof and sources](notes/2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)

Dependencies: 1.

### 3. Homological conjectures at level three

Status: proved/agent

Statement: On both sides of any algebra of c.gldim≤3, the little finitistic dimension is finite and ARC, TC1, TC2 (in its self-injective scope), Gorenstein symmetry and Wakamatsu tilting hold. The big finitistic dimension can be infinite at level three, and can strictly exceed the little one even at level two.

Evidence: [Proof and sources](notes/2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)

Dependencies: 1, homological-implications:2 and 11, self-orthogonal-pathologies:27.

### 4. A special biserial algebra with unequal corner and derived dimensions

Status: proved/agent

Statement: Over every infinite field there is a split directed special biserial algebra A of dimension twelve on four vertices with gl.dim A=c.gldim A=3, derived equivalent to an algebra of global dimension two.

Evidence: [Proof and sources](notes/2026-12-05-000824-special-biserial-and-generator-separations.md)

Dependencies: 1.

### 5. Strict generator and representation dimension gaps

Status: proved/agent

Statement: Over every infinite field some split monomial algebra of global dimension three has c.gldim=2 and gen.dim=3. Over any field some level-two algebra has rep.dim=4, and the difference rep.dim−c.gldim is unbounded among commutative Artinian local algebras.

Evidence: [Proof and sources](notes/2026-12-05-000824-special-biserial-and-generator-separations.md)

Dependencies: self-orthogonal-pathologies:27 and auslander-questions:66.

### 6. Corner dimensions of finite posets

Status: proved/agent

Statement: For the alternating four-cycle poset Q, the incidence algebra of Q to the r-th Cartesian power has corner global dimension r over every field. The Boolean cube has value two, while every three-dimensional grid with all sides at least three has value three over an infinite field. For posets with both extrema, level at most two is equivalent to finite representation type of the diagrams W∩(⊕_{p≤u}V_p), for subspaces W of finite P-indexed direct sums.

Evidence: [Proof and sources](notes/2026-12-05-001113-incidence-algebras-and-subspace-flags.md)

Dependencies: 1 and self-orthogonal-pathologies:35.

### 7. A brick-finite algebra of finite global dimension above level two

Status: proved/agent

Statement: Over an algebraically closed field of characteristic two, the τ-tilting finite Schur algebra S(2,6) of finite global dimension has c.gldim≥3.

Evidence: [Proof and sources](notes/2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md)

Dependencies: 2.

### 8. Shorter flags and the upper range for two powers

Status: proved/agent

Statement: For m,n≥2 with 1/m+1/n>1/2 and c any nonzero scalar,
the algebra on x,y with xᵐ=yⁿ=0 and yx=c xy has corner,
generator and representation dimensions three over every field.
More generally D[y;σ]/(yⁿ) for an automorphism σ of D has
generator dimension ≤3 if chains of n−1 finite D-modules with
epimorphic arrows have finite type (on the chosen module side).

Evidence: [Proof and sources](notes/2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md)
· [General flags](notes/2027-01-01-030800-separate-powers-in-two-variables-and-a-weighted-bound.md)
· [Shorter flags and the two-variable formula](notes/2027-01-01-031047-one-fewer-flag-position-gives-the-complete-two-variable-formula.md).

Dependencies: 2 and the finite flag classification located in the proof.

### 9. Ambient rank for quadratic monomial algebras

Status: proved/agent

Statement: For a finite-dimensional split basic quadratic monomial algebra R, n₂(R)≤n(R)+s, where s counts the nonprojective indecomposable summand types of finite second syzygies. The difference dim R−n₂(R) can grow arbitrarily at fixed n(R) and s.

Evidence: [Proof and sources](notes/2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md)

Dependencies: none.

### 10. Extension ranks characterize finite syzygy type

Status: proved/agent

Statement: For q≥1, bounded rational rank of all finite Ext^q dimension matrices is equivalent to finiteness of the indecomposable summand types among (q−1)-st syzygies, on either side, and to uniformly bounded nonnegative integral factorization rank with column degrees ≥q.

Evidence: [Proof and sources](notes/2026-12-05-002828-extension-ranks-and-the-sharp-bound-in-the-gorenstein-case.md)

Dependencies: none.

### 11. Sharp Boundedness for level-two corners with finite homological dimension of the family

Status: proved/agent

Statement: If c.gldim R≤2, every basic self-orthogonal finite R-module M of finite pd or finite id has at most n(R) summands. All finite self-orthogonal modules obey the bound if R is Iwanaga–Gorenstein.

Evidence: [Proof and sources](notes/2026-12-05-002828-extension-ranks-and-the-sharp-bound-in-the-gorenstein-case.md)

Dependencies: 1 and self-orthogonal-pathologies:28.

### 12. Distributive lattices at level two

Status: proved/agent

Statement: For the lattice of down-sets of T, corner global dimension is at most two exactly when T has finite subspace representation type over the ground field. A three-chain grid with side lengths a,b,c≥2 has value two if 1/a+1/b+1/c>1 and three otherwise. The four-dimensional Boolean lattice and an explicit ten-element poset both have value three over every field. Ten is the minimum cardinality among all finite posets of corner global dimension at least three.

Evidence: [Proof and sources](notes/2026-12-05-003621-distributive-lattices-and-a-ten-element-witness.md) · [Minimality for bounded posets](notes/2026-12-05-004515-minimal-bounded-posets-above-level-two.md) · [Unrestricted minimality and finite check](notes/2026-12-05-011631-ten-points-are-necessary-for-incidence-algebras-above-level-two.md)

Dependencies: 6.

### 13. Commutative local algebras with a Gorenstein socle quotient

Status: proved/agent

Statement: Let (R,m) be commutative Artinian local with residue equal to the ground field. If soc R∩m² has dimension one then c.gldim R≤2 exactly when m/(m²+soc R) has dimension at most one. This covers every nonzero principal m². For a split square-zero socle extension R=S⊕T of a nonsemisimple commutative local Gorenstein algebra S by residue simples, c.gldim R≥2+dim D_sg(S). Corner global dimension is unbounded at each fixed positive socle dimension.

Evidence: [Proof and sources](notes/2026-12-05-003907-socle-extensions-of-commutative-gorenstein-rings.md)

Dependencies: 1, 2 and self-orthogonal-pathologies:27.

### 14. Exact ambient rank for split radical-square-zero algebras

Status: proved/agent

Statement: For kQ/J², n₂−n is the nonnegative integral rank of the arrow-count matrix on rows with incoming arrows and columns with outgoing arrows. The supremal mixed higher-extension rank attains this value already in degree three. The number of nonprojective second-syzygy summand types can exceed n₂−n by arbitrarily much.

Evidence: [Proof and sources](notes/2026-12-05-005133-minimum-hosts-for-radical-square-zero-algebras.md)

Dependencies: self-orthogonal-pathologies:28.

### 15. Two restrictions of the Euler form and the self-orthogonal summand bound

Status: proved/agent

Statement: For R=eBe with gl.dim B≤2 and d=n(B)−n(R), a basic
self-orthogonal R-module M has at most n(R)+max(0,⌊(d−2)/2⌋) summands.
In particular the sharp bound holds for d≤3. If the excess h over
n(R) is positive, the composition vectors have rank at most n(R)−h.
Their rational relation space contains disjoint h-dimensional
subspaces in the left and right kernels respectively of the matrix
of Hom dimensions between the summands of M.

Evidence: [Two orthogonality conditions](notes/2027-01-01-005206-two-orthogonality-conditions-for-corner-summands.md) (constructing subagent
corners, no independent audit or owner check).

Dependencies: self-orthogonal-pathologies:60 and 28.

### 16. Dimension and simple count minima at level three

Status: proved/agent

Statement: Over every field the minimum number of simple types for gl.dim=c.gldim=3 is two. A split basic two-simple quadratic algebra of dimension 38 attains this pair of dimensions. A split example of dimension 20 has three simples. The minimum vector-space dimension is 12, even allowing nonsplit algebras and oriented cycles. A split directed algebra attains it with four simples, the fewest in the split directed class.

Evidence: [Unrestricted dimension minimum](notes/2026-12-31-201652-twelve-is-the-unrestricted-dimension-minimum-at-level-three.md) · [Two simples over every field](notes/2026-12-31-200110-two-simple-algebras-of-corner-and-global-dimension-three.md) (constructing agent fac, no independent audit or owner check) · [Three simples and directed minima](notes/2026-12-05-010306-three-simple-and-minimal-directed-level-three-algebras.md)

Dependencies: 1, 4 and self-orthogonal-pathologies:32.

### 17. Strict generator-dimension separation at unbounded levels

Status: proved/agent

Statement: For every r≥1 over every field there is an algebra R with c.gldim R=r+1 and gen.dim R=gl.dim R=r+2. For any finite generator G with d=gl.dim End(G)≥2 finite, Hom(G,X) has projective dimension ≤d−2 throughout the additive summand- and kernel-closure of the projectives.

Evidence: [Proof and sources](notes/2026-12-05-010713-strict-generator-gaps-at-unbounded-corner-dimension.md) · [Exact lower bound](notes/2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md)

Dependencies: 1, 6.

### 18. Parameter classes in syzygies of corners

Status: proved/agent

Statement: For nonsemisimple self-injective C, c.gldim C≥Odim C+2 for ordinary polynomial-lattice Oppermann dimension. For a nonzero finite-dimensional algebra D the trivial extension by its dual has corner dimension between Odim D+2 and Loewy(D)+1. Tang’s Frobenius A_L and the symmetric trivial extension of B_L both have value L+1.

Evidence: [Proof and sources](notes/2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md)

Dependencies: 1 and auslander-questions:66–67.

### 19. Four-level posets with a middle antichain of size at most four

Status: proved/agent

Statement: Let P consist of two antichains A,U between its extrema, with interior comparisons only from A to U. If min(|A|,|U|)≤4, then c.gldim kP≥3 exactly when four points on each side induce the standard example (aᵢ<uⱼ iff i≠j). The value is then three over every field.

Evidence: [Proof and sources](notes/2026-12-05-012155-four-coatoms-and-the-standard-example.md)

Dependencies: 6 and 12.

### 20. Total-degree truncations and commutative local algebras on two generators

Status: proved/agent

Statement: For R=k[x,y]/(x,y)ˡ the values are zero for l=1, two for l=2,3 and three for l≥4 over any field. In e≥2 variables total-degree truncations with l≥4 have infinite second-syzygy type; the endomorphism algebra of the sum of the l truncations has global dimension min(l,e+1) for l≥2. A split commutative local algebra of embedding dimension two with radical cube zero has value three exactly when its radical square is one-dimensional with nonsingular multiplication form.

Evidence: [Proof and sources](notes/2026-12-05-013109-corner-dimensions-of-truncated-polynomial-planes.md)

Dependencies: 1, 13 and self-orthogonal-pathologies:32.

### 21. Second syzygies and corner dimension of total-degree cubic truncations

Status: proved/agent

Statement: For R=k[x₁,…,xₑ]/(x₁,…,xₑ)³ over any field, finite second-syzygy type holds exactly for e≤3. For e≥4 the corner global dimension is three. For e=3 both the generator dimension and the corner global dimension are three over every field, despite finite second-syzygy type.

Evidence: [Second syzygies](notes/2026-12-05-013556-second-syzygies-in-total-degree-cubic-truncations.md) · [Six-dimensional algebra](notes/2026-12-31-191444-a-six-dimensional-algebra-for-the-cubic-truncation.md) · [Length-four test](notes/2026-12-31-191444-the-length-four-test-for-the-cubic-truncation.md) · [Perfect-field case split](notes/2026-12-31-192428-the-three-variable-cubic-truncation-has-corner-dimension-three.md) · [Uniform obstruction over every field](notes/2026-12-31-192943-the-cubic-corner-obstruction-over-every-field.md)

Dependencies: 1, 5, 20 and 22.

### 22. A criterion by torsionless modules with specified duals

Status: proved/agent

Statement: c.gldim R≤2 iff there is a finite list of finite right modules X with point-separating left submodules F⊆Hom_R(X,R), including the regular pair, whose sums and summands with maps preserving the specified duals under pullback admit categorical kernels. The minimum number of indecomposable pair types is n₂(R). There is a finite test per list and a positive semidecision over finite fields and ℚ.

Evidence: [Reduction of projectives and the finite test](notes/2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md)

Dependencies: none.

### 23. A sharp bound from the ambient simple count

Status: proved/agent

Statement: For R=eBe with gl.dim B≤2 and t=n(B)−n(R), both big finitistic dimensions of R are at most t+2, attained in finite global dimension for each t≥0. The number of types in add(Be) is unbounded at n(B)=3, n(R)=2 over each field.

Evidence: [Bound and examples](notes/2026-12-31-190321-sharp-big-finitistic-bound-and-heredity-chain-for-monomial-hosts.md)

Dependencies: 14 for sharpness.

### 24. Quasi-hereditary hosts for monomial algebras

Status: proved/agent

Statement: For finite-dimensional split monomial R, c.gldim_qh R = c.gldim R ≤ 2. If R is acyclic the minimum over acyclic hosts also agrees. The append and delete host has a heredity chain obtained by removing words in decreasing length and is acyclic for acyclic R.

Evidence: [Heredity chain](notes/2026-12-31-190321-sharp-big-finitistic-bound-and-heredity-chain-for-monomial-hosts.md#the-monomial-host-has-a-heredity-chain-cgd-005)

Dependencies: self-orthogonal-pathologies:27.

### 25. Finite second-syzygy type does not suffice

Status: proved/agent

Statement: Over each algebraically closed field of characteristic zero a 34-dimensional split basic algebra of radical cube zero has finite second-syzygy type on both sides and corner global dimension three. In particular uniform nonnegative integral factorization rank for the higher extension matrices in degrees at least three does not imply corner global dimension at most two.

Evidence: [Algebra and finite type](notes/2026-12-31-191444-eight-source-modules-with-finite-second-syzygy-type.md) · [Host restrictions](notes/2026-12-31-191444-a-six-dimensional-algebra-for-the-cubic-truncation.md) · [Length-four test](notes/2026-12-31-191444-the-length-four-test-for-the-cubic-truncation.md) · [Obstruction from the source maps](notes/2026-12-31-191444-finite-second-syzygy-type-does-not-suffice-for-a-level-two-corner.md)

Dependencies: 10, 21 and 22.

### 26. Resolving subcategories at level two

Status: proved/agent

Statement: For every finite-dimensional R of c.gldim≤2 over any field, every summand-closed resolving C in mod R has exact K₀ free of rank n(R). With enough relative injectives it is functorially finite, has exactly n(R) indecomposable relative injectives, and its second relative cosyzygies have finite type. The implication from enough injectives to contravariant finiteness holds over any Artin algebra if the m-th syzygies of C have finite type for some m.

Evidence: [Group computation and approximation](notes/2026-12-31-194250-resolving-subcategories-of-level-two-corners.md)

Dependencies: 1, resolving-pic:22, self-orthogonal-pathologies:28.

### 27. Two-sided finite syzygy type in exact categories

Status: proved/agent

Statement: In a Hom-finite Krull–Schmidt exact category over a field with enough projectives and injectives, the dimensions of Ext in degree h+1 have uniformly bounded rational matrix rank iff there are finitely many nonprojective indecomposable summand types in h-th syzygies, equivalently finitely many noninjective types in h-th cosyzygies, for every fixed h≥0.

Evidence: [Relative extension ranks](notes/2026-12-31-194250-resolving-subcategories-of-level-two-corners.md#relative-cosyzygies)

Dependencies: 10.

### 28. Thick subcategories, indecomposables and Hom-finiteness of singularities

Status: proved/agent

Statement: If R=eBe with gl.dim B≤2 and d=n(B)−n(R), D_sg(R) has at most 2ᵈ thick subcategories and d indecomposable isoclasses including shifts, both sharply. For the lifted syzygy graph on infinite-pd restricted projectives, Hom-finiteness is equivalent to having only one outgoing edge at each cycle vertex, counted with multiplicity. In general the category is a Verdier quotient of Dᵇ(mod B) by the thick closure of eB and the simples killed at e, and need not be a Verdier quotient of Dᵇ(mod B/BeB).

Evidence: [Singular quotients and bounds](notes/2026-12-31-194848-what-the-singularity-category-detects-at-corner-dimension-two.md)

Dependencies: 1, self-orthogonal-pathologies:48.

### 29. Unbounded corner dimension with only projective Gorenstein-projectives

Status: proved/agent

Statement: For every finite-dimensional A the triangular algebra with diagonal A,k and upper-right bimodule A/rad A has only projective finite Gorenstein-projectives and singularity category equivalent to D_sg(A). For A exterior on m≥2 generators its corner dimension is m+1, forced by singular dimension m−1. Conversely even a fixed nonzero singularity category can occur both at levels two and three.

Evidence: [Singular obstruction](notes/2026-12-31-194848-what-the-singularity-category-detects-at-corner-dimension-two.md#a-singularity-obstruction-even-when-all-gorenstein-projectives-are-projective)

Dependencies: 1, 2, 16.

### 30. Six simples with unbounded self-orthogonal excess at corner level three

Status: proved/agent

Statement: Over every field and for each r≥7 there is an algebra A
with six simple types, gl.dim A=4 and c.gldim A=3 carrying r mutually
self-orthogonal pairwise nonisomorphic bricks. The host of global
dimension three has r+6 simple types and carries r mutually
self-orthogonal bricks with a common dimension vector.

Evidence: [The third syzygies of the weighted-trace construction](notes/2026-12-31-202501-the-six-simple-boundedness-examples-are-level-three-corners.md) (constructing subagent fac, no independent audit or owner check).

Dependencies: self-orthogonal-pathologies:1, 28, 55, 57.

### 31. Many loops in a brick-finite corner force exponential Loewy length upstairs

Status: proved/agent

Statement: Over an algebraically closed field, let A be a loopless
finite-dimensional brick-finite algebra. If any idempotent corner has
d≥3 loops at one vertex, then the Loewy length of A is at least 2^(d−2).
For d≥4 the lower bound improves to 2^(d−1) and some omitted primitive
vertex of the basic algebra has noncommutative local corner.
This applies in particular when A is brick-finite of finite global
dimension.

Evidence: [Proof and the module through the omitted vertices](notes/2026-12-31-205000-exponential-cost-of-many-loops-in-brick-finite-corners.md) and [three repeated vertices](notes/2026-12-31-215636-three-repeated-vertices-in-a-brick-finite-corner.md) (constructing subagent fac, no independent audit or owner check).

Dependencies: none.

### 32. Derived embeddings of five weighted-trace generators

Status: proved/agent

Statement: For the six-simple weighted-trace construction with r≥4
and any field supporting the chosen scalars there is a directed derived
partner. The full corner Λ on the specified five projectives has
d.gldim Λ=2 and c.gldim Λ=3. Thus no embedding into global dimension
two takes all five to projectives up to a common shift, whereas a
two-term replacement allows a full perfect embedding on the five.
The original host excludes a completion even fixing only three images.
No bounded complex completes the fixed five in any convex enlargement
of that host of global dimension at most two.
For r≥7 any level-two host retaining the auxiliary category Γ on
projectives requires a projective representative of the missing A_s
extending past degree one. The general six-generator case stays open.

Evidence: [Directed partner and obstruction](notes/2026-12-31-210050-a-directed-derived-partner-still-has-a-level-three-corner.md) and
[two-term replacement](notes/2026-12-31-210228-a-global-dimension-two-embedding-for-five-of-the-six-generators.md), [Euler obstruction](notes/2026-12-31-211054-obstructions-to-extending-the-five-object-embedding.md) and [arbitrary host obstruction](notes/2026-12-31-212654-no-projective-completion-of-the-auxiliary-corner.md), [convex enlargements](notes/2026-12-31-214002-no-completion-in-a-convex-enlargement-of-the-five-generator-host.md) (constructing subagent fac,
no independent audit or owner check).

Dependencies: 1, self-orthogonal-pathologies:1, 32, 55.

### 33. The right Euler line of a family one short of full rank

Status: proved/agent

Statement: For a basic self-orthogonal N of pd≤2 with n(Γ)−1 summands
over Γ, suppose its derived right orthogonal contains two objects
unrelated by shift with division endomorphism rings and no negative
self-Hom. Then χ(Nᵢ,z)=0 cuts out a line generated by a nonnegative z
in composition coordinates. For projectives P→Q surjective under
Hom(−,N) one has z(P)≤z(Q) by evaluation of hom(P,−) and hom(Q,−).
For injectives J→I surjective under Hom(D Ext²(N,Γ),−) one has
z(I)≤z(J) using hom(−,I), hom(−,J). Both restrictions apply to the
lift of any excess family in 15 with d=4.

Evidence: [Sign, map tests and application](notes/2027-01-01-012022-sign-and-map-tests-for-the-lifted-family.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 15, self-orthogonal-pathologies:60.

### 34. Sharp self-orthogonal summand bounds from cyclic covers

Status: proved/agent

Statement: For a split basic ℤ-graded R with homogeneous vertex
idempotents and radical and det C(t)≠0, graded lifts of the summands
of a finite basic self-orthogonal M have dimension vectors independent
over ℚ(t) if R has corner global dimension at most two, if infinitely
many cyclic covers have corner global dimension at most two or if
the relative kernel test in the note holds on either side. The latter includes generator dimension at most two. With a
nonnegative grading and degree zero the vertex ring, distinct translates
are primitively independent in the cover and generator-dimension cases.
The Laurent independence and hence the sharp count apply to all
split radical-cube-zero algebras of corner dimension at most two.
For a summand-closed resolving category with gradable m-th syzygies
of finite type, specializing its graded rational exact Grothendieck
group at t=1 recovers its ordinary rational exact Grothendieck group.

Evidence: [Grading only the corner](notes/2027-01-01-081526-sharp-boundedness-for-graded-corners-without-grading-the-host.md) ·
[Cyclic covers and the relative kernel test](notes/2027-01-01-013327-cyclic-covers-and-a-relative-kernel-test.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: self-orthogonal-pathologies:28 and the grading and integral
independence results linked in the proof.

### 35. Two separate minus-one eigenspaces from excess summands

Status: proved/agent

Statement: Suppose c.gldim R≤2 and a basic self-orthogonal M has
n(R)+h summands with h>0. On the rational split space of nonprojective
second syzygy types let S be syzygy omitting projectives. Then −1 has
geometric multiplicity ≥h both on the types in syzygies of M of
orders ≥2 and on the quotient by the types with Ext^{>0}(−,M)=0.
The dual holds on cosyzygies. On each side at least two different
strongly connected components must carry −1. Some pair of components
carrying −1 on opposite sides must have Ext¹ vanishing from the first
successor closure to the second.

Evidence: [Separate eigenspaces and the joint test](notes/2027-01-01-014459-separating-the-minus-one-eigenspaces-of-syzygy.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 15, 26.

### 36. Source extensions and arbitrary socle arrows

Status: proved/agent

Statement: The minimum number of simples in a level-two host after
attaching m independent k-sources to R is m plus the minimum for hosts
of R over which all given source modules lift with pd≤1, allowing ∞.
Semisimple attachments always preserve level at most two. For split
basic R adding arrows killed by the radical on both sides also preserves
it, with at most 2n(R) plus the nonnegative integral factorization rank
of the new arrow-count matrix in additional simple types.

Evidence: [Lifting source modules and adding socle arrows](notes/2027-01-01-015820-lifting-source-modules-and-adding-socle-arrows-at-level-two.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 22.

### 37. Splitting a node at level two

Status: proved/agent

Statement: For split basic R, splitting a node preserves corner global
dimension at most two in both directions. In that range the minimum
host size changes by at most one, with both signs realized. The sharp
self-orthogonal summand bound holds for level-two corners in which
every oriented cycle meets a node.

Evidence: [Splitting, identifying and branch choices](notes/2027-01-01-015930-splitting-and-identifying-nodes-in-level-two-corners.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 22 and the node and Cartan tests linked in the proof.

### 38. Invariance at all levels under stable equivalence of Morita type

Status: proved/agent

Statement: For finite-dimensional algebras over any field with no
semisimple direct factors, a stable equivalence of Morita type
preserves corner global dimension and, for every d≥1, the minimum
extra simple count of hosts of global dimension at most d. Hosts
from corresponding specified-dual lists are themselves stably
equivalent of Morita type.

Evidence: [Transferring an arbitrary host](notes/2027-01-01-021117-stable-equivalence-of-morita-type-preserves-corner-global-dimension.md)
· [The specified-dual transfer](notes/2027-01-01-020803-stable-equivalences-of-morita-type-preserve-level-two.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: Hu–Xi on biadjoint functors as located in the notes,
and 22 for the specified-dual version.

### 39. Unbounded jumps under scalar extension or requiring a split host

Status: proved/agent

Statement: For every m≥4 a split basic directed algebra with m simples
has corner global dimension two, rising to m−1 both on extending
scalars by a finite purely inseparable extension and on restricting
hosts to split basic ones over the original field. The latter change
from two to three occurs over every field with a proper finite
extension. For any D, constant diagrams over the m-vertex algebra
with k on the diagonal and D strictly above preserve Ext through
degree m−2 and inject in degree m−1.

Evidence: [The directed algebra and the extension calculation](notes/2027-01-01-021403-unbounded-changes-under-scalar-extension-and-split-hosts.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 18 and 22.

### 40. Exponential cost in the second syzygy count for monomial algebras

Status: proved/agent

Statement: For a split basic monomial algebra R with s nonprojective
indecomposable summand types of second syzygies of finite right modules,
the minimum level-two excess n₂(R)−n(R) is at most 2ˢ−1. The same
bound holds with the count taken on the left. For h≥1 and r≥4 there
are directed monomial examples over any field with s=hr+1 and
excess at least ⌈(r/3)ʰ⌉ while the mixed higher-extension ranks are
at most s. Thus worst-case growth is exponential.

Evidence: [Chains of continuation sets](notes/2027-01-01-021929-monomial-host-size-from-second-syzygy-types.md)
· [Many projectives with the same restriction](notes/2027-01-01-022131-exponential-cost-of-monomial-hosts.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: the monomial constructions linked in the proof.

### 41. Arbitrarily fast growth under tensor powers at level two

Status: proved/agent

Statement: For every power of two m≥4 there is a split basic directed
algebra R on m vertices with c.gldim R=2, gl.dim R=m−1,
c.gldim(R⊗R)≥m−1 and lim c.gldim(R^⊗s)/s=m−1. Thus corner dimensions
of products cannot be bounded in terms of those of the factors even
when both factors are split. Subadditivity holds if one minimizing
host has separable semisimple quotient, in particular over perfect fields.

Evidence: [Parameter products on the grid](notes/2027-01-01-022300-arbitrarily-fast-growth-of-tensor-powers-at-corner-dimension-two.md)
(Codex /root, no independent audit or owner check).

Dependencies: 39 and the parameter argument of 18.

### 42. Unbounded level-two host size at five simples and two syzygy types

Status: proved/agent

Statement: Over every field and for every N≥1 there is a directed
algebra R with gl.dim R=3, c.gldim R=2, five simple types and just
two nonprojective indecomposable summand types of second syzygies,
yet ⌈√(2N)⌉≤n₂(R)−5≤2N. All mixed higher-extension matrices with
degrees indexed by columns have nonnegative integral rank at most
two. Over infinite fields R can be taken split basic.

Evidence: [Five simples and two second syzygy types](notes/2027-01-01-023522-five-simples-and-two-syzygy-types-with-unbounded-minimum-host-size.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 22.

### 43. Full corner dimension for large grids and type A higher Auslander algebras

Status: proved/agent

Statement: Over every field take d≥3 and m=8d(d−1)(2^(d−2)−1)+4.
A product of d chains each of at least m elements has global and
corner global dimensions d. So does the type A higher Auslander
algebra A_{n,d} indexed by d-element subsets for n≥dm. More generally
an order-convex subposet with r integral degree-one classes of nonzero
cup product over the field forces corner dimension at least r, with
an increase of one or two under the simple-grade conditions of the proof.

Evidence: [Tori in convex parts of grids](notes/2027-01-01-023951-full-corner-dimension-of-large-grids-and-type-a-higher-auslander-algebras.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: the parameter test of 18 and Dyckerhoff–Jasso–Lekili
as located in the proof.

### 44. Exact corner and generator dimensions on symmetric and exterior chains

Status: proved/agent

Statement: On a chain of m≥2 vertices with n≥2 arrows per step
and symmetric relations, the common value of corner and generator
dimensions is min(m−1,n−1) for m≤2n−2 and n for m≥2n−1. On the
Koszul dual with exterior relations it is min(m−1,n+1). In
particular Beilinson algebras and their duals have the projective
space dimension. The difference can reach two elsewhere.

Evidence: [Symmetric and exterior chains](notes/2027-01-01-024420-exact-corner-dimensions-of-the-symmetric-and-exterior-koszul-chains.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: parameter bounds from 18 and the calculations in the note.

### 45. Truncated polynomial algebras and modular group algebras

Status: proved/agent

Statement: Over any field for the tensor product R of r≥2 truncated
polynomial algebras in one variable with exponents ≥2, if a+1 of the
exponents are at least 2(a+1), then Odim R≥r−1+a and c.gldim R≥r+1+a.
Both lower bounds pass from abelian p-subgroup algebras to finite
group algebras in characteristic p. If all exponents are ≥2r, then
Odim R=2r−2 and the corner, generator and representation dimensions
are 2r. For elementary abelian groups of rank two the common value
of those three dimensions is three at p=2,3 and four at p≥5.
For any finite group with elementary abelian p-subgroup of rank
r≥2 and odd p, in characteristic p the corner dimension is at
least 2r−max(1,⌈2r/p⌉−1). Elementary abelian 3-groups of ranks
3,4,6 have all three dimensions 5,6,9 respectively. The weighted
bound in the proof also covers unequal exponents.

Evidence: [Shared variable construction](notes/2027-01-01-025127-elementary-abelian-groups-in-large-characteristic-attain-the-tensor-product-bound.md)
· [Mixed parameters](notes/2027-01-01-025959-changing-several-variables-in-elementary-abelian-group-algebras.md)
(constructing subagent corners, no independent audit or owner check)
· [Arbitrary fields and stronger unequal-exponent bounds](notes/2027-01-01-025844-truncated-polynomial-algebras-attaining-the-tensor-bound-over-every-field.md)
· [Weighted exponents](notes/2027-01-01-030800-separate-powers-in-two-variables-and-a-weighted-bound.md).

Dependencies: the two-variable matrices of hexagon:2612.00178v1
with locators and attribution in the proofs, 18, auslander-questions:98,
and 2 and 8 for the other rank-two cases.

### 46. Stable dimension and Oppermann parameters from products of chains

Status: proved/agent

Statement: For a product of r≥2 chains of sizes mᵢ−1≥1 write B
for its incidence algebra. For R the commutative truncated polynomial
algebra with exponents mᵢ or any character twist in the proof, both
Odim R and the Rouquier dimension of the stable category are at
least r−1+Odim B, over every field. Thus Odim B≤r−1. In two
variables with arbitrary relation yx=c xy for c≠0, stable dimension,
extension dimension and Odim equal one if 1/m₁+1/m₂>1/2 and two
otherwise. The corner, generator and representation dimensions
are all two higher.

Evidence: [The parameter transfer](notes/2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md)
· [Uniform ghosts and the two-variable formula](notes/2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md).

Dependencies: 1, 8, 18, auslander-questions:98, the periodic
extension comparison in 45, and the Bergh–Oppermann bound cited
in the proof.

### 47. Linear bounds for blocks with elementary abelian defect

Status: proved/agent

Statement: Let B be a block of kG in characteristic p with defect
group P of p-rank r≥2. The corner dimension is at least r+1 if
p=2, at least 2r for odd p≥2r, and at least 2r−max(1,⌈2r/p⌉−1)
otherwise. For elementary abelian P the representation dimension
is at most min(1+(p−1)r(r+1)/2, r+b) ≤ ⌊(4−4/p)r⌋, where
b=max{2s+t | s,t nonnegative integers, t≤r, ps+t≤(p−1)r}.
For GL₂, SL₂, PGL₂ and PSL₂ over
the field of pʳ elements, in defining characteristic the corner,
generator and representation dimensions of the group algebra and
each full-defect block all equal r+1 for p=2 and 2r for p≥2r.
For the subgroup flag generator of kP with P elementary abelian,
the image of the endomorphism ring on the top has global dimension
at most r, or at most r−1 within one Loewy length. Its image D
on the socle bounds the full global dimension by 1+gl.dim D.

Evidence: [The restriction bound](notes/2027-01-01-030809-a-quadratic-rank-bound-for-group-algebras-with-elementary-abelian-sylow-subgroup.md)
· [Blocks and groups with trivial Sylow intersections](notes/2027-01-01-031033-block-bounds-and-groups-with-trivial-intersections-of-sylow-subgroups.md)
· [Flag incidence algebras](notes/2027-01-01-041310-incidence-dimensions-for-the-subgroup-flag-generator.md)
· [Linear bound](notes/2027-01-01-042111-a-linear-rank-bound-for-blocks-of-elementary-abelian-defect.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 2, 45, and the Peacock and Bergh–Erdmann constructions
located in the first note.

### 48. Sharp Rouquier dimensions on large grids and character twists

Status: proved/agent

Statement: Over any field, for a product of r≥2 chains of sizes
mᵢ−1≥1 with ∑ᵢ 1/mᵢ≤1/2, the bounded derived category of the incidence algebra
has Rouquier dimension r−1. For the commutative truncated polynomial
algebra of exponents mᵢ and its character twists of 46, the stable,
extension and Oppermann dimensions are 2r−2 and the corner,
generator and representation dimensions are 2r. This includes
every common exponent m≥2r with all commutation scalars m-th
roots of unity.

Evidence: [Recovering grid families](notes/2027-01-01-032233-recovering-parameter-families-on-a-grid-from-graded-factorizations.md)
· [A finely graded factorization and trace](notes/2027-01-01-032341-maximum-rouquier-dimension-for-large-grids-and-quantum-complete-intersections.md)
· [Descent along powers](notes/2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md).

Dependencies: 45, 46 and the cited Bergh–Oppermann bound.

### 49. Fractional Serre bounds and exact stable dimensions for abelian p-groups

Status: proved/agent

Statement: Over every field, for the product of r chains of sizes
mᵢ−1, mᵢ≥2, the Rouquier dimension of the bounded derived
category is at most d=⌊∑ᵢ(1−2/mᵢ)⌋. Equality holds if ∑1/mᵢ≤1
or the mᵢ are totally ordered by divisibility. In particular
the r-fold tensor power of the path algebra on n vertices has
dimension ⌊r(n−1)/(n+1)⌋. For a quantum complete intersection
on r variables with these exponents and arbitrary nonzero parameters
the stable, extension and Oppermann dimensions are at most r−1+d
and the derived dimension is at most r+d. All four equalities
hold under either exponent hypothesis above if the parameters
come from a character twist times arbitrary roots of unity. Then
the corner dimension is at least r+1+d for r≥2. This includes
every nontrivial abelian p-group algebra in defining characteristic.
For arbitrary parameters the same corner lower bound holds
over perfect fields and with any additional square-zero
variables, also for products of cycles. Over imperfect fields
it suffices that each product qᵢⱼ^{mᵢmⱼ} qⱼₐ^{mⱼmₐ} qₐᵢ^{mₐmᵢ}
lie in the maximal perfect subfield, or that the proposed host
have separable semisimple quotient.

Evidence: [Moving point families and products](notes/2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md)
· [Curved diagonal and upper bound](notes/2027-01-01-042447-a-fractional-serre-bound-for-every-grid-including-the-fifth-cube-in-characteristic-two.md)
· [Ungraded modules and the trace comparison](notes/2027-01-01-043937-the-exact-stable-dimension-of-every-finite-abelian-p-group-algebra.md)
· [The finite interval of tests](notes/2027-01-01-044714-a-finite-range-of-tests-gives-the-extension-dimension-for-abelian-defect.md)
· [Derived dimension](notes/2027-01-01-045942-the-exact-bounded-derived-dimension-for-every-abelian-defect-group.md)
· [Arbitrary parameters](notes/2027-01-01-065316-lower-bounds-for-arbitrary-quantum-parameters-over-perfect-fields.md) and [perfect subfield](notes/2027-01-01-065522-specializing-commutation-products-inside-the-perfect-subfield.md) (subagent corners)
· [Specialization of a specified generator and Odim ≤ extension dimension](notes/2027-01-01-050252-uniform-derived-generators-survive-arbitrary-commutation-parameters.md).

Dependencies: 46, 48 and 56. Filtered duality and interval methods of
Cardoso and Hu–Schimpf as located in the second proof.

### 50. Simultaneous resolutions over ideal filtrations

Status: proved/agent

Statement: If I₁⋯Iₗ=0 for ideals of R with each R/Iᵢ of finite
representation type, both generator dimensions are at most l+1.
More generally the layer criterion (2) in the second note suffices.
For D⊗S with S of Loewy length l and separable semisimple quotient,
the left generator bound is l+1+max(dⱼ−j) for 0≤j<l, where dⱼ
is the supremum of proper resolution lengths over D with respect
to a fixed generator together with its first j syzygies. In particular
the bound is l+2 for left torsionless-finite D. For separate powers
m,2,…,2 in r variables, m≥2, the commutative case has all three
dimensions r+1, also an upper bound for arbitrary scalar commutations.

Evidence: [Dual layers](notes/2027-01-01-032228-a-generator-bound-from-ideals-with-layers-of-finite-submodule-type.md)
· [Simultaneous resolutions](notes/2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 2 for the complete intersection lower bound.

### 51. Two zero-dimensional components cannot generate the fifth cube semiorthogonally

Status: proved/agent

Statement: For B the incidence algebra of the five-dimensional Boolean
cube over any field, the symmetrized Euler form on real K₀ has signature
(20,2) with radical of dimension ten. The left Euler perpendicular of
every positive definite subspace retains both negative directions.
Over a perfect field Dᵇ(mod B) admits no semiorthogonal decomposition
into two components of Rouquier dimension zero.

Evidence: [Serre action and the signature calculation](notes/2027-01-01-033740-a-two-block-numerical-obstruction-for-the-fifth-power-of-a-two.md).

Dependencies: Hanihara’s classification as stated by Elagin–Lunts,
with scope and locator in the proof.

### 52. Products of two generic parameter classes vanish on the fifth cube

Status: proved/agent

Statement: For bounded projective complexes over the fifth Boolean
cube and any field, the maximal length of a nonzero generic product
of infinitesimal parameter classes is one. Over an algebraically
closed field a countable list generates its derived category in
two layers. More generally for diagrams over a k-linear hereditary
abelian category on a Dynkin quiver, the relative Yoneda functor
in the proof is full onto the cohomological functors of finite
support and has square-zero kernel given by Ext¹.

Evidence: [Relative Yoneda and the parameter bound](notes/2027-01-01-035723-a-hereditary-functor-category-and-the-parameter-bound-for-the-five-cube.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: the moving-point lower bound and the weighted
projective line results of Chen–Krause located in the proof.

### 53. Filtered duality for products of canonical algebras and line quivers

Status: proved/agent

Statement: For a product B of d split canonical algebras with
∑1/pᵢ≤m−2 for each factor with m arms, Dᵇ(mod(B⊗kQ)) has
Rouquier dimension d for Q of type A over every field and
also for Q of type D in characteristic different from two.
Several type A factors of sizes nⱼ cost at most ⌊∑(1−1/nⱼ)⌋
additional steps. For powers of type A see 49.

Evidence: [Mixed interval tests and Serre comparison](notes/2027-01-01-041823-filtered-duality-with-a-dynkin-coefficient-and-exact-dimensions-for-tensor-powers.md).

Dependencies: the cube mutation in 52 and the square mutation of
Elagin. The proof adapts Cardoso's filtered duality and binary
filtration, with links and locators for these and Hu–Schimpf.

### 54. Cyclic Nakayama tensors, abelian defect and type A Hecke algebras

Status: proved/agent

Statement: Set s=2r−1−⌈2∑ᵢ1/mᵢ⌉ for r≥1 exponents mᵢ≥2.
Over any field of characteristic p, every finite group block
with nontrivial abelian defect with these elementary divisors
has stable, extension and Oppermann dimensions s and derived
dimension s+1. The same holds for the
group algebra with such Sylow subgroup. For a tensor product
of r cyclic Nakayama algebras truncated at mᵢ the three dimensions
are at most s and the derived dimension at most s+1, with equality
if ∑1/mᵢ≤1 or for a divisibility chain.
For a type A Hecke block of positive weight w and quantum
characteristic e the Oppermann dimension is at least
2w−1−⌈2w/e⌉. For w! invertible these three dimensions equal this,
the bounded derived dimension is one higher,
and corner, generator and representation dimensions are at
most 2w with exact values 2w for e≥2w, w+1 for e=2 and
three for (e,w)=(3,2).

Evidence: [Stable and Oppermann transfers](notes/2027-01-01-044131-stable-and-oppermann-dimensions-for-abelian-defect-and-hecke-blocks.md)
· [Extension dimension](notes/2027-01-01-044714-a-finite-range-of-tests-gives-the-extension-dimension-for-abelian-defect.md)
· [Derived category](notes/2027-01-01-045942-the-exact-bounded-derived-dimension-for-every-abelian-defect-group.md)
· [Symmetric cubic generator](notes/2027-01-01-044302-a-symmetric-generator-for-two-cubic-variables-and-weight-two-hecke-blocks.md)
· [Cyclic Nakayama tensors](notes/2027-01-01-042729-finite-gradings-and-tensor-products-of-cyclic-nakayama-algebras.md)
· [Hecke blocks](notes/2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md)
· [Abelian defect splitting](notes/2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md)
(last four by constructing subagent corners, no independent
audit or owner check).

Dependencies: 47, 49, 56 and auslander-questions:63,98. The Hecke
reductions use Chuang–Rouquier, Bergh–Turner and Evseev as
located in the proof.

### 55. Bounds for abelian defect in finite groups

Status: proved/agent

Statement: A block with nontrivial abelian defect group of rank r
and elementary divisors mᵢ has representation dimension <4r
if its defect group is normal or if it is derived equivalent over
the given field to its Brauer correspondent in the normalizer.
The bound is 2r for GLₙ over a finite field in cross characteristic
over an algebraically closed field or a sufficiently large finite
splitting field, and for symmetric and alternating groups and their
central p′ covers at odd p over every field. In these latter classes
the corner, generator and representation dimensions equal 2r for
∑ᵢ1/mᵢ≤1/2, and r+1 if all but at most one divisor is two in
the characteristic-two general linear case. For these general
linear groups and the permutation groups and covers above,
defect C₃×C₃ in characteristic three gives the exact value
three, via a generator on two cubic variables invariant under
the swap and separate automorphisms. Over any field for the
principal block with nontrivial abelian Sylow subgroup P the
three dimensions are r+1 if P is a 2-group with at most one
elementary divisor above two, four for a 2-group of rank two
with both elementary divisors at least four, and three for
P=C₃×C₃. In the principal block case of any abelian Sylow
2-subgroup the upper bound is <4r. In characteristic two for
normal defect or the stated derived equivalence, principal
blocks with abelian Sylows, and full-defect blocks or group
algebras in the abelian trivial-intersection Sylow case, let
h count elementary divisors two and a≥1 the rest. If each
larger size occurs at most three times the bound is
2a+h+1_{h>0}, improved to 2a+h if four occurs or some
larger size occurs once. For a=2 all three values are h+4
when the sizes differ or both are four or h=0, and also in
the two Sylow cases over fields containing 𝔽₄.

Evidence: [Two larger divisors](notes/2027-01-01-065420-two-larger-elementary-divisors-in-characteristic-two.md) ·
[Principal blocks](notes/2027-01-01-045206-principal-blocks-in-characteristic-two-and-at-sylow-order-nine.md)
· [Symmetric cubic generator](notes/2027-01-01-044302-a-symmetric-generator-for-two-cubic-variables-and-weight-two-hecke-blocks.md)
· [Linear bound](notes/2027-01-01-043347-a-uniform-linear-bound-for-normal-abelian-defect.md)
· [General linear groups and central covers](notes/2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 47, 49, the flag argument, block transfer and
Chuang–Rouquier reductions located in the notes.

### 56. Derived dimension exceeds the dimension of a nonzero singularity category

Status: proved/agent

Statement: If a complex of cohomological width a generates all
perfects in Dᵇ(mod A) in n layers up to summands, it generates
the entire category in n layers. Put b=n(a+1)+1. For n≥2 all
b-th syzygies on either side are summands of extensions in n−1
layers from a fixed finite module on that side. For n=1 the
global dimension is at most b. In particular derived dimension
one forces syzygy-finiteness on both sides. For infinite global
dimension dim D_sg(A) ≤ dim Dᵇ(mod A)−1. For nonsemisimple
self-injective A the same upper bound holds for extension dimension.

Evidence: [Cutting both ends of a tower](notes/2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md).

Dependencies: none.

### 57. Reducing a generator bound by transposes

Status: proved/agent

Statement: For R self-injective with generator U, E=End_R(U)
of global dimension g≥3, the grade and cogenerator hypotheses
on V in the second note give repdim R≤max(g−1, gl.dim End_E(V)).
For r≥2 truncated polynomial factors of lengths mᵢ this gives
repdim R≤max(2r−1, repdim B), where B is the tensor product
of the preprojective algebras of types A_{mᵢ−1}. For m,n≥2 and h≥0 the corner, generator
and representation dimensions of Tₘ⊗Tₙ⊗T₂^{⊗h} are all
h+3 if 1/m+1/n>1/2 and h+4 otherwise over every field, with
Tᵢ=k[x]/xⁱ. Replacing the final h factors by S of Loewy
length l with separable semisimple quotient gives upper bounds
l+2 and l+3 respectively for generator dimension. The three-cosyzygy test in the fifth note gives a
sufficient condition for four for arbitrary m,n. For all m,n,h the same values hold
for cyclic Nakayama tensors and for quantum twists by
characters times roots of unity or over perfect fields.
The upper bounds hold with arbitrary quantum parameters,
also on products of cycles. Graded generators suffice.
For h≥1 additional square-zero variables in the commutative
case the bound is 2r+h if repdim B≤2r+1, in particular for
all mᵢ≤5.

Evidence: [Three factors](notes/2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md)
· [General reduction](notes/2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
· [One short factor suffices](notes/2027-01-01-052248-a-square-zero-variable-with-two-other-powers-one-at-most-five.md)
· [Two cubics](notes/2027-01-01-052723-two-cubic-variables-and-one-square-zero-variable.md)
· [Three cosyzygies](notes/2027-01-01-053310-three-cosyzygies-in-the-stable-auslander-tensor-product.md)
· [Adjoining square-zero variables](notes/2027-01-01-063628-adjoining-arbitrarily-many-square-zero-variables-at-cost-one.md)
· [Monomorphism chains](notes/2027-01-01-064216-monomorphism-chains-and-tensor-products-with-a-nilpotent-radical.md)
· [Any pair](notes/2027-01-01-064321-two-arbitrary-separate-powers-with-any-number-of-square-zero-variables.md)
· [Short chains](notes/2027-01-01-064549-shortening-the-monomorphism-chains-by-one-position.md)
· [Arbitrary scalar twists and cycles](notes/2027-01-01-065140-quantum-and-cyclic-versions-for-two-powers-and-square-zero-variables.md)
· [Five shifts](notes/2027-01-01-053723-five-shifts-over-a-radical-square-zero-two-cycle.md)
· [Quartic](notes/2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md)
· [Invariant generators](notes/2027-01-01-054213-four-shifts-and-an-invariant-generator.md)
· [Quintic](notes/2027-01-01-054330-a-square-zero-a-cubic-and-a-quintic-variable.md)
· [Graded generators](notes/2027-01-01-055032-graded-generators-for-three-powers-and-quantum-twists.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 49, 50 and the type A preprojective results located
in the notes.

### 58. Derived description of the quotient by a generator-cogenerator

Status: proved/agent

Statement: For a generator-cogenerator U over R with E=End_R(U)
of finite global dimension g, mod R modulo maps through add U
identifies with the full subcategory of Dᵇ(mod E) on L with
L in degrees ≥0 and RHom_E(L,E) in degrees ≥3. Its cohomology
lies in [0,g−3]. For the rectangle generator of two truncated
polynomial factors one gets the complexes in degrees 0,1 with
cohomology supported on the tensor of the stable Auslander
algebras. For Tᵢ=k[x]/(xⁱ), the resulting resolution method
gives rep.dim(T₃⊗T₃⊗S)≤5 whenever S is self-injective with
separable semisimple quotient and radical cube zero. At
S=T₂⊗T₂ the corner, generator and representation dimensions
all equal five.

Evidence: [Resolution criterion](notes/2027-01-01-060936-resolving-complexes-supported-on-the-stable-auslander-quotient.md) ·
[Auxiliary generator](notes/2027-01-01-061036-a-generator-for-the-tensor-product-of-two-radical-square-zero-two-cycles.md) ·
[Two cubic and two square-zero variables](notes/2027-01-01-061124-two-cubic-and-two-square-zero-variables.md) ·
[The generator quotient](notes/2027-01-01-055713-the-derived-category-description-of-a-generator-quotient.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: transpose constructions of 57 for the rectangle example.

### 59. Proper generators on squares and three-by-three grids

Status: proved/agent

Statement: For Hᵢ linearly oriented of type Aᵢ, if monomorphisms
of D-modules have finite type then H₂⊗H₂⊗D has a finite
generator giving proper resolutions of length at most one.
For nonsemisimple self-injective representation-finite A with
monomorphisms over its stable Auslander algebra of finite
type, H₃⊗H₃⊗A has corner and generator dimensions exactly
three, including A=k[z]/zⁱ for i=2,3,4. The generator W there
has add W closed under syzygies, and every diagram with
jointly injective outgoing arrows at all four interior
vertices has a proper add W resolution of length at most one.
This includes the intersection diagrams of pairs of flags.
A generator containing the epimorphism chains
W₃→W₃/W₁→W₃/W₂ in one direction gives proper resolutions
of length at most two for every diagram injective along
the other direction. Simultaneously including W is reduced
to a sufficient condition on diagrams with ten vertices.
For the square over D one may include initial rows given
by epimorphisms and arrows 0→T at the cost of allowing
proper length two.

Evidence: [Square and flags](notes/2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md) ·
[Grid dimensions](notes/2027-01-01-070552-exact-corner-and-generator-dimensions-for-a-three-by-three-grid-with-coefficients.md) ·
[One direction](notes/2027-01-01-073732-proper-resolutions-in-one-grid-direction-with-prescribed-epimorphism-chains.md) ·
[Initial rows](notes/2027-01-01-074352-adding-the-initial-row-to-a-proper-generator-of-squares.md) ·
[Ten-vertex sufficient condition](notes/2027-01-01-074554-a-ten-vertex-sufficient-condition-for-two-prescribed-classes-on-a-grid.md) ·
[No interior socle](notes/2027-01-01-071756-resolving-all-diagrams-with-no-socle-at-the-interior-of-the-grid.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: second-syzygy obstruction, grade and transpose
calculations as cited in the notes.

### 60. Mixed grades in the transpose construction

Status: proved/agent

Statement: For a finite generator U over R, suppose E=End_R(U)
is Auslander regular of global dimension g≥4. Take any set of
right simples containing all those of grade g and consisting
of simples of grade at least three. If the corresponding
idempotent quotient has a generator V giving proper resolutions
of length at most b, then gen.dim R≤max(g−1,b+2). One can
enlarge U by the object corresponding to Ω²_E V. The same
bound holds for representation dimension if R is self-injective.

Evidence: [Mixed grades](notes/2027-01-01-073302-enlarging-a-generator-by-transposes-of-modules-of-different-grades.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: grade and transpose arguments in the note.

### 61. Every level-two corner has generator dimension at most three

Status: proved/agent

Statement: Over any field, if R is a finite-dimensional algebra
of corner dimension at most two then both generator dimensions
are at most three. At corner dimension two one can use at most
n₂(R) indecomposable types, the minimum number of simple types
in a host of global dimension at most two. The bound three is
sharp. For a finite-dimensional monomial algebra R=kQ/I take the vertex projectives and for each
positive-length nonzero path v starting at i the right module
eᵢR/vR, in traversal order. Their sum G has dimₖ R pairwise
nonisomorphic simple-top summands, and gl.dim End_R(G)≤3.
The generator dimensions on both sides are at most three,
so on this entire class the gap from corner dimension is
at most one, sharply.

Evidence: [Minimal hosts](notes/2027-01-01-075756-every-level-two-corner-has-generator-dimension-at-most-three.md) ·
[Generators indexed by paths](notes/2027-01-01-075628-generator-dimension-at-most-three-for-every-monomial-algebra.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: minimal host and path arguments, with earlier strict
separations for sharpness.

### 62. The cost of prescribing an indecomposable

Status: proved/agent

Statement: Over a quantum complete intersection with at least
three variables, two exponents ≥3 or two variables with one
exponent ≥6, for each d there is one explicit indecomposable
M such that every finite G containing M satisfies gl.dim End G≥d.
This includes k[C₃×C₃] in characteristic three despite representation
dimension three. Conversely, if every finite list of A-modules
extends to a generator-cogenerator with endomorphism global
dimension ≤3, then rep.dim(A⊗k[x]/(x³))≤4.

Evidence: [An indecomposable and matrix pairs](notes/2027-01-01-090115-one-prescribed-indecomposable-can-force-arbitrarily-high-global-dimension.md) ·
[Tensor bound](notes/2027-01-01-084605-prescribing-summands-at-representation-dimension-three-and-adjoining-a-cubic-variable.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 49, the two-variable formula and transpose
arguments as detailed in the notes.

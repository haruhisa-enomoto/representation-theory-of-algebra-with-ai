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

### 8. The cubic complete intersection

Status: proved/agent

Statement: The corner, generator and representation dimensions of k[x,y]/(x³,y³) are three over every field.

Evidence: [Proof and sources](notes/2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md)

Dependencies: 2.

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

### 15. Sharp Boundedness for corners with at most two extra simples

Status: proved/agent

Statement: If R=eBe with gl.dim B≤2 and d=n(B)−n(R), a basic self-orthogonal R-module has at most n(R)+max(0,⌊(d−1)/2⌋) summands. In particular the sharp n(R) bound holds for d≤2.

Evidence: [Proof and sources](notes/2026-12-05-005133-self-orthogonal-bounds-with-few-extra-simples.md)

Dependencies: self-orthogonal-pathologies:60 and 28.

### 16. Three simples at level three and sharp directed minima

Status: proved/agent

Statement: Over every field a split algebra of dimension 20 with three simples has gl.dim=c.gldim=3. Among split directed algebras with these dimensions the minimum vector-space dimension is 12 and the minimum number of simples is four, attained simultaneously.

Evidence: [Proof and sources](notes/2026-12-05-010306-three-simple-and-minimal-directed-level-three-algebras.md)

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

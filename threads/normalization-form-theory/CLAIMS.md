# Durable claims: conceptual normalization and form theory

### 1. Representation-finite endpoint ideals form chains

Status: proved/literature

Statement: Let `A` be a basic finite-dimensional representation-finite
algebra over an algebraically closed field. Its two-sided ideal lattice is
finite and distributive. For primitive idempotents `e_i,e_j`, the subspaces
`e_iIe_j`, with `I` ranging over all two-sided ideals, form a chain.
Consequently endpoint-generated bimodules of two morphisms in the same hom
space are comparable.

Evidence:

- [Fresh audit, independent source audit](notes/2026-08-25-161210-fresh-audit-and-intrinsic-graded-forest.md), using Jans, Lemma 1.2, Corollary 1.3, Theorem 2.1, and Lemma 2.3.
- [Original exact-source note](notes/2026-08-25-092453-foundational-reduction.md), Proposition 1.

Dependencies: none

### 2. Finitely spaced module values are uniserial of dimension at most three

Status: proved/agent

Statement: Let `M` be a finitely spaced module over a finite Hom-finite
Krull–Schmidt `k`-category whose indecomposable endomorphism division algebras
are `k`. For every indecomposable object `X`, the `End(X)`-module `M(X)` is
uniserial and `dim_k M(X)≤3`.

Evidence:

- [Depth-three proof](notes/2026-08-25-110508-finitely-spaced-depth-bound.md), Proposition 25, including the explicit four-line cross-ratio family.
- [Fresh proof audit](notes/2026-08-25-161210-fresh-audit-and-intrinsic-graded-forest.md).

Dependencies: none

### 3. Finitely spaced modules have reduced rank-two action bases

Status: proved/literature

Statement: Over an algebraically closed field, every faithful finitely spaced
module `M` over a finite aggregate `𝒜` admits bases of the module values and
radical morphism spaces such that every basis morphism acts as a partial
injection with coefficients one and rank at most two. The basis may be chosen
reduced: the rank of a product expanded in the morphism basis is the sum of
the ranks of its nonzero basis terms.

Evidence:

- [Roiter–Sergeichuk audit](notes/2026-08-25-115440-roiter-sergeichuk-scalar-audit.md), Proposition 33 and exact arXiv source locators.
- [Fresh independent-source audit](notes/2026-08-25-161210-fresh-audit-and-intrinsic-graded-forest.md).

Dependencies: none

### 4. Endpoint chains close reduced action bases under composition

Status: proved/agent

Statement: Let `M` be a faithful finitely spaced module over a finite
aggregate `𝒞`, and assume endpoint-generated bimodules of nonzero morphisms
are linearly ordered in every hom space. Then the reduced action basis of
claim 3 is closed under composition and is a normed multiplicative basis of
`𝒞`. In particular this applies to a faithful source extension whose base is
a quotient of a representation-finite algebra.

Evidence:

- [Composition-closure proof](notes/2026-08-25-124228-distributive-action-closure.md), Proposition 49 and Corollary 50.
- [Fresh proof audit](notes/2026-08-25-161210-fresh-audit-and-intrinsic-graded-forest.md).

Dependencies: 1, 3

### 5. A minimal-socle lift is an exact binary functional problem

Status: proved/agent

Statement: Let `S=kω⊂rad²A` be a minimal ideal, `B=A/S`, and fix a normed
basis of `B`. The induced functional on the kernel of the binary
multiplication table admits a normed lift to `A` exactly when it vanishes on
differences of columns with the same nonzero output and takes all zero-product
columns into `{0,c₀}` for one `c₀∈k×`. Once collisions vanish, simultaneous
normalization of the nonzero zero-product coefficients is equivalent to
trivial multiplicative holonomy on the kernel of the integral weight map
recording all coefficient-one products of the quotient basis.

Evidence:

- [Binary functional criterion](notes/2026-08-25-130152-binary-defect-functional.md), Proposition 51.
- [Exact torus criterion](notes/2026-08-25-130415-zero-support-torus-criterion.md), Proposition 52.

Dependencies: none

### 6. The constrained Ext flag carries the minimal-relation class

Status: proved/agent

Statement: For a representation-finite minimal socle extension
`A→B=A/S` with relevant simples `s,t`, there is a class
`ξ∈Ext²_B(s,t)` such that
`K_ξ(X)=ker(Hom_B(t,X)→Ext²_B(s,X))` is finitely spaced and

`0→Ext¹_B(s,-)→Ext¹_A(s,-)→K_ξ→0`

is finitely constrained. Under the projective-cover syzygy quotient, this
flag is represented by the identity of `Ω_B(s)`; canonical dimension shift
sends its extension coordinate to `ξ`, which is the minimal-relation
functional of the socle extension.

Evidence:

- [Independent constrained-pair input](notes/2026-08-25-121240-minimal-ideal-ext-space-gate.md), Proposition 36.
- [Kernel and relation class](notes/2026-08-25-121903-relation-functional-kernel-functor.md), Propositions 39–41.
- [Extension coordinate](notes/2026-08-25-141549-ext-flag-coordinate-is-relation-class.md), Proposition 70.
- [Syzygy quotient](notes/2026-08-25-142435-syzygy-quotient-coordinate.md), Proposition 72.

Dependencies: 2

### 7. Every radical layer of a constrained flag has exact carrier tests

Status: proved/agent

Statement: Let `0→L→M→K→0` be a finitely constrained flag over a finite
Hom-finite Krull–Schmidt category, and put `L^r=(rad 𝒞)^rL`. Every quotient
pair `(M/L^r,L/L^r)` is finitely constrained, and each layer
`T_r=L^r/L^{r+1}` is radical-trivial. Graph lifts over an already admissible
quotient space have the exact affine automorphism action and Tits-slack
inequality. For an admissible line on `X`, radical stabilizer translations
surject onto `T_r(X)`; for a nonisomorphic target `Y`, the corresponding
correction quotient in `T_r(Y)` has dimension at most one.

Evidence:

- [Graph-fiber theorem](notes/2026-08-25-134032-constrained-graph-fibers.md), Propositions 61–63.
- [Tits-slack theorem](notes/2026-08-25-140249-constrained-tits-inequality.md), Propositions 66–67.
- [Relative radical tower](notes/2026-08-25-142736-relative-radical-layer-constraints.md), Propositions 73–75.
- [Off-diagonal line theorem](notes/2026-08-25-143617-off-diagonal-correction-lines.md), Proposition 76.

Dependencies: none

### 8. Separated correction bimodules are finite type with thin Dynkin grading

Status: proved/agent

Statement: At a radical-trivial layer of claim 7, take pairwise
nonisomorphic admissible marked sources and pairwise nonisomorphic targets,
with no target isomorphic to a source. The bimodule of correction matrices
modulo quotient-killing translations has a finite-type category of elements.
For its two-sided radical filtration `F`, every endpoint of
`F^n/F^{n+1}` has dimension at most one. The intrinsic bipartite graph whose
edges are its nonzero graded endpoints is a disjoint union of Dynkin diagrams
`A_m`, `D_m`, `E₆`, `E₇`, and `E₈`; hence every connected
one-dimensional graded support is a tree of valency at most three and has all
nonzero coefficients simultaneously normalizable to one.

Evidence:

- [Correction matrix realization](notes/2026-08-25-152947-separated-correction-matrix-problem.md), Proposition 84.
- [Thin graded theorem](notes/2026-08-25-154231-thin-graded-correction-bimodule.md), Propositions 86–87.
- [Intrinsic graded-forest theorem](notes/2026-08-25-161210-fresh-audit-and-intrinsic-graded-forest.md), Proposition 88.
- [Dynkin graded-correction theorem](notes/2026-08-25-162224-graded-correction-graphs-are-dynkin.md), Proposition 89, using the independently audited Bernstein–Gelfand–Ponomarev theorem.

Dependencies: 7

### 9. Signed rank-one gauges have only free cycles and one order-two residue

Status: proved/agent

Statement: For a connected signed graph `Γ`, the integral map
`(dx)_e=x_{h(e)}-σ_ex_{t(e)}` has cokernel `ℤ^m` when `Γ` is balanced and
`ℤ^{m-1}⊕ℤ/2` when it is unbalanced, where
`m=|E|-|V|+1`. Thus trees clear integrally, free cycle coordinates are
characteristic-independent, and after their exclusion the only torsion
possibility is an unbalanced unicycle, contracting to multiplication by two
at a negative loop.

Evidence:

- [Signed Smith-normal-form proof](notes/2026-08-25-134913-signed-translation-complex.md), Proposition 65 and Corollary 65.1.

Dependencies: none

### 10. A loop-square cubic correction has exactly two characteristic-two forms

Status: proved/agent

Statement: Suppose `ρ³≠0`, `ρ⁴=0`, and a competing return is
`w=Aρ²+Bρ³` with `A≠0`. Under changes
`ρ′=aρ+cρ²+dρ³` and rescaling of `w`, the return becomes `(ρ′)²` when
`char(k)≠2`. In characteristic two it has exactly the forms `(ρ′)²` and
`(ρ′)²+(ρ′)³`, distinguished by `B=0` or `B≠0`. The additive gauge is
multiplication by two. This is a conditional local theorem; recognition and
global compatibility of every exceptional return remain open.

Evidence:

- [Loop-square calculation](notes/2026-08-25-150955-loop-square-fold-calculus.md), Proposition 82.

Dependencies: 9

### 11. Higher corrections clear over indecomposable Dynkin carriers

Status: proved/agent

Statement: At a radical-trivial step `0→T→N→Q→0` of claim 7, let an
admissible separated quotient carrier have indecomposable residue
representation `R` in one of the Dynkin correction problems of claim 8. The
kernel `J` of its endomorphism-ring residue map is nilpotent and acts with
zero domain component and radical object component. The translation map
`J→Hom_k(V,T(X))` is surjective, so all graph lifts over that carrier are
isomorphic. Thus no higher correction class survives internally on one
indecomposable separated Dynkin block.

Evidence:

- [Dynkin-carrier translation theorem](notes/2026-08-25-162642-dynkin-carriers-clear-higher-corrections.md), Proposition 90, using the Schur property obtained from Bernstein–Gelfand–Ponomarev reflection functors.

Dependencies: 7, 8

### 12. Individual separated lifts are successive Dynkin gluings

Status: proved/agent

Statement: At one radical-trivial step, decompose an admissible separated
quotient carrier into pairwise nonisomorphic indecomposable Dynkin blocks
`Z_i`. Modulo nilpotent translations, all lifts over their additive closure
form `rep_kΔ`, where the residual quiver `Δ` has no self-arrows, every
off-diagonal arrow space has dimension at most one, and every connected
component is Dynkin. Iterating through the radical tower expresses every
individual separated lift as successive Dynkin gluings and leaves no
continuous objectwise parameter. This is an objectwise theorem; simultaneous
composition-compatible choices for a global algebra basis remain open.

Evidence:

- [Successive Dynkin-gluing theorem](notes/2026-08-25-163029-separated-lifts-are-successive-dynkin-gluings.md), Proposition 91 and its scope guard.

Dependencies: 7, 8, 11

### 13. Hammock action corrections form one normalized cocycle

Status: proved/agent

Statement: In the minimal-socle Ext flag of claim 6, fix a multiplicative
action basis of `K_ξ`. For every action-basis vector `f`, choose an extension
`g_f:E→X`. The unique factor maps

`h(a,f)p=ag_f-g_{K(a)f}`

satisfy

`h(ba,f)=b h(a,f)+h(b,K(a)f)`.

Changing `g_f` by `r_fp` changes `h` by the coboundary
`a r_f-r_{K(a)f}`. After pushout along the projective-cover extension, this
is exactly the correction cocycle of the finitely constrained Ext flag;
differences of two values with common nonzero output are the collision
labels, and values on zero action columns are the zero-product labels.
Thus all composition overlap belongs to one explicit normalized cocycle.

Evidence:

- [Action-cocycle formula and labelled frontier](notes/2026-08-25-164603-action-correction-cocycle-and-labelled-frontier.md), Proposition 92.
- [Syzygy-pushout calculation](notes/2026-08-25-141922-action-corrections-are-syzygy-pushouts.md), Proposition 71.

Dependencies: 4, 6

### 14. Vertex corners are truncated polynomial and square returns clear when `2` is invertible

Status: proved/agent

Statement: If `e` is primitive in a basic finite-dimensional
representation-finite algebra, then

`eAe≅k[ρ]/(ρᴺ)`

for some `N≥1`. Moreover, if an element in this corner has the form

`w=Aρ²+B₃ρ³+⋯+B_{N-1}ρᴺ⁻¹`,  `A≠0`,

then, when `char(k)≠2`, a change
`ρ′=aρ+c₂ρ²+⋯` and a rescaling of `w` give `w′=(ρ′)²`. In characteristic
two every square has only even powers of `ρ`, so the remaining possible
local square-return obstruction is its odd-power part.

Evidence:

- [Vertex-corner and arbitrary-depth square-root theorem](notes/2026-08-25-165235-vertex-corners-and-arbitrary-depth-square-roots.md), Propositions 93–94.

Dependencies: none

### 15. Matrix-finite bimodules admit a terminating global simple-layer reduction

Status: proved/literature

Statement: Let `B` be a matrix-finite bimodule over a finite aggregate. There
is a finite reduction sequence, preserving the complete inverse-image matrix
problem at every step, which removes one simple bimodule subquotient at a
time and terminates in an aggregate isomorphic to `mat B`. For a simple layer
supported at indecomposables `(a,b)`, the linear form

`L(γ)=γf_a-f_bγ`

has exactly three effects: if `L≠0`, the layer is eliminated and the relevant
morphism space becomes `ker L`; if `L=0` and `a≄b`, one rank-one glued
indecomposable is added; if `L=0` and `a=b`, an affine family indexed by
`k` occurs. Hence the third case is impossible for a matrix-finite bimodule.

Evidence:

- [Independent source audit and campaign interpretation](notes/2026-08-25-170139-bruestle-global-bimodule-reduction.md), Proposition 95.
- Thomas Brüstle, *Matrix-finite bimodules: an algorithm*, C. R. Acad. Sci. Paris, Série I 319 (1994), 1141–1145, especially published pages 1143–1145.

Dependencies: none

### 16. Collision labels form a nilpotent extension of the zero boundary

Status: proved/agent

Statement: For the formal action-column map of a multiplicative module basis,
the kernel `R` has a canonical post-action submodule `Z` spanned by
zero-product columns. The quotient `R/Z` is the direct sum of the collision
fibres. Post-whiskering sends a collision fibre either to another collision
fibre or into `Z`, while radical post-whiskering strictly increases the
radical depth of its common output; hence the radical acts nilpotently on
`R/Z` and no target-only collision chain closes. The action correction
cocycle defines a post-action map on `R`, and on a relation all
output-variable terms in a gauge change cancel. Therefore any persistent
closed correction obstruction must close through an identification of input
gauge variables.

Evidence:

- [Triangular collision filtration and cocycle compatibility](notes/2026-08-25-173250-collision-filtration-is-triangular.md), Propositions 96–97.

Dependencies: 4, 13

### 17. The binary relation kernel is a two-sided triangular extension

Status: proved/agent

Statement: For a normed basis of the quotient algebra, let `R₂` be the
kernel of its formal binary multiplication map and `Z₂` the span of its
zero-product columns. Then `Z₂` is a two-sided subbimodule, `R₂/Z₂` is the
direct sum of collision fibres, and radical multiplication on either side
strictly increases the radical depth of a nonzero common output. Hence the
collision quotient is two-sided nilpotent and has no radical return. For a
minimal socle extension, the binary defect functional annihilates
`(rad B)R₂+R₂(rad B)` and therefore factors through the semisimple bimodule
top of `R₂`.

Evidence:

- [Binary relation bimodule and top-support theorem](notes/2026-08-25-174456-binary-relation-bimodule.md), Propositions 98–99.

Dependencies: 4, 5, 16

### 18. The primitive binary core is the minimal-relation bimodule

Status: proved/agent

Statement: Let `B₀=B/rad B`, `J=rad B`, and present
`B=T_{B₀}(J/J²)/I`. The relative normalized bar complex has
`d₂:J⊗_{B₀}J→J` given by multiplication and
`d₃(a⊗b⊗c)=ab⊗c-a⊗bc`. There is a natural bimodule isomorphism

`ker d₂/im d₃ ≅ I/(Q⁺I+IQ⁺)`.

For a minimal socle extension, the binary defect functional vanishes on
`im d₃` and, under this isomorphism, is exactly the minimal-relation
functional. Hence outer whiskers and changes of binary cut carry no separate
primitive coordinate.

Evidence:

- [Relative bar/minimal-relation theorem](notes/2026-08-25-174932-binary-core-is-relative-bar-homology.md), Propositions 100–101.

Dependencies: 4, 5, 17

### 19. Every recognized higher bicycle is representation-infinite

Status: proved/agent

Statement: Let `q≥3`. For the explicit order-`q` bicycle corner with loop
`ρ:z→z`, complementary cycle paths `γ:z→x` and `ν:x→z`, and relations
`γν=ρ^q`, `νγ=cνργ`, `νρ²=0`, and `ρ²γ=0`, quotienting by
`(ρ³,νργ)` gives one fixed two-object monomial category `E`. A seven-vertex
convex subtree of the universal cover of `E` has a representation variety of
dimension at least `21` at dimension vector `(3,2,2,1,1,1,1)`, while every
base-change orbit has dimension at most `20`; hence `E` is
representation-infinite. Therefore a representation-finite algebra permits
only order two among recognized bicycle supports.

Evidence:

- [Uniform residue and convex-witness proof](notes/2026-08-25-175740-higher-bicycles-have-a-fixed-infinite-residue.md), Propositions 102–104 and Theorem 105.

Dependencies: none

### 20. Essential contours are exactly nonzero path-fibre homology

Status: proved/agent

Statement: For a normed base category `Σ` with quiver presentation
`kQ→kΣ`, the minimal-relation bimodule decomposes by path-evaluation fibres.
Its zero-fibre summand is spanned by minimal zero paths. For every nonzero
morphism `s`, form the graph `G_s` of paths evaluating to `s`, with edges
given by replacement of equal nonzero subpaths inside a nontrivial context.
Then the `s`-summand is canonically `H̃₀(G_s;k)`; essential contours are
exactly differences between its connected components. Consequently a
minimal-socle relation functional yields a path-based semi-normed lift
exactly when it vanishes on the direct sum of these nonzero-fibre summands.

Evidence:

- [Path-fibre decomposition and semi-normalization criterion](notes/2026-08-25-180525-contours-are-path-fibre-homology.md), Propositions 106–108.

Dependencies: 18

### 21. Every morphism ray is controlled by one endpoint port

Status: proved/agent

Statement: For a nonzero morphism `μ:x→y` in a basic
representation-finite algebra, put `M=A(y,y)μA(x,x)`. The effective
commutative endpoint algebra acting cyclically on `M` is a truncated
polynomial ring `k[τ]/(τ^ℓ)`. At least one endpoint radical generator has a
nonzero linear term in `τ`; hence `M=A(y,y)μ` or `M=μA(x,x)` (possibly
both). Every other generator of `M` is obtained from `μ` by a unit at one
such controlling endpoint. Thus changes of ray representatives are
one-endpoint port changes, and the two ports coincide for a loop.

Evidence:

- [Effective endpoint algebra and one-port theorem](notes/2026-08-25-181107-one-endpoint-controls-each-morphism-ray.md), Propositions 109–111.

Dependencies: 1, 14

### 22. Endpoint-port flow makes every first conflict binary

Status: proved/agent

Statement: Orient each morphism in a composable path toward one endpoint
which controls its generated bimodule as in claim 21. Arbitrary changes of
ray generators transport along these control arrows and can remain only at
the two path endpoints or at internal sinks. Hence a sink-free orientation
makes vanishing and the resulting ray independent of all representative
choices; if one product is nonzero, the path is stable. A minimal interval
with no sink-free orientation consists of a forward-only morphism, a chain
of bitransit morphisms, and a backward-only morphism. Transport through the
bitransit chain reduces all of its representative dependence to one binary
expression `μuν` with a single middle endpoint unit `u`.

Evidence:

- [Control orientations and unit-flow localization](notes/2026-08-25-181544-port-flow-localizes-path-instability.md), Propositions 112–114.

Dependencies: 21

### 23. The linearized port action is the Fox occurrence derivative

Status: proved/agent

Statement: The derivative at the identity of a unitriangular change of ray
generators on the minimal-socle relation functional is the noncommutative
Fox derivative: the signed sum of the terms obtained by changing one port
occurrence. Terms of second and higher correction order are the nonlinear
remainder. After projection to a minimal socle line, distinct contextual
terms carry scalar gains, while literally identical transported terms add
with their integer occurrence multiplicity. In particular, changing
`ρ` to `ρ+cρ^{d+1}` changes `ρ^q` first by `q cρ^{q+d}`.

Evidence:

- [Correction-order Fox formula and power derivative](notes/2026-08-25-182555-port-fox-derivative-at-the-socle-layer.md), Propositions 115–117.

Dependencies: 21, 22

### 24. One-sided port transport has a multiplicative ramification exponent

Status: proved/agent

Statement: A morphism controlled from one endpoint induces a canonical
unital homomorphism from the opposite primitive corner to the effective
truncated-polynomial quotient of the controlling corner. Its nonzero
radical image has the form `ρ^q u(ρ)` for a unique `q≥1` and a unit `u`.
The morphism is bitransit exactly when `q=1` (with the one-dimensional
quotient as the trivial case). Ramification exponents multiply for
composable effective-corner homomorphisms unless truncation makes the
composite zero. Hence every edge on a nonzero closed transport inducing an
endpoint automorphism has exponent one and is bitransit.

Evidence:

- [Canonical transport and exponent multiplication](notes/2026-08-25-182958-port-transport-has-one-ramification-exponent.md), Propositions 118–120.

Dependencies: 14, 21

### 25. Every acyclic bitransit port component normalizes by propagation

Status: proved/agent

Statement: A bitransit morphism canonically identifies the two effective
truncated-polynomial endpoint quotients and their unit groups. For any finite
tree of such transport isomorphisms with affine unit constants, prescribing
one root unit determines a unique simultaneous solution at every vertex.
Consequently an acyclic exponent-one port component has no normalization
obstruction; ordinary compatibility first appears from a second anchor or
from monodromy around a closed walk.

Evidence:

- [Bitransit quotient rings and tree propagation](notes/2026-08-25-183323-bitransit-port-trees-normalize-by-propagation.md), Propositions 121–123.

Dependencies: 24

### 26. Jans ideal-layer cycles and double branching force unbounded type

Status: proved/literature

Statement: Let `A` be a finite-dimensional basic algebra over an infinite
field with finite ideal lattice. For an ideal `J⊂rad A`, form the oriented
graph whose edges are the ideal covers `J′/J`, labelled by the unique
primitive source and target endpoints of that simple bimodule. If this graph
has an alternating cycle, a vertex with in-degree or out-degree greater than
three, or a chain branching at both ends, then `A` is of strongly unbounded
representation type. In particular none occurs for a representation-finite
algebra.

Evidence:

- [Exact-source and scope audit](notes/2026-08-25-183856-jans-ideal-layer-graphs-forbid-untied-returns.md), matching Jans, Theorem 3.2, published pages 424–427.

Dependencies: 1

### 27. Every repeated input word is a single corner power ray

Status: proved/agent

Statement: Let a radical morphism `s:x→y` occur `q≥1` times in a nonzero
cyclic word

`W=s u₁s u₂⋯s u_q`,  with `u_i:y→x`.

In the primitive corner `A(x,x)≅k[ρ]/(ρᴺ)`, every nonzero block `s u_i`
has the form `ρ^{n_i}v_i` with `n_i≥1` and `v_i` a unit. Hence
`W=ρⁿv`, where `n=Σ_i n_i≥q` and `v` is a unit; the ray of `W` is the
single power ray `ρⁿ`. If the surrounding primitive relation is recognized
as the order-`n` bicycle of claim 19 and `q≥2`, representation-finiteness
forces `n=q=2` and `n₁=n₂=1`.

Evidence:

- [Primitive-corner compression of repeated port words](notes/2026-08-25-185903-repeated-port-words-are-corner-powers.md), Propositions 125–126 and Corollary 127.

Dependencies: 14, 19

### 28. Representation-finiteness excludes closed alternating ray chains

Status: proved/agent

Statement: Let `A` be a finite-dimensional representation-finite algebra over
an algebraically closed infinite field, equipped with a complete split-basic
primitive-idempotent family. Its primitive-projective ray category admits no
infinite zigzag `ρ₀,σ₀,ρ₁,σ₁,…` in which each adjacent pair is alternately
incomparable under target and source factorization. Equivalently, it admits no
finite such zigzag of length at least three whose first and last `ρ` states
agree. The current Lean implementation has a same-carrier-universe interface
for the field and algebra, with no mathematical restriction at the bounded
algebra scope.

Evidence:

- [Fresh formal-proof audit](notes/2026-08-25-191234-closed-ray-chains-force-infinite-type.md), including the exact theorem statements, reconstructed module-family mechanism, successful 3,567-job build, and terminal axiom reports.

Dependencies: none

### 29. Every nondeep essential contour has one of three endpoint forms

Status: proved/agent

Statement: Let `P` be the ray category of a finite-dimensional
representation-finite algebra over an algebraically closed field, and let
`{p,q}` be a nondeep essential contour from `x` to `y`. Modulo proper
contextual interlacement and exchange of the two sides, either one side is a
simple path with no proper closed subpath; or the sides have the forms
`ℓ_xg` and `gℓ_y`, where `g:x→y` represents the full Hom generator and both
endpoint loops are positive local radical powers; or `x=y` and both sides
reduce to loop paths representing the same positive corner-power ray `ρⁿ`.
This is a coarse endpoint reduction, not a classification of the surrounding
ray subcategory.

Evidence:

- [Fresh formal-proof audit and three-form interpretation](notes/2026-08-25-192224-nondeep-contours-have-three-endpoint-forms.md).

Dependencies: none

### 30. Every essential two-port bridge is a primitive ramification relation

Status: proved/agent

Statement: In the two-port alternative of claim 29, choose repeated local
parameter paths at the two endpoints. Either one endpoint power path is not
properly interlaced with its repeated parameter path and hence already forms
a one-object power contour, or, up to duality, the bridge reduces to
`ρ^qg` versus `gσ`, where `g` is the full Hom generator and `q≥1` is exactly
its ramification exponent from claim 24. The bridge is unramified precisely
when `q=1`, equivalently when `g` is bitransit.

Evidence:

- [Endpoint valuation and repeated-context proof](notes/2026-08-25-192755-essential-bridges-are-primitive-ramification-relations.md), Proposition 128.

Dependencies: 24, 29

### 31. Ramified bridges collapse to order-two folded contours

Status: proved/agent

Statement: In the primitive bridge alternative of claim 30, suppose the
ramification exponent satisfies `q>1`. Then the full Hom path has length
zero, its endpoints agree, and the bridge is a one-object power contour.
Every nondeep essential one-object power contour has power exactly two.
Consequently every genuine two-object bridge has `q=1` and its full Hom
generator is bitransit. This recognizes only the order-two folded contour
core; the surrounding penny-farthing cross-relations and disjointness are
not part of the claim.

Evidence:

- [Affine-fork exhaustion and bridge application](notes/2026-08-25-204348-ramified-bridges-collapse-to-order-two-folds.md), Propositions 129–130.
- [`D̃₅` source/sink table checker](../../experiments/normalization-form-theory/affine_fork_cleaving_table.py), which asserts the complete four-entry tables for both orientations.

Dependencies: 14, 30

### 32. Every order-two fold has a zero seam and only the cubic mark

Status: proved/agent

Statement: Let a nondeep essential folded contour have sides `ρ²` and
`u=βu′δ`, with first and last quiver arrows `β,δ`. Then `δβ=0`,
`ρ³≠0`, and `ρ⁴=0`. Hence every linear lift of the return ray has the form
`Aρ²+Bρ³`, `A≠0`. It normalizes to `ρ²` when `char(k)≠2`; in
characteristic two its exact local forms are `ρ²` and `ρ²+ρ³`. The claim
does not assert simplicity of the intermediate support, exclusion of extra
arrows, or disjointness.

Evidence:

- [Mixed affine-star proof and scalar consequence](notes/2026-08-25-204850-folded-seam-forces-loewy-length-four.md), Proposition 131.
- [`D̃₄` seam-table assertion](../../experiments/normalization-form-theory/affine_fork_cleaving_table.py).

Dependencies: 10, 14, 31

### 33. The AR mesh reconstructs the graded Auslander corner of `A`

Status: proved/literature

Statement: Let `A` be a basic finite-dimensional representation-finite
algebra, let `M` be an additive generator of `mod A`, and choose the
Auslander-algebra convention `Γ=End_A(M)ᵒᵖ` for which `mod A≃proj Γ`. If
`e∈Γ` corresponds to the summand `A⊂M`, then `eΓe≅A`. The category `mod A`
is a finite strict `τ`-category, and Iyama's reconstruction theorem identifies
its associated completely graded category with the complete mesh category of
its AR `τ`-species. Restricting to the projective `A`-modules identifies the
distinguished mesh corner with

`gr_F A`, where `FⁿA=e(rad Γ)ⁿe`.

The ladder recursion computes every layer `Fⁿ/Fⁿ⁺¹` and every Hom length.
This filtration need not equal the ordinary Loewy filtration: already for
`A=k[ε]/(ε²)`, one has `ε∈F²A` but `(rad A)²=0`. Hence the mesh theorem gives
a canonical graded skeleton but does not split the filtered multiplication
or imply a normed basis.

Evidence:

- [Exact Iyama source audit and corner calculation](notes/2026-08-25-211600-iyama-mesh-corner-filtration.md), using *τ-Categories I*, Theorems 4.2, 7.1, and 9.2, and Iyama's Auslander-realization theorem.

Dependencies: none

### 34. A folded return has a simple noiseless cycle support away from its base

Status: proved/agent

Statement: In the order-two folded contour of claims 31--32, write the two
sides as a closed quiver path `u` and `R²`, where `R` represents the corner
radical parameter `ρ`. Then `u` is a simple closed path. Every nonempty
proper directed segment of `u` represents the full generator of its endpoint
Hom-space. Between two distinct vertices of `u`, the only quiver arrows are
the displayed cycle arrows, and no nonbase vertex of `u` carries a quiver
loop. At the base there is at most one loop, necessarily representing `ρ`.
The claim does not prove that this base loop exists; equivalently, it does not
yet exclude a factorization of `ρ` through vertices outside the cycle.

Evidence:

- [Endpoint-migration, segment-generator, and periodic-ray-chain proof](notes/2026-08-25-213620-folded-cycle-has-no-internal-quiver-noise.md), Proposition 132.

Dependencies: 14, 21, 28, 29, 31, 32

### 35. Distinct completed folded carriers are vertex-disjoint

Status: proved/agent

Statement: Call a folded carrier completed when its support is an oriented
simple cycle with a unique loop at its base and no other arrows among its
support vertices. Two distinct completed folded carriers have disjoint
vertex supports. A common base produces a looped center with two bidirected
arms and affine separated graph `D̃₅`. If two distinct bases had a common
internal cycle vertex, the four full segments are relative arrows: a
factorization through the other base would give an interlaced competing
cycle carrying that base loop at a nonbase vertex, contrary to claim 34.
The resulting relative quiver has affine separated graph `Ã₅`.

Evidence:

- [Full relative-arrow and overlap proof](notes/2026-08-25-222850-folded-carriers-are-pairwise-disjoint.md), Proposition 134.
- [Restoration audit](notes/2026-08-26-001228-folded-completion-and-disjointness-restored.md).
- [Exact affine-`D̃₅` and `Ã₅` Cartan checks](../../experiments/normalization-form-theory/three_point_base_loop_shapes.py).

Dependencies: 20, 21, 32, 34

### 36. Zero paths and deep contours normalize simultaneously

Status: proved/agent

Statement: Let `A` be a finite-dimensional basic representation-finite
algebra over an algebraically closed field and `P=ray(A)`. There is one choice
of ordinary representatives of all irreducible ray arrows such that the
ordinary composite of a quiver path is zero exactly when its composite in
`P` is zero. For the same choice, the two ordinary composites of every deep
ray contour are nonzero scalar multiples of one another. Consequently the
remaining semi-normalization problem is supported entirely on nondeep
essential contours.

Evidence:

- [Fresh singular-path and deep-contour proof audit](notes/2026-08-25-225131-singular-path-normalization-is-complete.md), including the rebuilt exact Figure-15/Figure-16 cleaving proof and terminal Lean axiom audit.
- `CriticalFigure16Quotient.exists_zeroDetectingNormalizedLift` and
  `CriticalFigure16Quotient.exists_zeroDetectingLift_scalar_on_deep_contours`
  in the checked scalar-presentation formalization.

Dependencies: none

### 37. Every scalar contour function on the ray category is exact

Status: proved/agent

Statement: Let `A` be a finite-dimensional basic representation-finite
algebra over an algebraically closed field `k` and `P=ray(A)`. Every
`k×`-valued contour function on `P` is an arrow coboundary. Hence every
semi-normed presentation of `A` whose base category is `P` can be rescaled to
a normed presentation and induces an isomorphism `A≅kP`. This statement does
not assert that a semi-normed presentation with base `P` exists, nor does it
cover a marked characteristic-two base category `P_Y`.

Evidence:

- [Representation-finite specialization and residue-induction proof audit](notes/2026-08-25-225550-ray-contour-scalar-holonomy-vanishes.md).
- `contourFunctionCohomologyVanishes_of_noInfiniteRayChain` in the checked
  contour-function formalization, specialized in the compiled scratch wrapper
  `RepresentationFiniteContourCohomology.lean`.

Dependencies: 28

### 38. A folded site has one exact two-by-two correction matrix

Status: proved/agent

Statement: On an order-two folded carrier, completed by claim 42, write the cycle as
`u=βu′δ=ρ²`, with `δβ=0`, `ρ³≠0`, and `ρ⁴=0`. The seam zero path `δβ`
is critical exactly when the inserted seam ray `δρβ` is nonzero; hence this
condition intrinsically defines the exceptional sites among completed folded
carriers. For a
zero-detecting ordinary lift with cycle return `r²+b r³`, the same-ray
changes `r↦r+cr²` and `β↦β+drβ` change the return and seam coordinates by
`b↦b+d−2c` and `0↦d·δrβ`, respectively. Thus a noncritical seam lets the
cycle-arrow variable clear the cubic term in every characteristic, while a
critical seam freezes that variable and leaves exactly the gauge
`b↦b−2c`. This is a local statement and does not assert preservation of
external zero paths or global simultaneous compatibility.

Evidence:

- [Intrinsic seam criterion and exact correction calculation](notes/2026-08-25-231708-folded-site-has-two-by-two-correction-matrix.md), Proposition 137.

Dependencies: 32, 36, 42

### 39. All folded returns normalize simultaneously when two is invertible

Status: proved/agent

Statement: Let `A` be as above with `char(k)≠2`, and start from the global
zero-detecting arrow lift. Changing only the base-loop representative on
each order-two folded carrier makes its ordinary cycle return literally the
square of that loop, simultaneously for all folded carriers, while preserving
ordinary zero exactly on the zero paths of the ray category. The loop changes
are bitransit and pairwise independent because claim 42 completes every
carrier and claim 35 makes their supports vertex-disjoint. This does not
normalize nonfolded simple-side or unramified-bridge contours.

Evidence:

- [Bitransit-loop stability and simultaneous square completion](notes/2026-08-25-232208-folded-returns-normalize-simultaneously-away-from-two.md), Proposition 138.
- [Completion and disjointness restoration audit](notes/2026-08-26-001228-folded-completion-and-disjointness-restored.md).

Dependencies: 14, 32, 35, 36, 42

### 40. An unramified bridge generator has no interior object

Status: proved/agent

Statement: Let a nondeep essential contour in the ray category of a basic
representation-finite algebra have the unramified bridge form `σg` versus
`gτ`, where `g:y→x` is the full Hom generator and is bitransit. Then every
stable quiver path representing `g` consists of one arrow. The proof first
shows that the two-object corner has no reverse Hom, then cuts a purported
interior factorization `g=αβ`. Essentiality forces `α` to prohibit transit
and `β` to prohibit cotransit. After quotienting by the nonzero depth-two
bridge ray `σ²g=gτ²`, every middle insertion `α rad(z,z)β` vanishes, and an
explicit cleaving affine `D̃₇` occurrence diagram gives the contradiction.

Evidence:

- [Cancellation reduction and affine occurrence proof](notes/2026-08-26-000042-unramified-bridges-have-no-interior.md), Lemmas 135.1–135.4.
- [Exact affine-Cartan and Hom-retraction checker](../../experiments/normalization-form-theory/unramified_bridge_affine_d7.py), over all 125 displayed nilpotence-cutoff triples.

Dependencies: 1, 21, 24

### 41. A nondeep essential contour has no common internal object

Status: proved/agent

Statement: In the ray category of a basic representation-finite algebra, two
sides of a nondeep essential contour cannot pass through the same internal
object. At a common cut, the full prefix generator must prohibit transit and
the full suffix generator must prohibit cotransit; endpoint-chain control
then reduces the contour, without losing the cut, to a genuine primitive
two-object bridge whose full generator still factors through that object.
Ramified bridges have already collapsed to the one-object fold, while claim
40 forbids an interior point on the remaining unramified bridge.

Evidence:

- [Common-cut reduction through the unramified bridge](notes/2026-08-26-000042-unramified-bridges-have-no-interior.md), Proposition 136.

Dependencies: 21, 30, 31, 40

### 42. Every order-two folded carrier has the completed penny-farthing support

Status: proved/agent

Statement: In every order-two folded contour, the competing return is an
oriented simple cycle and the corner parameter is represented by a unique
quiver loop at its base; there are no other arrows among the support
vertices. Thus every folded carrier is completed. If the parameter path were
to leave the base, claim 41 makes the resulting four-arm three-object corner
exhaustive. Its exact radical-square-zero census leaves only a leaf loop, a
crossed arm, or the bare four-arm; these are excluded respectively by the
zero-seam theorem, nilpotent absorption after the audited two-simple
Bongartz--Gabriel quotient, and a cleaving affine `D̃₆` occurrence diagram.

Evidence:

- [Corrected full three-point proof](notes/2026-08-25-221846-the-folded-corner-parameter-is-a-loop.md), Proposition 133.
- [Fresh restoration audit](notes/2026-08-26-001228-folded-completion-and-disjointness-restored.md), including the exact dependency repair and branch audit.
- [Exact census and affine Hom-retraction checker](../../experiments/normalization-form-theory/three_point_base_loop_shapes.py).

Dependencies: 32, 34, 41

### 43. Every unramified bridge has loop-arrow-loop quiver support

Status: proved/agent

Statement: Let a nondeep essential contour have unramified bridge form
`σβ` versus `βτ`, with full bitransit bridge generator `β:y→x`. Then `β` is
one quiver arrow, `P(x,y)=0`, and the endpoint parameters `σ,τ` are quiver
loops at `y,x`. Hence its full quiver support is exactly
`σ↻y─β→x↺τ`. If an endpoint parameter left its base through `z`, the common
cut theorem keeps the opposite parameter a relative loop, cancellation makes
the diagonal composite through `z` a full bitransit generator, and quotient
by the next bridge ray produces a cleaving affine `Ẽ₆` occurrence diagram.
This is a support theorem; it does not yet bound the loop nilpotence lengths
or prove disjointness of distinct bridges.

Evidence:

- [Endpoint transport, cancellation, and affine occurrence proof](notes/2026-08-26-002249-unramified-bridge-endpoints-are-loops.md).
- [Exact affine-Cartan and Hom-retraction checker](../../experiments/normalization-form-theory/unramified_bridge_endpoint_loop_affine_e6.py), over the 36 displayed nilpotence-cutoff pairs.

Dependencies: 24, 40, 41

### 44. Unramified bridges form directed paths and normalize by propagation

Status: proved/agent

Statement: Direct every unramified bridge from the source-loop endpoint to
the target-loop endpoint. The resulting incidence graph is a disjoint union
of consistently oriented finite paths: a common source or target gives a
cleaving affine `D̃₄` occurrence diagram, and a directed cycle has affine
`Ã_{2n-1}` radical-square-zero separated graph. Starting from the global
zero-detecting lift, choose one loop representative at the initial vertex of
each path and transport it successively through the bitransit bridge arrows.
This makes every bridge equality exact simultaneously, changes only
bitransit loops, and therefore preserves ordinary zero exactly on the zero
ray paths. The claim does not yet impose compatibility with folded-return
loop choices at a vertex meeting a bridge path.

Evidence:

- [Incidence-path and propagation proof](notes/2026-08-26-003055-unramified-bridges-form-normalizable-directed-paths.md).
- [Exact common-target, Hom-retraction, and cycle checker](../../experiments/normalization-form-theory/unramified_bridge_incidence_paths.py).

Dependencies: 24, 36, 43

### 45. Folded returns and bridge paths normalize together away from two

Status: proved/agent

Statement: If `char(k)≠2`, the global zero-detecting lift can be changed only
on primitive quiver loops so that every folded return is the literal square
of its base loop and every unramified bridge equality is literal,
simultaneously. A directed bridge-path component contains at most one folded
base: retaining one bidirected folded-cycle arm at each of two proposed
anchors gives a radical-square-zero separated tree with two trivalent
vertices, hence a non-Dynkin graph. Normalize every fold first; on each bridge
path, propagate from its unique folded anchor, in both directions, or from an
arbitrary root when there is no anchor. All changes are bitransit and preserve
ordinary zero exactly on zero ray paths. The remaining nondeep
characteristic-not-two problem is the simple-side locus.

Evidence:

- [Two-anchor exclusion and anchored propagation proof](notes/2026-08-26-003516-folded-anchors-and-bridges-normalize-together.md).
- [Exact finite separated-graph regression](../../experiments/normalization-form-theory/unramified_bridge_incidence_paths.py), for bridge lengths 1 through 10.

Dependencies: 34, 39, 44

### 46. Roiter's transit lemma is available independently

Status: proved/agent

Statement: Let `A` be a finite-dimensional representation-finite algebra over
an algebraically closed field and work in its split-basic
primitive-projective category. For composable morphisms `f:X→Y` and `g:Y→Z`,
if `f` prohibits cotransit and `g` prohibits transit, then

`f rad(End Y)²=0` or `rad(End Y)²g=0`.

Moreover `dimₖ f End(Y)g≤1`. The proof reconstructs the Figure-13 finite-type
contradiction and the endpoint-socle deduction; it does not import the BGRS
transit conclusion as a black box.

Evidence:

- [Fresh formal-proof audit](notes/2026-08-26-010158-roiter-transit-is-an-independent-local-input.md), including a successful 3,246-job build and terminal axiom reports.
- `RoiterFigure13EAmbient.roiterTransitSquareAlternative` and
  `hasRoiterTransitRankBound` in the checked scalar-presentation formalization.

Dependencies: none

### 47. Both clean-diamond long-arm overlap residues are representation-infinite

Status: proved/agent

Statement: The explicit five-object directed-arm residue `K₁` with relations
`ab=grd=lk=0` and `bl=ka`, and the explicit five-object returning-arm residue
`K₂` with relations `gd=arb=lrk=0` and `bl=ka`, are
representation-infinite over every algebraically closed field. For `K₁`, an
eight-occurrence commutative-square source has isotropic dimension vector
`(2,3,2,3,2,1,1,2)` and a two-sided Hom retraction. For `K₂`, a six-occurrence
affine-`D̃₅` source has a two-sided Hom retraction. Hence once clean
four-object diamond windows are known, either contour arm having length at
least three is impossible.

Evidence:

- [Exact long-arm obstruction proof](notes/2026-08-26-010226-simple-contour-long-arms-have-two-exact-obstructions.md).
- [Integral normal-form and Hom-retraction checker](../../experiments/normalization-form-theory/simple_side_long_arm_obstructions.py), with QPA presentation cross-checks over `GF(5)`.

Dependencies: none

### 48. Every distinct-endpoint simple-side contour has two simple arms

Status: proved/agent

Statement: Let `P` be the ray category of a basic finite-dimensional
representation-finite algebra over an algebraically closed field.  A
nondeep essential contour with distinct endpoints and one BGRS-simple side
has two BGRS-simple sides.  More precisely, the independently reconstructed
path-level endpoint reduction would put a nonsimple second side in the form
`gρʳ`, where `r≥1` and `g:t→x` is the full generator at its controlling
endpoint.  The full three-object corner then gives one of exactly two
representation-infinite factor-closed quotients.  If `ρ` remains a relative
loop the quotient contains a Hom-split affine `D̃₄` occurrence; if `ρ`
factors through `t`, endpoint depth gives `ρ=cg` and the quotient contains a
Hom-split affine `D̃₅` occurrence.  Hence `r≥1` is impossible.  Together
with claim 41, every distinct-endpoint simple-side contour consists of two
internally disjoint simple arms.

Evidence:

- [Endpoint-power reduction to two affine residues](notes/2026-08-26-013249-simple-side-powers-collapse-to-two-affine-residues.md), Proposition 148.
- [Integral normal-form, affine-Cartan, and Hom-retraction checker](../../experiments/normalization-form-theory/simple_side_power_obstructions.py), with QPA presentation cross-checks over `GF(5)`.

Dependencies: 1, 21, 29, 41

### 49. Every simple-diamond value is bitransit and has no source loop

Status: proved/agent

Statement: Let `M` be a representation-finite four-object ray category on
distinct objects `t,y,z,x`, with relative arrows
`a:t→y`, `b:y→x`, `g:t→z`, `d:z→x`, a loop `p` at `x`, and common full value
`μ=ab=gd`. If `M(t,x)=μM(x,x)` and `μp≠0`, then `μ` is bitransit and the
relative quiver has no loop at `t`.  Under the contrary assumption, Roiter's
rank-one sandwich makes `b,d` transit.  The complete transport table then has
only three nonformal residues: self plus cross transport gives affine `D̃₄`,
self without cross transport gives affine `Ẽ₇`, and cross without self
transport is algebraically contradictory; absence of all transports gives
affine `D̃₅`.  Each affine occurrence has an integral two-sided Hom
retraction.

Evidence:

- [Transport-trichotomy and affine-occurrence proof](notes/2026-08-26-021520-simple-diamond-value-is-bitransit.md), Proposition 149.
- [Integral normal-form, affine-Cartan, factor-table, and Hom-retraction checker](../../experiments/normalization-form-theory/simple_side_bitransit_obstructions.py), with QPA presentation cross-checks over `GF(5)`.

Dependencies: 1, 8, 21, 24, 46

### 50. A no-loop simple diamond has its first return arrow

Status: proved/agent

Statement: In the setup of claim 49, replace the target loop-arrow hypothesis
by the assumption that the relative quiver has no loop at `x`, and let `p` be
the first radical parameter of `M(x,x)`, with `M(t,x)=μM(x,x)` and `μp≠0`.
Then `b,d` allow transit, `p` does not factor through `t`, and, after swapping
the two arms, there is an arrow `λ:x→y` such that `p=λb`.  Moreover `q=bλ`
is the first radical parameter of `M(y,y)` and `b` is bitransit.  The
source-factor exclusion is a Hom-split affine `D̃₅` occurrence; the first
return then follows from the corner-valuation identity `1=d+r`, without a
two-point classification.

Evidence:

- [Transit, source-factor exclusion, and valuation proof](notes/2026-08-26-023053-the-first-diamond-return-is-forced.md), Proposition 150.
- [Integral normal-form, affine-Cartan, and Hom-retraction checker](../../experiments/normalization-form-theory/simple_side_first_return_obstruction.py), with a QPA presentation cross-check over `GF(5)`.

Dependencies: 1, 21, 24, 46

### 51. The second simple-diamond return has one crossed obstruction

Status: proved/agent

Statement: In the no-target-loop setup of claim 50, write
`p=λb` and `q=bλ`. Then `dλ` is the full generator of `M(z,y)`, and at least
one of `bλ` and `dλ` factors through `a`. Equivalently, there is a morphism
`κ:y→t` with `q=κa`, which is the desired second return, or a morphism
`m:z→t` with `dλ=ma`, the sole crossed-return obstruction. If neither
factorization exists, the complete five-entry source/sink table gives an
integrally Hom-split affine `D̃₅` occurrence.

Evidence:

- [Full cross-path and five-entry dichotomy proof](notes/2026-08-26-023531-the-second-return-has-one-crossed-obstruction.md), Proposition 151.
- [Integral normal-form, affine-Cartan, factor-table, and Hom-retraction checker](../../experiments/normalization-form-theory/simple_side_second_return_dichotomy.py), with a QPA presentation cross-check over `GF(5)`.

Dependencies: 1, 24, 50

### 52. The crossed second return is impossible

Status: proved/agent

Statement: In the no-target-loop simple-diamond setup of claims 50--51, the
crossed alternative `dλ=ma` cannot occur.  Indeed it forces first corner
parameters `s=gm` and `r=mg`, makes the whole diamond bitransit, and makes
`m:z→t` a quiver arrow.  The only four possible external factor failures of
the resulting eight-occurrence commutative-diamond category each close to a
four-ray alternating chain.  Once those are excluded, an integral two-sided
Hom retraction transfers the source's isotropic dimension-vector family and
contradicts representation-finiteness.  Therefore the other alternative of
claim 51 always holds: there is a morphism `κ:y→t` with `q=κa`.  This claim
does not yet assert that `κ` is irreducible.

Evidence:

- [Bitransit completion, four closed-chain exclusions, and dimension proof](notes/2026-08-26-025322-the-crossed-second-return-is-impossible.md), Proposition 152.
- [Integral normal-form, Hom-retraction, and isotropic-vector checker](../../experiments/normalization-form-theory/simple_side_crossed_return_obstruction.py), with a QPA presentation cross-check over `GF(5)`.

Dependencies: 24, 28, 50, 51

### 53. The second simple-diamond return is a quiver arrow

Status: proved/agent

Statement: In the no-target-loop simple-diamond setup of claims 50--52, the
forced morphism `κ:y→t` with `q=κa=bλ` is a relative quiver arrow.  The
relation makes `s=aκ` the first parameter at `t`, makes `a` bitransit, and
forces `κ` to be the full generator of `M(y,t)`.  In a stable path for `κ`, a
last arrow from `x` would make `p` factor through `t`, while a last arrow from
`z` either factors the arrow `b` or violates first-corner valuation.  Fullness
excludes a last loop at `t`, leaving only the arrow `y→t` itself.

Evidence:

- [Fullness and four-endpoint stable-path proof](notes/2026-08-26-030311-the-second-return-morphism-is-an-arrow.md), Proposition 153.

Dependencies: 1, 21, 50, 51, 52

### 54. The two simple-diamond returns compose to zero

Status: proved/agent

Statement: In the clean simple-diamond setup of claims 50--53, the two forced
reverse arrows satisfy `λκ=0`.  If their composite were nonzero, one
occurrence of `y` with incoming arrows `a,λ` and outgoing arrows `b,κ` would
be a factor-closed hereditary affine `D̃₄` star: its four length-two paths are
`ab=μ`, `aκ=s`, `λb=p`, and the assumed nonzero `λκ`, while its complete
factor table only compares pairs of distinct quiver arrows.  An integral
two-sided Hom retraction certifies the occurrence.

Evidence:

- [Affine-star proof](notes/2026-08-26-030720-the-two-diamond-returns-compose-to-zero.md), Proposition 154.
- [Integral normal-form, affine-Cartan, factor-table, and Hom-retraction checker](../../experiments/normalization-form-theory/simple_side_zero_return_obstruction.py), with a QPA presentation cross-check over `GF(5)`.

Dependencies: 24, 50, 53

### 55. The clean four-object diamond category is complete

Status: proved/agent

Statement: In the clean simple-diamond setup of claims 50--54, the relative
quiver has exactly the six arrows `a,b,g,d,λ,κ`, and after rescaling arrow
representatives the four-object category is presented by
`λκ=0`, `ab=gd`, and `bλ=κa`.  An exact separated-graph census reduces every
supplementary arrow to `x→t`, a loop at `z`, or one of `y→z,z→y`; the first
two close four-ray alternating chains and the last raises the first-descendant
valuation.  The resulting presentation has a 21-element integral normal
basis and unique minimal ideal spanned by `abλb=μp`, whose image is nonzero;
hence its natural full functor onto the original category is injective.

Evidence:

- [Supplementary-arrow exclusions and complete-presentation proof](notes/2026-08-26-031751-the-clean-diamond-category-is-complete.md), Proposition 155.
- [Exact separated-Cartan census, integral normal form, minimal-ideal certificate, and QPA dimension check](../../experiments/normalization-form-theory/simple_diamond_completion.py).

Dependencies: 1, 21, 24, 28, 50, 51, 53, 54

### 56. Every distinct-endpoint simple-side contour is an exact diamond

Status: proved/agent

Statement: Let `P=ray(A)` for a basic finite-dimensional
representation-finite algebra over an algebraically closed field.  Every
nondeep essential contour with distinct endpoints and one BGRS-simple side
has two internally disjoint arms of length two.  On its four objects the full
category is exactly the clean diamond of claim 55: after naming its arrows
`a,b,g,d,λ,κ`, its complete relations are `λκ=0`, `ab=gd`, and
`bλ=κa`.  Claim 48 supplies two simple disjoint sides, claim 55 identifies
every four-object cross-section, and claim 47 excludes either possible
overlap of successive cross-sections along a longer arm.

Evidence:

- [Cross-section synthesis and long-arm exclusion](notes/2026-08-26-032222-every-distinct-endpoint-simple-side-contour-is-a-diamond.md), Proposition 156.

Dependencies: 41, 47, 48, 55

### 57. Diamond arrow-overlap has one unresolved finite shape

Status: verified-computationally

Statement: Among all 18 partial identifications of two exact clean diamonds
which share an arrow and induce the same quiver on shared vertices, exact
positive-definite Cartan testing leaves seven: one identical embedding, two
common-endpoint embeddings sharing the whole return spine, and four
embeddings sharing exactly one bidirected bitransit pair.  After forbidding
common endpoint pairs, no third diamond can join an arrow-overlap component
while the union separated graph remains Dynkin.  Hence the sole unresolved
simultaneous-correction shape is two distinct diamonds with common endpoints
and common return spine; every other overlap supplies each diamond with a
private bitransit correction pair.

Evidence:

- [Finite reduction and normalization interpretation](notes/2026-08-26-033645-diamond-overlaps-have-one-unresolved-shape.md), Proposition 157.
- [Exact partial-identification and separated-Cartan census](../../experiments/normalization-form-theory/simple_diamond_overlap_census.py).

Dependencies: 55, 56

### 58. All diamonds scalarize simultaneously without disturbing zero paths

Status: proved/agent

Statement: Distinct exact diamonds cannot share both endpoints.  Hence claim
57 leaves only isolated diamonds and pairs sharing one bidirected bitransit
pair; in the latter case each diamond has a private bitransit pair, and no
third diamond joins the overlap.  Starting from the global zero-detecting
lift, change one pairwise distinct private bitransit arrow per diamond by an
endpoint unit.  The local 21-path presentation shows that this realizes an
arbitrary `μp` correction of the main diamond equality and leaves the second
relation unchanged because `q²=0`.  The reconstructed singular-pair theorem
implies that changes supported only on bitransit arrows preserve every zero
path.  Thus all diamond contours become scalar simultaneously in arbitrary
characteristic; full arrow-disjointness is unnecessary.

Evidence:

- [Common-endpoint exclusion and simultaneous correction proof](notes/2026-08-26-034042-all-diamonds-correct-simultaneously.md), Proposition 158.
- [Exact overlap census](../../experiments/normalization-form-theory/simple_diamond_overlap_census.py).
- `BGRSRayArrowLift.pathMap_eq_zero_iff_rayPathMap_eq_zero_of_representationFinite_changed_only_on_bitransit` in the checked scalar-presentation formalization.

Dependencies: 24, 28, 36, 55, 56, 57

### 59. Representation-finite algebras are standard away from two

Status: proved/agent

Statement: Let `A` be a basic connected finite-dimensional
representation-finite algebra over an algebraically closed field `k`, and put
`P=ray(A)`.  If `char(k)≠2`, then `A` has a normed multiplicative basis and
`A≅kP`; in particular, `A` is standard.  Start with the global zero-detecting
lift, scalarize all diamonds by claim 58 using only bitransit arrows, then
apply claim 45's loop-only simultaneous fold/bridge normalization.  Claims
29--32, 42--43, and 56 exhaust the nondeep essential contours, while deep
contours remain scalar under zero detection.  This gives a semi-normed
presentation with base `P`, and claim 37 removes its scalar contour function.
No load-bearing BGRS conclusion is imported.

Evidence:

- [Carrier exhaustion and global normalization proof](notes/2026-08-26-034332-standardness-and-normed-bases-away-from-two.md), Theorem 159.

Dependencies: 29, 30, 31, 32, 36, 37, 42, 43, 45, 56, 58

### 60. Noncritical characteristic-two folds correct with singular-pair compensation

Status: proved/agent

Statement: In characteristic two, start from a global zero-detecting lift.
At every noncritical completed folded carrier, the first-cycle-arrow change
from claim 38 clears the cubic return coefficient and keeps its seam zero.
The selected arrows on distinct folded carriers have disjoint endpoint sets,
so no singular pair contains two prescribed changes.  Because singular pairs
form an arrow-disjoint matching, compensate the unique partner of every
incident singular pair by the inverse middle endpoint unit.  All singular
pairs remain literally zero, hence every zero ray path remains zero.  The
critical carriers are left unchanged and, after scalar normalization, retain
exactly the forms `r²` and `r²+r³`.  Compatibility of the compensating
external changes with every diamond comparison is not asserted.

Evidence:

- [Matching-compensation proof](notes/2026-08-26-034758-noncritical-folds-correct-with-singular-pair-compensation.md), Proposition 160.
- `exists_zeroSecond_for_first` and its opposite-category form in the checked singular-pair formalization.

Dependencies: 32, 35, 36, 38, 42

### 61. Fold and diamond corrections are triangular in characteristic two

Status: proved/agent

Statement: Apply claim 60's zero-preserving fold correction and singular-pair
compensation first, and then apply claim 58's simultaneous diamond
correction. The latter chooses a forward arrow from a private bidirected
pair of each diamond. Such an arrow cannot lie on a completed folded cycle:
its reverse diamond arrow would force that cycle to have length two, putting
the folded base loop at a diamond vertex, contrary to claim 55's complete
six-arrow quiver. Thus the second stage changes no folded return or seam,
while its bitransit support preserves all zero paths. Fold and diamond
normalization are therefore globally compatible in characteristic two.

Evidence:

- [Bidirected-pair exclusion and triangular correction proof](notes/2026-08-26-035724-characteristic-two-corrections-are-triangular.md), Proposition 161.

Dependencies: 34, 35, 55, 58, 60

### 62. Marked folded anchors and bridge paths normalize together

Status: proved/agent

Statement: After claim 61, every unramified bridge component can be
normalized by loop propagation without changing any fold or diamond. The
bridge incidence graph is a union of directed paths and each component
contains at most one folded base. Keep that possibly marked base loop fixed
and propagate in both directions, or choose an arbitrary root when there is
no anchor. Only bitransit loops change, hence zero detection persists; no
diamond vertex carries a loop. Simultaneously, diamonds are scalar, bridge
equalities are literal, noncritical folds have return `r²`, and critical
folds have the scalar-normalized return `r²` or `r²+r³`.

Evidence:

- [Anchored propagation in the triangular correction order](notes/2026-08-26-035724-characteristic-two-corrections-are-triangular.md), Proposition 162.

Dependencies: 34, 44, 45, 55, 61

### 63. Cubic marks relocate to a semi-normed marked base category

Status: proved/agent

Statement: In characteristic two, let `Y` be the critical folded sites whose
zero-seam normalized return is `r²+r³`. At every site in `Y`, change the
first cycle arrow by `β*=β+rβ`. This makes the return `r²` and replaces the
singular zero seam by the single nonzero binomial law `δβ*=δrβ*`; all other
singular pairs remain zero. Rewriting a marked seam inserts one radical loop,
so finite radical nilpotence terminates every rewrite at zero or at a stable
path of `P`. One evaluated stable path per nonzero ray therefore forms a
semi-normed basis. Its associative base category `P_Y` has associated ray
category `P`, and `A≅k_cP_Y` for a scalar `2`-cocycle `c`.

Evidence:

- [Exact local relocation, terminating seam rewrite, and basis proof](notes/2026-08-26-041023-cubic-marks-relocate-to-a-seam-rewrite.md), Proposition 163.

Dependencies: 29, 30, 31, 32, 36, 42, 43, 56, 58, 60, 61, 62

### 64. Fold loops are absent from nondeep essential coordinates

Status: proved/agent

Statement: The base loop of a completed folded carrier cannot occur exactly
once on one side of a nondeep essential contour.  In the distinct-endpoint
simple-side case the exact carrier is a loopless diamond; in the equal-endpoint
case order-two fold uniqueness and ray cancellation force two loop
occurrences.  In the remaining bridge case, a bridge arrow incident with the
folded base and having nonzero loop product combines with the first or last
fold-cycle arrow and two loop occurrences to form a cleaving affine `D̃₄`
source.  The statement does not exclude an occurrence in a deep essential
contour.

Evidence:

- [Nondeep contour exhaustion and affine-star proof](notes/2026-08-26-043639-fold-loops-are-nondeep-inessential.md), Proposition 164.
- [Exact affine-Cartan and source/sink factor-condition certificate](../../experiments/normalization-form-theory/fold_loop_nondeep_essentiality.py).

Dependencies: 29, 31, 35, 42, 43, 48, 56

### 65. The deep fold external local algebra is representation-infinite

Status: proved/agent

Statement: Over every algebraically closed field, the three-object algebra
with arrows `r:b→b`, `e:b→x`, `l:x→b`, `d:z→x` and left-to-right relations
`le=lre=lr²=r²e=r³=dlr²=0`, `el=r²`, has dimension `12` and is
representation-infinite.  It has an explicit integral indecomposable module
of dimension vector `(14,11,5)`: exact commutant elimination has `288` unit
pivots and a `54`-element integral kernel basis whose endomorphisms have one
common diagonal scalar and acyclic off-diagonal support in every
characteristic.  Since the module has dimension
`30=max(2·12,30)`, Bongartz's independently sourced finite-type
missing-length criterion applies.  The claim does not yet derive this local
algebra from an arbitrary external morphism at a folded carrier.

Evidence:

- [Uniform local-algebra and triangular-commutant proof](notes/2026-08-26-052226-deep-fold-external-local-algebra-is-infinite.md), Proposition 165.
- [Exact integral normal-form and module certificate](../../experiments/normalization-form-theory/deep_fold_external_obstruction.py).
- [Computation manifest and expected output](../../results/normalization-form-theory/deep_fold_external_obstruction.md).
- K. Bongartz, *Indecomposables live in all smaller lengths*,
  arXiv:0904.4609v2, TeX lines 76--83 and 1963--1965.

Dependencies: none

### 66. An external morphism cannot cross a folded base loop

Status: proved/agent

Statement: Let `r:b→b` be the base loop of a completed order-two folded
carrier in the ray category of a basic finite-dimensional
representation-finite algebra.  If `z` lies outside its cycle support, then
`P(z,b)r=0` and, dually, `rP(b,z)=0`.  If an incoming product survived, a
full generator would have the forced form `dl` through a nonbase cycle
vertex, with `dlr≠0`.  Two four-edge alternating-chain arguments protect
`l` and `dlr` from lower factorizations.  Claims 59 and 63 then give, in
every characteristic, a factor-closed twelve-ray quotient of the
three-idempotent corner which is exactly the representation-infinite algebra
of claim 65.  Representation-finiteness of idempotent corners is proved
directly by coinduction.  This claim does not yet assert the lateral
vanishing between a nonbase folded vertex and an outside object.

Evidence:

- [Terminal-arrow, two-chain, and factor-closed-corner proof](notes/2026-08-26-054559-an-external-entrance-cannot-cross-a-fold-loop.md), Proposition 166.
- [Affine-`D̃₄` source/sink factor certificate](../../experiments/normalization-form-theory/fold_loop_nondeep_essentiality.py).
- [Uniform local-algebra certificate](../../experiments/normalization-form-theory/deep_fold_external_obstruction.py).

Dependencies: 21, 28, 31, 32, 34, 35, 42, 59, 63, 64, 65

### 67. The deep fold lateral local algebra is representation-infinite

Status: proved/agent

Statement: Over every algebraically closed field, the three-object algebra
with arrows `r:b→b`, `e:b→x`, `l:x→b`, `d:z→x`, `a:x→z` and
left-to-right relations
`le=lre=lr²=r²e=r³=dlr=ad=da=0`, `el=r²`, has dimension `14` and
is representation-infinite.  It has an explicit integral indecomposable
module of dimension vector `(13,11,7)`: its `463×339` commutant system has
`277` unit pivots and a complete `62`-element integral kernel basis with one
common diagonal scalar and acyclic off-diagonal support in every
characteristic.  Its length `31` yields an indecomposable of length `30` by
Bongartz's smaller-length theorem, contradicting the finite-type missing
length `max(2·14,30)=30`.  The claim does not yet derive this quotient from
an arbitrary lateral morphism at a folded carrier.

Evidence:

- [Uniform local-algebra and triangular-commutant proof](notes/2026-08-26-060828-deep-fold-lateral-local-algebra-is-infinite.md), Proposition 167.
- [Exact integral normal-form and module certificate](../../experiments/normalization-form-theory/deep_fold_lateral_obstruction.py).
- [Computation manifest and expected output](../../results/normalization-form-theory/deep_fold_lateral_obstruction.md).
- K. Bongartz, *Indecomposables live in all smaller lengths*,
  arXiv:0904.4609v2, TeX lines 36--38, 76--83, and 1963--1965.

Dependencies: none

### 68. A direct external entrance forbids a lateral fold exit

Status: proved/agent

Statement: Let `r:b→b` be the base loop of a completed order-two folded
carrier, let `x` be a nonbase carrier vertex, and let `z` be outside the
carrier.  If the three-idempotent corner has a relative arrow `g:z→b`, then
`P(x,z)=0`.  Assuming a lateral arrow `a:x→z`, the separated graph forces the
exact five-arrow relative quiver `r,e,l,g,a`.  According as `ea` is nonzero or
zero, a factor-closed quotient is one of two explicit eleven-dimensional
algebras.  Seven- and nine-occurrence bound categories have integral
two-sided Hom-bifunctor retractions into these quotients; positive null-vector
dimension counts prove both sources representation-infinite over every
algebraically closed field.  The dual statement also holds.

Evidence:

- [Separated-quiver reduction, factor-closed quotients, and occurrence proof](notes/2026-08-26-063705-a-direct-fold-entrance-forbids-a-lateral-exit.md), Proposition 168.
- [Integral normal-form, Hom-retraction, and null-vector certificate](../../experiments/normalization-form-theory/deep_fold_direct_obstructions.py).
- [Computation manifest and expected output](../../results/normalization-form-theory/deep_fold_direct_obstructions.md).

Dependencies: 32, 34, 42, 59, 63, 64, 66

### 69. Completed folded carriers satisfy full lateral isolation

Status: proved/agent

Statement: Let `r:b→b` be the base loop of a completed order-two folded
carrier, let `x` be any nonbase carrier vertex, and let `z` lie outside the
carrier.  Then
`P(z,b)≠0` implies `P(z,b)r=0=P(x,z)`; dually,
`P(b,z)≠0` implies `rP(b,z)=0=P(z,x)`.  In the no-direct-arrow branch the
full entrance is forced to be `dl` and a putative exit gives the exact
relative quiver `r,e,l,d,a` with separated graph `A₆`.  Twelve factor-closed
rays yield an explicit twelve-dimensional quotient.  A nine-occurrence bound
category has a positive null vector with representation-variety dimension
`73` and orbit dimension at most `72`, and its integral Hom-bifunctor map
retracts after `237` naturality equations.  Thus the quotient is
representation-infinite in every characteristic.

Evidence:

- [No-direct reduction and full lateral isolation](notes/2026-08-26-063706-folded-carriers-are-laterally-isolated.md), Proposition 169.
- [Integral normal-form, Hom-retraction, and null-vector certificate](../../experiments/normalization-form-theory/deep_fold_lateral_minimal_obstruction.py).
- [Computation manifest and expected output](../../results/normalization-form-theory/deep_fold_lateral_minimal_obstruction.md).

Dependencies: 32, 34, 42, 59, 63, 64, 66, 68

### 70. Folded base loops are not essential arrows

Status: proved/agent

Statement: The base loop `r` of a completed order-two folded carrier does not
occur exactly once on one side of any essential contour.  Claim 64 handles
nondeep contours.  For a deep contour `(w,ru)`, claim 66 confines `u` to the
folded support and claim 69 confines `w`; a base-to-base outside detour would
give an affine `D̃₅` separated graph.  The only primitive nonzero comparison
inside the completed support is the fold contour `U=r²`, where the loop occurs
twice.  The terminal-loop statement is dual.

Evidence:

- [Deep support confinement and primitive fold comparison](notes/2026-08-26-064520-fold-loops-are-not-essential-arrows.md), Proposition 170.

Dependencies: 35, 42, 64, 66, 69

### 71. Marked scalar holonomy is exact and Aim I holds in every characteristic

Status: proved/agent

Statement: For every marked base category `P_Y` constructed in claim 63,
every `k×`-valued scalar `2`-cocycle is a coboundary.  First kill the one
extra seam comparison `δβ=δrβ` at each marked site by a weight on its private
fold loop.  Restrict the corrected contour function to `P`; the
support-controlled Roiter correction of claim 37 can be supported on
essential arrows, so claim 70 lets it fix all marked loops and hence preserve
the seam comparisons.  Claim 63's terminating rewrite says these old
comparisons and marked seams generate all path comparisons of `P_Y`.
Therefore `A≅k_cP_Y` improves to `A≅kP_Y`.  Rescaling preserves the ray and
radical filtrations, so every algebra in the primary scope has a normed
multiplicative basis compatible with every radical layer in arbitrary
characteristic.  This completes campaign Aim I; claims 72--74 supply the
separate invariance, classification, and realization of the marked set `Y`.

Evidence:

- [Protected-loop correction and marked cocycle proof](notes/2026-08-26-064521-marked-scalar-holonomy-is-exact.md), Proposition 171.

Dependencies: 28, 35, 37, 63, 70

### 72. Every critical-fold subset defines an associative marked base

Status: proved/agent

Statement: Let `R(P)` be the intrinsic set of completed order-two folds with
nonzero inserted seam ray `δrβ`.  For every subset `Y⊆R(P)`, replace the ray
zero seam by the local stem law `δβ=δrβ`.  Distinct folds are vertex-disjoint,
and claims 66 and 69 kill all four mixed associativity cases involving an
outside morphism.  The resulting `P_Y` is an associative uniserial base
category with the same objects and morphisms as `P`, and
`ray(kP_Y)=P`.  Thus every subset is compatible at the categorical level.
Representation-finiteness of every `kP_Y` is the separate content of claim
74.

Evidence:

- [Local stem law, mixed associativity, and ray recovery](notes/2026-08-26-065346-every-marked-subset-has-an-associative-base.md), Proposition 172.

Dependencies: 35, 38, 42, 63, 66, 69

### 73. The marked subset is the complete invariant among realizable forms

Status: proved/agent

Statement: In characteristic two, every representation-finite marked form
`(B,i)` of `P` is equivalent to a unique `(kP_Y,id_P)`, where `Y⊆R(P)` is
the set of folds whose two seam-arrow rays have nonzero product in `B`.  The
empty subset is exactly the standard form.  Two realizable unmarked forms
`kP_Y,kP_Z` are isomorphic exactly when an automorphism of `P` sends `Y` to
`Z`.  Therefore marked forms are classified by the realizable subsets and
unmarked forms by their `Aut(P)`-orbits; claim 74 proves that every subset is
realizable in the required representation-finite sense.

Evidence:

- [Intrinsic seam test, completeness, uniqueness, and automorphism orbits](notes/2026-08-26-065347-the-marked-subset-is-the-complete-form-invariant.md), Proposition 173.

Dependencies: 38, 60, 61, 62, 63, 71, 72

### 74. Every marked subset is representation-finite

Status: disputed (proof route below failed due to the `k r³` kernel defect found in `normalization-form-refactor/notes/2026-08-26-155330-ar-grade-standard-fiber-and-open-deformation.md`; representation-finiteness of marked fibres is instead proved without a dimension-vector bijection in `normalization-form-refactor:30` and `multiplicative-basis-conceptual-proof:2` / `hexagon:2610.00505v1`)

Statement: Let `P` be the ray category of a basic finite-dimensional
representation-finite algebra in characteristic two.  If two subsets of
`R(P)` differ at one completed fold, then their marked linearizations have a
dimension-vector-preserving bijection on indecomposable modules and hence
the same representation type.  Quotient both forms by the private maximal
ideal `k r³`; the triangular change `δ↦δ+δr` identifies the quotients.
Full fold isolation makes `k r³` a two-sided radical-annihilated simple
ideal, and every base-to-base context of the changed seam contains two
complete returns and is therefore zero by `r⁴=0`.  A directly proved
`Ext¹`-orbit comparison then identifies indecomposables.  Starting with the
known representation-finite form and toggling the finite symmetric
difference proves that `kP_Y` is representation-finite for every
`Y⊆R(P)`.

Evidence:

- [Private-socle quotient and extension-orbit proof](notes/2026-08-26-072511-one-mark-socle-change-preserves-finite-type.md), Proposition 174.

Dependencies: 32, 35, 42, 63, 66, 69, 72, 73

### 75. Conceptual normalization and characteristic-two form theorem

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra, with
`P=ray(A)`.  Then `A` has a normed multiplicative basis compatible with all
radical layers.  If `char(k)≠2`, then `A≅kP`.  If `char(k)=2`, the
intrinsic critical completed folds form a finite set `R(P)`; every subset
`Y⊆R(P)` defines an associative representation-finite marked form `kP_Y`
with ray category `P`, every representation-finite marked form is uniquely
of this kind, the empty subset is standard, and unmarked isomorphism classes
are the `Aut(P)`-orbits on the full power set of `R(P)`.  The categorical
basis yields an explicit normed basis for arbitrary algebras in the same
Morita class by decorated block matrix units.

Evidence:

- [Integrated defect, carrier, correction, scalar, and form proof](notes/2026-08-26-073423-conceptual-normalization-and-form-theorem.md), Theorem 175.

Dependencies: 59, 71, 72, 73, 74

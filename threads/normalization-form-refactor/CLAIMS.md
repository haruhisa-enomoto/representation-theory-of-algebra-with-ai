# Durable claims: formalization-ready normalization and form theory

### 1. Orthogonal radial deformations preserve rays and filtered bases

Status: proved/agent

Statement: Let `C` be a finite distributive locally based `k`-category with a
normed multiplicative basis `B`. Let `(η_i)` be a finite family of normalized,
endpoint-trivial, radial Hochschild `2`-cocycles which is strongly orthogonal:
all left and right nested pairs of cochains vanish. Then any scalar linear
combination defines an associative category on the same vector spaces. Every
such deformation has ray category canonically isomorphic to `ray(C)`. If the
cochains have disjoint zero support on `B` and a subset is activated with
coefficients zero or one, then `B` remains a normed multiplicative basis and
`B∩rad^n` is a basis of every radical power.

Evidence:

- [Orthogonal radial deformation theorem](notes/2026-08-26-091419-orthogonal-radial-deformations.md), Propositions 1, 3, and 4.

Dependencies: none

### 2. Filtered correction systems have only order-two residues

Status: proved/agent

Statement: Let a finite ordered correction system have ordinary blocks with
unit affine pivots and fold blocks whose exact current-block gauge is
`(b,z)↦(b+d−2c,z+s d)`, where admissible states have `z=0`, `s∈{0,1}`, and
moves affect only their own or later blocks. Assume also that every nonzero
fold coordinate can be diagonally rescaled to one without changing earlier
blocks. Then all ordinary and noncritical coordinates clear over every field;
critical coordinates clear when `2≠0`; and in characteristic two every state
has a normal form supported by a subset of the critical blocks, with value one
on that subset.

Evidence:

- [Filtered gauge elimination theorem](notes/2026-08-26-092344-filtered-gauge-elimination.md), Proposition 1.

Dependencies: none

### 3. Zero paths and deep contours normalize simultaneously

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be a finite-dimensional
split-basic representation-finite `k`-algebra, with `P=ray(A)`. There is one
choice of ordinary representatives of all irreducible ray arrows such that an
arbitrary quiver path evaluates to zero exactly when its product in `P` is
zero. For the same choice, the values of the two sides of every deep contour
are nonzero scalar multiples.

Evidence:

- [Fresh formal-proof import audit](notes/2026-08-26-092922-certified-zero-detection-and-endpoint-reduction.md), Sections 1 and 3.
- `CriticalFigure16Quotient.exists_zeroDetectingLift_scalar_on_deep_contours`
  in `formalization/cartan_determinant`.

Dependencies: none

### 4. Nondeep essential contours have three coarse endpoint forms

Status: proved/agent

Statement: In the ray category of a finite-dimensional split-basic
representation-finite algebra over an algebraically closed field, every
nondeep essential contour, modulo proper contextual interlacement and exchange
of its sides, has one of three forms: one side is simple; the sides are a
positive source power followed by a full-Hom generator and that generator
followed by a positive target power; or both sides lie at one object and are
interlaced with paths representing the same positive local corner-power ray.
This is only an endpoint reduction and asserts no completed carrier,
disjointness, or correction theorem.

Evidence:

- [Fresh formal-proof import audit](notes/2026-08-26-092922-certified-zero-detection-and-endpoint-reduction.md), Sections 2 and 3.
- `IsBGRSNonDeepEssentialContour.exists_section27_reducedInput` in
  `formalization/cartan_determinant`.

Dependencies: none

### 5. Gain graphs separate ordinary correction cycles from power blocks

Status: proved/agent

Statement: Let `Γ` be a finite connected directed multigraph with gains
`g_e∈k×`, and let `(d_Γx)_e=x_{h(e)}−g_e x_{t(e)}`. If
`c=|E|−|V|+1`, then `dim coker d_Γ=c` when every closed-walk holonomy is one
and `dim coker d_Γ=c−1` otherwise. Hence an ordinary component has zero
cokernel precisely when it is a tree or an unbalanced unicycle; the latter
has a unit pivot over `k` and leaves no characteristic residue. A repeated
corner-power port is a separate block: the linearization of
`r↦r+t r²` on `r^q` is multiplication by `q` in the next radical layer. In
particular, the coefficient two comes from a repeated square, not from an
ordinary signed circuit.

Evidence:

- [Gain-incidence normal form and power-block separation](notes/2026-08-26-095651-gain-graph-normal-form.md), Proposition 1, Corollary 2, and Section 2.

Dependencies: none

### 6. Representation-finiteness excludes closed alternating ray chains

Status: proved/agent

Statement: The primitive-projective ray category of a finite-dimensional
split-basic representation-finite algebra over an algebraically closed field
has no closed or infinite alternating ray chain, where each step alternates
target-factorization and source-factorization incomparability. Conversely, an
explicit closed chain forces infinitely many pairwise nonisomorphic
finite-dimensional indecomposable modules.

Evidence:

- [Fresh formal-proof import audit](notes/2026-08-26-093730-certified-closed-ray-chain-exclusion.md).
- `RayCategory.hasNoInfiniteRayChain_of_isRepresentationFinite` in
  `formalization/cartan_determinant`.

Dependencies: none

### 7. Zero-preserving correction has one exact relative obstruction

Status: proved/agent

Statement: Let `D:G→C` and `Z:G→W` be linear maps of vector spaces with `D`
surjective. For `c∈C`, the class of `Zg` in `W/Z(ker D)`, where `Dg=c`, is a
well-defined linear obstruction `θ(c)`. Its kernel is exactly `D(ker Z)`, so
`C/D(ker Z)≅im θ⊆W/Z(ker D)`. Hence every contour correction can be made
while preserving all zero constraints exactly when `Z(ker D)=Z(G)`.

Evidence:

- [Relative correction exact sequence](notes/2026-08-26-094041-relative-correction-exact-sequence.md), Lemma 1 and Proposition 2.

Dependencies: none

### 8. Contour exactness holds for every abelian coefficient group

Status: proved/agent

Statement: Let `P` be a finite ray category with cancellation, no infinite
alternating ray chain, and relevant endpoint valency at most three. Every
contour function on `P` with values in an arbitrary abelian group is an arrow
coboundary. In particular, for the ray category of a finite-dimensional
split-basic representation-finite algebra over an algebraically closed field,
the unrestricted additive correction map is surjective at every radical
layer and every multiplicative scalar contour function is exact.

Evidence:

- [Coefficient-independent contour-exactness proof and formal-source audit](notes/2026-08-26-094327-coefficient-independent-contour-exactness.md).
- `contourFunctionCohomologyVanishes_of_noInfiniteRayChain` in
  `formalization/cartan_determinant` for the formally checked unit-group
  instance.

Dependencies: 6

### 9. Finite-type correction bimodules have forest graded support

Status: proved/agent

Statement: Let `𝒜,𝒴` be finite Krull--Schmidt `k`-categories over an
algebraically closed field, with residue division algebra `k` at every
indecomposable, and let `C` be a finite-dimensional `𝒴`--`𝒜` bimodule whose
category of elements has finite representation type. For the two-sided
radical filtration `Fⁿ⁺¹C=(rad 𝒴)FⁿC+FⁿC(rad 𝒜)`, every endpoint component
of `Lₙ=FⁿC/Fⁿ⁺¹C` has dimension at most one, and the bipartite support graph
of every `Lₙ` is a forest. Consequently every gain-incidence correction
subsystem supported in one such layer has an ordered list of unit pivots and
is surjective; higher-degree feedback is then cleared by Claim 2.

Evidence:

- [Finite-type bimodule forest theorem](notes/2026-08-26-100455-finite-type-bimodule-forests.md), Lemma 1, Propositions 2--3, and Corollary 4.

Dependencies: 2 for the filtered nonlinear consequence only

### 10. Forest gauges relocate all collision defects to zero products

Status: proved/agent

Statement: Let a finite correction layer have gauge variables at the vertices
of a forest. Let collision rows be its ordinary gain-incidence edges
`c_e↦c_e+x_h−g_ex_t`, with `g_e∈k×`, and let permitted zero-product rows be
boundary edges with one gauge endpoint. Then a gauge kills every collision
row simultaneously; one freely chosen root value determines the solution on
each collision component, and only zero-product boundary labels may remain.
The same conclusion holds through a finite radical filtration when a
degree-`n` gauge fixes lower degrees and may affect higher degrees
arbitrarily. Repeated-input self-rows are excluded from the statement.

Evidence:

- [Labelled forest relocation theorem](notes/2026-08-26-101054-labelled-forest-relocation.md), Propositions 1--2.

Dependencies: 9 for application to finite-type separated correction systems

### 11. Every nondeep repeated-port carrier has one order-two block

Status: proved/agent

Statement: In the ray category of a basic finite-dimensional
representation-finite algebra over an algebraically closed field, every
primitive ramified two-port form `ρ^qg` versus `gσ` with `q>1` collapses to a
one-object power form, and every nondeep essential power form has exponent
two. If its other closed side is `u=βu′δ`, then
`δβ=0`, `ρ³≠0`, and `ρ⁴=0`. Every lifted return is therefore
`Aρ²+Bρ³`, `A≠0`; the cubic coefficient clears when `2` is invertible and
has exactly zero/nonzero normal forms in characteristic two. This is a local
repeated-block theorem and does not assert completed support or isolation.

Evidence:

- [Repeated-port order-two theorem and fresh affine audit](notes/2026-08-26-101804-repeated-ports-are-order-two.md), Sections 1--5.

Dependencies: 4, 5

### 12. Repeated ports realize the exact fold correction matrix

Status: proved/agent

Statement: At a repeated-port site of Claim 11, choose the zero-detecting lift
and write `u=βu′δ`, `δβ=0`, and `U=r²+b r³`, with `r⁴=0`.  The zero pair
`(δ,β)` is critical exactly when the intrinsic inserted seam ray `δρβ` is
nonzero.  The same-ray changes `r↦r+c r²` and `β↦β+d rβ` act on the return
and scalar seam coordinates by the exact matrix
`(b,z)↦(b+d−2c,z+εd)`, where `ε=1` precisely at a critical site.  There are
no higher remainders.  A diagonal ray rescaling sends `b` to `b/a` for any
`a∈k×`, so every nonzero residue can be normalized to one.  This is the
concrete fold block of Claim 2, without a claim of completion or isolation.

Evidence:

- [Repeated-port exact correction block](notes/2026-08-26-103330-repeated-port-exact-correction-block.md), Sections 1–2.

Dependencies: 2, 3, 11

### 13. Endpoint ports localize ordinary correction to tree transport

Status: proved/agent

Statement: For every nonzero ray generator `μ:x→y` in a basic
representation-finite algebra over an algebraically closed field, its
effective endpoint algebra is a truncated polynomial ring and at least one
endpoint controls all generators of its ray by unit multiplication.  A
one-sided transport has a positive ramification exponent, these exponents
multiply, and every edge of a nonzero closed transport returning to one
radical layer has exponent one and is bitransit.  Along a path, unit changes
flow to inward endpoint-port sinks; an inclusion-minimal conflict contracts
through a bitransit chain to one binary expression `μuν`.  Its linearization
is the Fox occurrence derivative: distinct occurrences give ordinary field
gains, whereas a repeated occurrence gives its integer multiplicity.
Acyclic bitransit port systems normalize by propagation from one root.

Evidence:

- [Endpoint-port localization and tree transport](notes/2026-08-26-104814-endpoint-port-localization.md), Propositions 1–2 and Sections 2–4.
- Jans, *On the Indecomposable Representations of Algebras*, Theorem 2.1 and
  Lemma 2.3, for the endpoint ideal-chain input used in Proposition 2.

Dependencies: none

### 14. The socle defect has a one-way binary relation filtration

Status: proved/agent

Statement: Let `B` have a normed multiplicative basis and let
`A→B=A/S`, `S=kω⊂rad A`, be a minimal two-sided socle extension.  The
complete basis-lifting obstruction is a linear functional `φ` on the kernel
`R` of the binary multiplication table.  Canonically,
`R=Z⊕⊕_{g≠0}C_g`, where `Z` is spanned by zero products and `C_g` consists
of differences between products with common output `g`.  The space `Z` is a
two-sided subbimodule; radical multiplication sends `C_g` to a collision
with strictly deeper output or into `Z`, so `R/Z` is two-sided nilpotent.
The functional annihilates all radical whiskers and factors through
`H₂(bar(B))≅I/(Q⁺I+IQ⁺)`.  The basis lifts exactly when `φ` vanishes on
all collision fibres and has one common nonzero value on its zero columns.

Evidence:

- [Binary relation filtration and primitive core](notes/2026-08-26-105202-binary-relation-filtration.md), Propositions 1–4.

Dependencies: none

### 15. Mesh correction obstructions are balanced path-rotation cycles

Status: proved/agent

Statement: Let `Γ` be a finite square-free translation quiver with scalar
mesh polarization and graded mesh category `C`.  At every correction order
`m≥2`, the linear map from degree-`m` changes of arrow representatives to
degree-`m+1` mesh defects has a free gain-incidence presentation whose
vertices are literal paths `w:τx→x` of length `m+1` and whose edges rotate the
last arrow of `w` to its translated mate at the beginning.  Every free
component is a path or a cycle.  After the mesh relations among paths are
imposed, the actual cokernel is a quotient of the direct sum of the
one-dimensional residues of the balanced rotation cycles.  Hence boundaries,
trees, and unbalanced cycles have unit pivots, and every possible mesh
correction obstruction is supported on a balanced periodic rotation path.  A
fixed one-vertex rotation has derivative equal to the sum of its two incidence
coefficients, hence multiplication by two after equal normalization.

Evidence:

- [Mesh feedback as path rotation](notes/2026-08-26-113347-mesh-feedback-path-rotation.md), Sections 1–5.
- Bongartz--Gabriel, *Covering Spaces in Representation-Theory*, §3.3 and the
  proof of §3.6, for the independently sourced square-free AR input.

Dependencies: 5 for the gain-cycle calculation

### 16. Stable type-D mesh residues are characteristic-two twisted necklaces

Status: proved/agent

Statement: Let `C_s` be the scalar-polarized mesh category of
`ℤD_n/⟨τ^s⟩`, `n≥4`, and let `D_d` be the degree-`d` mesh correction map
from arrow changes by parallel paths of length `d−1` to mesh defects of path
length `d≥3`.  Put `q_D=floor((n−2)/2)`.  Then `coker D_d` is
one-dimensional exactly when `char(k)=2`, `d=4ℓ`,
`1≤ℓ≤q_D`, and `2ℓ≡1 mod s`; it is zero otherwise.  The surviving line is
the `ℓ`-th power of the four-step necklace joining the two short arms of
`D_n`.  In particular, for `n=3m`, period `2m−1` has one residue in length
`4m` in characteristic two, while period `4m−2` has none.  This is a stable
mesh-cover theorem and does not yet assert survival across an inserted
projective configuration.

Evidence:

- [Type-D mesh residues as twisted necklaces](notes/2026-08-26-121255-type-d-rotation-necklaces.md), Sections 1--3.
- Berger--Taillefer, *Koszul calculus of preprojective algebras*,
  arXiv:1905.07906v2, source lines 950--1030, 1610--1755, and 1855--1880,
  as an independent exact comparison with the reconstructed necklace
  calculation.

Dependencies: 15 for the path-rotation presentation

### 17. The exceptional necklace has cubic projective shadow

Status: proved/agent

Statement: Let `m≥2`, `σ=τ^(2m−1)`, and let `C` be a `σ`-stable
configuration in `ℤD_{3m}`.  In the projective subcategory of the standard
configuration quotient, the unique special-arrow orbit is a completed
critical fold with loop `r`, ordinary return `u=r²`, zero seam, nonzero
inserted seam, `r³≠0`, `r⁴=0`, and `kr³` in the two-sided socle.  Replacing
the return by `u=r²+a r³` gives an associative finite-dimensional
selfinjective representation-finite algebra with the same ray category and
stable Auslander--Reiten quiver.  All parameters clear when `2` is
invertible; in characteristic two there are exactly the distinct relative
forms `a=0,1`.  The difference class is the projective restriction of the
unique twisted necklace `γ_m` of Claim 16.  Thus that necklace survives every
permitted projective configuration and is exactly the completed fold block of
Claims 11--12.

Evidence:

- [The exceptional necklace has cubic projective shadow](notes/2026-08-26-124153-necklace-projective-shadow.md), Sections 1--5.
- Bongartz, *On representation-finite algebras and beyond*,
  arXiv:2305.17418v1, source lines 2533--2630 and 2727--2778, only for the
  independently constructed standard configuration corner.

Dependencies: 11, 12, 16

### 18. Every minimal rotation carrier is a repeated square

Status: open; the submitted proof failed independent audit

Statement: For a basic finite-dimensional representation-finite algebra over
an algebraically closed field, every support-minimal nonzero class in the
zero-preserving relative correction quotient is, after contraction of
bitransit endpoint transport, a repeated-square block.  Indeed, a balanced
rotation cycle with distinct endpoint-port labels is a closed alternating
ray chain and is impossible; a shortest repeated port is a primitive corner
power, whose exponent is two by Claim 11.  Thus there is no ordinary
distinct-port correction carrier, and every minimal failure has the exact
fold matrix and local relations of Claim 12.

Evidence:

- [Minimal rotation carriers are repeated squares](notes/2026-08-26-125348-rotation-port-dichotomy.md), Sections 1--4.

Dependencies: 3, 6, 7, 8, 11, 12, 13, 15

### 19. The filtered correction system has a fold-block basis

Status: open; the submitted proof failed independent audit

Statement: For a basic finite-dimensional representation-finite algebra `A`
over an algebraically closed field, every radical-order zero-preserving
correction cokernel has a basis represented by pairwise base-distinct
repeated-square folds; all remaining current-layer rows and columns are unit
pivots, and all cross-layer effects move to strictly larger radical depth.
Therefore the complete filtered correction system admits the elimination of
Claim 2.  The algebra `A` has a normed multiplicative basis compatible with
every radical power, and `2≠0` implies `A≅k ray(A)`.  In characteristic two
the surviving chosen cokernel coordinates can be transferred to marked
seams.  This does not yet prove that all geometric critical fold lines survive
independently of mesh consequences, so it does not yet define the intrinsic
site set `R(P)` or construct every marked form.

Evidence:

- [The global correction system is a forest of fold blocks](notes/2026-08-26-131424-global-correction-forest.md), Sections 1--5.
- [`D̃₅` common-base exact Cartan check](../../experiments/normalization-form-theory/three_point_base_loop_shapes.py), freshly rerun for the Section 2 local witness.

Dependencies: 2, 3, 7, 8, 12, 13, 14, 15, 18

### 20. Local fold detectors make all critical sites independent

Status: open; the submitted proof failed independent audit

Statement: In characteristic two, let `b_x` be the cubic-return coordinate
and `z_x` the seam coordinate of a critical square fold at base `x`.  After
ordinary tree pivots and passage to the primitive-relation quotient, the
functional `κ_x(b_x,z_x)=b_x−z_x` annihilates every global zero-preserving
correction: transported cycle-port changes contribute `(d,d)`, and the base
port contributes `(-2c,0)`.  The detectors have Kronecker values on the
normalized fold residues.  Hence no primitive or mesh consequence kills a
critical line or identifies two lines, and the characteristic-two correction
cokernel is canonically `⨁_{x∈R(P)}kq_x`, where `R(P)` is the intrinsic finite
set of critical fold bases.  This isolation statement does not require the
full folded quiver supports to be vertex-disjoint.

Evidence:

- [Local fold detectors prove global independence](notes/2026-08-26-132202-fold-residue-detectors.md), Sections 1--5.

Dependencies: 12, 13, 14, 15, 18, 19

### 21. Every subset has an associative partial-stem form

Status: open; the submitted proof failed independent audit

Statement: Assume `char(k)=2`, let `P` be a representation-finite ray
category, and let `R(P)` be the critical fold sites of Claim 20.  For every
`Y⊆R(P)`, the ray-basis table which keeps every nonzero ray product and, at a
marked middle base `x`, replaces a zero product `pq` by `pr_xq` exactly when
that inserted product is nonzero, is associative.  A support-minimal
associator is a binary-cut rotation carrier: distinct ports give a forbidden
closed alternating ray chain, while a repeated port contracts to one square
fold, whose marked table is the basis-change form of Claim 17.  The resulting
category `P_Y` has ray category `P` and a normed basis compatible with every
radical power.  Every form with ray category identified with `P` is
relatively isomorphic to exactly one `P_Y`.

Evidence:

- [Every subset has an associative partial-stem form](notes/2026-08-26-133241-partial-stem-associativity.md), Sections 1--6.

Dependencies: 1, 6, 11, 12, 13, 14, 17, 18, 19, 20

### 22. Every critical fold cubic is a global socle line

Status: open; the finite certificates have narrower scope than the statement

Statement: For every critical fold base `x∈R(P)`, the support-minimal square
carrier completes to a simple oriented return cycle with an actual base loop
`r`, and `S_x=kr³` is a simple two-sided socle ideal.  The only filtered
isolation input is bounded: failure of an external annihilation product gives
a factor-closed 12-dimensional quotient with a certified 30-dimensional
indecomposable, contradicting finite type.  The partial-stem forms preserve
`S_x`.  In characteristic two, the global triangular change `β↦β+rβ`
removes all marked seam contexts and changes only the closed return from
`u=r²` to `u=r²+r³`; hence forms differing at one site have a common quotient
by `S_x`.

Evidence:

- [Every critical fold cubic is a global socle line](notes/2026-08-26-134436-fold-cubics-are-global-socles.md), Sections 1--4.
- [Exact completion and affine occurrence certificate](../../experiments/normalization-form-theory/three_point_base_loop_shapes.py), freshly rerun.
- [Exact integral external-product obstruction](../../experiments/normalization-form-theory/deep_fold_external_obstruction.py), freshly rerun.
- Bongartz, *Indecomposables live in all smaller lengths*,
  arXiv:0904.4609v2, TeX lines 76--83 and 1963--1965, for the finite-type
  missing-length criterion.

Dependencies: 4, 6, 11, 13, 18, 19, 21

### 23. One fold toggle preserves finite representation type

Status: open; the common-socle mechanism is only conditionally supported

Statement: If `Y,Z⊆R(P)` differ at one critical fold, then the forms `P_Y`
and `P_Z` have a dimension-vector-preserving bijection between module
isomorphism classes which preserves and reflects indecomposability and their
Auslander--Reiten translation quivers.  In cubic coordinates they have a
common quotient by the simple socle `kr³`; their radical projective rows over
that quotient are identical away from the fold base and are identified at the
base by the involution `r²↦r²+r³`.  The resulting natural `Ext¹` comparison
identifies the extension-orbit classifications of modules.  Consequently one
toggle preserves representation-finiteness, and every `P_Y` is
representation-finite.

Evidence:

- [One fold toggle preserves all indecomposable modules](notes/2026-08-26-134635-one-toggle-preserves-finite-type.md), Sections 1--4.
- Bautista--Salmerón, *On non-standard algebras and their representations*,
  Arch. Math. 56 (1991), published pages 16--17, for an independent general
  comparison with the common-socle `Ext¹` mechanism; the needed specialization
  is reproved in the note.

Dependencies: 21, 22

### 24. Forms descend by ray automorphisms and bases amplify by matrix units

Status: open; the formal transport is conditional on Claims 19--23

Statement: The relative characteristic-two forms with ray category `P` are
the `P_Y`, and two are isomorphic without a fixed ray identification exactly
when their subsets lie in one `Aut(P)`-orbit.  For a nonbasic algebra
`A≅End_B(⊕_i(e_iB)^{n_i})ᵒᵖ`, matrix units tensored with the normed basis of
the basic algebra `B` form a normed multiplicative basis; its radical layers
are the corresponding matrix amplifications of `e_jrad^m(B)e_i`.  Morita
classes therefore have the basic form classification.  With fixed
multiplicity vector `n`, literal algebra isomorphism classes use the stabilizer
`Aut(P,n)`.

Evidence:

- [Automorphism descent and matrix-unit transport](notes/2026-08-26-134936-automorphisms-and-morita-transport.md), Sections 1--4.

Dependencies: 19, 20, 21, 23

### 25. Normalization, standardness, and all marked forms

Status: open; the submitted proof failed independent audit

Statement: Let `k` be algebraically closed and `A` a basic connected
finite-dimensional representation-finite `k`-algebra, with `P=ray(A)`.  Then
`A` has a normed multiplicative basis compatible with every radical power;
if `char(k)≠2`, then `A≅kP`; and if `char(k)=2`, the intrinsic critical-fold
set `R(P)` parametrizes relative forms by its full power set, every such form
is representation-finite, and unmarked forms are the `Aut(P)`-orbits.  For a
nonbasic algebra, matrix-unit amplification gives the normed basis and
radical layers explicitly; Morita classes retain the basic classification,
while literal isomorphism also records projective multiplicities.

Evidence:

- [The normalization and form theorem](notes/2026-08-26-135036-normalization-and-form-theorem.md), complete proof assembly.

Dependencies: 1--24

### 26. The normalization obstruction has a direct projective bar complex

Status: proved/agent

Statement: Let `B` be a basic normed category with finite ray basis `P`, and
let `A→B` be an extension by a one-dimensional minimal two-sided radical
ideal.  The lifted multiplication defect is a functional on the primitive
relation space `Rel(P)=I/(Q⁺I+IQ⁺)`.  This space splits intrinsically as the
zero-path fibre plus the direct sum of the reduced degree-zero homologies of
the nonzero path-factorization graphs.  At each layer of the finite
triangular same-ray substitution filtration, the legal projective gauge map
is the Fox occurrence derivative

```text
(D,Z):G→Rel₊(P)*⊕Rel₀(P)*.
```

The exact zero-preserving normalization obstruction is
`Rel₊(P)*/D(ker Z)`; when `D` is onto, Claim 7 identifies it with the image
in `Rel₀(P)*/Z(ker D)`.  This construction uses no AR mesh complex and does
not assert a carrier classification or constrained realization theorem.

Evidence:

- [The normalization obstruction has a direct projective bar complex](notes/2026-08-26-141925-direct-projective-correction-complex.md), Sections 1--5.

Dependencies: 7, 13, 14

### 27. Nondeep contours have one compatible literal normalization selector

Status: proved/agent

Statement: Let `A` be a basic finite-dimensional representation-finite
algebra over an algebraically closed field and put `P=ray(A)`.  Every
nondeep essential contour, modulo proper contextual interlacement, has one
of three exact reduced carriers: a completed order-two fold, a
loop-arrow-loop unramified bridge, or the explicit 21-path clean diamond.
Fold supports are vertex-disjoint; bridge incidence is a disjoint union of
directed paths with at most one fold anchor per path; and every diamond has
a private bitransit correction pair.  Starting from the zero-detecting lift,
if `char(k)≠2` one may correct first all diamonds, then all folds, and then
all bridge paths using only literal same-ray bitransit-arrow and loop
changes.  Zero detection is preserved and every nondeep contour becomes
scalar.  The theorem includes a human exhaustedness bridge for each exact
finite certificate and does not classify an abstract correction cokernel.

Evidence:

- [The nondeep normalization selector is certified away from two](notes/2026-08-26-143523-certified-nondeep-normalization-selector.md), Sections 1--7.
- Exact integral certificates under
  [`experiments/normalization-form-theory`](../../experiments/normalization-form-theory),
  with the commands and finite scopes recorded in Section 6 of the note.
- Bongartz--Gabriel, *Covering spaces in representation-theory*, published
  page 373, items 14 and 14 bis, only for the local two-simple corollary in
  the fold-base proof.

Dependencies: 3, 4, 6, 11, 12, 13

### 28. Representation-finite algebras are standard away from two

Status: proved/agent

Statement: Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra, with `P=ray(A)`.  If
`char(k)≠2`, the nonzero rays have representatives which, together with the
identities, form a normed multiplicative basis `B` of `A`; for every `n`,
`B∩rad(A)^n` is a basis of `rad(A)^n`; and the ray-basis map is an algebra
isomorphism `kP≅A`.

Evidence:

- [The selector gives a normed multiplicative basis away from two](notes/2026-08-26-143738-standardness-away-from-two-from-selector.md), Sections 1--3.

Dependencies: 3, 8, 27

### 29. Critical folds are isolated orthogonal deformations

Status: proved/agent

Statement: Let `P` be the ray category of a basic connected
representation-finite algebra over an algebraically closed field of
characteristic two.  The intrinsic critical completed folds are those with
zero seam `δβ`, order-two return `U=r²`, and nonzero inserted seam `δrβ`.
Every given algebra with ray category `P` is a scalar twist of one marked
category `P_Y`.  Each critical fold satisfies the full external isolation
laws

```text
P(z,b)r=0,  rP(b,z)=0,
P(z,b)≠0⇒P(x,z)=0,  P(b,z)≠0⇒P(z,x)=0
```

for outside `z` and nonbase carrier `x`.  Its stem correction is a normalized
radial Hochschild `2`-cocycle on `kP`; distinct stem cocycles are strongly
orthogonal.  Hence every subset gives an associative marked category `P_Y`
with normed ray basis, radical-layer compatibility, and ray category `P`.
Protected-loop contour exactness removes the scalar twist of the original
algebra, so normed multiplicative bases exist in characteristic two.

Evidence:

- [Critical folds are isolated orthogonal deformations](notes/2026-08-26-144916-marked-folds-are-orthogonal-deformations.md), Sections 1--6.
- Exact integral obstruction certificates and their tracked manifests under
  [`experiments/normalization-form-theory`](../../experiments/normalization-form-theory)
  and [`results/normalization-form-theory`](../../results/normalization-form-theory),
  with fresh outputs recorded in Section 6.
- Bongartz, *Indecomposables live in all smaller lengths*,
  arXiv:0904.4609v2, source lines 76--83 and 1963--1965, only for the
  finite-type missing-length criterion.

Dependencies: 1, 3, 8, 12, 27

### 30. The AR standard fiber and openness classify all marked forms

Status: proved/agent; independent regression audit passed

Statement: In characteristic two, let `P` be the ray category of a basic
representation-finite algebra and let `R(P)` be its critical-fold set.  The
AR-radical associated graded of the projective corner is isomorphic to `kP`;
Iyama's graded τ-category and realization theorems imply that `kP` is
representation-finite.  The strongly orthogonal fold cocycles form an affine
family through `kP`, and every nonzero coefficient with support `Y` is
isomorphic to `kP_Y`.  Gabriel openness and density of each coordinate torus
therefore imply that every `kP_Y` is representation-finite.  Relative marked
forms are uniquely the `kP_Y`, the empty subset is standard, and unmarked
basic forms are the `Aut(P)`-orbits on the full power set.  Decorated block
matrix units transport the normed basis and every radical layer to arbitrary
algebras in the same Morita scope; literal nonbasic isomorphism with fixed
multiplicity vector uses `Aut(P,n)`.

Evidence:

- [The AR-grade standard fiber and the open marked deformation](notes/2026-08-26-155330-ar-grade-standard-fiber-and-open-deformation.md), Sections 1--6.
- [Independent regression audit of the AR-grade repair](notes/2026-08-26-161147-independent-regression-audit-ar-grade-repair.md), complete PASS verdict.
- [Disputed one-fold transport and the surviving invariant/descent arguments](notes/2026-08-26-145233-fold-toggle-transport-and-form-classification.md), Sections 5--6 only; its finite-type transport is not used.
- Bretscher--Gabriel, *The standard form of a representation-finite algebra*,
  Lemma 1.4 on published pages 26--27, only for stable-path grade additivity.
- Iyama, *τ-Categories I: Ladders*, Theorems 5.2 and 9.2, and Iyama,
  *The relationship between homological properties and representation
  theoretic realization of artin algebras*, arXiv:math/0307392v1, source
  lines 677--699, for the independent graded-mesh realization.
- Gabriel, *Finite representation type is open*, LNM 488 (1975), 132--155;
  exact theorem statement and proof summary in Bongartz,
  arXiv:1301.4088v2, source lines 1378--1400.

Dependencies: 13, 29

### 31. Normalization, standardness, and all marked forms

Status: proved/agent; independent regression audit passed

Statement: Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra, with `P=ray(A)`.  Then
`A` has a normed multiplicative basis compatible with all radical layers;
if `char(k)≠2`, then `A≅kP`; and if `char(k)=2`, the intrinsic critical-fold
set `R(P)` parametrizes relative forms by its full power set, every such form
is associative and representation-finite, the empty set is standard, and
unmarked forms are the `Aut(P)`-orbits.  Decorated block matrix units give the
corresponding basis and radical layers in the nonbasic Morita scope.

Evidence:

- [The refactored normalization and form theorem](notes/2026-08-26-145420-normalization-and-form-theorem-refactored.md), including the five-package formalization interface and dependency audit.
- [The AR-grade standard fiber and the open marked deformation](notes/2026-08-26-155330-ar-grade-standard-fiber-and-open-deformation.md), which repairs the only defect found by the first independent audit.
- [Independent regression audit of the AR-grade repair](notes/2026-08-26-161147-independent-regression-audit-ar-grade-repair.md), complete closure verdict.

Dependencies: 1, 3, 4, 6, 8, 11, 12, 13, 27, 28, 29, 30

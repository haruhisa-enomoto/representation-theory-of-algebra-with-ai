# Durable claims: self-contained multiplicative bases away from two

### 1. Finite type gives endpoint-uniserial ray calculus

Status: proved/agent

Statement: Let `A` be a basic finite-dimensional representation-finite
algebra over an algebraically closed field.  Every primitive corner `e_xAe_x`
is a truncated polynomial algebra.  For `f∈e_yAe_x`, the subspaces
`(e_yAe_y)f(e_xAe_x)` form a chain, and at least one endpoint corner controls
that chain.  The nonzero unit orbits, called rays, have an intrinsic
associative composition with zero.  Any choice of one element from every
nonzero ray, together with the primitive identities, is a vector-space basis;
its intersection with every radical power is a basis of that power.

Evidence:

- [Finite ideals force endpoint uniseriality](notes/2026-08-27-000649-finite-ideals-force-endpoint-uniseriality.md).
- [Intrinsic ray calculus from endpoint uniseriality](notes/2026-08-27-005931-intrinsic-ray-calculus.md).
- [Local foundation attachment audit](notes/2026-08-27-100030-local-foundation-attachment-audit.md).

Dependencies: none

### 2. Explicit thin occurrences detect infinite representation type

Status: proved/agent

Statement: A radical-square-zero cycle or four-star has an explicit
one-parameter family of pairwise nonisomorphic indecomposables.  More
generally, an acyclic thin source with a nonzero connected integral Tits
vector of value at most zero is representation-infinite.  If a functor from
such a source into a linearized ray category is division-closed, or into an
endpoint-uniserial category is protected from all forbidden cross-
composites, coefficient projection is a two-variable natural Hom retraction.
It therefore transfers infinite representation type to the target.

Evidence:

- [Elementary separated-quiver obstructions](notes/2026-08-27-002021-elementary-separated-quiver-obstructions.md).
- [Split Hom transfer](notes/2026-08-27-002733-split-hom-transfer.md).
- [Integral Tits vectors certify infinite hereditary sources](notes/2026-08-27-011836-tits-null-vector-obstruction.md).
- [Ray-cleaving is an explicit split-Hom embedding](notes/2026-08-27-012351-ray-cleaving-is-split-hom.md).
- [Protected thin occurrences have split Hom](notes/2026-08-27-032150-protected-thin-occurrences.md).
- [Complete finite delegation and the repaired zero-product source](notes/2026-08-29-092439-complete-finite-delegation-and-zero-source-repair.md).

Dependencies: 1

### 3. One presentation detects all zero paths and deep contours

Status: proved/agent

Statement: For every basic representation-finite algebra over an
algebraically closed field, ordinary-quiver arrow representatives can be
chosen so that a path evaluates to zero exactly when its ray product is
zero.  For the same presentation, the two sides of every deep contour have
nonzero proportional values.  The construction is characteristic-
independent and uses only endpoint calculus and explicit finite-type
occurrences.

Evidence:

- [Every representation-finite algebra has a zero-detecting presentation](notes/2026-08-27-040654-zero-detecting-presentation.md).
- [Zero-detection package attachment audit](notes/2026-08-27-100608-zero-detection-package-attachment-audit.md).
- [A03 ordinary-algebra coefficient bridge gap](notes/2026-09-01-081233-a03-coefficient-bridge-gap.md).
- [Generator naturality closes all ordinary-algebra coefficient bridges](notes/2026-09-01-083442-all-ordinary-coefficient-bridges.md).
- [First-layer return transport across a bitransit seam](notes/2026-09-01-101647-reverse-seam-ray-level-correction.md).

Dependencies: 1, 2

### 4. Zero detection makes ray-quotient induction honest

Status: proved/agent

Statement: For a zero-detecting presentation, every proper ray ideal `I`
lifts to a two-sided algebra ideal `J_I` with
`ray(A/J_I)≅ray(A)/I`.  If a basic connected counterexample to the
multiplicative-basis theorem is chosen with minimal dimension, then
the linearization `k(ray(A)/I)` is representation-finite for every nonzero
proper `I`; thus `ray(A)` is mild without assuming a ray basis for `A`.  In the
same setting, proportionality on nondeep contours implies proportionality for
every two paths with the same nonzero ray, and a nonzero outside context
permits cancellation of the middle ray.

Evidence:

- [Zero detection makes ray ideals honest algebra ideals](notes/2026-08-27-025049-zero-detection-lifts-ray-ideals.md).
- [After zero detection, scalar defects live on nondeep contours](notes/2026-08-27-040918-contour-reduction-after-zero-detection.md).
- [Nonzero ray contexts cancel the middle ray](notes/2026-08-27-041202-ray-context-cancellation.md).

Dependencies: 1, 3

### 5. Finite mild ray categories have no infinite extendable zigzag

Status: proved/agent

Statement: A representation-finite linearized ray category contains no
crown.  A finite mild ray category contains no extendable crown and no
infinite extendable zigzag.

Evidence:

- [Ray crowns and weak zigzag-finiteness](notes/2026-08-27-103255-ray-crowns-and-weak-zigzag-finiteness.md).

Dependencies: 2, 4

### 6. Nondeep contours admit simultaneous zero-preserving normalization away from two

Status: proved/agent — D03 union-relativity and arrow-disjointness repair
supplied; its Lean check and manuscript integration remain outstanding

Statement: In the zero-detecting mild minimal-counterexample setting, every
nondeep essential contour has one of three completed forms: an order-two fold,
a bridge of exponent one, or the displayed four-object diamond with six
relative arrows, of which the four contour arrows are ordinary. Distinct
actual diamonds share none of these six displayed rays. When the
characteristic is not two, changes within the same arrow rays normalize every
such contour simultaneously and preserve every path already made zero.

Evidence:

- Continuous manuscript proof, Sections 6--7.
- [Reverse-fold essentiality finding](notes/2026-09-05-182645-reverse-fold-essentiality-handoff.md).
- [Square-quotient replacement of reverse-fold essentiality](notes/2026-09-05-185010-reverse-fold-square-quotient-repair.md).
- [Bridge path-normalization finding](notes/2026-09-05-191035-bridge-path-normalization-handoff.md).
- [Bridge normalization through two interlacement classes](notes/2026-09-05-192517-bridge-two-interlacement-classes-repair.md).
- Lean-checked bridge repair and full ray-level bridge forest.
- [Two-fold-base tree-occurrence finding](notes/2026-09-05-201711-two-fold-base-tree-occurrence-handoff.md).
- [Ordinary-arrow tree repairs the two-fold-base occurrence](notes/2026-09-05-202902-two-fold-base-ordinary-arrow-tree-repair.md).
- Lean-checked ordinary occurrence and one-fold-base-per-component attachment.
- [A27 relation-source coefficient-transfer finding](notes/2026-09-05-235309-a27-relation-source-coefficient-handoff.md).
- [One-arrow cancellation repairs A27 coefficient naturality](notes/2026-09-06-061629-a27-generator-cancellation-repair.md).
- Lean-checked A27 cancellation and coefficient transfer.
- [Proposition 7.1 six-candidate exclusion finding](notes/2026-09-06-145801-proposition-seven-one-six-candidate-handoff.md).
- [Six-candidate exclusion for the nondeep diamond](notes/2026-09-06-154549-six-candidate-diamond-exclusion-repair.md).
- Lean-checked six-candidate ingredients.
- Lean-checked D02 six-case assembly.
- [Long-arm path-to-window attachment finding](notes/2026-09-06-233410-long-arm-path-to-window-attachment-handoff.md).
- [Constructing the two long-arm windows](notes/2026-09-07-000530-long-arm-path-to-window-repair.md).
- [D03--D04 union-relative-arrow occurrence finding](notes/2026-09-07-111039-d03-d04-union-relative-arrow-handoff.md).
- [Pairwise union relativity and diamond arrow-disjointness](notes/2026-09-07-113303-diamond-union-relativity-and-arrow-disjointness-repair.md).
- Lean-checked D03--D04 separated occurrence transfer.
- Lean-checked D03 role normalization and identical-image exclusion.
- Lean-checked D04 third-role normalization.
- Public four-object verification program.
- Order-one fold correction and manuscript checks.
- [Decisive-quotient endpoint-factor lemma](notes/2026-08-27-104440-decisive-quotient-endpoint-factor-lemma.md).
- [Clean diamonds and private correction carriers](notes/2026-08-27-105841-clean-diamonds-and-private-correction-carriers.md).
- [The omitted long-arm supplement is isolated or impossible](notes/2026-08-27-114926-long-arm-supplement-repair.md).
- [Complete finite delegation and the repaired zero-product source](notes/2026-08-29-092439-complete-finite-delegation-and-zero-source-repair.md).
- [Complete local-obstruction verification program](../../experiments/multiplicative-basis-away-from-two/local-obstruction-certificate/certificate.py).

Dependencies: 1--5

### 7. Every abelian-valued contour function is an arrow coboundary

Status: proved/agent

Statement: In the finite mild ray category supplied by Claim 4, every contour
function with values in an abelian group is an arrow coboundary.  The
construction is by induction over the objects and preserves the vanishing
already obtained at earlier objects.  More precisely, if `S` is a set of
ordinary arrows such that no member occurs exactly once on one side of an
essential contour and not on the other, with that occurrence first or last on
its side, the coboundary can be chosen to vanish on `S`.

Evidence:

- [Factorization posets have controlled joins](notes/2026-08-27-081631-factorization-posets-have-controlled-joins.md).
- [Essential contour rays are boundary joins](notes/2026-08-27-082211-essential-contour-rays-are-boundary-joins.md).
- [Efficient tackles meet essential contours at the boundary](notes/2026-08-27-082556-efficient-tackle-boundary-and-replacement.md).
- [Contour functions are exact](notes/2026-08-27-083008-contour-functions-are-exact.md).
- [Weak-zigzag contour exactness audit](notes/2026-08-27-112426-weak-zigzag-contour-exactness-audit.md).
- [Contour exactness relative to prescribed arrows](notes/2026-08-30-074022-relative-contour-exactness.md).

Dependencies: 1, 4, 5

### 8. An exact scalar defect gives the ray-linearization isomorphism

Status: proved/agent

Statement: Suppose an arrow presentation detects exactly the zero ray paths
and gives proportional values to every two paths with the same nonzero ray.
Their ratios form a multiplicative contour function.  If that function is an
arrow coboundary, rescaling the arrow representatives makes all paths with
the same ray have the same value.  One path value per nonzero ray then gives
a normed multiplicative basis, bases of all radical powers, and an algebra
isomorphism `k ray(A)≅A`.  This is the linearization of the ray category; no
mesh-category equivalence is used.

Evidence:

- [Presentation-first reduction to one scalar cocycle](notes/2026-08-27-024445-presentation-first-reduction.md).
- [Normed basis, standardness, and matrix assembly](notes/2026-08-27-112627-normed-basis-standardness-and-matrix-assembly.md), Section 1.

Dependencies: 1, 7

### 9. The normed multiplicative-basis theorem holds away from two

Status: proved/agent

Statement: Let `k` be algebraically closed with `char(k)≠2`, and let `A` be
a basic finite-dimensional representation-finite `k`-algebra.  There are
representatives `b_r` of the nonzero rays such that `b_r b_s=0` when `rs=0`
and `b_r b_s=b_(rs)` otherwise.  They and the primitive identities form a
normed multiplicative basis; its intersection with every radical power is a
basis of that power, and the ray-basis map is an algebra isomorphism
`k ray(A)≅A`.

The last isomorphism is a ray-category linearization statement.  A bridge to
the familiar mesh-category meaning of standardness is not part of this claim.

Evidence:

- Continuous manuscript proof.
- Order-one fold correction and manuscript checks.
- [Normed basis, standardness, and matrix assembly](notes/2026-08-27-112627-normed-basis-standardness-and-matrix-assembly.md), Section 1.
- [Independent whole-closure audit](notes/2026-08-27-115509-independent-whole-closure-audit.md).
- [Proof and exposition regression](notes/2026-08-27-180738-paper-ready-dossier-audit.md).
- [Complete finite delegation and the repaired zero-product source](notes/2026-08-29-092439-complete-finite-delegation-and-zero-source-repair.md).

Dependencies: 3, 4, 6--8

### 10. Decorated matrix units transport the basis and radical powers

Status: proved/agent

Statement: Every finite-dimensional representation-finite algebra over the
same field, without basicness or connectedness assumptions, has a normed
multiplicative basis compatible with every radical power.  If `B` is its
basic algebra and `A≅End_B(⊕_i(e_iB)^(n_i))ᵒᵖ`, decorate every rectangular
matrix unit by the basic ray basis.  Matrix multiplication gives the normed
table, and `rad(A)^m` is the corresponding rectangular amplification of
`e_jrad(B)^m e_i`.

Evidence:

- Continuous manuscript proof, Section 10.
- [Normed basis, standardness, and matrix assembly](notes/2026-08-27-112627-normed-basis-standardness-and-matrix-assembly.md), Section 2.
- [Independent whole-closure audit](notes/2026-08-27-115509-independent-whole-closure-audit.md).

Dependencies: 9

### 11. Mesh standardness is equivalent to ray standardness

Status: proved/agent

Statement: Let `A` be a basic finite-dimensional representation-finite
algebra over an algebraically closed field, in arbitrary characteristic, and
put `P=ray(A)`.  Then `kP` is representation-finite and
`add k(Γ_A)≃gr_J(mod-A)≃mod-kP`; the projective full subcategory is
`(kP)ᵒᵖ`, and the equivalences preserve the τ-sequences.  Hence `A` and `kP`
have isomorphic Auslander--Reiten quivers, and `A` is standard in the
mesh-category sense if and only if `A≅kP`.  In particular, when `A=kP`, its
mesh category is equivalent to `ind(mod-A)` and its additive hull to `mod-A`.

Evidence:

- [Mesh standardness is equivalent to ray standardness](notes/2026-09-01-194156-mesh-standard-iff-ray-standard.md).
- [Mesh--ray comparison and mesh standardness](notes/2026-08-28-222952-mesh-ray-comparison-and-standardness.md).
- [Finite radical-layer graded mesh presentation](notes/2026-08-28-221839-finite-radical-layers-and-graded-mesh.md).
- [Finite layered mesh lift and ray-grade additivity](notes/2026-08-28-221132-finite-layered-mesh-lift-and-grade-additivity.md).
- [Finite Auslander realization](notes/2026-08-28-222505-finite-auslander-realization-of-graded-category.md).
- [Whole-closure audit](notes/2026-08-28-223623-mesh-ray-whole-closure-audit.md).
- [Post-closure proof strengthening](notes/2026-08-28-224903-mesh-ray-post-closure-proof-strengthening.md).

Dependencies: 1, 3--5, 7

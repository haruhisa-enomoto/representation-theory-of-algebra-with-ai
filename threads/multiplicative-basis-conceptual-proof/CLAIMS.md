# Durable claims: conceptual multiplicative bases

## Representation-finite algebras and scalar meshes

### 1. Normed multiplicative bases and ray linearization away from two

Status: proved/agent

Statement: Every basic representation-finite finite-dimensional algebra A
over an algebraically closed field k of characteristic different from two
has a multiplicative basis containing primitive identities, exactly one
representative of each nonzero ray, and a basis on intersection with every
power of rad A. These representatives induce an object-fixing isomorphism
k ray(A) -> A. Every nonbasic representation-finite finite-dimensional
algebra over the same field also has a normed multiplicative basis.

Evidence:

- [Complete proof](COMPLETE-PROOF.md), Parts A–E.
- [Unified simplified proof](SIMPLIFIED-PROOF.md), Sections 2–5, 10.4 and 11; author-checked assembly; see the [direct correctness audit](notes/2026-09-19-210800-correctness-audit-of-the-simplified-proof.md) for the replacement-route checks and their limits.
- [Independent correctness and recursive source audit](notes/2026-09-07-131959-independent-correctness-and-source-audit.md).
- [September 20 direct replacement audit](notes/2026-09-20-094329-correctness-audit-of-elementary-replacements.md): the elementary common route, scalar descent and early non-two conclusion, at its stated retained-calculation scope.

Dependencies: 4.

### 2. Normed multiplicative bases and independent marked fibres in characteristic two

Status: proved/agent

Statement: Every finite-dimensional representation-finite algebra A over an
algebraically closed field of characteristic two has a basis containing its
designated primitive identities and exactly one representative of each nonzero
primitive-endpoint ray, with every product zero or one basis element with
coefficient one. Its intersection with every ordinary radical power is a
basis of that power. For nonbasic A the construction uses A's original
split matrix sizes. For each fixed actual graded module category C with
projective companion A0, one zero-pair indicator per residual character
gives an associative polynomial
family whose marking support is {i:t_i≠0}. Every binary fibre has a normed
ray basis, and these fibres represent all marked forms on C up to
object-fixing isomorphism.

Evidence:

- [Complete characteristic-two proof](CHARACTERISTIC-TWO-PROOF.md), Sections 1–8.
- [Unified simplified proof](SIMPLIFIED-PROOF.md), Sections 2–11; author-checked assembly; see the [direct correctness audit](notes/2026-09-19-210800-correctness-audit-of-the-simplified-proof.md) for the replacement-route checks and their limits.
- [Direct filtered normalization and binary rescaling](notes/2026-10-03-223659-direct-filtered-normalization-of-indicator-families.md), Sections 1–4; alternative basis and fibre-exhaustiveness proof, retaining initial ray labels, without nonlinear module-category reconstruction. Mesh-marking assertions retain the earlier proofs.
- [Fresh isolated correctness and source-dependency audit](notes/2026-09-08-165705-isolated-characteristic-two-proof-and-source-audit.md).
- [September 20 direct replacement audit](notes/2026-09-20-094329-correctness-audit-of-elementary-replacements.md): the new common arguments, dimension induction and ray preservation, together with the September 19 audit of the retained characteristic-two steps.

Dependencies: 7, 8, 9.

### 3. Periodic localization and finite presentation rigidity

Status: proved/agent

Statement: Let `Q` be a finite square-free translation quiver with scalar
polarization, `C` its graded mesh category, and `T` the vertices on cycles
of its partial translation. Let `C_T` be the mesh category of the full
subquiver on `T`, with inherited coefficients. Write `D_m(C)` for the
derivative of the mesh relations from parallel arrow corrections of path
length `m` to mesh defects of length `m+1`. For every field and `m≥2`, the
quotient induces `coker D_m(C)≅coker D_m(C_T)`. Suppose C is finite-dimensional
and these derivatives are surjective. Choose N with C_d=0 for d≥N and
write m for the arrow ideal. Every presentation
`kQ/(m^N, r_x+u_x)`, with u_x∈m³ parallel to r_x, is isomorphic to C
by an object-fixing filtered isomorphism inducing the identity on initial
arrows; equality of associated gradings is not an assumption. In particular,
every finite-dimensional basic category E with a specified object-fixing
identification gr_rad E≅C is isomorphic to C compatibly with that identification.

Evidence:

- [September 20 direct replacement audit](notes/2026-09-20-094329-correctness-audit-of-elementary-replacements.md): finite presentation rigidity and the final ideal-generation argument; retained periodic localization was not rederived.
- [Periodic localization proof](notes/2026-09-07-095230-periodic-localization-of-mesh-corrections.md), Sections 1–4.
- [Finite presentation rigidity](notes/2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md), Section 1.
- [Direct arrow corrections and final ideal generation](notes/2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md), Sections 1–2; author-side checks, without an independent audit.

Dependencies: none.

### 4. Elementary structure of finite stable scalar mesh categories

Status: proved/agent

Statement: Over any field, let `Q` be a finite stable square-free
translation quiver whose scalar mesh category is finite-dimensional.
Every connected component containing an arrow is isomorphic, as a
translation quiver with mates, to `ℤΔ/〈τ^sρ〉`, where `Δ` is simply-laced
Dynkin, `s≥1`, and `ρ` fixes a root and lifts without integer shift in
the orientation away from that root, or to an odd loop-fold model of
even type A as defined in the evidence, Section 5.

Evidence:

- [Structural proof](notes/2026-09-07-111310-general-periodic-mesh-normalization.md), Sections 2–5.

Dependencies: none.

### 5. Positive mesh corrections on the periodic Dynkin components

Status: proved/agent

Statement: Use the scalar mesh derivative D_m of claim 3. Over any field, let C be a finite-dimensional scalar mesh category
on a connected periodic type-A model. If every nonempty object-deletion
quotient has an object with endomorphism ring k, then coker D_m(C)=0 for
all m>=2. For the reflected model ZA_(2L+1)/<tau^s rho>, L>=1, the condition
forces s>L; for the odd fold ZA_(2n)/<eta^r>, eta^2=tau^(-1), r positive odd,
it forces r>2n−1. Both models then have zero mesh-value spaces in every
path degree at least three. Pure-translation type-A vanishing requires
no deletion-brick hypothesis.

Let k have characteristic two and let C be the scalar mesh
category of ZD_n/<tau^s rho>, n>=4, s>=1, with all coefficients nonzero.
Put N=n−2. For d>=3, coker D_(d−1)(C) is one-dimensional exactly when
d=2j, j=1+(2t+1)s<=N for an integer t>=0, and either rho=id with s odd
or rho a short-arm interchange with s even. It is zero in every other
case, including D4 triality.

Over any characteristic-two field, let C be the scalar mesh
category of ZE_n/<tau^s rho>, n=6,7,8, s>=1, with all coefficients
nonzero. For rho=id, put S_6={2}, S_7={2,4,8}, S_8={2,4,8,14}.
For d>=3, coker D_(d−1)(C) has dimension one exactly when d=2j,
j belongs to S_n, and s divides j−1; otherwise it is zero. For the
E6 reflection, it has dimension one exactly at (s,d)=(1,4),(4,10).

Evidence:

- [Uniform type-A proof](notes/2026-09-07-131959-type-a-periodic-obstructions-in-characteristic-two.md).
- [Exact type-D proof](notes/2026-09-07-134233-exact-characteristic-two-type-d-mesh-obstructions.md).
- [Direct cokernel computation](../../results/multiplicative-basis-conceptual-proof/mesh-correction-cokernels-2026-09-09.md), verified-computationally for D_4..D_7 with s<=5 and the listed twists, over Q, F_2 and Z.
- [Exact exceptional proof](notes/2026-09-07-140953-exact-characteristic-two-exceptional-mesh-obstructions.md).
- [Direct cokernel computation](../../results/multiplicative-basis-conceptual-proof/mesh-correction-cokernels-2026-09-09.md), verified-computationally for E_6 (s<=4, both actions), E_7 (s<=7) and E_8 (s=1,2,3,7,13), over Q, F_2 and Z.

Dependencies: 3, 4.

### 6. Local mesh deformations, leaf presentations, and isomorphism classes

Status: proved/agent

Statement: Over any characteristic-two field, let C be one of these
models: D_n with N=n−2, s+1<=N<2s, and rho=id for odd s or short-arm
interchange for even s; reflected E6 with s=4; E7 with s=3 or 7; or E8
with s=3 or 13. Normalize its mesh scalars and choose the center-row
representative p of its sole positive correction class, of degree 2s+2,
as specified in the evidence. For every lambda in k the separated
completed presentation with that mesh replaced by r−lambda p and all
other meshes retained is finite-dimensional and has associated graded
category C. Every finite-dimensional E with a specified gr_rad E=C is
filtered isomorphic to such a presentation, inducing the specified
graded identification. Over algebraically closed k all nonzero parameter
values give isomorphic algebras. Over every characteristic-two field,
no nonzero value is isomorphic to the zero value, allowing arbitrary
algebra isomorphisms. Thus there are exactly two local isomorphism
classes over algebraically closed k. A presentation with the same parameter can be chosen with just one modified leaf relation ba=λbwa, where w is the square-zero return of length 2s specified in the evidence.

Evidence:

- [Uniform integration and normal-form proof](notes/2026-09-07-144241-all-residual-mesh-coordinates-integrate.md).
- [Full local isomorphism classification](notes/2026-09-07-150607-intrinsic-periodic-marking-in-characteristic-two.md), Sections 2–3.
- [Leaf presentations and square-zero middle loops](notes/2026-09-07-162346-leaf-presentations-of-characteristic-two-marks.md), Sections 1–5.

Dependencies: 5.

### 7. Global mesh normal forms and intrinsic periodic marking

Status: proved/agent

Statement: Over algebraically closed k of characteristic two, let E be a
finite-dimensional basic category with a specified object-fixing graded
identification gr_rad E=C, where C is a finite scalar mesh category on a
square-free translation quiver and every nonempty object-deletion quotient
of C has a brick. Then E has a finite truncated mesh presentation retaining
only one scalar multiple of the representative in claim 6 on each residual
periodic component. If T is the periodic vertex set and Gamma one of its
quiver components, the natural maps C_T -> gr(E_T) and
C_Gamma -> gr(E_Gamma) are isomorphisms, where subscripts denote deletion
of the complementary objects. Each E_Gamma is the corresponding local
presentation, homogeneous on components without a coordinate. The set
M(E) of components containing arrows for which E_Gamma is not isomorphic
to C_Gamma is invariant under arbitrary algebra isomorphisms and is empty
exactly when E is isomorphic to C. These assertions apply to
E=ind(mod A) for every representation-finite finite-dimensional
k-algebra A. Identification with the ray-fold marking is not asserted.

Evidence:

- [Global normal form and intrinsic marking](notes/2026-09-07-150607-intrinsic-periodic-marking-in-characteristic-two.md), Sections 4–7.
- [Direct finite normal form inside the supplied category](notes/2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md), Sections 2–3; the marking assertions retain their earlier proofs.
- [Equivalent leaf representatives](notes/2026-09-07-162346-leaf-presentations-of-characteristic-two-marks.md), Sections 4 and 6; the involution assertion concerns the periodic deletion quotient.

Dependencies: 3, 4, 5, 6.

### 8. Binary module-category forms and split models over F2

Status: proved/agent

Statement: Let k be algebraically closed of characteristic two and let C be
the graded mesh category of ind(mod A) for a basic representation-finite
finite-dimensional k-algebra A. Normalize all scalar meshes to coefficient
one, and index by I its residual periodic correction representatives p_i
from claim 6. Every completed presentation B_epsilon with relations
r_v−sum_i epsilon_i(p_i)_v, epsilon in {0,1}^I, has associated grading C
and is the indecomposable category of a finite module category with the
same tau-sequence objects and boundaries. These forms classify all finite
filtered categories with grading C up to object-fixing isomorphism by
their support; arbitrary isomorphism classes are the support orbits under
graded automorphisms of C. The original A and every resulting projective-
corner algebra have finite-dimensional F2 models whose scalar extensions
are the given algebras. All indecomposables of these models are absolutely
indecomposable with residue endomorphism field F2, and extension to k
induces a bijection on indecomposable isomorphism classes. The statement
extends to nonbasic A by the original split block enlargement.

Evidence:

- [Binary forms, realization, and prime-field models](notes/2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md), Sections 2–6.

Dependencies: 6, 7.

### 9. Positive deformations preserve a categorically graded module category

Status: proved/agent

Statement: Let A0 be basic and representation-finite over algebraically
closed k in any characteristic, with a finite nonnegative grading and
semisimple degree-zero part. Suppose all indecomposables have graded
representatives M_i, including the regularly graded projectives, whose
Hom spaces vanish in negative degrees and whose degree-zero category
consists only of scalar identities. Suppose this graded Hom category C
is generated in degree one with its homogeneous mesh presentation.
Then Ext^n_A0(M_i,M_j)_t=0 for n≥1 and t>−2n. Every finite filtered
deformation B with gr B=A0 lifts each M_i uniquely up to an isomorphism
with specified leading identity, and every homogeneous map between them
lifts with its prescribed leading form. These lifts are all the
indecomposable B-modules; B is representation-finite and its graded
indecomposable category in the categorical radical is C.

Evidence:

- [September 20 direct replacement audit](notes/2026-09-20-094329-correctness-audit-of-elementary-replacements.md): the new Ext argument and its degree bound; the older completeness assertion is outside this replacement audit.
- [Positive extension vanishing and module lifting](notes/2026-09-07-163622-positive-deformations-and-a-multiplicative-candidate.md), Sections 1–4.
- [Almost split factorization and the stronger Ext bound](notes/2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md), Section 4; author-side checks, without an independent audit.
- [Elementary density proof using a generator-cogenerator](notes/2026-09-19-171534-direct-grading-descent-and-deformation-density.md), Section 3.

Dependencies: none.

## Field descent and length

### 10. Modulated standardness has an exact perfect-field boundary away from two

Status: proved/agent

Statement: For a representation-finite finite-dimensional algebra A over
a perfect field k, its indecomposable category is k-linearly equivalent
to the mesh category of its full AR species if and only if A over an
algebraic closure is standard. In particular every such A is
modulated-standard when char k≠2. For a field k with char k≠2, universal
modulated standardness of representation-finite finite-dimensional
k-algebras is equivalent to perfectness of k. Over every imperfect field
of characteristic p, there are two local k-algebras of dimension 2p,
each with exactly two indecomposables, having isomorphic full AR species
but non-equivalent k-linear module categories; one is standard and the
other has no k-algebra lift of a vertex residue division algebra.

Evidence:

- [Perfect-field descent and the inseparable two-object obstruction](notes/2026-10-12-130025-perfect-field-modulated-standardness-and-inseparable-obstruction.md), Sections 1 and 3–6; constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 11. Auslander algebras are Koszul over perfect fields away from two

Status: proved/agent

Statement: Let k be perfect with char k≠2, A a finite-dimensional
representation-finite k-algebra, and M the sum of one representative of
each indecomposable finite left A-module. Then E=End_A(M) admits its
radical grading as a Koszul grading over the semisimple algebra
E₀=∏_X End_A(X)/rad End_A(X). Simple E-modules have linear projective
resolutions of length at most two, given by the almost split meshes and
the projective boundary sequences. No splitness assumption is required.

Evidence:

- [Koszul and grading consequences](notes/2026-10-12-131244-consequences-of-perfect-field-modulated-standardness.md), Section 1; constructing-agent deduction, not independently audited; no novelty claim.

Dependencies: 10.

### 12. Simultaneous module gradings and a dense acyclic integer cover

Status: proved/agent

Statement: Let k be perfect with char k≠2 and A a finite-dimensional
representation-finite k-algebra. There is a nonnegative grading on A
with A₀ semisimple and rad A=A₊ for which every finite A-module is
gradable. Indecomposable representatives admit compatible gradings
with all Hom spaces concentrated in nonnegative degrees, degree-zero
endomorphisms their residue division algebras, and degree-zero Hom
between distinct representatives zero. Every End_A(N) consequently
admits a nonnegative grading with semisimple degree zero and radical
its positive part. For basic A, a finite interval of the integer cover
is representation-directed and its pushdown to mod A is exact, faithful,
dense on objects, and preserves indecomposability and composition length.
Every indecomposable A-module is accessible: a nonsimple one has an
indecomposable submodule or quotient of length one less. The grading on
A need not be its radical grading, and no Koszul assertion for A is made.

Evidence:

- [Simultaneous gradings, covering construction, and endomorphism gradings](notes/2026-10-12-131244-consequences-of-perfect-field-modulated-standardness.md), Sections 2–4; constructing-agent deductions, not independently audited; no novelty claim.
- [Directed interval and accessibility strengthening](../no-gap-indecomposable-lengths/notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md), Sections 3 and 6; constructing-agent deductions, not independently audited.

Dependencies: 10.

### 13. Artin graded companions and finite representation-directed grading intervals

Status: proved/agent

Statement: Let R be commutative Artinian, A a representation-finite Artin
R-algebra, and G=gr_J(mod A) for the categorical radical J. If P is the sum
of the indecomposable projective representatives, A0=End_G(P)^op is basic
and finite over R/rad R, and evaluation gives G≃mod A0. Indecomposable
labels preserve composition multiplicities, simples, projectives, injectives,
and the full modulated AR data. There is a representation-directed algebra
B finite over R/rad R and an exact faithful functor mod B→mod A0, dense
on objects and preserving indecomposability and composition length. B is a
finite grading-cover interval; composition coordinates sum over height fibres.
For R=k a field the constructions are k-linear. No equivalence mod A≃mod A0
is asserted.

Evidence:

- [Artin companion and composition-vector transfer](notes/2026-10-23-075402-artin-companions-and-composition-vector-transfer.md), Sections 1–4; constructing-agent deduction, not independently audited or owner-checked; no novelty claim.
- [Arbitrary-field companion and directed interval](../no-gap-indecomposable-lengths/notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md), Sections 1–3; inherited constructing-agent proof, with links to earlier proofs and audits at their original scopes.

Dependencies: none.

### 14. Finite-type composition-vector shortening for every Artin algebra

Status: proved/agent

Statement: Let A be a representation-finite Artin algebra. For every
nonsimple indecomposable finitely generated left A-module X there
are an indecomposable Y and a simple S with [X]=[Y]+[S] in K₀(mod A).
Thus every indecomposable composition vector v with total length greater
than one admits an indecomposable vector v−e_i, and the indecomposable
composition lengths form an initial interval. No submodule or quotient
relationship with the original X is asserted.

Evidence:

- [Artin coefficient reduction and no-gap](notes/2026-10-23-075402-artin-companions-and-composition-vector-transfer.md), Sections 3–4; constructing-agent extension, not independently audited or owner-checked; no novelty claim.
- [Arbitrary-field finite-type no-gap](../no-gap-indecomposable-lengths/notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md), Sections 1–5; constructing-agent proof of the enlarged scope, not independently audited; no novelty claim.
- [Earlier algebraically closed proof through directed grading intervals](notes/2026-09-09-082355-finite-type-no-gap-through-directed-grading-intervals.md), Sections 1–5, and its [independent proof and dependency audit](notes/2026-09-09-082355-independent-audit-of-finite-type-no-gap.md). These do not audit the new nonsplit scope.

Dependencies: 13.

### 15. Finite ideals and Hom-separated finite torsion gluing

Status: proved/agent

Statement: A basic finite-dimensional distributive minimal representation-infinite
algebra A over an algebraically closed field has at most
product_(i,j)(dim_k e_i A e_j+1) two-sided ideals, for a fixed primitive system,
and only finitely many nonfaithful finite-dimensional indecomposables.

More generally, let A be basic finite-dimensional minimal representation-
infinite over ANY field, with at least two simple modules. Choose a nonzero
bimodule-simple ideal I⊂rad A with JI=IJ=0 and I=e_p I e_q, and a nonempty
proper vertex set Σ containing p. Use left modules. Let T_Σ be the
Σ-supported modules and F_Σ the modules receiving no nonzero map from T_Σ.
Both have finite lists of indecomposables, with F_Σ⊂mod(A/I). Every module
has its canonical support-torsion extension 0→t_Σ(M)→M→F→0 with F∈F_Σ,
and every extension with endpoints in T_Σ,F_Σ has that canonical kernel.
The functor to triples (T,F,ξ∈Ext_A^1(F,T)), with compatible endpoint maps,
is full and essentially surjective, has square-zero kernel Hom_A(F,T′),
and preserves and reflects isomorphism classes and indecomposability.
If k is algebraically closed, A distributive, and Σ={p}, T_Σ is the
inflated module category of k[t]/t^m for some m≥1.

Evidence:

- [Arbitrary-field finite torsion halves](../no-gap-indecomposable-lengths/notes/2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md), Section 6; constructing-agent extension, not independently audited. Earlier audits below retain their algebraically closed scope.
- [Finite-quotient reduction and its limits](notes/2026-09-09-092719-finite-quotients-and-the-extension-detection-boundary.md).
- [Independent audit, with scope corrections incorporated](notes/2026-09-09-092719-independent-audit-of-the-finite-quotient-reduction.md).
- [Finite torsion halves and canonical extension gluing](notes/2026-09-09-105135-finite-torsion-halves-and-canonical-extension-gluing.md).
- [Independent torsion-gluing audit](notes/2026-09-09-105135-independent-audit-of-finite-torsion-gluing.md).

Dependencies: none.

### 16. Nonuniserial extension detection fails in the minimal infinite class

Status: proved/agent

Statement: Over any algebraically closed field, some basic distributive minimal representation-infinite algebra has the following property: for every pair of nonzero indecomposable right modules U,V with Hom(U,V)=0, the Ext¹(V,U) bimodule is uniserial or zero under the actions of the endpoint endomorphism rings. One such algebra is a quotient of the two-vertex algebra with loops a,c, an arrow b:1→2 and relations a⁴=c⁴=0, ab=bc, a²b=0.

Evidence:

- [Assembled refutation and explicit-presentation boundary](notes/2026-09-09-121030-corrected-extension-detection-is-not-universal.md).
- [Elementary cyclic-domain proof and exhaustive detector exclusion](notes/2026-09-09-121030-bridge-two-no-detector-audit.md).
- [Explicit infinite family](notes/2026-09-09-121030-bridge-two-graded-family.md) and [independent audit](notes/2026-09-09-121030-bridge-two-graded-family-audit.md).
- [Independent quotient-descent and dependency audit](notes/2026-09-09-121030-detector-free-minimal-quotient-descent-audit.md).
- [Explicit minimality reduction](notes/2026-09-09-121030-bridge-one-finiteness-and-minimality-reduction.md) and [independent audit](notes/2026-09-09-121030-bridge-one-finiteness-and-minimality-reduction-audit.md).

Dependencies: none.

## Categorical recognition

### 17. First-extension and homological tensor criteria for normed bases

Status: proved/agent

Statement: Let A be finite-dimensional over algebraically closed k and
C=mod A. Then A has a normed multiplicative basis exactly when C admits
a k-bilinear biexact symmetric semigroupal product ⊙ satisfying
S_i⊙S_j≅δ_ij S_i and semisimple S_i⊙M, with the following property.
On E_ij=Ext¹_C(S_i,S_j), tensoring short extensions defines the associative
commutative degree-one multiplication ⋆ of the evidence, including its
canonical extraction for self-extensions. Each trace form
(α,β)↦Tr(γ↦(α⋆β)⋆γ) must be nondegenerate. This is equivalent to
reducedness of all E_ij, and already forces reducedness of every
projective-to-injective coefficient algebra. No bound on dimension,
radical length, or representation type is imposed. No tensor unit is required.

Evidence:

[First extensions and trace recognition](notes/2026-11-01-142415-first-extensions-and-tensor-recognition.md), §§1–6; [internal actions and injective reflection](notes/2026-11-01-130029-internal-actions-and-injective-reflection.md), §§1–9; [Frobenius and strong evaluations](notes/2026-11-01-123016-frobenius-projectives-and-normed-retracts.md), §§1–4 and 8; [original reconstruction and Morita transport](notes/2026-11-01-085125-tensor-recognition-of-normed-multiplicative-bases.md), §§1–6. Constructing-agent proofs, not independently audited or owner-checked; no novelty claim. The [assessment correction](notes/2026-11-01-092647-diagonal-coalgebras-and-reconstruction-assessment.md) remains in force.

Dependencies: none.

### 18. Recognition from canonical projective composition lines

Status: proved/agent

Statement: Let A be split basic and finite-dimensional over any field, P its
category of indecomposable projectives, and R its radical. Form the finite
collections L(X,Y) of nonzero composite lines of all one-dimensional spaces
R(U,V). Let [c_A] be their scalar twisting class in the nonzero-composition
cohomology H²(L;k×), as defined in the evidence. Normed-basis existence
forces the distinct lines in each L(X,Y) to be linearly independent
(equivalently, their generated subspace lattice is distributive) and
[c_A]=0. These conditions are sufficient whenever
R(X,Y)/R²(X,Y)≠0 implies dim R(X,Y)=1 for every pair X,Y. There is no
radical-length bound. Over algebraically closed k, the scalar condition is
equivalent to triviality of the associated character H₂(L;Z)→k×.

For three-layer quivers with arrows only S→M→T and no parallel arrows,
linear independence is equivalent to distributivity of projective-trace
lattices; the criterion is recoverable from the simples, Ext¹, Ext² and
Yoneda multiplication. With one source its scalar condition is automatic.

Evidence:

[Canonical composition lines](notes/2026-11-01-100928-canonical-composition-lines-and-Hochschild-recognition.md), §§1–3; [three-layer trace and Ext interpretations](notes/2026-11-01-001011-projective-traces-and-categorical-basis-criteria.md), §§3–5. Constructing-agent proofs, not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 19. Homological obstruction to lifting a fixed normed quotient basis

Status: proved/agent

Statement: Let A be split basic and finite-dimensional over any field,
J=rad A, I⊆J with JI=IJ=0, Q=A/I, and S the span of compatible primitive
idempotents. Multiplying radical lifts induces a canonical S-bimodule map
κ_A:Tor₂^Q(S,S)→I with image I∩J². Fix a normed basis B of Q. Let D_B
be the span of bar classes [b⊗c−b′⊗c′] with bc=b′c′≠0, and Z_B the
set of classes [b⊗c] with bc=0, using composable radical basis pairs.
There is a normed basis of A adapted to I and inducing exactly B if and only
if κ_A(D_B)=0 and the distinct nonzero vectors in κ_A(Z_B) are linearly
independent. This applies to every A/J^{m+1}→A/J^m, m≥2. It remains a
criterion relative to B, not an intrinsic solution of general basis existence.

Evidence:

[Radical extensions and the local invariant test](notes/2026-11-01-095019-radical-extension-obstructions-and-intrinsic-local-test.md), §§1–3; constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 20. Intrinsic recognition with uniserial corners and cyclic Hom bimodules

Status: proved/agent

Statement: Let A be connected basic over algebraically closed k. Suppose
each primitive corner R_i is local uniserial and every nonzero off-diagonal
corner is cyclic over each of its endpoint rings. Then A has a normed basis
exactly when Z(A)→R_i is surjective for every i and the intrinsic class
ω_A in the cokernel of the unit-group homomorphism (9.3) in the evidence
vanishes. Its vanishing is independent of the generators used to calculate
it. If all these bimodules are invertible, their common dimension is m,
the center condition is dim_k Z(A)=m, and for char k=0 or char k=p≥m the
obstruction reduces to integer character relations and linear systems.

Evidence:

[Uniserial transport, unit obstructions and central splitting](notes/2026-11-01-110722-uniserial-corner-recognition-and-central-splitting.md), §§1–9; symbolic constructing-agent proofs, with classical mechanisms credited in §11; not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 21. Scalar composition invariants for all distributive algebras

Status: proved/agent

Statement: Let A be finite-dimensional basic and distributive over
algebraically closed k. Fix vertex labels, local corner lengths m_i,
nonzero corner dimensions, and an endpoint over which each off-diagonal
corner is cyclic. Put M=max_i m_i. In characteristic zero or p>3(M−1),
all changes of cyclic coordinates form a connected solvable group whose
multiplication-tensor orbits have complete scalar invariants obtained by
successive linear stabilizer normalization and integer torus-character
relations. These invariants classify the labelled algebras with the fixed
profile; finite vertex permutations remove labels. When M=1 this holds in
every characteristic. Arbitrary compositions and interacting local rings
are allowed.

A has a normed basis exactly when its invariant signature occurs among a
finite catalogue of zero-or-one multiplicative-table signatures of that
profile.

Evidence:

[Distributive composition invariants](notes/2026-11-01-140221-distributive-composition-invariants-and-solvable-reduction.md), §§1–8; symbolic constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 22. Faithful tensor squares for algebras generated by cyclic corners

Status: proved/agent

Statement: Let A be finite-dimensional over algebraically closed k. Suppose
its basic representative B is generated by its primitive identities, all
uniserial local corners, and all off-diagonal corners cyclic over at least
one uniserial endpoint ring. This intrinsic hypothesis includes every
distributive algebra and some non-distributive algebras, but is not necessary
for normed bases. Put C=mod A and P=⊕_i P_i, one projective cover per simple.
In every characteristic, A has a normed basis exactly when C admits a
k-bilinear biexact symmetric semigroupal product ⊙ satisfying
S_i⊙S_j≅δ_ij S_i and semisimple S_i⊙M, for which P embeds in P⊙P.
Equivalently products of faithful objects remain faithful, where X is
faithful if P embeds in a finite direct sum of copies of X.

Evidence:

[Faithful tensor squares and cyclic generation](notes/2026-11-01-140221-faithful-tensor-squares-for-distributive-algebras.md), §§1–7, especially Theorem 5.2; symbolic constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: 17.

### 23. Normed multiplicative-basis existence is not derived invariant

Status: proved/agent

Statement: Over every field, normed multiplicative-basis existence is not
preserved by k-linear equivalences of bounded derived module categories,
even for split basic finite-dimensional algebras of global dimension at most
two. A 13-dimensional algebra without such a basis has a tilting module of
projective dimension at most one whose endomorphism algebra is a
12-dimensional hereditary path algebra of affine D4 type.

Evidence:

[Explicit three-path tilting pair](notes/2026-11-01-001011-projective-traces-and-categorical-basis-criteria.md), §6; constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 24. Bounded module and higher-Ext data do not detect multiplicative bases

Status: proved/agent

Statement: Over every algebraically closed field of characteristic zero, for
any positive L,N there are commutative local complete-intersection algebras
A_+,A_− of the same dimension and radical Hilbert function such that A_+ has
a normed multiplicative basis and A_− has no multiplicative basis. Their
full subcategories of modules of length at most L are k-linearly equivalent,
preserving the short exact sequences contained in those subcategories.
Their entire bigraded Yoneda algebras of the unique simples are isomorphic,
and their minimal A∞ Ext algebras are isomorphic through arity N on the
whole Ext space.

Evidence:

[Complete-intersection families and bounded-data obstruction](notes/2026-11-01-093446-bounded-homological-data-do-not-detect-multiplicative-bases.md), §§1–5; [matrix polynomial identities](notes/2026-11-01-120933-rank-three-local-recognition.md), §1. Constructing-agent proofs, not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 25. Full-scope one-brick localization and cubic Ext reduction

Status: proved/agent

Statement: Every nonzero split basic finite-dimensional algebra A over any
field, with dimension d and n simple modules, determines a hereditary
algebra H and a brick N with End_H(N)=k, as constructed in the one-brick
evidence §1. Their one-point extension C(A) has dimension 6d+7n+4 and
3n+3 simples, is directed, and has Loewy length five and global dimension
at most two. A has a normed multiplicative basis if and only if C(A) does.
The construction uses only the primitive
projective category, its identities, radical and composition, and is
independent up to isomorphism of the primitive idempotent choice. At fixed corner dimensions all C(A) have isomorphic radical associated graded algebras and ordinary graded Yoneda algebras of their simples. The minimal A∞ Ext structures admit models with only m₂ and m₃ nonzero. In the relation coordinates of §5 of the one-brick proof, m₃ recovers the radical multiplication of A.

Evidence:

[One-brick reduction](notes/2026-11-01-184848-one-brick-reduction-and-extension-invisibility.md), §§1–5; complete symbolic constructing-agent proof, not independently audited or owner-checked. The [earlier directed localization](notes/2026-11-01-182400-directed-localization-and-normed-basis-reduction.md), §§1–7, retains the original several-source construction and the precise Neeman–Ranicki–Schofield comparison. No novelty or computational claim.

[Fixed graded algebra and cubic Ext calculation](notes/2026-11-01-183446-cubic-ext-and-fixed-graded-reduction.md), §§1–6; explicit relation spaces and differential graded resolution, proved/agent and not independently audited. Section 7 identifies the classical higher-product and bar-cobar inputs.

[Rigid attachment classes](notes/2026-11-01-190620-projective-functors-and-rigid-attachments.md), §§1, 5–6; complete symbolic constructing-agent proofs with fixed H, P_w and Q. No classification modulo automorphisms of H is asserted.

Dependencies: none.

### 26. Full-scope localization has two fixed normed derived pieces

Status: proved/agent

Statement: For C(A) of claim 25, the homological universal localization at the 2n old projective maps specified in the evidence is injective. Its finite-dimensional target D₀ has a normed basis and is fixed up to isomorphism by the corner dimensions of A. The bounded derived kernel is Dᵇ(mod R), where R is the hereditary bipartite algebra on vertices uᵢ,vⱼ with dim eᵢ(rad A)eⱼ arrows vⱼ→uᵢ. Over every algebraically closed field there are normed and non-normed directed algebras C(A) of dimension 35 with the same two outer terms in this recollement.

Evidence:

[Fixed normed localization and ambient gluing](notes/2026-11-01-191525-fixed-normed-localization-and-ambient-gluing.md), §§1–6; complete symbolic constructing-agent proofs. Not independently audited or owner-checked; no novelty or new computational claim. Section 7 gives precise classical source locators.

[Kernel category and ordinary gluing](notes/2026-11-01-192436-kernel-category-and-ordinary-gluing.md), §§1–5; explicit exceptional kernel generators, injective multiplicities, bounded decomposition and classical tilting model. Proved/agent, not independently audited or owner-checked; §6 compares the precise recollement precedent.

Dependencies: 25.

### 27. Arithmetic specialization of normed multiplication tables

Status: proved/agent

Statement: Let B be a normed multiplicative basis of a split basic
finite-dimensional algebra. Its table defines a finite free Z-algebra A_Z;
put A_F=F tensor_Z A_Z for each field F and label its simples S_i^F by
the basis idempotents. All A_F have the same quiver, Cartan matrix and
radical-layer corner dimensions. For every N≥0, outside finitely many
primes, all dimensions Ext^n_(A_F)(S_i^F,S_j^F) and HH^n(A_F), for n≤N,
equal their rational counterparts. At every prime these dimensions are
at least their rational counterparts. Equality also holds in characteristic
zero. Consequently gl.dim A_F≥gl.dim A_Q in every characteristic,
including infinity; if the rational global dimension is finite, equality
holds outside finitely many primes. No uniform exceptional set over all
cohomological degrees or general module specialization is asserted.

Evidence:

[Applications and arithmetic specialization](notes/2026-11-04-235602-applications-of-normed-bases-and-arithmetic-specialization.md), integral models and homological comparison sections; constructing-agent proof, not independently audited or owner-checked; no novelty claim.

Dependencies: none.

### 28. Intrinsic rank criteria, layer lifting and cubic rigidity

Status: proved/agent

Statement: For every finite-dimensional algebra A over an algebraically
closed field, let μ be radical composition between indecomposable projective
representatives of mod A. With C_d, U_r, N, u from §§1–3 of the evidence,
A admits a normed multiplicative basis exactly when
u_{dN}(μ) belongs to U_r for r=rank C_d(μ). The test uses only
dimension-dependent tensor powers and fixed linear maps. With marked
kernel it gives the rank-stratified locus (5) in Hom_{S-S}(Tor₂^Q(S,S),I)
where some normed quotient basis lifts, for every extension of claim 19.
For the reduction C(A) of claim 25, the same rank test applies to a
quotient tensor extracted from quadratic and cubic Ext operations alone,
invariant under full higher coordinate changes. Over any field these
operations up to coordinates determine the split basic input up to
isomorphism.

Evidence:

[Intrinsic rank tests and the cubic quotient](notes/2026-12-31-193741-intrinsic-ranks-radical-extensions-and-cubic-ext.md),
§§1–6. Constructing subagent coxeter, not independently audited or owner-checked.
No efficiency or novelty claim.

Dependencies: 19, 25.

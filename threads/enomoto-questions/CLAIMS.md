# Durable claims: Enomoto questions

Existing exact claims retain their primary ownership; see [STATUS.md](STATUS.md). These entries contain reusable imported results after agent audit and subsequent owner-directed results.

The Mochizuki extended-window investigation now has its own
claim catalog. Claims 1–13 here
retain their numbering and primary ownership.

### 1. Unrestricted marked AR graphs do not determine extensions or homological data

Status: proved/agent

Statement: The ordinary valued Auslander–Reiten translation graph with projective and injective vertices marked, without dimension labels or full morphism-category data, does not in general determine extension- and summand-closed vertex subsets, syzygies (with multiplicities), vertex projective or injective dimensions, global dimension, Fac M, Sub M, or kernels of minimal right add M-approximations. These failures occur for finite-dimensional algebras over algebraically closed fields, allowing disconnected and representation-infinite algebras. This does not answer the representation-finite questions ENO-011–018.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-ar-quiver-reconstruction-audit.md)

Dependencies: none.

### 2. A regular congruence-uniform lattice is not a torsion lattice

Status: proved/agent

Statement: There exists a twelve-element congruence-uniform lattice with 3-regular undirected Hasse graph which is not isomorphic to the torsion lattice of any essentially small abelian length category. In particular congruence-uniformity, or merely semidistributivity, together with Hasse regularity is insufficient for realization as the torsion lattice of a τ-tilting finite Artin algebra.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-hearts-ice-and-grothendieck-monoids.md)

Dependencies: Enomoto’s core-label/wide correspondence; the exact finite certificate in the evidence.

### 3. Canonical saturation characterizes interval hearts

Status: proved/agent

Statement: Let A be an essentially small abelian length category and C a full isomorphism-closed subcategory. Set L={X:Hom(X,C)=0}, let rX be the largest L-subobject, and let V_C be the least torsion class containing C and closed under r. Then C is a torsion-interval heart iff V_C∩L^⊥₀=C, equivalently X/rX∈C for every X∈V_C. In this case C=V_C∩(V_C∩L)^⊥₀, and V_C is contained in the upper endpoint of every interval presentation of C.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-hearts-ice-and-grothendieck-monoids.md)

Dependencies: none.

### 4. Brick-annihilating quotients preserve the wide poset

Status: proved/agent

Statement: Let A be an Artin algebra and I an ideal annihilating every finite brick. Then W↦W∩mod(A/I) is an order isomorphism wide A→wide(A/I), preserving intrinsic simple objects. In particular for a connected split bound-quiver Nakayama algebra with n simples and radical J, wide A≅wide(A/J^n).

Evidence:

- [Proof and audit](notes/2026-09-12-213900-wide-poset-and-relative-finiteness-boundaries.md)

Dependencies: The semibrick–wide correspondence.

### 5. The full Kronecker wide lattice has no Artin order-dual realization

Status: proved/agent

Statement: Let K be the two-arrow Kronecker algebra over C. There is no Artin algebra Γ such that wide K≅(wide Γ)^op, where wide denotes all wide subcategories of finite modules.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-wide-poset-and-relative-finiteness-boundaries.md)

Dependencies: none.

### 6. ICE covers and outgoing counts from torsion and wide subcategories

Status: proved/agent

Statement: Let C be ICE-closed in finite modules over an Artin algebra, W its least wide hull, T_W torsion closure in W, and Q_C={C∩V:V⊊W wide}. Its lower ICE covers are the disjoint union of its lower covers in tors W and {D maximal in Q_C:T_W(D)=C}. The number of outgoing arrows is |sim L_C| plus the cardinality of the second set, where L_C={X∈C:ker(Y→X)∈C for every map from Y∈C}. If wide W is finite, Q_C can be replaced by intersections with wide coatoms before taking maximal elements.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-hearts-ice-and-grothendieck-monoids.md)

Dependencies: Enomoto–Sakai’s sincere torsion/wide correspondence and Asai–Pfeifer’s brick-label theorem, with exact sources in the evidence.

### 7. Weyl-group parameters count ICE subcategories

Status: proved/agent

Statement: Let Λ be a τ-tilting finite Artin algebra and θ:tors Λ→(W,≤_R) an order isomorphism for a finite Coxeter system (W,S). The pairs (u,x), with u∈W, J=Asc_R(u), x∈W_J and supp(x)=J, parametrize ICE Λ via θ⁻¹(ux)∩θ⁻¹(u)^⊥₀. Thus #ICE Λ=Σ_{w∈W}Σ_{K⊆Des_R(w)}(−1)^{|Des_R(w)|−|K|}|W_K|. This applies to ordinary Dynkin preprojective algebras of types A,D,E over algebraically closed fields.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-hearts-ice-and-grothendieck-monoids.md)

Dependencies: Enomoto–Sakai’s sincere torsion/wide correspondence; Mizuno’s weak-order theorem.

### 8. Representable defects classify higher exact structures

Status: proved/agent

Statement: Let C be a locally small additive category and n≥2. Let E_n(C) consist of functors F with a resolution 0→h_A(n+1)→…→h_A0→F→0 by representables h_X=C(−,X), and Ext^i(F,h_X)=0 for every X and 0≤i≤n. Let T(F)(X)=Ext^{n+1}(F,h_X), P(Fclass) select objects for which all maps from representables have image and cokernel in Fclass, and O=T⁻¹PT. The n-exact structures on C are in inclusion-preserving bijection with nonempty isomorphism-closed extension-closed full classes Fclass⊆E_n(C) fixed by P and O. The inverse selects the n-exact complexes with defects in Fclass. There is a greatest n-exact structure. Idempotent completeness is not required.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-higher-exact-structure-proof-audit.md)

Dependencies: Jasso’s n-exact axioms and Herschend–Liu–Nakaoka’s homotopy invariance, checked in the evidence.

### 9. Invertible classes correspond to the smallest Serre subcategory

Status: proved/literature

Statement: Let E be a skeletally small extriangulated category and S₀ its smallest Serre subcategory, where Serre means full additive and, in each conflation, membership of the middle term is equivalent to membership of both end terms. Then [X] is a unit of M(E) iff X∈S₀.

Evidence:

- [Proof and audit](notes/2026-09-12-213900-hearts-ice-and-grothendieck-monoids.md)

Dependencies: Enomoto–Saito 2208.02928v2, Proposition 6.1, source lines 2692–2703.

### 10. Finite triangulated AR graphs determine approximations and fibres

Status: proved/agent

Statement: Let T be a Hom-finite k-linear Krull–Schmidt triangulated category
with finitely many indecomposable isomorphism classes and AR triangles, over
an algebraically closed field k. Its AR translation graph, retaining arrow
multiplicities and the actual AR translation, determines the source E and
fibre K of every minimal right add M-approximation triangle K→E→X→ΣK,
with all summand multiplicities, and dually the target and cone of minimal
left approximations. No standardness assumption is required.

Evidence:

- [Proof and source audit](notes/2026-09-14-085617-finite-triangulated-approximation-and-extension-closure.md)

Dependencies: Iyama's finite τ-category quotient and ladder theorems;
Iyama–Yoshino's triangulated Wakamatsu lemma; exact source locators in the
evidence.

### 11. Finite valued τ-quivers determine minimal approximation sources and targets

Status: proved/agent

Statement: Let C be a Hom-finite k-linear Krull–Schmidt τ-category over any
field k, with finitely many indecomposable isomorphism classes. Its valued
AR τ-quiver, retaining both valuations and intrinsic partial translations,
determines the source of every minimal right add M-approximation and the
target of every minimal left approximation, with all summand multiplicities.
Inputs for M and the approximated object are their support and multiplicity
vector, respectively. Strictness and standardness are not required.

Evidence:

- [Proof and input correction](notes/2026-09-14-091124-finite-tau-approximations-and-extriangulated-mesh-closure.md)

Dependencies: Iyama's quotient τ-category and ladder theorems, with exact
source locators and the functor-category argument in the evidence.

### 12. Minimal weak kernels are controlled by the stable socle

Status: proved/agent

Statement: Let C be a finite Hom-finite k-linear Krull–Schmidt τ-category,
f:E→X a minimal right add M-approximation with indecomposable X outside
add M, K→E its minimal weak kernel, and F=(C/[add M])(−,X). For
Y=τ⁻T≠0, [K:T]·dim_k(End(T)/rad End(T)) equals the dimension of
Hom_mod C(S_Y,F) modulo maps factoring through projective functors;
[K:T]=0 if τ⁻T=0. Equivalently subtract from (soc F)(Y) the image of
Hom(S_Y,C(−,X)) under C(−,X)→F. The valued τ-quiver determines all these
weak kernels if C is strict, or for targets whose representables have
simple socle; zero approximations have weak kernel zero. The latter case
includes every finite Hom-finite triangulated category. The uncorrected
translated quotient-socle formula can fail for nonzero approximations in a
finite non-strict τ-category.

Evidence:

- [Proof and seven-object example](notes/2026-09-14-094341-finite-tau-minimal-weak-kernels-stable-socle.md)
- [Exact GF(2) verification](../../results/enomoto-questions/finite-tau-weak-kernel-check.md)

Dependencies: enomoto-questions:11; Iyama's τ-sequence and quotient-ladder
theorems, with exact source locators in the evidence.

### 13. Finite split τ-quivers determine minimal approximation weak kernels

Status: proved/agent

Statement: Fix a field k. Let C be a Hom-finite k-linear Krull–Schmidt
τ-category with finitely many indecomposables and End(U)/rad End(U)=k for
every indecomposable U. Its intrinsic AR τ-quiver determines every minimal
right add M-approximation source and minimal weak-kernel object, with all
summand multiplicities, and dually minimal left approximations and minimal
weak cokernels. Neither strictness, standardness, nor acyclicity is required.
If J^(l+1)=0, a layered mesh category with 3l+1 copies of each vertex
suffices for reconstruction; l is graph-computable. This applies to every
finite split extended module window D^[−d,0](mod A). The field is fixed:
characteristic independence and merely valued nonsplit input are not asserted.

Evidence:

- [Finite layered functor, folding and minimality proof](notes/2026-09-14-101946-finite-tau-weak-kernels-via-layered-meshes.md)
- [Exact layered-cover verification](../../results/enomoto-questions/finite-tau-layered-kernel-check.md)

Dependencies: Iyama's τ-sequence, radical-layer and mesh-realization theorems;
Zhou's extended-module AR existence theorem for the window application,
with exact source locators in the evidence.

### 14. Finite resolving generation supplies finite injective cogeneration

Status: proved/agent

Statement: Let A be an Artin algebra and E=res G for a finite left
A-module G. If E has enough relative injectives, it has a finite
injective cogenerator. Separately, an extension- and summand-closed
subcategory with a finite Ext-progenerator and enough Ext-injectives has
a finite Ext-injective cogenerator whenever it has weak kernels; in
particular when it is contravariantly finite in its ambient module category.

Evidence: [Resolving generation and the ENO-004 approximation subquestion](notes/2026-10-08-230244-eno004-resolving-realization-and-finiteness.md).

Dependencies: resolving-pic:8 for the weak-kernel implication; the finite
resolving-generation argument is direct.

### 15. Self-orthogonal families realize prescribed relative injectives

Status: proved/agent

Statement: Let W be an additive summand-closed subcategory of finite left
modules over an Artin algebra A, with A in W and Ext_A^{>0}(W,W)=0.
Then res W has enough injectives, its projectives are proj A, and its
injectives are exactly W. It has a finite injective cogenerator exactly
when W has finitely many indecomposable types. For selfinjective A,
failure of ENO-004 among resolving subcategories is therefore equivalent
to existence of an infinite family of pairwise nonisomorphic indecomposable
modules mutually orthogonal in all positive Ext degrees.

Evidence: [Explicit resolving realization](notes/2026-10-08-230244-eno004-resolving-realization-and-finiteness.md).

Dependencies: none; Wakamatsu-subcategory antecedents are identified in
the evidence note.

### 16. An infinite family with only a third positive self-extension

Status: proved/agent

Statement: Over every characteristic-zero field k, a fixed split basic
connected algebra B of dimension 56 and global dimension three has finite
left modules M_n, n>=0, of dimension vector (n+1,n+1,n+1,n+1), with
Ext_B^r(M_m,M_n)=k when m=n and r is 0 or 3, and zero otherwise
for r>=0. Each M_n is a brick of projective dimension three.

Evidence: [Four-vertex homogenized sl2 construction and exact resolution](notes/2026-10-08-230244-four-vertex-sl2-ext-family.md);
[exact QPA corroboration for n=0,1,2 over Q](../../results/enomoto-questions/eno004-sl2-four-vertices.md).

Dependencies: PBW and Whitehead's lemmas; the exact scope and local source
locators are in the evidence note.

### 17. An infinite orthogonal periodic family over a symmetric algebra

Status: proved/agent

Statement: Over every characteristic-zero field k, the 112-dimensional
symmetric trivial extension A of the algebra B in claim 16 has inflated
left modules N_n of dimension 4(n+1), n>=0, with
Ext_A^a(N_m,N_n)=k exactly when m=n and a>=0 is congruent to 0 or 3
modulo 4, and zero otherwise. Each N_n is a brick of stable period
exactly four. For the source family, Ext_B^a(M_n,B) vanishes outside
a=3, where it is D M_n as a right B-module. Neither family is
self-orthogonal.

Evidence: [Regular duality, symmetric realization and all-degree Ext profile](notes/2026-10-11-155108-eno004-periodic-family-and-triangular-obstruction.md).

Dependencies: claim 16 and its projective-resolution construction.

### 18. Periodic diagonal inputs obstruct triangular self-orthogonality

Status: proved/agent

Statement: Let C be a finite-dimensional selfinjective algebra and F a
finite C-C-bimodule projective on both sides. Put Lambda=[[C,0],[F,C]],
D_0(U)=(U,FU,1), D_1(U)=(0,U,0). Let X,Y have common stable period
p>0, with at least one nonprojective, and P_X,P_Y be complete projective
resolutions. For the degree-zero cokernel Z of any cone of a lifted
stable map D_1(P_Y)->D_0(P_X), at least one of
Ext_Lambda^1(Z,Z), Ext_Lambda^p(Z,Z), Ext_Lambda^{p+1}(Z,Z) is nonzero.

Evidence: [Periodic-input dimension obstruction](notes/2026-10-11-155108-eno004-periodic-family-and-triangular-obstruction.md#5-periodic-inputs-obstruct-every-side-projective-two-column-cone).

Dependencies: none; the complete-resolution argument is in the evidence.

### 19. An infinite all-degree self-orthogonal family over one ordinary algebra

Status: proved/agent

Statement: There is a fixed split basic 3249-dimensional Q-algebra C with
five simples and bricks L_n, n>=0, of dimension vector
(n+1,n+1,n+1,n+1,0), such that Hom_C(L_m,L_n)=Q for m=n and zero
otherwise, and Ext_C^a(L_m,L_n)=0 for every a>0 and all m,n. Every
L_n has infinite projective dimension. For the added idempotent e,
Hom_C(L_n,C) is (eC)^{4(n+1)}; its only nonzero positive regular Ext
is Ext_C^2(L_n,C)=D L_n, inflated through C->B on the right.
The exact-category consequences and failure of enough injectives in both
its resolving closure and full left perpendicular are in Claim 25.

Evidence: [Nonsplit Hochschild cancellation, ordinary realization and regular defect](notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md);
[bounded characteristic-map corroboration](../../results/enomoto-questions/eno004-hochschild-characteristic.md).

Dependencies: claim 16 for the seed family and claim 17 for its regular
Ext calculation; derived-quotient and minimal-model sources are identified
in the proof note. The all-n conclusion is proved by the argument, not by
the finite computation.

### 20. Homological wide embeddings with rank-one Grothendieck image

Status: proved/agent

Statement: Over any characteristic-zero field, scalar-extend C and L_n
from Claim 19. For I contained in N, W_I=add{L_i:i in I} is a homological
semisimple wide subcategory and D^b(W_I) embeds fully faithfully with
image S_I=thick{L_i:i in I}. Both the wide interval below W_N and the
thick interval below S_N are P(N). The K_0 map sends [L_i] to (i+1)v,
v=(1,1,1,1,0), and has rank-one image for nonempty I. Every L_i has
infinite pd and id; every nonempty S_I is neither left nor right
admissible and intersects neither the perfect nor the bounded-injective
complexes nontrivially. W_I has both abelian adjoints exactly for finite I;
for infinite I it is neither covariantly nor contravariantly finite and
S_I has no classical generator. The basic object L_0+L_1+L_2[1] has
End=k^3, zero Hom in every nonzero shift, and zero ambient K_0 class.

Evidence: [Derived, numerical and approximation consequences](notes/2026-10-11-172416-self-orthogonal-semibrick-consequences.md), Sections 1--3.

Dependencies: 19.

### 21. Unbounded semisimple targets of homological ring epimorphisms

Status: proved/agent

Statement: For C over a characteristic-zero field as in Claim 20 and
any finite nonempty I contained in N, simultaneous action gives a
homological ring epimorphism C->R_I=product_(i in I) M_(4(i+1))(k).
Restriction has finite-module image W_I. For I={0,...,r-1}, R_I has r
simples and dimension (8/3)r(r+1)(2r+1), so neither invariant has a
finite C-dependent bound. R_I has infinite projective dimension as a
C-module on both sides. The induced map on projective K_0 has rank one.

Evidence: [Explicit epimorphisms and Tor proof](notes/2026-10-11-172416-self-orthogonal-semibrick-consequences.md#4-homological-ring-epimorphisms-with-unbounded-semisimple-rank).

Dependencies: 19--20.

### 22. A sincere grade-three semibrick and hereditary derived embeddings

Status: proved/agent

Statement: With P=Ce and d_n=4(n+1), the basis evaluation L_n->P^{d_n}
is monic. Its cokernels K_n form an infinite self-orthogonal semibrick
over the same characteristic-zero algebra C, with dimension vectors
(n+1)(139,59,19,3,4) and infinite pd and id. Their regular Ext is zero
in every nonnegative degree except Ext_C^3(K_n,C)=D L_n. In particular
these bricks are sincere and have grade three. Finite subsets give
homological epimorphisms to products of M_(224(n+1))(k), killing no
primitive vertex idempotent. For finite I, End_C(P+sum_(i in I)L_i)^op
is a hereditary star algebra with |I|+1 vertices and 4(i+1) parallel
arrows on each arm, whose bounded derived category embeds fully
faithfully into D^b(mod C). In particular the 4(n+1)-Kronecker derived
categories embed for every n; t-exactness is not asserted.

Evidence: [Mutation, pure regular defect and hereditary embeddings](notes/2026-10-11-172416-self-orthogonal-semibrick-consequences.md), Sections 5--6.

Dependencies: 19--21.

### 23. Infinite homological replication of any finite module category

Status: proved/agent

Statement: Let k have characteristic zero, take C,L_n as in Claim 20,
and let A be any finite-dimensional k-algebra. The exact functors
F_n:mod A->mod(C tensor_k A), X->L_n tensor_k X, satisfy
Ext^t(F_m X,F_n Y)=Ext_A^t(X,Y) for m=n and zero otherwise, for every
t>=0. They give a homological wide embedding of finite-support families
of A-modules and a fully faithful bounded derived embedding. Thus one
fixed algebra of dimension 3249 dim A contains infinitely many mutually
all-degree-orthogonal homological copies of mod A. Their finite-support
union has enough internal projectives and injectives but no finite
generator or cogenerator.

Evidence: [Tensor-replication proof and scope](notes/2026-10-11-172416-self-orthogonal-semibrick-consequences.md#7-tensor-replication-of-arbitrary-module-categories).

Dependencies: 19.

### 24. Unbounded eventual Ext and regular-orthogonal syzygy families

Status: proved/agent

Statement: For C,L_n in characteristic zero as in Claim 20 and every
r>=2, Ext_C^(r+1)(L_m,Omega^r L_n)=delta_(m,n) k and all higher
groups vanish. The modules Y_(n,r)=Omega^r L_n have infinite pd,
Ext_C^{>0}(Y_(n,r),C)=0, Ext_C^1(Y_(m,r),Y_(n,r))=delta_(m,n) k,
and Ext_C^a(Y_(m,r),Y_(n,r))=0 for a>=2. Hence C fails Auslander's
condition, its uniform version, the symmetric Auslander condition and
numerical GARC at cutoff one. The modules L_0+Omega^r L_0 have last
nonzero self-Ext degree r+1, proving fed(C)=infinity. No finite
projective dimension or ARC counterexample is asserted.

Evidence: [Exact syzygy and eventual-Ext formulas](notes/2026-10-11-172416-self-orthogonal-semibrick-consequences.md#8-explicit-unbounded-eventual-ext-and-a-regular-orthogonal-syzygy-family).

Dependencies: 19.

### 25. Neither the resolving closure nor the full perpendicular has enough injectives

Status: proved/agent

Statement: In the characteristic-zero construction of Claim 19, put
R=res{L_n:n>=0} and E={}^perp{L_n:n>=0} inside mod C, using all positive Ext.
Both have projectives exactly proj C, C as a finite Ext-progenerator,
and infinitely many indecomposable relative injectives L_n; neither has
a finite injective cogenerator or enough injectives. C admits no
admissible embedding into a relative injective of either category.
Every X in R has finite support {n:Ext_C^1(L_n,X)!=0}. For every relative
injective I of E, every nonzero I->L_n is surjective, so
Hom_C(I,L_n)=0 whenever 4(n+1)>dim_k I. No old-vertex projective C f_j
admits an admissible injective embedding in E, and C has no left
Inj(E)-approximation. The proper W-coresolution category for W=add{L_n}
equals W, not E. Finite Ext-one support on all of E is not asserted.

Evidence: [Resolving-closure obstruction](notes/2026-10-11-182338-enough-injectives-finite-support-obstruction.md);
[full-perpendicular obstruction](notes/2026-10-11-185853-perpendicular-injectives-surjective-arrow-obstruction.md).

Dependencies: 19. The new perpendicular obstruction uses the ordinary
algebra presentation and sl_2 modules, not the all-degree cancellation.

### 26. The large perpendicular has enough injectives but a product/sum defect

Status: proved/agent

Statement: In the characteristic-zero construction of Claim 19, let
E_big={}^perp{L_n:n>=0} inside Mod C, using all positive Ext, and
F=E_big^{perp_1}. E_big is definable and resolving, and (E_big,F) is a
complete hereditary cotorsion pair. E_big has enough relative injectives,
but any admissible embedding of C into one has infinite-dimensional
middle term. For T=direct_sum_n L_n, P=product_n L_n and U=P/T,
0->T->P->U->0 is a nonsplit pure exact sequence in E_big. P and each L_n
are relatively injective, whereas T is not. Hom and all positive Ext
between U and each individual L_n vanish in both directions, but
Ext_C^1(U,T)!=0. Thus {}^perp T is strictly contained in {}^perp P=E_big,
although their finite-dimensional parts coincide. F is not closed under
coproducts or direct limits, and the cotorsion pair is not of finite type;
it is not a module-telescope counterexample.

Evidence: [Large perpendicular and the product/sum defect](notes/2026-10-11-191804-large-perpendicular-and-product-sum-defect.md).

Dependencies: 19 and 25; the Eklof--Trlifaj application and its hypotheses
are recorded in the proof.

### 27. Unbounded semisimple localizations have a finite/infinite smashing dichotomy

Status: proved/agent

Statement: For S contained in N, the functor
Phi_S:D(Mod C)->product_(n in S) D(k), X |-> (DL_n tensor_C^L X)_n,
is a localization with fully faithful right adjoint
Psi_S((V_n))=product_(n in S)(L_n tensor_k V_n). Its kernel K_S is
smashing exactly when S is finite. For infinite S it is not generated
by ambient compact objects, and its quotient has no single compact
generator. K_S=intersection_(n in S) K_{ {n} }, so countable intersections
of these smashing kernels need not be smashing. Separately, the sum
functor F_S((V_n))=direct_sum_(n in S)(L_n tensor_k V_n) is fully faithful
with image Loc{L_n:n in S}; this image has no nonzero ambient compacts
and is not smashing for nonempty S. Both [0,Loc{L_n:n>=0}] and
[K_N,D(Mod C)] are Boolean localizing-subcategory intervals. The nonzero
U of Claim 26 lies in K_N and in Loc{L_n}^perp. The finite-S smashing
kernels are compactly generated by Claim 31; the telescope conjecture for
all smashing subcategories of D(Mod C) remains undecided.

Evidence: [Unbounded localizations and the precise telescope boundary](notes/2026-10-11-191804-unbounded-localizations-and-telescope-boundary.md).

Dependencies: 19, 21 and 26.

### 28. The self-orthogonal semibrick is nowhere tau-rigid

Status: proved/agent

Statement: In the characteristic-zero construction of Claim 19, for all
m,n>=0, dim Hom_C(L_m,tau L_n) = dim Hom_C(tau^- L_n,L_m) =
2(m+1)(n+1)+delta_(m,n). Hence no L_n is tau-rigid or tau^-rigid,
although each is a brick with Ext_C^{>0}(L_n,L_n)=0; every map
L_m -> tau L_n factors through the injective envelope D(f_3C)^{m+1},
and every map tau^- L_n -> L_m through the projective cover
(Cf_0)^{m+1}. The minimal projective presentation of L_n is
(Cf_1)^{3(n+1)} (+) (Ce)^{4(n+1)} -> (Cf_0)^{n+1}, so
g^{L_n}=(n+1)([Cf_0]-3[Cf_1]-4[Ce]); the right presentation of D L_n
is (f_2C)^{3(n+1)} -> (f_3C)^{n+1}. These two-term complexes are
pairwise and individually non-presilting, and L_n is not Ext-projective
in Fac L_n. Each torsion class T(L_n) lies in mod(C/CeC), and M_n is not
tau_B-rigid either.

Evidence: [Presentations, g-vectors and the translate pairing](notes/2026-10-12-180144-non-tau-rigid-semibrick-and-characteristic-zero-boundedness.md).

Dependencies: 17, 19.

### 29. Self-orthogonal modules of unbounded excess on one fixed algebra

Status: proved/agent

Statement: Over every field of characteristic zero, for every finite I
contained in N, the left C-module Ce (+) (+)_(i in I) L_i of Claim 19 is
basic, self-orthogonal in every positive degree, has |I|+1 indecomposable
summands over the five-simple algebra C, has a projective summand, has
dimension vectors of its non-projective summands on the single ray
spanned by (1,1,1,1,0), and has the hereditary star algebra of Claim 22
as endomorphism algebra. The right module (+)_(i in I) D L_i over C^op is
basic and self-orthogonal with |I| summands. Thus the excess |T|-n(C)
of self-orthogonal modules over one fixed algebra is unbounded in
characteristic zero. Boundedness itself is already refuted over every
field with an element of infinite multiplicative order by
[Negative-degree calculation and symmetric transfer over the original field](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md), with excess one. Every summand L_i has
infinite projective dimension, so finite-pd Boundedness is not addressed.

Evidence: [Theorem B](notes/2026-10-12-180144-non-tau-rigid-semibrick-and-characteristic-zero-boundedness.md#5-theorem-b);
[self-orthogonality of the star module](notes/2026-10-11-172416-self-orthogonal-semibrick-consequences.md#6-hereditary-derived-categories-of-unbounded-rank-and-arrow-number).

Dependencies: 19, 20, 22.

### 30. The semibrick stays Ext-one orthogonal over the symmetric trivial extension

Status: proved/agent

Statement: Let T(C) be the trivial extension algebra C (x) DC of the
characteristic-zero algebra C of Claim 19, a symmetric algebra with five
simples and dimension 6498. The modules L_n, inflated along T(C) -> C,
satisfy Hom_(T(C))(L_m,L_n)=delta_(m,n) k and Ext_(T(C))^1(L_m,L_n)=0
for all m,n>=0. Thus they form an infinite rigid semibrick over a
symmetric algebra, and L_0 (+) ... (+) L_r is a basic rigid T(C)-module
with r+1 summands for every r. Every map L_m -> Omega^2_(T(C)) L_n
factors through a projective. Ext groups over T(C) in degrees at least
two are not determined.

Evidence: [Theorem C](notes/2026-10-12-180144-non-tau-rigid-semibrick-and-characteristic-zero-boundedness.md#6-theorem-c-first-extensions-over-the-trivial-extension).

Dependencies: 19.

### 31. Finite semibrick localizations are stably flat universal localizations

Status: proved/agent

Statement: In the characteristic-zero construction of Claim 19, let S be
a finite nonempty subset of N and R_S=product_(n in S) End_k(L_n). Then
C -> R_S is the universal localization of C at an explicit finite set of
maps between finitely generated projectives: 0->Ce, the three t-arrows,
and one homogenized linear matrix killing ann_U(V_n), n in S. It is
stably flat. Hence the smashing kernel K_S of Claim 27 is generated by
one compact object G_S, with K_S intersect perf C=thick(G_S), and the
telescope assertion holds for every finite-S kernel. K_{-1}(thick G_S)
is Z^S/Z(n+1)_(n in S), that is Z^(|S|-1)+Z/gcd{n+1}; every Z^r+Z/m
occurs. Unless S={0}, thick(G_S) has no bounded t-structure, and the
complementary side D(REnd G_S) of the recollement with D(Mod R_S) is
not dg Morita equivalent to any finite-dimensional algebra.

Evidence: [Universal localization, K-theory and recollements](notes/2026-10-12-181622-telescope-universal-localization-and-spherical-twists.md#2-theorem-a-the-finite-kernels-are-universal-localizations).

Dependencies: 19, 21, 27. Neeman–Ranicki stable flatness and
Antieau–Gepner–Heller are cited with source locators in the evidence.

### 32. Infinitely many commuting spherical twists on the seed algebra

Status: proved/agent

Statement: Over a field of characteristic zero, the bricks M_n of the
56-dimensional global-dimension-three algebra B of Claim 16 are pairwise
orthogonal 3-spherical objects of D^b(mod B), with nu M_n=M_n[3]. Their
Seidel–Thomas twists commute and generate a free abelian subgroup of
countably infinite rank of the autoequivalence group, with
T_n(M_m)=M_m[-2 delta_(m,n)]. The subgroup acting trivially on K_0(B),
{(a_n): sum a_n(n+1)^2=0}, is still free of infinite rank. Finite
generation of the full derived Picard group is not decided.

Evidence: [Spherical twists](notes/2026-10-12-181622-telescope-universal-localization-and-spherical-twists.md#5-theorem-d-infinitely-many-commuting-spherical-twists-on-dbmod-b).

Dependencies: 16, 17.

### 33. The semibrick algebra is Iwanaga–Gorenstein, with Serre-one bricks

Status: proved/agent

Statement: The characteristic-zero algebra C of Claim 19 has finite
injective dimension on both sides, so it is Iwanaga–Gorenstein. Hence
D_sg(C) is stable Gproj C, with Serre functor nu[-1]. In D_sg(C) every
L_n is nonzero and satisfies nu L_n=L_n[2], so S L_n=L_n[1]. Via the Tate
spectral sequence of the derived quotient, the L_n are pairwise orthogonal
in every degree and End^*_sg(L_n)=k+k[-1]. The excess phenomenon of
Claim 29 therefore occurs over a Gorenstein algebra.

Evidence: [Gorenstein property and the PIC perpendicular reduction](notes/2026-10-12-185646-gorenstein-property-and-pic-perpendicular-reduction.md).

Dependencies: 19, 29. The Tate identification in the evidence note is
used only for the orthogonality and endomorphism statements.

### 34. Functorially finite torsion classes are those whose cover labels generate mod A as a wide subcategory

Status: proved/agent; independently audited, not owner-checked

Statement: Let A be a finite-dimensional algebra over an arbitrary field
and T a torsion class in mod A. Let D(T) and U(T) be the brick labels of
the lower and upper covers of T in tors A. Then T is functorially finite if
and only if the smallest wide subcategory of mod A containing D(T) and
U(T) is mod A. Equivalently, in the poset tors A: with N(x) the set of
completely join-irreducible labels of the covers of x, x_down the meet of
the lower covers of x (with x_down = x if there are none), kappa the
canonical bijection from completely join-irreducible to completely
meet-irreducible elements, and w(y) the set of completely
join-irreducible j with j <= y and y_down <= kappa(j), the class x is
functorially finite if and only if N(x) is contained in w(y) for no y other
than the top element. Consequently every poset isomorphism
tors A -> tors B maps functorially finite classes onto functorially finite
classes. This answers ENO-023 affirmatively and does not prove Asai's
bicompact conjecture.

Evidence:

- [Proof](notes/2026-11-10-205457-eno023-wide-generation-characterization.md)
- [Independent proof audit](notes/2026-11-10-210032-eno023-wide-generation-audit.md)
- [Earlier conditional reduction through bicompactness](notes/2026-11-10-202446-eno023-bicompact-reduction.md)

Dependencies: none in this catalog. [asai-bicompact:1](../asai-bicompact/CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation)
contains the bicompact case of the thick-generation statement.

### 35. A reduced Grothendieck monoid can have a wild category of objects of class zero

Status: proved/agent

Statement: Over every field there is an indecomposable Hom-finite extriangulated category with Grothendieck monoid ℕ whose zero class contains a fully faithful copy of all finite-dimensional modules over the free algebra in two generators. Its smallest Serre subcategory is the stable module category of a twelve-dimensional symmetric algebra. Each positive class d contains pairwise nonisomorphic indecomposables given by modules of dimension 2n+d for every n≥d. This refutes Question 6.3 of Enomoto–Saito v2.

Evidence: [The symmetric algebra, its one-point extension and the monoid calculation](notes/2026-11-26-093618-a-reduced-grothendieck-monoid-with-a-wild-zero-class.md).

Dependencies: none in this catalog.

### 36. Every commutative monoid occurs in a category of two-term complexes

Status: proved/agent

Statement: For every set-sized commutative monoid and every field k there is a skeletally small k-linear extriangulated category of two-term complexes with that Grothendieck monoid. For these models the exact localization by the smallest Serre subcategory is split exact and realizes the quotient by the units. The models have no nonzero full triangulated subcategory with the inherited conflations. This answers Question 6.8 of Enomoto–Saito v2.

Evidence: [Two-term localization, arbitrary-monoid realization and unit quotient](notes/2026-11-26-093711-realizing-every-commutative-monoid-by-two-term-complexes.md).

Dependencies: Ara–Goodearl's realization of conical monoids by projective modules.

### 37. The Ext-orthogonal families give indecomposables of class zero

Status: proved/agent

Statement: Over every characteristic-zero field, the images of the modules Lₙ for n≥1 from Claim 20 are pairwise orthogonal exceptional objects of class zero in a Hom-finite extriangulated category with Grothendieck monoid ℕ. All their shifts and all morphisms between them are preserved. This subcategory of Dᵇ(mod C)/thick(L₀) is not idempotent-complete. Over ℂ and the algebraic numbers, sums of shifted tubular Auslander modules also give infinitely many pairwise first-extension-orthogonal indecomposables of class zero in a Hom-finite category with monoid ℕ.

Evidence: [Quotient, intrinsic monoid calculation and Hom-finiteness](notes/2026-11-26-095434-an-infinite-ext-orthogonal-family-of-grothendieck-class-zero.md).

Dependencies: Claim 20 and [auslander-questions:80](../auslander-questions/CLAIMS.md#80-a-functorially-finite-rigid-subcategory-can-have-infinite-type).

### 38. Infinitely many mutually orthogonal self-orthogonal modules over one algebra

Status: proved/agent

Statement: Over every field k of characteristic zero there are a
finite-dimensional algebra Λ with 50 simples and self-injective dimension
at most one on both sides, its symmetric trivial extension A=Λ⋉DΛ, and
pairwise nonisomorphic indecomposable nonprojective modules Z_x
(Gorenstein-projective over Λ) and M_x (over A), x in ℕ², such that
TateExt_Λ^n(Z_x,Z_y) is k for x=y and n in {0,−1} and zero otherwise,
and stable Hom_A(M_x,M_y[n]) has dimension 2 for x=y and n in {0,−1} and
is zero otherwise. Hence add(Λ,Z_x) and add(A,M_x) are self-orthogonal in
all positive degrees, contain the regular module and have infinitely many
indecomposables. Their resolving closures have a finite Ext-progenerator,
enough Ext-injectives and no finite Ext-injective cogenerator, so the
general case of ENO-004 is negative. For every r the module
A⊕M_{x_1}⊕⋯⊕M_{x_r} is Wakamatsu tilting with 50+r summands, and its
resolving closure has 50 indecomposable projectives and 50+r indecomposable
injectives. For r≥1 none of these resolving closures is contravariantly
finite. The construction applies to every set of pairwise Hom- and
Ext-orthogonal bricks over a split basic Iwanaga–Gorenstein algebra with a
scalar of infinite multiplicative order, when singular Hom is k in degrees
0 and 3 on the diagonal and zero off it and one weight vanishing on
projectives is nonzero on every member.

Evidence: [Twist normalization, mixed vanishing and the tensor bricks](notes/2026-12-03-114042-infinitely-many-orthogonal-self-orthogonal-modules-and-eno004.md).

Dependencies: 15, 19, 33; [The relative character, group inclusions and the stable Hochschild homology summand](../auslander-reiten-counterexample/notes/2026-11-28-141723-which-almost-split-maps-come-from-bimodules.md#the-relative-character), [The common induction maps, orthogonal cones and cyclic covers](../auslander-reiten-counterexample/notes/2026-11-28-141957-cyclic-covers-and-simultaneous-tachikawa-witnesses.md), [The two adjoints, the Euler derivation and the triangular comparison](../auslander-reiten-counterexample/notes/2026-11-28-145353-the-euler-derivation-and-self-extensions-from-singular-morphisms.md).

### 39. Contravariantly finite resolving subcategories over symmetric algebras are closed under cosyzygies

Status: proved/agent

Statement: Let A be a finite-dimensional symmetric algebra over a field and
𝒳 a contravariantly finite resolving subcategory of mod A closed under
direct summands. Then 𝒳 is closed under cosyzygies, its Ext-projectives
and its Ext-injectives are exactly the projective modules, and the stable
category is the orthogonal direct sum of the image of 𝒳 and its
perpendicular. If A is connected, 𝒳 is proj A or mod A. Equivalently,
every co-t-structure on the stable category has zero coheart and splits
it into two orthogonal triangulated subcategories. Hence for a
nonprojective self-orthogonal module M over a symmetric algebra, in
particular for the modules M_x of Claim 38, no resolving subcategory 𝒳
with M∈𝒳⊆^⊥M is contravariantly finite, and M^⊥ is not covariantly
finite. For a self-injective algebra and a contravariantly finite
resolving 𝒳: the Ext-projectives are the projectives, 𝒳 has enough
Ext-injectives, these are the projectives if and only if 𝒳 is closed
under cosyzygies, and every nonprojective Ext-injective is a
counterexample to the second Tachikawa conjecture. The same holds inside
the Gorenstein-projective modules of any algebra, with the
Auslander–Reiten conjecture in place of the Tachikawa conjecture. So the
two numbers of ENO-047 agree for contravariantly finite resolving
subcategories over symmetric algebras and over self-injective algebras
satisfying the second Tachikawa conjecture. The proof extends to
self-injective algebras when 𝒳 is stable under the Nakayama functor; the
Nakayama algebra with two simples and Loewy length four has a resolving
subcategory of finite type other than proj and mod. ENO-047 stays open
in general. Novelty is not established; only commutative analogues were
found.

Evidence: [Theorem 1, Corollary 2 and Proposition 3](notes/2026-12-03-123909-contravariantly-finite-resolving-subcategories-over-symmetric-algebras.md).

Dependencies: Claim 38 for the application. Krause–Solberg, Applications
of cotorsion pairs (2003), Corollary 0.3; Iyama–Yoshino,
arXiv:math/0607736v3, torsion pairs from contravariantly finite
extension-closed subcategories; stable duality for symmetric algebras,
with the trace-pairing proof in the
[bimodule note](../auslander-reiten-counterexample/notes/2026-11-28-141723-which-almost-split-maps-come-from-bimodules.md).
Locators are in the evidence note.

### 40. Constraints on infinite self-orthogonal families in finite global dimension

Status: proved/agent

Statement: Let Γ be a finite-dimensional algebra of finite global
dimension with n simples and (W_a) pairwise nonisomorphic indecomposable
modules with all positive Ext groups among them zero. Every finite matrix
(dim Hom(W_a,W_b)) has rank at most n. At most n members are pairwise
Hom-orthogonal, and no n+1 members W_1,…,W_(n+1) have Hom(W_b,W_a)=0 for
all a<b. An infinite family has members of unbounded dimension and an
infinite subfamily with nonzero Hom in both directions between any two
members. So an infinite self-orthogonal semibrick, as in Claim 19, does
not exist in finite global dimension, and the infinite family of
boundedness-counterexample:106 has these properties. For algebras A₁, A₂
and pairwise nonisomorphic modules E_a⊗F_a over A₁⊗A₂, with E_a and F_a
indecomposable of projective dimension at most one and all positive Ext
groups among the tensor products zero, the family is finite; this covers
the shape of the infinite Ext¹-rigid family of auslander-questions:80. If
Γ=End_Λ(Λ⊕G)^op has finite global dimension and Ext_Λ^i(G,Y)=0 for all
i>0, then Y has finite injective dimension, so the modules of Claim 38
are not carried to finite global dimension by such an Ext-preserving
embedding. Over any algebra, an infinite family of pairwise nonisomorphic
indecomposables in which all maps between distinct members factor through
projectives has no contravariantly finite additive closure, with or
without the projectives; so the infinite self-orthogonal subcategories of
Claims 19 and 38 and of boundedness-counterexample:106 are not
functorially finite. By contrast, over any finite-dimensional algebra, an all-degree self-orthogonal subcategory admitting right or left approximations has finite type ([self-orthogonal-pathologies:114](../self-orthogonal-pathologies/CLAIMS.md#114-functorially-finite-all-degree-self-orthogonal-subcategories-have-finite-type), `proved/agent`).

Evidence: [Propositions 4, 5 and 6 and Section 6](notes/2026-12-03-123909-contravariantly-finite-resolving-subcategories-over-symmetric-algebras.md).

Dependencies: Claim 19;
[boundedness-counterexample:100](../boundedness-counterexample/CLAIMS.md#100-boundedness-for-semibricks-and-local-summands-over-graded-algebras),
[boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension);
[auslander-questions:80](../auslander-questions/CLAIMS.md#80-a-functorially-finite-rigid-subcategory-can-have-infinite-type).
Standard inputs named in the note: the Künneth formula, Bongartz's bound,
finiteness of rigid modules in each dimension.

### 41. Inclusion and length bounds for wide and IE subcategories

Status: proved/agent

Statement: In any essentially small abelian length category record the sets of bricks receiving a nonzero map from X and sending one to X. The IE lattice is the distinct coordinatewise unions of these pairs for indecomposables, ordered by containment. For wide subcategories use the pairs of semibricks with the same order. Membership of X uses only brick witnesses of length ≤length X. Inclusion of wide subcategories can be tested locally in the graph through each simple's length. The wide lattice is atomistic and algebraic, the inverse limit as a poset of the complete lattices obtained by bounding ambient lengths of internal simples. Its compact elements have finitely many simples. The IE lattice has either chain condition iff it is finite iff every IE class has one object as generator iff there are finitely many bricks. The torsion lattice and brick graph together can miss IE elements.

Evidence: [Neighborhoods, length projections, a Nakayama pair and finite generation](notes/2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md)

Dependencies: Ringel’s correspondence, Enomoto’s IE intersection lemma

### 42. Walks and colors for all wide subcategories of a string algebra

Status: proved/agent

Statement: For any finite-dimensional string algebra kQ/I, including all gentle algebras, words and color sets of size max(ℵ₀,|k|) on primitive bands give a directed graph by a marked path test. The wide lattice consists of independent sets ordered by simultaneous containment of outgoing and incoming neighborhoods, with loops included. Comparison of finite sets uses bounded word lengths and one fresh color per relevant band. Additional word rows give the entire IE lattice. Both lattices are invariant under changes of field preserving the color cardinality.

Evidence: [Word test, comparison, uniformity and IE extension](notes/2026-12-23-120251-the-wide-lattice-of-a-string-algebra-from-walks-and-colors.md)

Dependencies: Claim 41, string and band classification

### 43. Central fibers and direct factors of the finite-length torsion lattice

Status: proved/agent

Statement: In an essentially small abelian length category with central Z-action the torsion and wide lattices are products over primes p of those for the full abelian categories where p acts by zero and scalars outside p are invertible. For a module-finite Z-algebra and finite-length modules this is the product over maximal ideals of the lattices for the finite-dimensional residue algebras, without Noetherian hypotheses. For a commutative ring both lattices are the power set of its maximal spectrum. Intrinsic directly indecomposable factors for torsion, wide and IE are indexed by the components of the undirected Ext¹ graph on simples. For torsion this graph is read off from two-atom intervals.

Evidence: [Central character and factor arguments](notes/2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md)

Dependencies: Claim 41

### 44. Functorial finiteness after adjoining a nilpotent operator

Status: proved/agent

Statement: Adjoining an arbitrary nilpotent endomorphism to objects of an abelian length category preserves its torsion, wide and IE lattices. The functorially finite torsion classes after this operation are exactly the lifts of Serre classes, and likewise for left finite wides. Thus the abstract torsion lattice fails to determine functorial finiteness among length categories, even at five elements. More generally over an algebra finite over its central base, functorial finiteness on finite-length modules is equivalent primary part by primary part to functorial finiteness on all central thickenings and bounded lengths of minimal left approximation targets there for each fixed source.

Evidence: [Nilpotent operators and the stabilization test](notes/2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md#approximations-are-extra-information)

Dependencies: Claim 43, IE intersection theorem

### 45. The quotient by units need not be a localization

Status: proved/agent

Statement: For any field k the full extriangulated subcategory of Dᵇ(mod (k×k)) on objects of nonnegative total Euler characteristic has Grothendieck monoid ℤ⊕ℕ. Localization by its smallest Serre subcategory exists and is zero. No exact localization at any class of morphisms and no exact functor to an exact category induces the quotient by the units. This refutes Enomoto–Saito v2 Question 6.6(2) in a Hom-finite example without weak idempotent completeness.

Evidence: [The retract and cone arguments](notes/2026-12-23-125712-localization-can-kill-every-object-while-the-quotient-by-units-is-infinite.md)

Dependencies: Submonoid formula from the evidence for Claim 37

### 46. The Grothendieck monoid from two projective covers

Status: proved/agent

Statement: For any skeletally small Krull–Schmidt extriangulated category take the free commutative monoid on indecomposables. For each indecomposable A and each nonzero finitely generated subfunctor U of 𝔼(−,A), impose β₁(U)=e_A+β₀(U), using the first two projectives of its minimal presentation. This gives exactly the Grothendieck monoid. There is a version whenever the idempotent completion is Krull–Schmidt. In Hom-finite linear finite type with split idempotents explicit bounds give a finite presentation computable over finite and effective algebraically closed fields.

Evidence: [Presentation, bounds and the version with missing summands](notes/2026-12-23-130017-computing-the-grothendieck-monoid-from-modules-of-extensions.md)

Dependencies: The extriangulated axioms and Hom exactness. For automatic finite-dimensionality in finite type use [extriangulated-triangulated-embedding:7](../extriangulated-triangulated-embedding/CLAIMS.md#7-finite-type-reduction-and-one-indecomposable-realization).

### 47. When Wakamatsu tilting is ordered by Ext

Status: proved/agent

Statement: In finite representation type put an arrow X→Y for positive-degree Ext between self-orthogonal indecomposables. The relation orders Wakamatsu tilting modules exactly when for every arrow X→Y the vertices Z with neither X→Z nor Z→Y have independence number below the simple count. For Nakayama algebras the Kupisch series gives this graph by an interval rule. At rank n with minimum length at least 2n, adding n to every projective length preserves the whole relation. For arbitrary Artin algebras there is a criterion using finite lists and arbitrarily large finite depths.

Evidence: [The graph, the periodic reduction and finite list criterion](notes/2026-12-23-130504-when-the-ext-relation-orders-wakamatsu-tilting-modules.md)

Dependencies: Enomoto’s finite-type cardinality and completion theorems.

### 48. Unbounded summand change across a single Hasse arrow

Status: proved/agent

Statement: For a radical-square-zero path algebra of a finite strongly connected quiver the basic Wakamatsu tilting classes are the regular module and its dual, possibly coincident. For every even n≥4 a connected representation-finite example over any field has precisely these two classes with no common indecomposable summand, and n summands at each endpoint. No bounded exchange rule reaches all classes from the regular module.

Evidence: [Strong connectivity and a separated quiver of type A₄](notes/2026-12-23-130504-one-wakamatsu-tilting-arrow-can-change-every-summand.md)

Dependencies: Interval decomposition for type A.

### 49. Split projectives classify torsion classes with generators

Status: proved/agent

Statement: In a Krull–Schmidt exact category with semiprimary endomorphism rings the torsion classes generated under deflations by one object correspond to basic normal objects M with Ext¹(M,Fac M)=0. The inverse takes all indecomposable split projectives. This covers all classes in finite type and exactly the functorially finite classes in any torsion-free class of an Artin module category. In a weakly idempotent complete exact category with enough projectives the subcategory version classifies classes admitting minimal left approximations of ambient projectives, without admissibility of those approximations.

Evidence: [Correspondence, finite tests and scope comparison](notes/2026-12-23-132428-torsion-classes-in-exact-categories-from-split-projectives.md)

Dependencies: Exact-category deflation cancellation. Compare Pan–Zhang–Zhu, Wang–Wei–Zhang–Zhou and image-closed:60.

### 50. Projective lifting by inverse systems for arbitrary torsion classes

Status: proved/agent

Statement: For any essentially small exact category the torsion lattice is the order of directed inverse systems of deflations whose stages jointly cover pairwise sums by deflations and whose colimit Ext¹ against any deflation quotient of a stage vanishes. Compare systems by coverage of every stage of one by a deflation from a stage of the other and identify mutually covering systems. The corresponding torsion class consists of the stage quotients. Projective lifting concerns small conflations. Ordinary projectives alone cannot distinguish all torsion classes.

Evidence: [Construction by finite diagrams, torsion-pair test and finite p-groups](notes/2026-12-23-132428-a-projective-lifting-test-for-every-torsion-class.md)

Dependencies: Exact-category axioms.

### 51. Ordinary join-irreducibles by single opposite-side bricks

Status: proved/agent

Statement: For every Artin algebra A and every binary join-irreducible
in the torsion lattice of finite left modules, one right A-brick H
represents it as the torsion class generated by the duals of the finite
submodules of H. Use the H for which the finite modules mapping
nontrivially to H but with no proper quotient doing so are directed
by embedding. Identify H by equality of all finite Hom-vanishing tests.
One can require H finite precisely in the completely irreducible case.
Over a field k one may take size at most max(|k|,ℵ₀)^ℵ₀. Neither
pure-injectivity nor a single left brick by finite quotients is asserted.

Evidence: [Criterion, compatible embeddings and reduction to fields](notes/2026-12-23-135035-one-opposite-side-brick-for-an-ordinary-join-irreducible.md), [common field](notes/2026-12-23-135035-a-common-field-for-incompatible-embeddings.md), [pure extension tests](notes/2026-12-23-135035-detecting-scalar-compatibility-by-pure-extensions.md), [construction of the brick](notes/2026-12-23-135035-assembling-one-brick-while-keeping-every-finite-test.md)

Dependencies: The initial tests and countable argument build on brick-semibrick-bicompact:112,115. The incompatible case uses linear algebra, Baire category and transfinite constructions as detailed in the proof.

### 52. Covers of the ideal completion and ultrafilters on finite bricks

Status: proved/agent

Statement: Let L be the torsion lattice of an essentially small abelian
length category. In Idl(L) every cover changing the supremum has the
usual finite-length brick as least join label. For t=tors S generated
by a semibrick S, the lower covers of ↓t correspond exactly to
ultrafilters on S. A least join label exists precisely for the principal
ultrafilters. For arbitrary t all lower covers of ↓t have least labels
iff t admits a finite join refining every finite join representation.
The entire completion is the ordered set of mutual perpendicular pairs
on ultrafilters of bricks with open first set, using vanishing of Hom
between two large sets.

Evidence: [Arrows, maximal ideals and the ultrafilter description](notes/2026-12-25-010611-covers-of-the-ideal-completion-and-ultrafilters-on-bricks.md)

Dependencies: brick-semibrick-bicompact:112, 123 for length-category
labels. The cardinal refinement uses brick-semibrick-bicompact:104.

### 53. Brick labeling the entire ideal completion characterizes E-finiteness

Status: proved/agent

Statement: For a finite-dimensional algebra over any field, every cover
X ⋖ Y of Idl(tors A) has a least member of Y ∖ X iff A is E-finite,
equivalently iff the completion is completely join-semidistributive.
In this case it is completely semidistributive and is the lattice of
mutual Hom-perpendicular pairs on the finite bricks and one simultaneous
infinite brick per maximal interval avoiding functorially finite points.
Every Hasse component is the original component times the Boolean
lattice on the intervals through it. The two directions of edges carry
the original labels and the corresponding infinite labels. Canonical
joins refining arbitrary representations occur precisely at principal
ideals and canonical meets at the least ideals in the supremum fibers.

Evidence: [Order, arrows, κ-pairing and canonical joins](notes/2026-12-25-010812-brick-labeling-the-ideal-completion-in-e-finite-type.md)

Dependencies: Claim 52 and brick-semibrick-bicompact:9, 109, 111, 113, 118.

### 54. Directedness can fail for a brick exhausted by finite bricks

Status: proved/agent

Statement: For a nonzero module H over an Artin algebra the finite
submodules on which all nonzero maps to H are monic are directed by
embedding iff any two nonzero finite submodules admit maps to a single
nonzero finite submodule inducing injections on Hom(−,H). Even a
scalar brick that is a directed union of finite scalar bricks can
fail this test, over a three-vertex hereditary algebra over every field.

Evidence: [Restriction test and counterexample](notes/2026-12-25-111632-directedness-of-finite-submodules-testing-a-large-brick.md)

Dependencies: None for the test and counterexample. Claim 51 for the
lattice interpretation.

### 55. Directed cofinally closed monobricks and arrows at principal ideals

Status: proved/agent

Statement: Over an Artin algebra, M(H) is the finite part of the cofinal
closure of a singleton brick H in all modules and consists of the exact
simples of the torsion-free class generated by its finite submodules.
Every nonempty directed cofinally closed monobrick occurs as such an
M(H), uniquely up to equal finite Hom tests. For a torsion-free class F
in an essentially small abelian length category, the lower covers of
↓F in Idl(torf) admitting a least join label correspond to exact simples
B of F whose upper sets in sim F are directed, identifying those with
a common upper bound. The label is the torsion-free class generated by
that upper set.

Evidence: [Singleton closure, wide projection and the upper-set test](notes/2026-12-25-112144-cofinal-closure-of-one-large-brick-and-labels-from-exact-simples.md)

Dependencies: Claim 51, brick-semibrick-bicompact:112 and Enomoto,
arXiv:2005.01626v3, Proposition 3.13 and Theorems 3.15 and 4.5.

### 56. When a large brick is simple in a wide interval heart

Status: proved/agent

Statement: For a torsion class U of all modules over a ring put F=U^⊥.
A brick H is simple in a wide interval heart with bottom U iff H∈F,
all proper quotients lie in U and the transfinite H-filtrations C
belong to W(F) defined by the cokernel test. Then [U,U∨Tors(H)] has
heart C. A wide cover with this bottom and simple H exists iff also
each nonzero object of C maps nontrivially to H. Over the three-arrow
Kronecker algebra over every field, the same non-complete ordinary
join label has one representative simple in a wide interval but in
no wide cover and another simple in no coproduct-closed wide subcategory.

Evidence: [Wide intervals, transfinite filtrations and two representatives](notes/2026-12-25-112859-when-a-large-brick-is-simple-in-a-wide-interval.md)

Dependencies: Claim 51 and brick-semibrick-bicompact:81, 102, 115, 116.

### 57. Cofinal closure and directedness for arbitrary modules

Status: proved/agent

Statement: Over any ring the cofinal closure of a monobrick M in all
modules equals the bricks among the exact simples of Torf(M). These
closures classify the torsion-free classes generated by their brick
exact simples. For set-sized M, Torf(M) is join-irreducible iff M
is nonempty directed, completely so iff M has a greatest member.
The same results hold for epibricks with Tors and reversed quotient
order, and with the brick requirement removed throughout and preorders
used. The trace on any subfamily of the simples is onto its lower
subsets and preserves joins and meets in the interval below the class.

Evidence: [Cofinal closure, correction to the large test in Claim 55, traces and filtrations](notes/2026-12-25-114250-monobricks-and-exact-simples-in-all-modules.md)

Dependencies: None.

### 58. Boundary of reconstruction by large exact simples and arbitrary orders

Status: proved/agent

Statement: For finite-dimensional algebras over any field, brick-finiteness
is equivalent to each of the following universal assertions on large
torsion-free classes, and separately to each dual assertion on large
torsion classes. Every class is generated by its exact simples, every
class is generated by its brick exact simples, all exact simples are
bricks, or the brick exact simples always form a cofinally closed
monobrick. In brick-infinite type every set-sized poset occurs as a
monobrick order and as an epibrick order of infinite modules. For the
three-arrow Kronecker algebra the same exact simples, all finite bricks
with a greatest member, occur for a completely join-irreducible and
a join-reducible class on each side.

Evidence: [Kronecker examples, all-field boundary and prescribed orders](notes/2026-12-25-114347-the-limit-of-monobrick-reconstruction-and-arbitrary-orders.md)

Dependencies: Claim 57 and brick-semibrick-bicompact:103.

### 59. Height and countability of the left finite wide poset

Status: proved/agent

Statement: Over any Artin algebra with n simple types the left finite
wide subcategories under inclusion form a countable bounded poset of
height n. Every element is equivalent to a finite module category over
an Artin algebra. Each proper inclusion in this poset strictly increases
the number of internal simple types, and the smaller element is left
finite inside the larger one.

Evidence: [Generation, internal passage and positive functionals](notes/2026-12-31-212616-height-and-countability-of-the-left-finite-wide-poset.md)

Dependencies: None.

### 60. All finite bounded posets below left finite semisimple wide subcategories

Status: proved/agent

Statement: Given r ≥ 1 and any family F of subsets of an r-element
set containing the empty and full sets, there is over every field a
connected split basic finite-dimensional quadratic monomial algebra
of global dimension at most two with a semisimple wide subcategory
whose r scalar simples are indexed by that set. The subsets giving
ambient left finite wide subcategories are exactly F. Hence every
finite bounded poset occurs as a principal interval of left finite
wide subcategories.

Evidence: [Construction and the exact test for left finiteness](notes/2026-12-31-212616-every-finite-bounded-poset-below-a-left-finite-wide-subcategory.md)

Dependencies: None.

### 61. Complements, sphere retracts and congruences of wide lattices

Status: proved/agent

Statement: For any essentially small abelian length category every
principal lower interval of the wide lattice has Serre complements
inside its top. For a top with n ≥ 2 simple types, the proper part
retracts onto the proper part of the Boolean lattice on these types, giving a
sphere of dimension n−2 on order complexes. Complete congruences are
exactly kernels of projections forgetting arbitrary components of the
undirected Ext¹ graph on simples. With finitely many simple types,
this holds for all congruences, giving a Boolean lattice on the blocks
for Artin algebras.

Evidence: [Serre complements, retractions and congruences](notes/2026-12-31-213049-serre-complements-and-all-lattice-congruences-of-wide-subcategories.md)

Dependencies: Claims 41 and 43.

### 62. Modularity and the two semimodular laws for wide lattices

Status: proved/agent

Statement: For any essentially small abelian length category the
wide lattice is modular iff upper semimodular iff lower semimodular
iff every pair of distinct atoms has join covering both. Equivalently
each Ext¹ component has at most two simple types, with the ambient
simples the only two-element semibrick in each two-type component.
For Artin algebras this means exactly that each block is brick-finite
with at most two simple types. Either semidistributive law is equivalent
to being Boolean, equivalently all components have one simple type.

Evidence: [Two- and three-type obstructions and the product description](notes/2026-12-31-213049-exactly-when-the-wide-lattice-is-semimodular.md)

Dependencies: Claims 41, 43 and 61, brick-semibrick-bicompact:1 and 9.

### 63. Uniform size bounds from a finite torsion lattice

Status: proved/agent

Statement: For an essentially small abelian length category with
m < ∞ torsion classes and n ≥ 1 simple types, put R = (1+3mn)^m
and D = m R². Every brick has composition multiplicities at most
R and length at most nR. For basic finite-dimensional algebras
over any field, chamber g-matrices and their inverse transposes
have entries bounded in absolute value by R. The quotient by the
common brick annihilator has the same torsion lattice, has corner
dimensions at most D times the smaller of the two residue division
algebra dimensions and has projectives of length at most nD per
indecomposable on either side.

Evidence: [Composition bounds and the stronger corner estimate](notes/2026-12-31-215128-a-smooth-newton-polytope-for-a-finite-torsion-lattice.md#uniform-size) · [Fan bounds, residue ratios and the common quotient](notes/2026-12-31-213950-uniform-size-bounds-from-a-finite-torsion-lattice.md)

Dependencies: Claims 41, 43 and 66.

### 64. Arithmetic characterization of finite torsion lattices

Status: proved/agent

Statement: A nontrivial finite lattice occurs for a τ-tilting finite
Artin algebra iff its directly indecomposable factors admit the
integer cone, permutation and invariant prime certificates of the
evidence note. The certificate test is decidable for each value
of one positive integer per factor and gives recursive enumerability
in general. Split realization over some field is decidable and
equivalent to split realization over a finite field. No general
decision bound on the permutation degrees is claimed.

Evidence: [Polynomial systems, reduction of residue rings and invariant primes](notes/2026-12-31-213950-a-finite-certificate-for-realizing-a-torsion-lattice.md)

Dependencies: Claims 43 and 63.

### 65. Exactly which torsion intervals are detected by Newton faces

Status: proved/agent

Statement: In any essentially small abelian length category, the
inverse limit of nonempty face posets of finite sums of brick
subobject polytopes is the containment poset of torsion intervals
[t,u] such that for T ∈ t, F ∈ u^⊥, Wᵢ ∈ u ∩ t^⊥ the equality
[T] + [W₁] = [F] + [W₂] forces T = F = 0. These intervals are
wide. All wide intervals occur iff every singleton occurs iff
equal nonzero composition classes force nonzero Hom iff every
wide inclusion induces an injection on Grothendieck groups.

Evidence: [Coherent faces, the criterion and its equivalent forms](notes/2026-12-31-215128-which-torsion-intervals-are-recovered-from-subobject-polytopes.md)

Dependencies: Claim 41.

### 66. Smooth polytope of a finite torsion lattice

Status: proved/agent

Statement: For any essentially small abelian length category with
finitely many torsion classes the sum of the subobject polytopes
of all bricks, one per type, is a full-dimensional smooth lattice
polytope in the composition lattice. Its nonempty faces are exactly
the wide torsion intervals ordered by containment. The dimension
is the number of simple types of the interval heart. Increasing
coordinate sum gives the inclusion Hasse diagram on the vertices,
with primitive edge directions the classes of the brick labels.

Evidence: [Exchange of signed bases, strict separation and the normal fan](notes/2026-12-31-215128-a-smooth-newton-polytope-for-a-finite-torsion-lattice.md)

Dependencies: Claims 41 and 65.

### 67. Universal laws of torsion lattices via subquotient categories

Status: proved/agent

Statement: For any essentially small abelian length category A the
torsion lattice is the inverse limit via surjective complete lattice
maps of those for subquotients of sums of single objects. Every finite
Boolean combination of order, cover and wide interval tests on lattice
terms stabilizes under restriction. Universal laws in this language
transfer from Artin algebras if all these stages are Artin module
categories, in particular for Hom-finite A over a commutative Artin
ring. The same transfer including the endomorphism-action tests on
labels in the note can fail for general A with finite torsion lattice.

Evidence: [Transfer, the exact criterion for Artin stages and the labelled cycle](notes/2026-12-31-215128-transferring-universal-laws-of-torsion-lattices-from-artin-algebras.md)

Dependencies: Claim 41 and asai-bicompact:52.

### 68. Full exact abelian subcategories generated by one module

Status: proved/agent

Statement: For an Artin R-algebra A and finite left module M,
iterate D ↦ {x ∈ D | x ⊗ 1 = 1 ⊗ x in D ⊗_A D} from End_R M.
The stable algebra under A is the largest ring epimorphic
image inside End_R M extending the A-action. Restriction gives
the full additive closure of M under kernels and cokernels.
In the lattice of all such closed subcategories, compactness,
one-module generation, covariant finiteness, contravariant
finiteness and being a finite ring epimorphism image are equivalent.
The lattice is the ideal completion of finite ring epimorphisms
under reverse factorization with joins computed by the iteration.

Evidence: [Finite construction, unit test and order](notes/2026-12-31-215659-generating-full-exact-abelian-subcategories-over-an-artin-algebra.md)

Dependencies: asai-bicompact:20.

### 69. All full exact abelian subcategories and their covers

Status: proved/agent

Statement: Over any Artin algebra the full exact abelian
subcategories correspond bijectively to semibricks S with a
compatible family of radical ideals of the finite algebras
for stages of Filt(S) of finite support and bounded Loewy
length. Fixed S gives a complete modular interval ordered by
reverse inclusion. Compactness is equivalent to finite S and
bounded internal Loewy length. A cover C ⊊ D occurs exactly
by a minimal nonzero compatible radical ideal inside D, or
when C is maximal proper wide in D and C together with the
D-simples generates D under finite sums and D-subquotients.
A compact member can have a noncompact lower cover.

Evidence: [Stage construction, reconstruction, order and covers](notes/2026-12-31-215659-full-exact-abelian-subcategories-from-semibricks-and-compatible-ideals.md)

Dependencies: Claim 68 and brick-semibrick-bicompact:68.

### 70. Artin realization from a forest of pentagons

Status: proved/agent

Statement: Suppose the intervals below joins of pairs of distinct
atoms of a nontrivial finite lattice are squares or pentagons,
and the pairs giving pentagons form a forest. Then Artin
realizability as a torsion lattice is decidable. Direct each
pentagon edge from the atom on the longer chain. For each tree
the lattice prescribes a split monomial quotient, keeping precisely
the paths whose vertex sets are minimal atom supports for some
join-irreducible. A realization exists iff the component product
test and the prescribed monomial quotient tests over finite fields
in the note succeed, allowing different fields for distinct trees.

Evidence: [The two-vertex argument, removal of diagonal radicals and path reconstruction](notes/2026-12-31-220031-recovering-a-split-monomial-algebra-from-a-forest-of-pentagons.md)

Dependencies: Claims 41, 43, 64 and 66.

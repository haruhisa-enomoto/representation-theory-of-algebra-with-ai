# Durable claims: Auslander bijections and functorial finiteness

### 1. Iterated zero-submodule maps detect extension layers

Status: proved/agent

Statement: Let T be an essentially small idempotent-complete Hom-finite
k-linear triangulated category with Serre autoequivalence S, and M an object.
Put Q=S^-1 M and let B_n be the summand closure of n-fold extensions of
add M, without adjoining shifts. Choose, for each Y, a left add M
approximation Y -> M_Y and a triangle X_Y --gamma_Y--> Y -> M_Y -> X_Y[1].
Then [gamma_Y] is the zero-submodule point of the Auslander lattice L_Q(Y).
Recursively set Y_0=Y, Y_i=X_{Y_(i-1)}, and
g_n(Y)=gamma_Y ... gamma_{Y_(n-1)}:Y_n -> Y. Every n-fold composite of
Q-ghosts into Y factors through g_n(Y), and
Y in B_n if and only if g_n(Y)=0. In particular the extension- and
summand-closed hull of M is the class of targets on which some power of
the Q-ghost ideal vanishes.

Evidence: [Full construction and proof](notes/2026-10-23-083335-zero-auslander-maps-and-extension-layers.md#1-the-zero-submodule-is-a-universal-ghost).

Dependencies: Krause, arXiv:1110.5625v1, triangulated Auslander bijections;
standard approximation/coghost argument (Oppermann--Stovicek,
arXiv:1006.3568v2, lemma `classic_ghost`). No novelty claim.

### 2. A fixed determiner loses nontrivial higher ghost layers

Status: proved/agent

Statement: Under the conventions of claim 1, every g_n(Y) has zero
Hom(Q,-)-image. If g_n(Y) is right Q-determined, it is right equivalent
to gamma_Y. Consequently, if gamma_Y is nonzero but g_n(Y)=0, then
g_n(Y) is not right Q-determined. This occurs in Db(rep_k(1 -> 2)):
for M=S_1+S_2, Q=P_1+S_1[-1], and Y=P_1, one can take gamma_Y to be
the nonzero inclusion S_2 -> P_1 and g_2(Y)=0. Here P_1 belongs to
B_2 but not B_1.

Evidence: [Failure of fixed-determiner iteration and the explicit example](notes/2026-10-23-083335-zero-auslander-maps-and-extension-layers.md#3-why-one-fixed-auslander-lattice-is-not-enough).

Dependencies: auslander-extension-generation:1; uniqueness in the Auslander
bijection. Not independently audited; no computational or novelty claim.

### 3. Determiner control characterizes stabilization of approximations

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra, X_1 contained in X_2
contained in ... additive summand-closed subcategories of mod A, and
X their union. Fix Y and right X_n-approximations f_n for all n. Then
Y has a right X-approximation if and only if [f_n] eventually stabilizes
under mutual factorization, if and only if some finite module D right
determines infinitely many f_n. If no right X-approximation exists, then
for every D all sufficiently large f_n fail to be right D-determined,
although Im Hom(C,f_n) stabilizes for every fixed finite module C.

Evidence: [Criterion and proof](notes/2026-10-23-090536-filtration-approximations-and-growing-determiners.md#2-a-criterion-for-an-increasing-sequence-of-subcategories).

Dependencies: full module-category Auslander bijection. An equivalent
criterion, not a new general functorial-finiteness theorem. Not independently
audited or owner-checked; no novelty claim.

### 4. Semibrick filtration depth has explicit growing Kronecker determiners

Status: proved/agent

Statement: In rep_k(1 ==> 2), k algebraically closed, let
R_(lambda,j)=(k^j,k^j;I,J_j(lambda)), with superdiagonal Jordan convention,
and let B consist of r>=1 distinct R_(lambda_i,1). The nth extension and
summand layer of add B is add{R_(lambda_i,j):j<=n}. Its minimal right
approximation of Y=S_1 is f_n:direct_sum_i R_(lambda_i,n)->Y, given by
the sum of first-coordinate functionals. Write P_m for the preprojective
of dimension (m,m+1), and N=rn. The minimal right determiner of f_n is
P_(N+1), and dim Im Hom(P_m,f_n)=min(m,N). In the standard coordinates on
Hom(P_(N+1),Y), this image is the hyperplane with coefficient vector of
product_i(t-lambda_i)^n. The category Filt B has no right approximation
of Y; in Db(rep_k(1 ==> 2)), thick B has no right approximation of Y,
so its inclusion has no right adjoint.

Evidence: [Construction, coordinates and derived consequence](notes/2026-10-23-090536-filtration-approximations-and-growing-determiners.md#3-a-semibrick-and-its-extension-layers).

Dependencies: auslander-extension-generation:3; Ringel,
arXiv:1301.1251v2, minimal determiner formula and Kronecker calculations.
Not independently audited or owner-checked; no computational or novelty claim.

### 5. One-step stabilization at an injective target is permanent

Status: proved/agent

Statement: Let A be finite-dimensional over k, M a finite module, C_n the
summand closure of n extensions of add M, C their union, I a finite
injective, and f_n:J_n->I a minimal right C_n-approximation. If D_n right
determines f_n, the following are equivalent: f_(n+1) factors through f_n;
Ext^1_A(M,J_n)=0; f_n is a right C-approximation; and
Im Hom(D_n,f_(n+1))=Im Hom(D_n,f_n). If I is a cogenerator and C is
image-closed, such a stage exists exactly when C is contravariantly finite.
The dual projective-generator statement detects covariant finiteness.

Evidence: [Proof and image-closed application](notes/2026-10-23-093104-finite-stopping-certificates-for-approximations.md#2-one-consecutive-equality-is-enough-at-an-injective-target).

Dependencies: Gentle--Todorov/Sikko--Smalø finite-layer approximation
existence as in Chen, arXiv:0809.3387v2; Auslander--Smalø finite-cover
criterion as in Enomoto, arXiv:2005.05536v3; Auslander determination.
Not independently audited or owner-checked; no novelty claim.

### 6. A constructive finite certificate for semibrick functorial finiteness

Status: proved/agent

Statement: Let A be finite-dimensional over k, B a nonempty finite
semibrick, W=Filt B, W_n its nth extension and summand layer from add B,
and I a finite injective cogenerator. Let f_n:J_n->I be the minimal right
W_n-approximation. The stopping conditions of claim 5 at n are equivalent
to W=W_n. Such a stage exists exactly when W is functorially finite;
the least stage is its maximal internal Loewy length, and J_n is then an
injective cogenerator of W. If k is algebraically closed, these maps are
constructed by J_1=direct_sum_B B^(dim Hom(B,I)), with the evaluation map,
and successive universal extensions
0->J_n->J_(n+1)->direct_sum_B B^(dim Ext^1(B,J_n))->0,
extending the maps to I. No projective-dimension restriction is required.

Evidence: [Filtration bound and construction](notes/2026-10-23-093104-finite-stopping-certificates-for-approximations.md#4-semibricks-the-certificate-also-bounds-all-filtration-lengths).

Dependencies: auslander-extension-generation:5; Ringel--Enomoto
semibrick/wide correspondence; Enomoto's one-sided wide-finiteness
equivalences; universal-extension construction of Bongartz/Lukas.
Not independently audited or owner-checked; no novelty or total-decision claim.

### 7. Second self-Ext gives a finite obstruction to subcategory finiteness

Status: proved/agent

Statement: Let k be algebraically closed, A a finite-dimensional k-algebra,
and B a finite-dimensional left A-module with End_A(B)=k. If
d=dim_k Ext_A^1(B,B)>0 and 4 dim_k Ext_A^2(B,B)<=d², no functorially
finite wide subcategory of mod A has B as a simple object. For every finite
semibrick S containing B, Filt S is neither covariantly nor contravariantly
finite, the smallest torsion class T(S) containing S is not covariantly
finite, and the smallest torsion-free class F(S) containing S is not
contravariantly finite.

Evidence: [Proof and example with nonzero second Ext](notes/2026-10-23-094233-second-ext-obstructs-functorial-finiteness.md).

Dependencies: extension-conjecture-proof:5 (Golod--Shafarevich bound for
simple modules); Enomoto, arXiv:2005.05536v3, wide-finiteness equivalences;
Asai, arXiv:1610.05860v5, left finite wide subcategories are functorially
finite, and its dual. Not independently audited or owner-checked; novelty
not established. The proof does not require the Auslander bijection.

### 8. Two finite tests select ordinary torsion classes in an Auslander lattice

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra, C a finite left
A-module, and U a fully invariant A-submodule of C. Let f_U:A->M_U be
the minimal left C-determined map with Im Hom_A(f_U,C)=Hom_A(A,U),
viewed inside Hom_A(A,C). Put t_U(X)=intersection_(h:X->C) h^(-1)(U).
The map U->Fac M_U restricts to an order isomorphism from the submodules
satisfying t_U(M_U)=M_U and t_U(C/U)=0 onto the functorially finite
torsion classes T whose minimal left approximation of A is left
C-determined. Its inverse is T->t_T(C), and f_U is that approximation.

Evidence: [Construction, proof, and all eight coordinates in type A_2](notes/2026-10-23-100924-auslander-coordinates-for-finite-torsion-classes.md).

Dependencies: the left Auslander bijection; Schlegel,
arXiv:2405.19023v1, the determined-ideal correspondence. Not independently
audited or owner-checked; novelty not established.

### 9. A fixed determiner admits only finitely many torsion-class approximations

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field k and C
a finite left A-module of dimension d. Let F_C consist of the
functorially finite torsion classes T whose minimal left approximation
A->M_T is left C-determined. Then
|F_C|<=|{U<=C:Hom_A(U,C/U)=0}|<=sum_(s=0)^d binomial(d,s)2^(s(d-s)).
Moreover, for T in F_C and U=t_T(C), one has T^perp=Sub(C/U) and
T=^perp(C/U), where orthogonality means Hom-orthogonality. A common
finite left determiner for these approximations for all functorially
finite torsion classes exists if and only if A is tau-tilting finite.

Evidence: [Finite-chart deduction and interval endpoint](notes/2026-10-23-100924-auslander-coordinates-for-finite-torsion-classes.md#4-finite-torsion-parts-turn-the-chart-into-a-finite-set).

Dependencies: auslander-extension-generation:8;
ringel-brick-chain-filtrations:1 (Enomoto's torsion-part finiteness and
bound, arXiv:2609.10217v2); Adachi--Iyama--Reiten,
arXiv:1210.1036v4, support-tau-tilting/torsion-class bijection. Not
independently audited or owner-checked; novelty not established.

### 10. Minimal determiners are irredundant cogenerators

Status: proved/agent

Statement: In Claim 9, F_C consists exactly of the left Hom-orthogonals
of Q in add C with Sub Q extension-closed. Its cardinality is at most
2^s for s distinct indecomposable summands of C, sharply. For each member
T the minimal left determiner is the unique basic irredundant cogenerator
of T^⊥, with irredundancy tested by embedding in sums of the other summands.

Evidence: [Cogenerator theorem, §1](notes/2026-12-31-180804-minimal-determiners-and-corrected-intersections.md).

Dependencies: Claims 8–9, Auslander's first theorem.

### 11. Correction and finite stopping for intersections

Status: proved/agent

Statement: For finite Q and T=^⊥Q, iterate the reject p of Q by composing
left ideal approximations from the zero Q-coordinate, minimizing at each
step, starting at the identity of A. At step n the target belongs to T iff
pⁿ=t_T iff every member of T^⊥ has a filtration of at most n Sub Q layers.
A stop gives the minimal left T-approximation and occurs iff T is
functorially finite. For finite intersections of functorially finite
torsion classes take Q the sum of their minimal determiners. The first
step is the inverse of the intersection of their coordinates for a common
determiner.

Evidence: [Iteration and proof, §2](notes/2026-12-31-180804-minimal-determiners-and-corrected-intersections.md).

Dependencies: Claims 8 and 10.

### 12. Kronecker coordinates for preprojective determiners

Status: proved/agent

Statement: For the two-arrow Kronecker quiver over any field, let P_j have
dimensions (j,j+1) and arrows multiplication by x,y on binary forms.
For C the sum of the P_j indexed by a finite set J, F_C is a chain of
size |J|+1 consisting of mod A and ^⊥P_m for m in J. The latter coordinate
is the sum of the summands with j>m. On P_i for i=0,1 its inverse is the
tuple of all monomials of degree m+1−i mapping into copies of P_{m+1}.

Evidence: [Candidates and inverse maps, §3](notes/2026-12-31-180804-minimal-determiners-and-corrected-intersections.md).

Dependencies: Claims 8 and 10.

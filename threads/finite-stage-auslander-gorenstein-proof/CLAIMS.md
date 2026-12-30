# Durable claims: Auslander--Gorenstein proof campaign

### 1. Algebraic field descent for universal Auslander--Gorenstein

Status: proved/agent

Statement: Let K/k be a field extension and A a finite-dimensional
k-algebra. Scalar extension preserves the minimal projective and injective
resolutions of finite A-modules term by term, their projective and injective
dimensions, every finite-stage Auslander condition, the full Auslander
condition, and Iwanaga--Gorensteinness. No splitness or separability is
required. Write AG(k) for the conjecture for every finite-dimensional
k-algebra. Then AG(K) implies AG(k), and AG(K) is equivalent to AG(k)
when K/k is algebraic.

Evidence:

- [Field descent and the finite-field counting boundary](notes/2026-09-25-222215-field-descent-and-the-finite-field-counting-boundary.md)

Dependencies: none.

### 2. Exceptional transpose modules with arbitrarily long finite coresolutions

Status: proved/agent

Statement: Over every field k and for every m>=2, let A_m be the m-fold
tensor product of the path algebra k(1->2), and let S_m be the tensor
product of its right simples at vertex 1. Then A_m satisfies the full
Auslander condition and has global dimension m. The left module
X_m=Tr S_m has dimension 2m-1, projective dimension one, endomorphism
ring k, vanishing positive self-Ext, and Ext^1(X_m,A_m)=S_m.
It is (m-1)-torsionfree but not m-torsionfree, and the greatest number
of projective terms in any finite projective coresolution of X_m is m-1.
For m>=3, its left-module right perpendicular category
{Y : Hom(X_m,Y)=Ext^1(X_m,Y)=0} is equivalent to modules over
k^m x D_m, where D_m is the incidence algebra of the inclusion
poset of subsets of [m] of size at least two. This algebra fails
the Auslander condition in degree zero, and the exact inclusion
of the perpendicular category into A_m-mod fails to preserve Ext^2.

Evidence:

- [Construction and proof](notes/2026-09-25-230144-exceptional-transposes-with-long-finite-coresolutions.md)
- [Perpendicular category and the two inheritance failures](notes/2026-09-26-014116-transpose-tilting-and-the-perpendicular-reduction-boundary.md)

Dependencies: none.

### 3. Second Tor of the stable quotient of a symmetric generator

Status: proved/agent

Statement: Let Gamma be a finite-dimensional symmetric algebra over any
field, N=Gamma direct_sum M a finite left Gamma-module, A=End_Gamma(N)
with ordinary composition, and e the projection onto Gamma. For
B=A/AeA and D=Hom_k(-,k), there is an exact A-bimodule sequence
0->DB->DA->A->B->0, and Tor_1^A(B,B)=0 while Tor_2^A(B,B)~=DB
as B-bimodules. Thus the quotient A->B has vanishing positive
self-Tor exactly when B=0, equivalently when N is projective.
No self-orthogonality hypothesis on N is required.

If B is Frobenius, choose a Frobenius functional phi with
phi(ab)=phi(b nu(a)), and identify DB with B as left modules. Let eta be
the resulting two-extension class. For every finite left A-module Y,
Ext_A^*(B,Y), with t acting by precomposition with eta, is finitely
generated over k[t] if and only if Ext_A^n(DA,Y)=0 eventually.
For Y=A/rad A this is equivalent to pd_A DA<infinity.
If additionally Ext_Gamma^{>0}(N,N)=0, the Yoneda algebra is
B^op[t;sigma], where |t|=2, t r=sigma(r) t, and
sigma(r_b)=r_(nu(b)) for right multiplications r_b. A symmetric
functional gives sigma=id.

Evidence:

- [Idempotent Tor and the symmetric evaluation pairing](notes/2026-09-25-234347-the-second-tor-of-a-gendo-symmetric-quotient.md)
- [The actual degree-two Yoneda operator](notes/2026-09-26-005536-quotient-syzygy-growth-and-polynomial-self-extensions.md), section 5.
- [Frobenius twist and the coefficient finiteness criterion](notes/2026-09-26-012628-frobenius-quotients-and-the-coefficient-finiteness-criterion.md)

Dependencies: none.

### 4. Descent to the union of the finite-grade supports

Status: proved/agent

Statement: Let A be a basic finite-dimensional algebra over any field
satisfying the full Auslander condition. Using left modules, write
T=D(eA) for its finite-pd injective sum, f for its finite-id projective
support, and d=pd_A T. For every sum g of primitive labels containing
e and f, B=gAg satisfies the full Auslander condition, has exactly
the same supports e,f and parameter d, and preserves both simple
grades at every retained label, including infinity. Moreover
id_B(Be_i)=id_A(Ae_i) for every e_i<=g. If e differs from f,
(e union f)A(e union f) has both self-injective dimensions infinite.
Thus a minimal unequal-support counterexample must have e union f=1.

Over each fixed field k, universal Auslander--Gorenstein is equivalent
to e=f for every algebra of infinite dominant dimension with
e union f=1. It suffices to test A=End_R(N)^op, where R is basic,
Ext_R^{>0}(DR,R)=0, and N is a basic additive generator of
add(R direct_sum DR). This A has infinite dominant dimension and d=0;
its canonical e and f select the projective and injective R-summands
of N, respectively, and eAe~=R~=fAf. Here e=f if and only if R
is self-injective. This is an equivalent-strength reduction using
universal TC1<=>AG, not a proof that the supports agree.

It suffices further to test basic connected algebras in this d=0,
e union f=1 class with Z(A)=k and a primitive h in e intersection f
such that hAh=k. In particular, this universally sufficient class
admits no presentation A=Lambda/t^n Lambda with n>=2 and Lambda
a finite free central k[[t]]-algebra.

Evidence:

- [Restriction of the minimal resolutions and exact support preservation](notes/2026-09-25-235535-corners-containing-both-finite-grade-supports.md)
- [Generator-cogenerator supports and the zero-parameter universal reduction](notes/2026-09-26-050920-zero-parameter-support-reduction-through-generator-cogenerators.md)
- [Scalar-center reduction and the central-thickening boundary](notes/2026-09-26-065415-scalar-center-reduction-and-the-central-thickening-boundary.md)

Dependencies: homological-implications:27; classical-conjecture-campaign:23,53; homological-implications:90.

### 5. Diverging syzygies of rigid regular-orthogonal modules

Status: proved/agent

Statement: Let A be finite-dimensional over any field and X a nonzero
finite left module with Ext_A^i(X,A)=0 for every i>=0 and
Ext_A^1(X,X)=0. Its syzygies are rigid and pairwise nonisomorphic
even stably, and the dimensions of Omega_A^n X, of its minimal
projective terms P_n(X), and of Ext_A^n(X,A/rad A) tend to infinity.
For a full-Auslander-condition algebra, this applies whenever
B=A/AeA is nonzero, where D(eA) is its finite-pd injective sum.
In Claim 3's self-orthogonal Frobenius-quotient case with B!=0,
Ext_A^*(B,A/rad A) is therefore not finitely generated over
Ext_A^*(B,B)=B^op[t;sigma].

Evidence:

- [Stable syzygy lifting, rigid-orbit proof, and quotient application](notes/2026-09-26-005536-quotient-syzygy-growth-and-polynomial-self-extensions.md)
- [Extension of the coefficient obstruction to Frobenius quotients](notes/2026-09-26-012628-frobenius-quotients-and-the-coefficient-finiteness-criterion.md), section 4.

Dependencies: 3; classical-conjecture-campaign:53.

### 6. The trace quotient of the transpose perpendicular

Status: proved/agent

Statement: Let A be basic finite-dimensional over any field, e a sum
of primitive idempotents, and B=A/AeA a nonzero right module with
Hom_A(B,A)=0. Put X=Tr B using a minimal presentation, G=Ae,
t=tr_X(G), and J=e t. Then G direct_sum X is a classical tilting
module of projective dimension one, J is contained in rad(eAe),
and e(-) is an exact equivalence from
{left Y : Hom_A(X,Y)=Ext_A^1(X,Y)=0} to left (eAe/J)-modules.
Its projective generator is G/t. If Ext_A^1(B,A)=0 on the right,
then J!=0. The quotient retains every simple type of eAe.

For basic symmetric Gamma and nonzero basic projective-free left M
with Ext_Gamma^1(M,M)=0, take A=End_Gamma(Gamma direct_sum M)
with ordinary composition and e projecting onto Gamma. Then
X=Hom_Gamma(Omega M,Gamma direct_sum M) and
eAe/J~=(Gamma/tr_(Omega M)(Gamma))^op, with the trace a nonzero
ideal contained in rad Gamma. No inheritance of the Auslander
condition or higher Ext preservation is asserted.

Evidence:

- [Reflection, radical trace, and the symmetric-generator identification](notes/2026-09-26-020037-the-trace-quotient-of-the-transpose-perpendicular.md)

Dependencies: none.

### 7. Centralizer criterion for perpendicular Ext preservation

Status: proved/agent

Statement: In Claim 6's symmetric-generator setup, put K=Omega M,
E=End_Gamma(K), C=(Gamma/tr_K(Gamma))^op, and let
rho:Gamma->End_E(K) be the action map for the natural left E-module K.
For q>=2, the exact inclusion of the transpose perpendicular category
preserves Ext through degree q if and only if rho is onto and
Ext_E^j(K,K)=0 for 1<=j<=q-2. It preserves all Ext if and only if
rho is onto and all positive self-Ext over E vanish. If U is the
perpendicular projective generator from Claim 6 and V=U tensor_C DC,
then Ext_A^2(U,V) is isomorphic as a k-vector space to coker(rho).

For every m>=3 odd over any field, and also every m>=2 in characteristic
two, the symmetric exterior cover Gamma_m with m vertices and m
variables has a simple S such that every M=Omega^r S, r>=0,
has its first nonzero positive self-Ext in degree m. For each such M,
E=k and dim Ext_A^2(U,V)=(dim Omega^(r+1) S)^2-m 2^(m-1)>0.
All its trace quotients are isomorphic and fail the degree-zero
Auslander inequality, although the first m+1 injective terms of the
right regular A-module are projective. The trace and annihilator
ideals of Omega^n S, n>=1, have exact period m, while the syzygy
dimensions tend to infinity; for m=3 they equal 2n^2+4n+1.
Thus no uniform finite self-orthogonality window ensures these
preservation properties, even after passing to later syzygies.

Evidence:

- [Tilting, the dual evaluation map, and the exterior-line obstruction](notes/2026-09-26-023207-centralizers-and-the-transpose-perpendicular-ext-defect.md)
- [Ordinary endomorphisms, periodic ideals, and failure along the whole syzygy orbit](notes/2026-09-26-031436-periodic-traces-and-brick-syzygies-in-the-exterior-cover.md)

Dependencies: 6; classical-conjecture-campaign:17.

### 8. Finite self-extension detection over graded symmetric algebras

Status: proved/agent

Statement: Let Gamma be a finite-dimensional symmetric algebra over any
field, nonnegatively graded with d=gl.dim Gamma_0<infinity, s simple
types, and top degree L>=1. Put Q_d(a)=(d+1)(a+1)-1.
Every nonprojective finite left M of dimension m with semisimple stable
endomorphism algebra has a nonzero self-Ext in some degree
1<=i<=Q_d(L(s+2m-2)), improved to Q_d(sL+2m-2) when Gamma is generated
by degrees zero and one. This includes ordinary and stable bricks.
For d=0, a module admitting a grading generated in one internal degree
is projective if its self-Ext vanishes through (s+1)L-1. No basicness,
splitness, or algebraic closure is required for these assertions.

Without an endomorphism hypothesis, Gamma_+ M=0 gives a projectivity
test by vanishing through Q_d(sL). If d=0 and Gamma is generated in
degrees zero and one, (rad Gamma)^2 M=0 gives a test through sL+1
(through s when L=1). Both tests also apply when their module hypothesis
holds for a representative of any stable syzygy or cosyzygy of M.
Consequently, over any split symmetric algebra with radical cubed zero
and s simple types, every module is projective if its self-Ext vanishes
through degree 2s+1; no grading is assumed for this consequence.

On a block with basic Gamma_0, let C(z)_(ij)=sum_a dim(e_i Gamma_a e_j)z^a,
v(z)_i=sum_a dim(e_i M_a)z^a, and E_M(z)=sum_a dim End_Gamma(M)_a z^a,
where maps of degree a raise degree by a. For a nonzero graded M of
width w, vanishing through degree Q_d(sL+2w) implies
E_M(z)=v(z^-1)^T C(z^-1)^(-T) v(z)=z^L E_M(z^-1).
For every graded M, its ideal P of maps through projectives satisfies
P~=(DP)<L> as graded End_Gamma(M)-bimodules, where <L> raises degrees
by L. Thus the same finite vanishing forces the Hilbert polynomial
b_M of stable End_Gamma(M) to satisfy b_M(z)=z^L b_M(z^-1).
If M is generated in one degree, the sufficient range shortens to
Q_d(w+max((s-1)L+w,sL)). No projectivity conclusion for arbitrary modules
outside the stated cases is asserted.

Separately, suppose Gamma is left projective over R=Gamma_0 and M restricts
projectively to R, without assuming gl.dim R finite. Then R is
self-injective. The same semisimple-stable-endomorphism test holds
with bounds L(s+2m-2), or sL+2m-2 for generation in degrees zero and one.
On a block, a graded M of width w has the same ordinary and stable
endomorphism Hilbert symmetries under vanishing through sL+2w. Gamma_+ M=0
gives a projectivity test through sL without an endomorphism condition.

For every self-injective R over any field, a T(R)-module M projective
over R is projective over T(R) if its positive self-Ext vanishes.
Over a field of size q, vanishing through
q^((2 dim_k R-1)(dim_k M)^2) suffices. This assertion requires neither
an endomorphism-ring hypothesis nor a grading of M.

Evidence:

- [Homogeneous symmetric form, completed Euler identity, and finite bounds](notes/2026-09-26-033817-graded-cartan-symmetry-and-self-extension-detection-for-bricks.md)
- [Graded evaluation duality and the semisimple stable-endomorphism criterion](notes/2026-09-26-040059-projective-factor-duality-and-stable-brick-detection.md)
- [Finite degree-zero global dimension, nonsplit fields, and trivial extensions](notes/2026-09-26-040846-stable-brick-detection-with-finite-global-dimension-in-degree-zero.md)
- [Dimension-independent small-layer tests, syzygies, and homological embeddings](notes/2026-09-26-043433-small-layer-self-extension-tests-and-homological-embeddings.md)
- [Relative Cartan identity and bounded resolutions over trivial extensions](notes/2026-09-26-053753-relative-graded-detection-and-projective-restrictions-to-trivial-extensions.md)

Dependencies: 3 (symmetric evaluation); classical-conjecture-campaign:83
(its general all-field rigidity-to-gradability lemma), 168 (finite windows).

### 9. Self-extension descent through central polynomial extensions

Status: proved/agent

Statement: Let R be a finite-dimensional algebra over any field,
f in Z(R)[t] monic of degree n>=2, S=R[t]/(f), and M a finite
left S-module with restriction V. Every rigid M, meaning
Ext_S^1(M,M)=0, is a summand of a module induced from R. If all
lower coefficients of f are nilpotent, induction bijects isomorphism
classes of rigid R-modules and rigid S-modules, preserving and
reflecting indecomposability and projectivity. The same classification
holds for f=t^(p^r)-a over every perfect field of characteristic p>0,
with a central and r>=1. The earlier toral truncated classification
has primary record classical-conjecture-campaign:88.

Write ARC_q(R) for the assertion that vanishing of
Ext_R^i(X,X direct_sum R) for 1<=i<=q forces every finite X to be
projective, with q=infinity meaning all positive degrees.
If the reduction of f over the residue field of the center of each
block of R splits into linear factors, ARC_q(R)<=>ARC_q(S) for every
q>=1 and q=infinity. This includes every monic central f over an
algebraically closed field and both classification cases above.

For every monic central extension and i>=0,
Ext_R^i(V,R)~=Ext_S^i(M,S).
For f=t^n and i>=1,
dim Ext_R^i(V,V)<=(2n-1)(dim Ext_S^i(M,M)+dim Ext_S^(i+1)(M,M)).
For f=t^(p^r)-a in characteristic p, this two-degree bound holds
with coefficient p^r over arbitrary fields; all-degree ARC is
equivalent, ARC_q(R) implies ARC_(q+1)(S), and ARC_q(S) implies
ARC_q(R). For p=2, including imperfect fields,
dim Ext_R^i(V,V)<=2^r dim Ext_S^i(M,M) and ARC_q(R)<=>ARC_q(S)
for every q>=1 and q=infinity. All these extensions preserve and
reflect self-injectivity. For self-injective R, the stated ARC
transfers also hold for the corresponding self-Ext-only projectivity
tests.

Evidence:

- [Exact sequence, nilpotent commutator, and induction classification](notes/2026-09-26-060946-self-extension-descent-through-central-polynomial-extensions.md)
- [Rigidity over central polynomial deformations and the canonical Hom-dimension obstruction](notes/2026-09-26-062342-rigidity-over-central-polynomial-deformations.md)

Dependencies: none.

### 10. Self-orthogonality and ARC under formal central thickenings

Status: proved/agent, with a source-matched literature lifting ingredient

Statement: Let k be any field, C=k[[t]], and Lambda a finite free
central C-algebra. Put A_n=Lambda/t^n Lambda for n>=1.
Any finite left A_n-module M with Ext_A_n^2(M,M)=0 is free over
C/(t^n) and lifts to a finite C-free Lambda-module.
For every q>=2, including q=infinity, M->M/tM bijects isomorphism
classes of modules with self-Ext vanishing through q over A_n and
A_1. The bijection preserves and reflects indecomposability and
projectivity, and preserves regular Ext vanishing in each degree.
Thus ARC_q(A_n)<=>ARC_q(A_1), with ARC_q as defined in claim 9.
All A_n are self-injective simultaneously, and in that case the
same equivalences hold for self-Ext-only projectivity tests.
Symmetry of A_n implies symmetry of A_1.

For any finite C-free Lambda-modules L,Y, vanishing of
Ext_A_n^i(L/t^n L,Y/t^n Y) is independent of n for each i>=0.
A nonprojective full ARC witness over A_n with n>=2 therefore
descends to A_1, decreasing both algebra and module dimensions
by the factor n. No formal-order lift for an arbitrary central
nilpotent quotient is asserted.

For every nonzero split basic self-injective k-algebra R with s
simple types, an explicit Frobenius order Lambda as above has
Lambda tensor_C k((t))~=R tensor_k k((t)), a radical-cube-zero
special fiber A_1, and the same primitive corner ranks as R.
Every A_n is split basic self-injective and has s simple types;
vanishing of a finite module's self-Ext through b=3s+1 forces
projectivity over A_n, uniformly in n. If R is symmetric, Lambda
can be symmetric and b=2s+1 suffices. A finite C-free L with its
self-Ext over Lambda zero through b+1 is projective. Conversely,
every Lambda-lattice in a hypothetical nonprojective fully
self-orthogonal generic-fiber module has nonzero C-torsion
Ext_Lambda^j(L,L) for some 1<=j<=b+1. No corresponding finite
test or projectivity conclusion over the generic fiber is proved.

Evidence:

- [Lifting, exact Ext comparison, uniqueness, and strict dimension descent](notes/2026-09-26-063922-self-orthogonality-and-arc-under-formal-central-thickenings.md)
- [Explicit Frobenius degeneration, uniform tests on its thickenings, and generic-lattice torsion](notes/2026-09-26-073714-frobenius-degeneration-and-uniform-tests-on-its-thickenings.md)

Dependencies: 8; classical-conjecture-campaign:26.

### 11. Tate groups of cyclic induction and the limit of syzygy shifts

Status: proved/agent

Statement: Let A be finite-dimensional over any field, r>=3,
Gamma=T_r(A) with DA in corners (i,i+1) cyclically, and
F_i M=M tensor_A e_i Gamma for right A-modules. Use [1]=Omega^(-1)
on stable Gamma-modules and underline Hom modulo projectives on A.
For M,N with Ext_A^{>0}(M,A)=Ext_A^{>0}(N,A)=0, define
H^n(M,N)=Ext_A^n(M,N) for n>0, H^0(M,N)=underline Hom_A(M,N),
and H^(-a)(M,N)=underline Hom_A(M,Omega_A^a N) for a>=1.
Then Hom_st-Gamma(F_i M,F_j N[n]) is H^n(M,N) when j=i,
is D H^(-n-1)(N,M) when j=i-1, and is zero otherwise,
for every integer n. All composites of two neighboring-diagonal
stable morphisms vanish. No dg formality is asserted.

For arbitrary finite right M,N, with M*=Hom_A(M,A),
Tor_n^A(N,M*)~=underline Hom_A(M,Omega_A^(n+1) N) for n>=1.
If Ext_A^{>0}(M,M direct_sum A)=0, the existence of integers a_i
making direct_sum_i F_i(M)[a_i] positively self-orthogonal is
equivalent to Tor_n^A(M,M*)=0 for every n>=1. When this holds,
all a_i=0 already work. This is also the exact condition for
M tensor_A T(A) to be positively self-orthogonal. The condition
is not established for general full ARC inputs.

Evidence:

- [Complete stable-Hom profile, evaluation identities, and cycle-sum obstruction](notes/2026-09-26-071549-tate-groups-of-cyclic-induction-and-the-syzygy-shift-obstruction.md)

Dependencies: classical-conjecture-campaign:56; homological-implications:90.

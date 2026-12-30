# Durable claims: classical conjecture campaign

Partial results from the September 8--13, 2026 campaign that attacked the
conjectures of the [`homological-implications`](../homological-implications/LEDGER.md)
pool (Tachikawa and Auslander--Reiten, delooping and finitistic dimension,
Wakamatsu tilting, silting liftability). Resolutions of whole conjectures and
implications between them are owned by `homological-implications`. Evidence
notes stayed in `../homological-implications/notes/`; numbers before the
2026-10-07 split are mapped in
[the split note](../homological-implications/notes/2026-10-07-075440-thread-split.md).

### 1. Tensor products with infinitely deloopable factors

Status: proved/agent

Statement: Let A and B be finite-dimensional algebras over any field k,
and let M and N be finite right modules over A and B, respectively.
For q≥1 and m,n≥0, if `(n+q)-dell_A M≤m` and
`(m+q)-dell_B N≤n`, then `q-ddell_(A⊗_k B)(M⊗_k N)≤m+n`.
In particular, if N is infinitely deloopable (a stable retract of a
syzygy of every positive order), then
`q-ddell_(A⊗_k B)(M⊗_k N)≤q-dell_A M` for every q≥1. This answers
the explicitly specified infinitely deloopable-factor case in Guo's
final Question, part (3), arXiv:2406.00253v2.

Evidence:
- [Proof, source match, and conditional algebra additivity](../homological-implications/notes/2026-09-07-084414-infinitely-deloopable-tensor-factors.md)

Dependencies: none in this catalog.

### 2. Tensoring with torsionless modules

Status: proved/agent

Statement: Let A,B be finite-dimensional algebras over any field k, and
let M,N be finite right modules over A,B. If N embeds in a finite
projective B-module, then
`ddell_(A⊗B)(M⊗N)≤sub-ddell_(A⊗B)(M⊗N)≤sub-ddell_A M`.
If A,B are nonzero and split and `ddell B=0`, then
`sub-ddell(A⊗B)=sub-ddell A` and
`ddell A≤ddell(A⊗B)≤sub-ddell A`.
If additionally `sub-ddell A=Findim A^op=m<∞`, then
`ddell(A⊗B)=sub-ddell(A⊗B)=Findim((A⊗B)^op)=m`, where opposite
Findim uses arbitrary left modules. In particular these three invariants
equal `gldim A` whenever A is split of finite global dimension and B is
split local.

Evidence:
- [Proof, source audit, and remaining tensor-additivity question](../homological-implications/notes/2026-09-07-214014-torsionless-tensor-factors.md)

Dependencies: homological-implications:41.

### 3. Semisimple triangular gluing over a self-injective corner

Status: proved/agent

Statement: Let A,B be nonzero Artin algebras over a common commutative
Artin ring R, with B self-injective, and let M be a finite central
A–B-bimodule satisfying J(A)M=0. For Λ=[[A,M],[0,B]] and every q≥1,
using finite right modules,
`q-dell A≤q-dell Λ≤q-dell A+1` and
`q-ddell A≤q-ddell Λ≤q-ddell A+1`.
Write f_L,F_L for the little and big finitistic dimensions of left
modules, and set s(M) to the largest finite projective dimension of a
simple constituent of _A M, or −1 if there is none. Then
`f_L(Λ)=max{f_L(A),s(M)+1}` and
`F_L(Λ)=max{F_L(A),s(M)+1}`, including infinite values.

Evidence:
- [Proof and source match to Guo's triangular-construction question](../homological-implications/notes/2026-09-08-091752-semisimple-triangular-gluing.md)

Dependencies: none in this catalog.

### 4. Serial delooping gaps are at most one

Status: proved/agent

Statement: For every finite-dimensional right serial quiver algebra A
over any field and every q≥1,
`f_L(A)≤F_L(A)≤q-ddell A≤q-dell A≤f_L(A)+1`,
where f_L,F_L are left little and big finitistic dimensions and delooping
uses finite right modules. Thus both ordinary and derived gaps from
F_L(A) are at most one; the ordinary constant is sharp. If A is connected
with a cycle on c vertices, put B=eAe=A/A(1−e)A for its cycle idempotent,
T=A/AeA, g=gldim T (g=0 for T=0), b=pd_A(_A B), and
σ=φ-dim(mod-B). Then g,b are finite and also
`q-dell A≤max{g,b+σ}≤f_L(A)+σ`, with σ≤2c−2. If B is
self-injective, all the invariants equal max{g,b} for every q≥1.
For maximum tree-to-cycle distance h, `q-dell A≤h+2c−2`.

Evidence:
- [Uniform bound and resolution of Guo's final question](../homological-implications/notes/2026-09-10-092013-serial-delooping-gaps-are-at-most-one.md)
- [Independent corner bounds and the self-injective equality](../homological-implications/notes/2026-09-08-094945-serial-delooping-gap-controlled-by-cycle.md)

Dependencies: none in this catalog.

### 5. Finite graded self-Ext detection and Euler restrictions

Status: proved/agent

Statement: Let B be finite-dimensional nonnegatively graded over any field,
B_0=k, with top degree L, and X nonzero graded of width w. Write
H_X(z)=sum_j dim X_j z^j and E_X(z)=sum_d dim End_d(X)z^d.
Vanishing of Ext_B^i(X,X) for 1<=i<=L+2w implies
E_X=H_X(z)H_X(z^-1)/H_B(z^-1). For Frobenius B of socle degree L>=1,
this gives E_X(z)=z^L E_X(z^-1); vanishing through 2L-1 forces
projectivity when X is generated in one degree.
For H_B=1+ez+ez²+z³, e>=1, the first three self-Ext degrees suffice
for such modules; a nonzero three-consecutive-degree module with first
two self-Ext groups zero has dim Ext^3(X,X)_(-1)>=dim End(X)_0>=1.
For self-orthogonal X and Frobenius B of this Hilbert series with e>=5,
H_B divides H_X in Z[z,z^-1]. At dimension 2e+2, H_X=z^a H_B and
E_X=H_B. For commutative B, H_X=E_X=H_B forces X=B as graded modules.
For connected graded Frobenius B, the rational defect
E_X-H_X(z)H_X(z^-1)/H_B(z^-1) is stable and syzygy invariant.
For local Frobenius B, delta(M)=dim B dim End(M)-(dim M)^2 is likewise
invariant without grading. For connected graded Frobenius B with L>=1,
delta(M)!=0 detects self-Ext in degrees 1 through L(2 dim M-1),
improved to L+2 dim M-2 when B is generated by B_1.

Evidence:
- [Proof, gradability source match and symmetric host](../homological-implications/notes/2026-09-09-152931-graded-euler-restrictions-for-tachikawa-ii.md)
- [Finite certification, three-degree theorem, and the forced third extension](../homological-implications/notes/2026-09-13-005321-three-degree-self-ext-detection-for-graded-frobenius-algebras.md)
- [Stable defects, an ordinary-module test, and the mixed-degree boundary](../homological-implications/notes/2026-09-13-042726-syzygy-invariant-euler-defects-and-mixed-generation.md)
- [Commutative projectivity at the regular Hilbert vector](../homological-implications/notes/2026-09-13-045417-commutative-projectivity-at-the-regular-hilbert-vector.md)

Dependencies: 83 (ordinary-module defect test only).

### 6. Rigid modules admit simultaneous gradings

Status: proved/agent

Statement: Over an algebraically closed field of any characteristic,
every finite rigid module over a finite-dimensional Z²-graded algebra
admits a compatible Z²-grading. Here rigid means Ext¹(M,M)=0 in the
ordinary module category.

Evidence:
- [Finite weight-space graph proof](../homological-implications/notes/2026-09-09-154032-two-gradings-and-the-smallest-tachikawa-candidate.md)

Dependencies: none in this catalog.

### 7. Tachikawa II holds for the symmetric twelve-dimensional host

Status: proved/agent

Statement: Over every field k, let A have basis 1,a,b,c,w_0,w_1,
with ac=ba=w_0, bc=ca=w_1 and all other products of radical basis
elements zero. Set B=T(A)=A semidirect Hom_k(A,k). Every finite left
or right B-module M satisfying Ext_B^q(M,M)=0 for every q>0 is
projective. This covers every module dimension. It does not assert
Tachikawa II for arbitrary symmetric or self-injective algebras.

Evidence:
- [All-field replicated theorem and the finite-strip consequence](../homological-implications/notes/2026-09-10-010412-all-finite-replicates-and-the-symmetric-twelve-dimensional-host.md), section 7.

Dependencies: 5, 6, 10, 36.

### 8. Symmetric trace data permit arbitrarily late corner Tor

Status: proved/agent

Statement: Over any field, let A=kQ_n/J^(n+1), where Q_n is the
oriented n-cycle, n≥2, and let e omit one vertex. Put C=eAe and I=AeA.
Then A and C are symmetric, A/I=k, multiplication Ae⊗_C eA→I is
an isomorphism, and 0→HH_0(C)→HH_0(A)→HH_0(k)→0 is exact.
The symmetrizing trace restricted to I has a one-dimensional radical.
For i>0, dim Tor_i^C(Ae,eA) is one exactly when i≡0 or −1 modulo
2n−2, and zero otherwise. Thus the first nonzero positive Tor is
in degree 2n−3; these ideals are not stratifying.

Evidence:
- [Symbolic resolution, trace calculation and infinite-resolution obstruction](../homological-implications/notes/2026-09-09-161636-symmetric-traces-and-arbitrarily-late-corner-tor.md)

Dependencies: none in this catalog.

### 9. Uniform graded Ext detection over a self-injective degree-zero algebra

Status: proved/agent

Statement: Let A be a finite-dimensional nonnegatively graded k-algebra,
with R=A_0 self-injective and A projective on both sides over R.
Choose primitive idempotents e_j representing the r projective R-types
and let S_i be the corresponding simple left R-modules. Put
L=max{q:A_q≠0}, F(z)_{ji}=Σ_q dim_k Hom_R(S_i,A_q e_j)z^q,
d=deg det F(z), and h=max degree of the nonzero entries of adj F(z).
Every nonzero finite gradable left A-module M has Ext_A^i(M,A)≠0
for some 0≤i≤L+h−d≤rL−d. Generalized Nakayama holds for A;
infinite dominant dimension therefore forces A to be self-injective.
No finite self-injective dimension, splitness or basicness is assumed.
When R=k^r, F is the transpose of the graded Cartan matrix, recovering
the earlier bound. Over an algebraically closed field a nonzero module
with Ext_A^i(M,A)=0 for all i≥0 would be nongradable and have
Ext_A^1(M,M)≠0. Strong Nakayama for arbitrary nongradable modules
is not asserted.

Evidence:
- [Relative bar resolution, uniform bound and canonical Tachikawa boundary](../homological-implications/notes/2026-09-10-104126-relative-bar-and-uniform-strong-nakayama-detection.md)
- [Completed Euler proof, source comparison and transfer tests](../homological-implications/notes/2026-09-09-162138-a-graded-cartan-bound-for-strong-nakayama-detection.md)

Dependencies: none in this catalog.

### 10. A socle criterion for semi-Gorenstein-projective freeness of finite replicates

Status: proved/agent

Statement: Let A be a finite-dimensional split local algebra over any
field k, J=rad A, with J^3=0. Put L=soc(_A A) and R=soc(A_A).
Assume dim_k(L/J^2)>=2 or L is not contained in R. For m>=0 let C_m(A)
have m+1 diagonal copies of A, Hom_k(A,k) in each adjacent lower
position with its usual dual bimodule action, and zero products of
two adjacent dual blocks; C_0(A)=A. Every finite left C_m(A)-module M
with Ext_Cm^i(M,C_m)=0 for all i>0 is projective.

Evidence:
- [General socle criterion and replicated induction](../homological-implications/notes/2026-09-09-173121-a-two-sided-socle-criterion-for-tachikawa-ii.md)
- [Original six-dimensional-base proof](../homological-implications/notes/2026-09-09-170642-semi-gorenstein-projective-freeness-of-all-finite-replicates.md)

Dependencies: none in this catalog.

### 11. Unimodular Euler matrices for compatible graded Wakamatsu tilting

Status: proved/agent

Statement: Let A be finite-dimensional nonnegatively graded with
A_0=k^r. Let T be a finite graded left Wakamatsu tilting A-module of
finite projective dimension. Suppose the induced grading on
B=End_A(T), with ordinary composition, is nonnegative and B_0=k^m.
For primitive degree-zero idempotents of B write T=direct_sum T_j.
Let C_A(z), C_B(z) be the graded Cartan matrices with entries
H(e_i A e_j) and H(f_i B f_j), respectively, and let P(z) be the
r-by-m matrix of alternating shifted-projective multiplicities in finite graded A-resolutions of
the T_j. Then m=r, P belongs to GL_r(Z[z,z^(-1)]),
det P=+z^u or -z^u for an integer u, and det C_A=det C_B.
The graded add-T coresolutions obtained from minimal B-projective
resolutions of e_iT have completed alternating multiplicity matrix
P^(-1). No termination assertion follows here.

Evidence:
- [Graded lifting, support drift, matrix proof and cancellation countertests](../homological-implications/notes/2026-09-09-165909-graded-wakamatsu-coresolutions-and-euler-cancellation.md)

Dependencies: none in this catalog.

### 12. The symmetric host is not isomorphic to its opposite

Status: proved/agent

Statement: Let A have the presentation in claim 7, now over any field,
and let C_m(A) be its finite replicates as defined in claim 10. Then
C_m(A) is not isomorphic as a k-algebra to C_m(A)^op for every m>=0.
If char k=2,
the symmetric trivial extension B=A direct_sum Hom_k(A,k) is also
not isomorphic as a k-algebra to B^op.

Evidence:
- [Primitive corners, cubic singular locus and the invariant dual ideal](../homological-implications/notes/2026-09-09-170933-the-symmetric-host-is-not-isomorphic-to-its-opposite.md)

Dependencies: none in this catalog.

### 13. The b-action detects right projectivity

Status: proved/agent

Statement: For the six-dimensional algebra A of claim 7 and any finite right
module N, the b-action on Tor_n^A(N,DA) has rank 2 beta_(n-2)(N)
for n>=3; its vanishing forces N projective. For a minimal cover P->N,
b Ext^2(N,A)=0 iff Omega N is contained in PJ². This implies
b Ext^1(N,A)=0, and together with b Hom(N,A)=0 forces N=0.
For a minimal right-free complex G, with G*=Hom(G,A),
H_(j+1)(G)=0 and bH^j(G*)=bH^(j+2)(G*)=0 imply H_j(G)b=0.
The unqualified complex detector fails, even with positive exactness
of G* and G tensor_A DA. Actual duplicated resolutions can also have
bH^j(G*)=0 for j=0,1,2 but H_0(G)b!=0. All assertions hold over every
field; these countertests are not semi-Gorenstein-projective witnesses.

Evidence:
- [Split chain-map factorization, exact Tor rank and right duplicated-algebra proof](../homological-implications/notes/2026-09-09-173121-the-b-action-detects-right-projectivity.md)
- [Exact diagonal complexes and the adjacent-corner action obstruction](../homological-implications/notes/2026-09-09-220658-diagonal-complexes-and-the-adjacent-corner-obstruction.md)
- [Second-Ext criterion, actual envelope and the homology correction](../homological-implications/notes/2026-09-09-224608-second-ext-detection-and-first-syzygy-support.md)
- [Actual duplicated module realizing the nonzero correction](../homological-implications/notes/2026-09-09-231446-an-actual-homology-correction-in-a-duplicated-resolution.md)

Dependencies: none in this catalog.

### 14. Tachikawa II for trivial extensions with the two-sided socle criterion

Status: proved/agent

Statement: Let A be a finite-dimensional split local algebra over any
field, J=rad A, with J^3=0. Put L=soc(_A A), R=soc(A_A),
h_L=dim(L/J^2) and h_R=dim(R/J^2). Assume both
(h_L>=2 or L is not contained in R) and
(h_R>=2 or R is not contained in L). Then every finite
self-orthogonal module over the symmetric trivial extension T(A)
is projective. In particular incomparable left and right socles
suffice. Self-orthogonality means Ext^i(X,X)=0 for every i>0.

Evidence:
- [Both-sided replicated argument, exact mixed Ext and all-field descent](../homological-implications/notes/2026-09-09-173121-a-two-sided-socle-criterion-for-tachikawa-ii.md)

Dependencies: 5, 6, 10.

### 15. The remaining self-extension after two syzygies

Status: proved/agent

Statement: Let B be a finite-dimensional algebra over any field and M
a finite left B-module with Ext_B^i(M,M)=0 for all i>0 and
Ext_B^j(M,B)=0 for all j>2. Put Y=Omega_B^2 M and E=Ext_B^2(M,B),
with its natural right B-action. Then Ext_B^i(Y,B)=0 for all i>0,
Ext_B^i(Y,Y)=0 for all i>=2, and
Ext_B^1(Y,Y) is naturally isomorphic to E tensor_B M. For every r>=0,
Ext_B^1(Omega_B^r Y,Omega_B^r Y) is isomorphic to the same tensor
product. The identities also respect compatible gradings.

Evidence:
- [Exact syzygy sequences and Wakamatsu application](../homological-implications/notes/2026-09-09-173121-self-orthogonal-cancellation-and-a-degree-two-obstruction.md)

Dependencies: none in this catalog.

### 16. Constraints on the top derived-evaluation term

Status: proved/agent

Statement: For finite-dimensional A over any field and finite left self-orthogonal
T of pd n>=2, put S=End_A(T)^op, Delta=Ext_A^n(T,A) with its natural
S-A actions, and Q=T tensor_S Delta. For j=0,1,
Tor_j^A(Delta,T)=Tor_j^A(Q,T)=Tor_j^A(Q,Q)=0, and Hom_(Aop)(Q,A)=0.
For n=2 the fiber K of T tensor_S^L RHom_A(T,A)->A has degreewise
finite cohomology, H^{>2}K=0 and H^2K=Q. For every q,
Ext_A^1(T,H^qK)=0 and the hyper-Ext differential
d_2:Hom_A(T,H^qK)->Ext_A^2(T,H^(q-1)K) is an isomorphism.
In particular Ext_A^{>0}(T,Q)=0; Q!=0 implies Ext_A^2(T,H^1K)!=0.
No Wakamatsu balancedness is required.

Evidence:
- [Balanced actions, top edges, and an explicit higher self-Tor countertest](../homological-implications/notes/2026-09-09-175548-finite-projective-dimension-and-the-top-evaluation-term.md)

Dependencies: none in this catalog.

### 17. Unbounded compatible rigid syzygies over fixed symmetric algebras

Status: proved/agent

Statement: Over every field and for each finite q>=1, a fixed split basic
symmetric algebra admits q-rigid basic generator-cogenerators with
arbitrarily many indecomposable summands. The algebra may depend on q.
Explicitly, for m>=3, odd unless char k=2, a host B_m has dimension
m 2^m and m simples. It has a simple S with indecomposable pairwise
distinct syzygies and dim Ext^n(S,S)=binomial(n+m-1,m-1) when m|n,
zero otherwise. The sums of Omega^(mj)S, 0<=j<r, are (m-2)-rigid
and have nonzero self-Ext in degree m-1 for r>=2.

Evidence:
- [Symmetrizing trace, exact resolution and both signs of Tate degree](../homological-implications/notes/2026-09-09-181902-exterior-covers-and-unbounded-compatible-rigid-syzygies.md)

Dependencies: none in this catalog.

### 18. Anti-involution bounds for Tachikawa I

Status: proved/agent

Statement: Let A be a finite-dimensional nonnegatively graded algebra
over a field k of characteristic different from two, with A_0=k and
a degree-preserving k-linear anti-involution sigma. Put
A^+=ker(sigma-1), A^-=ker(sigma+1), and
s=dim soc(A_A)=dim soc(_A A). If Ext_A^i(DA,A)=0 for all i>0,
then N=(DA)^sigma tensor_A DA, with its first factor made a right
module by f.a=sigma(a)f, has flip eigenspaces satisfying
dim N^+=dim A^+ and dim N^-=dim A^-. Consequently

    binomial(s,2)<=dim A^-,
    binomial(s+1,2)<=dim A^+,
    s^2<=dim A.

The flip is f tensor g -> g tensor f. In particular failure of
either of the first two inequalities forces a positive Ext_A^i(DA,A).

Evidence:
- [Balanced signed flip, completed Euler identity and coefficient countertest](../homological-implications/notes/2026-09-09-181902-tachikawa-one-and-the-anti-involution-trace.md)

Dependencies: none in this catalog.

### 19. Frobenius transport and invariance of gradability

Status: proved/agent; the pull-up and finite direct-summand ingredients are proved/literature

Statement: For every finite-dimensional k-algebra A and algebraic field
extension K/k, SNC(A) is equivalent to SNC(A tensor_k K), where SNC(A)
means that a finite left module M with Ext_A^i(M,A)=0 for all i>=0 is zero.
If A is Z-graded, gradability of each fixed finite left module M is
invariant under every field extension, algebraic or transcendental.
For every N>=1, put
R_N=k[t]/(t^N-1), C_N(M)=M tensor_k R_N, with
a_i(m tensor r)=a_i m tensor t^i r for homogeneous a_i in A_i. Then

    Ext_A^j(C_N(M),A)=Ext_A^j(M,A) tensor_k R_N  (k-vector spaces, j>=0),
    C_N(M) is gradable if and only if M is gradable.

No restriction on the characteristic or cycle length is needed.
In characteristic p, C_(p^r)(M) has a filtration with p^r factors
isomorphic to M.
No invariance of SNC under arbitrary transcendental field extensions
is asserted.

Evidence:
- [Frobenius adjunction and finite cyclic induction](../homological-implications/notes/2026-09-09-181902-strong-nakayama-under-field-extension-and-cyclic-induction.md)
- [All cyclic lengths and fixed-module field descent](../homological-implications/notes/2026-09-10-013400-cyclic-induction-and-field-extension-preserve-gradability.md)

Dependencies: none in this catalog.

### 20. Tate models, infinite radicals and the Auslander–Reiten component restriction

Status: proved/agent, with source-matched category and component ingredients

Statement: Let A be finite-dimensional symmetric over k and X nonprojective
with Ext_A^{>0}(X,X)=0. Put E=End_st(X). Its graded stable endomorphism
algebra has E in degree zero and DE in degree -1, with (DE)^2=0;
a strictly unital minimal A-infinity model has only possible higher
operation m_3:E^3->DE. The inclusion thick(X)->stable mod A has neither
adjoint. If E=k, thick(X)=per(k[epsilon]/epsilon²), |epsilon|=-1,
has Serre functor [-1] and no strong generator; it has an ordinary
derived realization over a nine-dimensional algebra of global dimension four.
For indecomposable X with E split local and J=rad E, the stable infinite
radicals at (X,X) and (X,Omega X) are J and DE, respectively, and are
images of the ordinary infinite radicals. Thus X cannot lie in a
generalized-standard ordinary Auslander--Reiten component.
If E=k, thick(X) consists of two entire stable components of strings Z_r,
r>=1, with triangles Z_r[-2]->Z_(r+1) direct_sum Z_(r-1)[-2]->Z_r
and Z_0=0. Their ordinary components have infinitely many nonperiodic
tau-orbits. The stable infinite radical restricted to thick(X) is
square-zero; on projective-free ordinary representatives the restricted
ordinary infinite radical has exponent at most 2(LL(A)-1).

Evidence:
- [Tate model, adjoint obstruction and ordinary derived realization](../homological-implications/notes/2026-09-09-185059-two-degree-tate-models-and-the-stable-realization-obstruction.md)
- [Interval classification and the spherical case](../homological-implications/notes/2026-09-10-083249-self-orthogonal-objects-inside-one-thick-subcategory.md)
- [All-degree strings, infinite-radical factorizations and component exclusion](../homological-implications/notes/2026-09-10-114734-self-orthogonality-infinite-radicals-and-auslander-reiten-components.md)
- [Exact ambient radical depth and restricted nilpotence](../homological-implications/notes/2026-09-10-120749-projective-factor-nilpotence-and-stable-radical-depth.md), sections 1–4.

Dependencies: 49.

### 21. Finite projective dimension under comparison maps and algebra extensions

Status: proved/agent; Frobenius restriction also has an exact classical literature match

Statement: For a finite Frobenius extension A subset S of finite-dimensional
k-algebras, restriction preserves pd of finite S-modules of finite pd.
Thus findim S<=findim A, with equality for an A-bimodule splitting;
in particular findim(A tensor_k C)=findim A for Frobenius C.
For the radical-square-zero cyclic Nakayama algebra C_r, finite-pd
A tensor C_r-modules are exactly acyclic r-periodic A-complexes with
finite-pd cycles, and their pd is max_i pd_A Z_i (including infinity
for acyclic complexes).
For f:U->V and a projective epimorphism p:P->V, put K=ker(f,p).
If s(f) is the first syzygy level making f stably invertible, then
s(f)<infinity iff pd K<infinity, and pd K<=s(f)<=pd K+1.
No map between the positive-index Hanson--Igusa input pairs has this property.
For any finite bimodule M, findim_L[[B,0],[M,A]]<=findim_L A+findim_L B+1.
The square-zero two-cycle with diagonal A and both off-diagonals A/rad A
has left findim zero. The square-zero two-cycle Gamma=[[A,DA],[A,A]]
preserves both little and big finitistic dimensions on each side:
for nonzero left Gamma-modules of finite pd, pd M=pd_A(e_1M), e_1M!=0,
where e_1 is the second corner. No finite pd of DA is required.

Evidence:
- [Positive nilpotence, cycle criterion and action-correct Frobenius proof](../homological-implications/notes/2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md)
- [Actual comparison maps, arbitrary triangular gluing and the cyclic return summand](../homological-implications/notes/2026-09-10-104126-actual-syzygy-maps-and-fixed-enlargement-obstructions.md)
- [Cyclic dual/regular matrix algebra and arbitrary-module restriction](../homological-implications/notes/2026-09-10-131726-a-cyclic-matrix-algebra-preserves-finitistic-dimensions.md)

Dependencies: homological-implications:39.

### 22. Serre-orbit Euler detection for ordinary trivial-extension images

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra of global dimension d,
with r simple-module types. Use right modules and nu=- tensor_A^L DA.
Let P be a nonzero derived object represented by finite projectives in
degrees [a,b], and put w=b-a. Let X be its finite ordinary T(A)-module
image under Happel's graded stable equivalence followed by forgetting
the grading, up to projective summands. If X is self-orthogonal, then
chi(P,nu^n P)=0 for every integer n, where chi is the k-dimension
Euler pairing. If this sequence is not identically zero, then
Ext_T(A)^i(X,X) is nonzero for some

    1 <= i <= (d+1)(w+r+1)+w-1.

The sequence is identically zero exactly when its values at
n=0,...,r-1 are all zero. The field is arbitrary; no claim that every
ordinary module lies in this graded image is required.

Evidence:
- [Serre-orbit theorem and exact eighteen-dimensional realization test](../homological-implications/notes/2026-09-09-192536-serre-orbit-detection-and-the-trivial-extension-test.md)

Dependencies: none in this catalog.

### 23. Finite-pd modules under the Auslander condition and injective cuts

Status: proved/agent; the injective-term estimate and canonical tilting construction also have exact literature matches

Statement: For finite-dimensional A over any field satisfying pd I^i(A)<=i,
let T be the basic sum of occurring left injective types and d=pd T.
Then d is finite; T comprises exactly the finite-pd injective types;
pd I(S)=grade S for simples, including infinity; and finite-pd M satisfies
pd I^q(M)<=pd M+q. The finite-pd exact category has enough projectives
add(A) and injectives add(T). Nonzero regular cosyzygies C_n have pd n
and are self-orthogonal; T direct_sum C_n is tilting for n>d.
Neither individual-summand nor whole-isotypic cuts of canonical injective
embeddings preserve finite pd, even over Auslander--Gorenstein algebras.
Over every field a ten-dimensional 2-Auslander--Gorenstein algebra has
infinitely many exact simples of pd two in its finite-pd category and
regular-module composition series of lengths four and five. Over finite
fields those exact simples have unbounded dimensions.

Evidence:
- [Finite injective generator, rigid cosyzygies and explicit projective cut](../homological-implications/notes/2026-09-09-192536-finite-injective-generators-and-projective-summand-cuts.md)
- [Whole-isotypic cut of an actual canonical cosyzygy](../homological-implications/notes/2026-09-09-200507-whole-isotypic-cuts-of-a-canonical-cosyzygy.md)
- [Infinitely many exact simples and two composition lengths for the regular module](../homological-implications/notes/2026-09-10-100427-finite-pd-composition-series-under-the-auslander-condition.md)

Dependencies: none in this catalog.

### 24. Finite Serre-Hom support and a nonadmissible invariant orbit category

Status: proved/agent

Statement: Over any field k containing an element q of infinite
multiplicative order, there is a split algebra A of dimension fifteen
and global dimension two with finite left modules M_lambda for every
lambda!=0 such that nu M_lambda=M_(q^3 lambda)[2], where
nu=DA tensor_A^L -. For every integer n, the only nonzero groups
Hom(M_lambda,nu^n M_lambda[m]) are one-dimensional and occur at
(n,m)=(0,0),(0,1),(1,-1),(1,0).
The thick subcategory generated by all M_(q^(3j)lambda), j in Z,
is Serre-invariant but has no classical generator and neither a left
nor a right adjoint inclusion in D^b(mod A). Its objects M_(q^(6j)lambda)
are pairwise totally orthogonal and have the same nonzero K0 class.
Every nonzero object X of this thick orbit category has
Hom(X,X[1])!=0. The ordinary stable image of M_lambda over the
symmetric algebra T(A) has stable endomorphism ring k, first self-Ext k,
and zero self-Ext in every degree >=2. These modules are not self-orthogonal.

Evidence:
- [Explicit algebra, complete Serre action and the orbit-category obstruction](../homological-implications/notes/2026-09-09-200507-finite-serre-hom-support-and-a-nonadmissible-orbit-category.md)
- [The entire orbit category has no nonzero rigid object](../homological-implications/notes/2026-09-09-203857-the-serre-orbit-category-has-no-rigid-objects.md)

Dependencies: 22.

### 25. Evaluation kernels and projective approximation of ARC candidates

Status: proved/agent

Statement: Let A be finite-dimensional over any field and M a finite
left module with Ext_A^i(M,A direct_sum M)=0 for all i>0. For a left
add(A)-approximation f:M->P with P projective, put K=ker f and
C=coker f. Then K=ker(M->M**) and

    Ext_A^1(C,A)=0, Ext_A^2(C,A)=Hom_A(K,A),
    Ext_A^(i+2)(C,A)=Ext_A^i(K,A) for i>=1.

The canonical two-extension of C by K pushes to zero along K->M.
The complex L=[M->P] in degrees -1,0 satisfies that A direct_sum L
is presilting in D^b(mod A), with Hom(A,L[-1])=K and
Hom(L,L[-1])=Hom_A(C,K). Perfection is not asserted.
If K=0, C again satisfies the full ARC hypotheses. Consequently,
for each fixed A, every ARC candidate is torsionless if and only if
every ARC candidate is Gorenstein-projective; neither is asserted
for an arbitrary A.

Evidence:
- [Exact defects, zero pushout, derived Hom and closure](../homological-implications/notes/2026-09-09-203857-evaluation-kernels-and-projective-approximation.md)

Dependencies: none in this catalog.

### 26. Finite self-Ext detection with square-annihilated syzygies

Status: proved/literature

Statement: Let A be a split finite-dimensional algebra over any field,
J=rad A, s the number of simple modules, and M a finite left module
with Ext_A^i(M,A)=0 for every i>0. Suppose J^2 Omega_A^n M=0 for all
sufficiently large n. Then M is projective if and only if
Ext_A^q(M,M)=0 for 1<=q<=3s+1. In particular ARC holds for every
split algebra with J^3=0, and Tachikawa II holds for its self-injective
members. No assertion follows here from annihilation of only one syzygy.

Evidence:
- [Zhang--Zhou source match and independent proof check](../homological-implications/notes/2026-09-09-203857-evaluation-kernels-and-projective-approximation.md), section 6; arXiv:2609.08679v1, main theorem at source lines 141–154 and eventual-syzygy proposition at 626–643.

Dependencies: none in this catalog.

### 27. Unbounded rigid chains in a symmetric socle quotient

Status: proved/agent; Beilinson and Happel equivalences source-matched

Statement: Over every field there is a symmetric algebra A of
dimension 30 with J(A)^3=soc A and J(A)^4=0, whose socle quotient
B has dimension 27, and modules F_m, m>=1, annihilated by soc A.
They are indecomposable and nonprojective over A and B, with End(F_m)=k.
For all m,n their first Ext over A and B vanishes; for j>i,
Hom_A(F_j,F_i)=Hom_B(F_j,F_i)=0. Each F_m is individually a minimal
A-syzygy. For every m and p>0,

    dim Ext_A^p(F_m,F_m)=binomial(3r+2,2) if p=3r with r>=1,
    and zero otherwise.

Thus every finite prefix is a rigid backward-Hom-orthogonal chain,
but none of these modules is self-orthogonal. No consecutive-syzygy
compatibility for the displayed sequence is asserted.

Evidence:
- [Explicit polynomial modules, symmetric socle quotient and all-degree Ext](../homological-implications/notes/2026-09-09-204603-rigid-chains-in-a-symmetric-socle-quotient.md)

Dependencies: 22.

### 28. The injective-cogenerator kernel is its stable endomorphism quotient

Status: proved/agent

Statement: For a finite-dimensional algebra A over any field, use left
modules and let tau_R be the trace of the right module DA in A_A.
The evaluation kernel K of _A DA is D(A/tau_R), and restriction induces

    stable End_A(DA) = End_A(K) = (A/tau_R)^op,
    add(DA)/[projectives] equivalent to inj(A/tau_R).

If e is the sum of the primitive idempotents e_i for which D(e_i A)
is projective, then AeA is contained in tau_R and tau_R/AeA is radical in A/AeA;
tau_R is idempotent exactly when tau_R=AeA. Under the full
Tachikawa I vanishing, every stable End_A(Omega^j DA) is the same
quotient for j>=0. Neither its vanishing nor a homological quotient
by tau_R is asserted.

Evidence:
- [Canonical actions, trace ideals and exact finite-range countertests](../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md)

Dependencies: 25.

### 29. Positive local gradability need not pass to the canonical endomorphism algebra

Status: proved/agent

Statement: Over every field k, the commutative local algebra
A=k[x,y]/(x^5,y^5,x^2 y,xy^2) is positively graded, but
End_A(A direct_sum DA) admits no nonnegative Z-grading whose
degree-zero part is semisimple. This refutes Zeng's 1990 Theorem 1.1
and Corollary 1.2, with their stated meaning of positive grading.
It does not refute the Tachikawa conclusion of that paper's
Theorem 1.3 or any classical conjecture.

Evidence:
- [All-field proof for every grading and original-source check](../homological-implications/notes/2026-09-09-211643-a-counterexample-to-the-local-endomorphism-grading-theorem.md)

Dependencies: none in this catalog.

### 30. Extremal graded Tachikawa restrictions and a canonical two-cycle countertest

Status: proved/agent

Statement: Let A be finite-dimensional nonnegatively graded over any field,
A_0=k, top degree L and h=H_A. Under Ext_A^{>0}(DA,A)=0,
dim A_L=1 and H_Hom(DA,A)(t)=h(t)^2/h(t^-1), with lowest degree L
of dimension one. With Q=DA[L] (shift raising degrees), End_A(A direct_sum Q)
is nonnegatively graded; if A is not self-injective its degree-zero
algebra is the radical-square-zero two-cycle. Its two extremal maps
u:A->Q, v:Q->A have rank sum less than dim A, and the endomorphism
algebra is nonprojective over its degree-zero part on both sides.
These Hilbert, degree-zero and flip identities alone do not imply the
Ext hypothesis, even with one-sided degree-zero projectivity.
For the alternating complex P given by u,v, its lowest internal homology
degree d is preserved by ordinary Q tensor_A -, with
H^j(Q tensor_A P)_d=H^j(P)_d and no lower homology.
Regradings of one sixteen-dimensional countertest separate this homology
from positive self-Tor by arbitrarily long initial internal ranges.

Evidence:
- [Extremal-degree proof, complete Ext calculation and canonical component actions](../homological-implications/notes/2026-09-09-213938-the-extremal-hilbert-restriction-and-a-canonical-two-cycle.md)
- [Zero-shift periodic Ext, strict rank defect and the tensor countertest](../homological-implications/notes/2026-09-10-104126-relative-bar-and-uniform-strong-nakayama-detection.md), sections 6–7.
- [Lowest homology transport and weighted internal separation](../homological-implications/notes/2026-09-10-111054-derived-dual-powers-and-the-extremal-homology-defect.md), sections 5–7.

Dependencies: 18.

### 31. Wakamatsu completion, derived products and a finite-module countertest

Status: proved/agent

Statement: For a finite-dimensional algebra A and a finite Wakamatsu
tilting left module T with pd_A T=n<infinity, put S=End_A(T)^op.
Let R be the minimal projective resolution of T_S and P=Hom_(Sop)(R,S).
Then P is K-flat exactly when pd(T_S)<infinity, in which case
pd(T_S)<=n. The comparison of T tensor_S^L - with the homotopy
inverse limit of the canonical finite dual coresolutions is precisely
the evaluation counit at A; its being an isomorphism is the tilting
conclusion. For any finite A-S bimodule T, derived tensor by T
preserves countable products exactly when pd(T_S)<infinity.
Over every field containing an element of infinite multiplicative
order, there is a 37-dimensional algebra Gamma with a faithful
projective-injective module T and a finite module M outside Loc(T),
yet M has an infinite minimal Hom_Gamma(-,T)-exact add(T)-coresolution.
Here M is not the regular module, pd_Gamma M=infinity, and
T is not Wakamatsu tilting. This is not a Wakamatsu counterexample.

Evidence:
- [Canonical tower, K-flatness criterion, explicit product defect and finite-module construction](../homological-implications/notes/2026-09-09-213938-wakamatsu-completion-and-a-finite-module-countertest.md)
- [Integral Cartan obstruction to finite projective dimension](../homological-implications/notes/2026-09-09-220658-regular-tail-self-extensions-and-the-auslander-reiten-branch.md), section 6.

Dependencies: 24.

### 32. Regular Wakamatsu tails and the Auslander–Reiten branch

Status: proved/agent

Statement: For finite-dimensional A over any field and a finite left Wakamatsu
tilting T of pd n, write its minimal proper regular coresolution as
0->K_i->T_i->K_(i+1)->0, K_0=A. If it does not terminate, all K_i have
finite pd; for i>=n, End(K_i)/[add T] is a fixed nonzero unital ring Q,
pd K_i=i+c, and their positive self-Ext groups stabilize with highest
nonzero degree c. Here 0<=c<=n-1 for n>=1, c=0 for n=0, and c=0
means all positive self-Ext vanish. For i>=n,r>=1,
Ext_A^r(K_(i+r),K_i)=Q; for r>=n+1, Ext_A^r(K_r,A)=Q.
The augmentation A->product_l[T_0->...->T_l] retracts in D(A-Mod),
but a retraction through finitely many factors exists iff the core terminates.
The c=0 branch yields a classical tilting enlargement of T and an
ordinary ARC counterexample over an endomorphism algebra.
Universally over each fixed field, projective Wakamatsu modules being
generators is equivalent to ARC.

Evidence:
- [Regular-tail identities, tilting transport, purity and finite-stage obstruction](../homological-implications/notes/2026-09-09-220658-regular-tail-self-extensions-and-the-auslander-reiten-branch.md)

Dependencies: none in this catalog.

### 33. The highest Wakamatsu self-extension has zero coinvariants

Status: proved/agent

Statement: In claim 32's nonterminating tail, put B=A^op and Q=End(K_i)/[add T]
for i>=n. The canonical localization into T's derived right perpendicular
gives a dg homological epimorphism B->R with degreewise finite cohomology,
H^0R=Q and H^qR=Ext_A^q(K_i,K_i) for q>0. Its Hochschild chains have
no positive cohomological degrees. If c>0 and H=Ext_A^c(K_i,K_i), then
H!=0 and HH_0(B,H)=HH_0(Q,H)=HH_1(B,H)=0 with the canonical actions.
Hence Q/rad Q cannot be one split matrix block. A single non-add(T)
indecomposable type with residue field k forces c=0 and an ARC witness.

Evidence:
- [Actual localization, two-algebra cyclicity, finite bar edges and the split-block exclusion](../homological-implications/notes/2026-09-09-224608-wakamatsu-localization-and-highest-self-extension-traces.md)
- [The unit removes the first Hochschild edge also when c=1](../gorenstein-symmetry-proof/notes/2026-09-09-231446-the-localization-unit-and-the-first-nonzero-self-tor.md), section 5.

Dependencies: 32.

### 34. Adjacent Wakamatsu mutations retain a positive self-extension

Status: proved/agent

Statement: In claim 32's positive-offset tail fix i>=n+1, X=K_i, Z=K_(i+1),
Q=End(X)/[add T] and H=Ext^c(X,X). The reverse adjacent extension
E_alpha obtained by pushing out the canonical sequence along alpha in Q
has Ext^(c+1)(E_alpha,E_alpha)=H/(alpha H+H alpha) and no self-Ext above c+1.
For a lift's Fitting nilpotent summand X_f, if X_f=0 then E_alpha is in
add(T). Otherwise let x_f be its image in C=per(A)/thick(T),
d=max{q>=0:Hom_C(x_f,x_f[q])!=0}, V=Hom_C(x_f,x_f[d]). The exact highest
self-Ext of E_alpha is in degree d+1 and equals
V/(alpha_f V+V alpha_f)!=0; thick_C(E_alpha)=thick_C(x_f).
Thus this construction yields no nonzero rigid relative object.

Evidence:
- [Actual extensions, both actions, nilpotent cone and exact Fitting summand](../homological-implications/notes/2026-09-09-224608-adjacent-wakamatsu-mutations-and-the-surviving-summand.md)

Dependencies: 32.

### 35. Acyclic degree-one tails admit finite tilting replacements

Status: proved/agent

Statement: For a sufficiently late nonterminating tail K_i in claim 32, suppose
Ext^{>=2}(K_i,K_i)=0 and the full Ext^1 graph of its non-add(T) types
is acyclic (loops count as cycles). There is a finite self-orthogonal
module Y filtered by these types with the same thick closure, such that
T direct_sum Y is tilting. Nontermination then gives an ARC witness
over End_A(T)^op, and is impossible when |T|=|A|.
In particular, for n=pd(DA_A)<infinity and right regular cosyzygy C_n,
Ext^{>=2}(C_n,C_n)=0 and acyclicity of the noninjective-type Ext^1 graph
force id(A_A)<infinity; the higher-Ext hypothesis is automatic for n<=2.
Conversely, retaining positive copies of every type of a cyclic strongly
connected component in any finite extension by modules filtered by those
types leaves nonzero first self-Ext.

Evidence:
- [Finite universal coextensions, the actual transported core and GSC](../homological-implications/notes/2026-09-09-234817-acyclic-cosyzygy-extensions-and-gorenstein-symmetry.md)
- [The semisimple case and its actual simultaneous cosyzygies](../homological-implications/notes/2026-09-09-231446-semisimple-cosyzygy-endomorphisms-and-gorenstein-symmetry.md)
- [Cyclic envelopes and the exact universal-coextension recurrence](../homological-implications/notes/2026-09-10-001224-cyclic-coextensions-and-the-persistent-reverse-extension.md)

Dependencies: 32, 33; gorenstein-symmetry-proof:2,12,13.

### 36. Every finite replicate of the fixed base is semi-Gorenstein-projective free

Status: proved/agent

Statement: Let A be the six-dimensional algebra of claim 7 over any
field. For every m>=0, let C_m(A) have A at vertices 0,...,m, DA in
each adjacent lower block, and zero products of consecutive DA blocks.
Every finite right C_m(A)-module X with Ext_(C_m(A)op)^q(X,C_m(A))=0
for all q>0 is projective. The same holds for left modules.
Equivalently, every finite left module M with Ext_Cm^q(D(C_m),M)=0
for all q>0 is injective. For m>=1 the latter hypothesis is equivalent
to Ext_Cm^q(I_0,M)=0 for all q>0, with I_0=D(e_0 C_m).
No self-Ext, gradability, module-dimension bound or characteristic
restriction is required.

Evidence:
- [The actual adjacent recurrence, both Kronecker splittings and induction](../homological-implications/notes/2026-09-10-010412-all-finite-replicates-and-the-symmetric-twelve-dimensional-host.md), sections 1–6.

Dependencies: 10,38.

### 37. Simple summands bound the dual b-action

Status: proved/agent

Statement: Over any field let A be as in claim 7, J=rad A, W=J² and S=A/J.
Let C be a complex of finite free left A-modules with radical
differentials, and C*=Hom_left-A(C,A) its right-free dual chain complex.
If bH^n(C)=0, then

    2 dim_k(H_n(C*)b) <= mu_S(H^n(C)),

where mu_S is the multiplicity of S as an actual direct summand.
More precisely, if the reductions modulo J of the degree-n dual cycles
span a space of dimension s, then S^(2s) is a direct summand of H^n(C).
Thus absence of an S² direct summand forces every dual cycle to have
image in J and forces H_n(C*)b=0. The unconditional eventual transfer
is false: over every field there is a bounded-below period-one minimal
linear complex of free rank five with H^n(C)=S^8, dim H_n(C*)=12 and
dim(H_n(C*)b)=2 for every n>=1. This complex is not asserted to occur
inside an actual replicated ARC witness.

Evidence:
- [The periodic counterexample and the split-surjection repair](../homological-implications/notes/2026-09-10-004232-simple-summands-and-the-dual-b-action.md)

Dependencies: none in this catalog.

### 38. Exact free boundaries have a regular matrix normal form

Status: proved/agent

Statement: Let A be the algebra of claim 7 and J=rad A. Every nonzero eventual
exact minimal cochain tail of finite free left A-modules is eventually
of constant rank and chain-isomorphic to a linear tail. Over an
algebraically closed field it splits coherently into a finite regular
part with differentials r_(aI-bT_n+cT_n²), T_n=T_(n+1)², and an
infinity part with differential r_c. In characteristic two the finite
matrices admit one simultaneous eigenbasis, so the tail splits into
rank-one strands r_(a+theta_n b+theta_n² c) with theta_n=theta_(n+1)²,
and r_c strands. The linearization itself works over every field.
More generally, a radical free complex with constant finite ranks
and d_n(JP^n)=J²P^(n+1) can be linearized by a chain isomorphism,
without exactness. These are assertions about abstract free complexes;
no actual replicated-core realization is assumed.

Evidence:
- [Ungraded linearization, Kronecker recurrence and characteristic-two refinement](../homological-implications/notes/2026-09-10-010412-all-finite-replicates-and-the-symmetric-twelve-dimensional-host.md), sections 2, 5 and 8.

Dependencies: none in this catalog.

### 39. Relative cuts have an exact second-self-extension obstruction

Status: proved/agent

Statement: Let T be a finite left Wakamatsu tilting module of finite
projective dimension over a finite-dimensional algebra. Let X have
finite projective dimension, both positive T-perpendicularities, an
actual Hom(-,T)-exact add(T)-coresolution and Ext^q(X,X)=0 for q>=2.
For L,V in add(X), let f:L->V be monic and Y=coker f, or let f be epic
and Y=ker f. Then

    Ext²(Y,Y) = Ext¹(L,V)/(f_*Ext¹(L,L)+f^*Ext¹(V,V)),
    Ext^q(Y,Y)=0 for q>=3.

The module Y retains all the stated finite-pd, perpendicular and core
properties except the higher self-Ext condition exactly when
Hom(V,T)->Hom(L,T) is onto in the monic case, or Hom(T,L)->Hom(T,V)
is onto in the epic case. Its positive self-Ext groups then persist
under every subsequent relative cosyzygy. The pd bounds are respectively
max(pd V,pd L+1) and max(pd L,pd V-1). Put Q=End(X)/[add(T)] and
H=Ext¹(X,X). If L,V use disjoint indecomposable types, the displayed
Ext² group surjects onto the corresponding matrix block of
H/(rad(Q)H+H rad(Q)). Thus a nonzero such block prevents higher-Ext
vanishing after the cut. For injective T, the monic preservation
condition is automatic. No suitable cut is asserted to exist.

Evidence:
- [Actual core cancellation, both cuts and the top-Ext quotient](../homological-implications/notes/2026-09-10-004232-relative-cuts-and-the-second-self-extension.md)

Dependencies: 32,33.

### 40. Radical degeneration loses Ext vanishing and finite injective dimension

Status: proved/agent

Statement: Over every field and for every r>=1, a split path-length-graded
algebra A_r of dimension 8^r has a brick M_r of dimension 4^r and pd r,
self-orthogonal with regular Ext supported only in degree r, of
dimension 2^r. Yet gr_rad M_r has a projective summand and
dim Ext^i(gr_rad M_r,A_r)=binomial(r,i)3^i for 0<=i<=r.
Its extended radical Rees family has k[t]/(t) torsion in first regular Ext.
There are also nongradable infinite-pd indecomposables over split graded
algebras with arbitrarily late first regular Ext but nonzero regular Hom
after radical grading.
A five-dimensional split commutative local symmetric algebra has radical
associated graded algebra G of infinite injective dimension, with
dim Ext_G^i(k,G)=3*2^(i-1), i>=1. For its extended radical Rees algebra R
and the simple's Rees module K=k[t], Ext_R^0(K,R) is free rank one and
Ext_R^i(K,R)=(k[t]/(t))^(2^(i-1)) for every i>=1.
These examples are not full regular-orthogonal witnesses.

Evidence:
- [Radical filtration, rigid-brick tensor family and exact Rees torsion](../homological-implications/notes/2026-09-10-013400-radical-degeneration-and-arbitrarily-long-ext-vanishing.md)
- [Symmetric five-dimensional algebra and regular Rees torsion in every degree](../homological-implications/notes/2026-09-10-023442-filtered-euler-transfer-and-unbounded-rees-torsion.md), sections 2–3.
- [Exponent-one pairing factorization](../homological-implications/notes/2026-09-10-083249-uniform-rees-annihilation-and-the-thickening-defect.md), section 7.

Dependencies: none in this catalog.

### 41. Finite injective dimension gives a uniform Rees annihilator

Status: proved/agent

Statement: Let A be finite-dimensional over any field with
n=id(_A A)<infinity, S=k[t], R the extended radical Rees algebra
of A, and omega=Hom_S(R,S), with (r f)(x)=f(xr). There are
a>=0 and a bounded complex T of objects in add(_R omega), in
degrees 0,...,n, with maps R->T->R in D(R-Mod) whose composite
is t^a id_R. The same a satisfies t^a Ext_R^i(L,R)=0 for every
left R-module L and every i>n+1; for finite S-free L this holds
for every i>n.

If a finite left A-module M has Ext_A^i(M,A)=0 for all i>=0,
let mathcal M be its radical Rees module and H^i=Ext_R^i(mathcal M,R).
Then H^0=0 and there is one b>=0 with t^b H^i=0 for every i>=0.
Some power of t also annihilates the identity of
RHom_R(mathcal M,R) in D(S); no such assertion in D(R^op) is made.
For all integers N>=max(1,b), writing R_N=R/t^N R and
M_N=mathcal M/t^N mathcal M, there are exact S-module sequences

    0 -> H^i -> Ext_(R_N)^i(M_N,R_N) -> H^(i+1) -> 0

for every i>=0. No vanishing on these finite thickenings is asserted.

Evidence:
- [Uniform factorization, all-degree annihilation and the thickening correction](../homological-implications/notes/2026-09-10-083249-uniform-rees-annihilation-and-the-thickening-defect.md)

Dependencies: none in this catalog.

### 42. Presilting objects and full ARC reductions from one witness

Status: proved/agent; the approximation and silting-reduction ingredients are proved/literature

Statement: In any Hom-finite Krull--Schmidt k-linear triangulated
category C, if X is indecomposable and Hom_C(X,X[i])=0 for all i>0,
every nonzero presilting object in thick_C(X) is X[s]^r for some
integer s and r>=1. In particular the same assertion holds in the
stable category of every finite-dimensional self-injective algebra,
without a brick or symmetry hypothesis.

For any finite-dimensional A and indecomposable finite module M with
Ext_A^{>0}(M,M)=0, one also has
thick_(D^b(A-mod))(M) intersect A-mod=add(M), with no condition
on the output module's self-extensions.

Now assume M is nonprojective and satisfies the full left ARC
condition Ext_A^{>0}(M,M direct_sum A)=0. Set
T=thick_(D^b(A-mod))(A direct_sum M). Every nonprojective finite
left module N in T satisfying Ext_A^{>0}(N,N direct_sum A)=0
has the form N0^r direct_sum P, where N0 is indecomposable
nonprojective, r>=1 and P is projective. For some j>=0, either
N0 is stably isomorphic to Omega^j M or M is stably isomorphic
to Omega^j N0. Moreover End_st(N0) is isomorphic to End_st(M)
as a k-algebra, and thick(A direct_sum N)=T.
All assertions hold over every field. No existence or exclusion
of a nonprojective ARC witness is asserted.

Evidence:
- [Finite approximation, full ARC reduction and syzygy lifting](../homological-implications/notes/2026-09-10-092540-full-auslander-reiten-reductions-preserve-the-syzygy-chain.md)
- [The full ordinary-module intersection](../homological-implications/notes/2026-09-10-090032-ordinary-modules-in-a-self-orthogonal-thick-subcategory.md)

Dependencies: none in this catalog.

### 43. Nakayama delooping levels are uniform in positive degree

Status: proved/agent

Statement: For every nonzero split finite-dimensional Nakayama algebra B over
a field and every q>=1,

    q-dell B = q-ddell B = dell B = Findim B^op.

Moreover dell B is the maximum, over its simple right modules S, of
the first degree at which Omega^d S is projective or periodic.
Consequently, if A is nonzero and split with
q-dell A=Findim A^op=m<infinity for every q>=1, then
ddell(A tensor B)=Findim((A tensor B)^op)=m+Findim B^op.
Delooping uses finite right modules and Findim B^op uses arbitrary
left modules. This does not settle the tensor assertion for arbitrary B.

Evidence:
- [Interval proof, source audit and tensor consequence](../homological-implications/notes/2026-09-10-100027-nakayama-delooping-and-periodic-entry.md)
- [Finite QPA check](../../results/homological-implications/nakayama-delooping-entry.md)

Dependencies: 1.

### 44. Injective repairs of radical maps and their summand obstruction

Status: proved/agent

Statement: For any finite-dimensional A and indecomposable noninjective finite
left M with Ext^1(M,M)=Ext^2(M,M)=0, every monic injective repair
(alpha,j):M->M direct_sum I of alpha in rad End(M) has nonrigid cokernel L.
For the minimal repair from I(ker alpha), if alpha factors through an
injective then L=M direct_sum Omega^-1 M; otherwise Ext^1(I,M)=0
implies L indecomposable. Without that cross-Ext assumption, every
nontrivial idempotent of End(L) has the nonzero obstruction in
ker(alpha_*:Ext^1(I,M)->Ext^1(I,M)) specified in the note.
For an ARC test M with injective envelope I, Omega^-1 M is again an ARC
test iff Ext^{>0}(I,A)=0, Hom(I,A)->Hom(M,A) is onto and Ext^{>=2}(I,M)=0.
Unconditional indecomposability of the minimal repair is false, even
for projective input over a seven-dimensional algebra.

Evidence:
- [Whole-cokernel Ext, exact splitting, idempotent obstruction and the explicit decomposition](../homological-implications/notes/2026-09-10-100427-global-injective-repairs-and-their-summands.md)

Dependencies: none in this catalog.

### 45. Big finitistic dimension is additive under tensor products

Status: proved/literature

Statement: For a field k, any nonzero k-algebra A, and any nonzero
semiprimary k-algebra B whose semisimple quotient is finite-dimensional
over k, the big left finitistic dimensions satisfy
F_l(A tensor_k B)=F_l(A)+F_l(B), allowing
infinity. In particular, for nonzero finite-dimensional k-algebras A,B,
Findim((A tensor_k B)^op)=Findim A^op+Findim B^op. These invariants use
arbitrary modules of finite projective dimension. No splitness or
separability hypothesis is required.

Evidence:
- [Source and convention check, split-case proof and delooping reduction](../homological-implications/notes/2026-09-10-102607-tensor-finitistic-dimension-and-the-remaining-delooping-bound.md)

Dependencies: none in this catalog.

### 46. Ordinary module delooping need not be subadditive under tensor products

Status: verified-computationally over F_5; auxiliary implications proved/agent

Statement: There exist split F_5-algebras L,B of dimensions 3,10, a
simple right L-module U, and a two-dimensional right B-module N with
q-dell_L U=Findim L^op=0 for every q>=1, dell_B N=ddell_B N=1, and
ddell_(L tensor B)(U tensor N)=1<dell_(L tensor B)(U tensor N).
Thus ordinary module delooping is not subadditive under external tensor
products, even for the uniform first-factor hypothesis in allocation 33.

Evidence:
- [Presentation, stable-adjunction certificate and derived bounds](../homological-implications/notes/2026-09-10-104008-an-ordinary-module-tensor-obstruction.md)
- [Exact finite verification and certificate manifest](../../results/homological-implications/tensor-module-delooping-obstruction.md)

Dependencies: 1.

### 47. Actual derived dual powers and the third regular-Ext obstruction

Status: proved/agent

Statement: For a finite-dimensional algebra A over any field, put W=DA
with its canonical bimodule actions and T_n=W tensor_A^L ... tensor_A^L W
(n factors). Suppose Ext_A^i(W,A)=0 for every i>0, equivalently the
right-sided assertion or Tor_i^A(W,W)=0 for every i>0. Then T_2 is the
ordinary bimodule N=W tensor_A W, and, with actual outer actions,
D T_3=RHom_A(N,A)=RHom_(Aop)(N,A)=RHom_A(W,Hom_A(W,A)).
Thus T_3 is concentrated in degree zero iff N is semi-Gorenstein-projective
on either side. Independently of the vanishing hypothesis, for Lambda=A tensor_k A^op,
T_3=D Lambda tensor_Lambda^L W and D T_3=RHom_Lambda(W,Lambda).

If A is nonnegatively graded with A_0=k, write h(t)=H_A(t), L=deg h,
and h_rev(t)=t^L h(t^(-1)). For every n>=1 the coefficientwise Euler
series of the genuine T_n is t^(-nL) h_rev(t)^n/h(t)^(n-1).
Failure of h^(n-1) to divide h_rev^n forces nonzero cohomology of T_n
in arbitrarily negative degrees. Under the full vanishing hypothesis,
h divides h_rev^2; if h^2 does not divide h_rev^3, then N has nonzero
regular Ext on both sides in arbitrarily high degrees. More generally,
if h!=h_rev, some 3<=n<=L+1 has T_n unbounded below. Concentration in
degree zero for unboundedly many n would therefore force h=h_rev.
No propagation from T_2 to T_3 and no realization of nonpalindromic
Hilbert data by a Tachikawa I witness are asserted.

Evidence:
- [Bimodule adjunctions, enveloping realization and reciprocal multiplicities](../homological-implications/notes/2026-09-10-111054-derived-dual-powers-and-the-extremal-homology-defect.md), sections 1–4.

Dependencies: 30.

### 48. Iterated approximations obstruct derived delooping levels

Status: proved/agent

Statement: Let Gamma be an Artin algebra, Y a finite right module,
m>=0, d=m+1, and M_0=Omega^m Y. Let Z_d consist of the stable
summands of d-th syzygies, including projectives. Suppose there are
monic left Z_d approximations f_i:M_i->D_i for 0<=i<=m, with
M_(i+1)=Omega(coker f_i). If an exact additive functor to a module
category sends every D_i to a projective and M_0 to a nonprojective,
then ddell_Gamma Y>m. There are no dimension bounds on the terms of
a proposed certificate and no extension-closure hypothesis on Z_d.
Alternatively, the same strict lower bound follows if every F(f_i)
factors through an injective and F(M_0) is not injective; this
alternative does not require F to preserve projectives or injectives.

Evidence:
- [General theorem and successive extension approximations](../homological-implications/notes/2026-09-10-121718-iterated-approximations-and-the-ordinary-tensor-question.md)
- [Injective-factorization obstruction and direct transpose construction](../homological-implications/notes/2026-09-10-132041-direct-transpose-units-and-source-restriction.md)
- [Universal extension approximation and the value-one obstruction](../homological-implications/notes/2026-09-10-111437-a-counterexample-to-derived-delooping-tensor-additivity.md)

Dependencies: none in this catalog.

### 49. Projective-factor nilpotence and failure of infinite-radical lifting

Status: proved/agent

Statement: For a finite-dimensional algebra A of Loewy length ell, maps through
projectives on projective-free finite modules form an ideal P with
P^ell=0; for self-injective A and ell>=2 the sharp bound is P^(ell-1)=0.
Stable quotienting maps the ordinary infinite radical onto the stable
one, with kernel P intersect rad_mod^infinity. This kernel can be nonzero
at a stable brick over a symmetric algebra with P²=0.
Over an algebraically closed field of characteristic not two,
k[x,y]/(x²,y²) has a full extension- and Omega^(+/-1)-closed Frobenius
subcategory with countably infinitely many indecomposables, whose intrinsic
infinite radical equals the restricted ambient one and has exact exponent
five. It is not contravariantly finite; every nonprojective indecomposable
there has nonzero first self-Ext.

Evidence:
- [Uniform bound, quotient identity and explicit all-degree countertest](../homological-implications/notes/2026-09-10-120749-projective-factor-nilpotence-and-stable-radical-depth.md), sections 2 and 5.
- [Frobenius closure, the exact radical and approximation failure](../homological-implications/notes/2026-09-10-123754-a-countable-frobenius-subcategory-with-nilpotent-infinite-radical.md).

Dependencies: none in this catalog.

### 50. Ordinary algebra delooping is not tensor additive

Status: proved/agent, using a verified-computationally F_5 certificate

Statement: Over every field of characteristic five there are split basic
algebras A,B of dimensions four and ten with q-dell A=Findim A^op=1
for every q>=1 and dell B=Findim B^op=1, but
dell(A tensor B)>2=Findim((A tensor B)^op). Delooping uses finite
right simple modules and opposite Findim uses arbitrary left modules.
No strict lower bound above two for ddell(A tensor B) is asserted.

Evidence:
- [Presentation, universal approximation obstruction and field extension](../homological-implications/notes/2026-09-10-123502-ordinary-algebra-delooping-is-not-tensor-additive.md)
- [Matrix certificate and verification commands](../../results/homological-implications/ordinary-tensor-candidate.md)

Dependencies: 45.

### 51. A self-orthogonal simple descends to a smaller symmetric algebra

Status: proved/agent

Statement: Let A be a basic finite-dimensional symmetric algebra over
any field k, and let S be a nonprojective simple left module with
End_A(S)=k and Ext_A^n(S,S)=0 for every n>0. For the primitive
idempotent p covering S, put e=1-p, C=eAe and I=AeA. Then A/I=k,
I is stratifying, ann_A(I) is contained in I, and
End_C(eA)=(A/ann_A(I))^op. The algebra C is nonzero basic symmetric
with one fewer simple type and strictly smaller dimension. The module
M=eAp is indecomposable and nonprojective, with stable End_C(M)=k
and Ext_C^n(M,M)=0 for every n>0.

For an indecomposable nonprojective fully self-orthogonal stable brick over a symmetric
algebra, if the union of its two forced stable Auslander–Reiten
components contains an ordinary simple, it contains a mouth simple.
A projective attachment therefore forces a fully self-orthogonal simple.
Consequently, for fixed k, a basic symmetric algebra of least dimension
admitting such a stable-brick witness has neither simples nor projectives
in the two ordinary components of that witness and its syzygy. Stable
brick here means stable endomorphism algebra k; no reduction of arbitrary
self-orthogonal modules to stable bricks is asserted.

Evidence:
- [Full stratification, corner module and ordinary minimum-row argument](../homological-implications/notes/2026-09-10-134410-symmetric-corner-descent-and-projective-free-components.md)

Dependencies: 20.

### 52. Right-Kasch thickening preserves full regular orthogonality

Status: proved/agent

Statement: Fix any field k and a nonzero finite-dimensional k-algebra B.
Put W=B tensor_k DB with the outside bimodule actions and A=B semidirect W,
with W^2=0. Then A is right Kasch (every simple right module embeds in
A_A), has left little finitistic dimension zero, and is left Kasch
exactly when B is left Kasch. Every nonzero finite left B-module M with
RHom_B(M,B)=0 inflates to a module iM with RHom_A(iM,A)=0.
Derived induction is fully faithful on thick(M) in the finite bounded
derived category, agrees there with inflation, and has image thick(iM).
Every ordinary module in that image is annihilated by W and is nonfaithful.

For d=dim_k B, the inflated regular module satisfies
Omega_A^n B is isomorphic to B^(d^n), and
dim_k Ext_A^n(B,A)=d^n(d^2-1) for n>=1.
Both self-injective dimensions of A are infinite if d>1, and zero if d=1.

Over k, universal left Strong Nakayama is therefore equivalent to its
restriction to right-Kasch algebras, and also to equality of the left and
right truth values for every finite-dimensional k-algebra. Both universal
equivalences hold with Generalized Nakayama in place of Strong Nakayama.
They are equivalent-strength reductions; no witness is constructed.

Evidence:
- [Construction, derived induction, exact socles and universal quantifiers](../homological-implications/notes/2026-09-10-144025-right-kasch-thickening-preserves-full-orthogonality.md)
- [Actual syzygies and complete self-injective-dimension classification](../homological-implications/notes/2026-09-10-145234-regular-ext-of-the-right-kasch-thickening.md)

Dependencies: none in this catalog.

### 53. Exact grade and the finite homological core under the Auslander condition

Status: proved/agent

Statement: For basic finite-dimensional A over any field satisfying the full
Auslander condition, let T=D(eA) be the occurring left injective sum,
d=pd T and f the finite-id projective support. For finite M,
grade M is the minimum grade of its composition factors. Full regular-
orthogonal modules are exactly mod(A/AeA); the bounded derived dual kernel
consists of complexes with cohomology there. This kernel description needs
only finite pd of all occurring regular injective types, without basicness;
then finite grades are at most pd T.
One has thick(T)=thick(Af), whose ordinary modules have both pd and id
finite. The module fT is tilting over fAf with endomorphism algebra
(eAe)^op; |e|=|f|. For R=cone(Af tensor^L_(fAf) fA->A),
H^{>0}R=0, H^0R=A/AfA and RHom_right-A(R,A)=0; its left dual vanishes
iff e=f, otherwise first occurs at g=min{grade S_i:i outside f}<=d,
with cohomology Ext_left-A^g(A/AfA,A).
For Gamma=eAe and N=eA, restriction is fully faithful on per(A), and
Ext_Gamma^q(DGamma,N)=Ext_A^q(T,A) as Gamma-A bimodules for q>=0.
N is a cogenerator iff d=0; if d>0, N direct_sum DGamma has exact
highest positive self-Ext degree d.

Evidence:
- [Exact grade, bounded kernel and remaining quotient Tor](../homological-implications/notes/2026-09-10-152237-exact-grade-and-the-missing-simple-derived-kernel.md)
- [Common thick category, actual quotient and both full duals](../homological-implications/notes/2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md)
- [Natural corner Ext and loss of injectivity under canonical tilting](../homological-implications/notes/2026-09-10-152237-the-injective-corner-retains-the-positive-ext-degree.md)

Dependencies: 23, homological-implications:55.

### 54. Canonical corner symmetry and exact homological descent

Status: proved/agent

Statement: Let A be a nonzero basic finite-dimensional algebra over any
field satisfying the full Auslander condition. Let T=D(eA) be its basic
finite-pd left injective sum, d=pd_A T, f the finite-id left projective
support, Gamma=eAe, and N=eA. Then id_A(Af)=d. Each corner eAe and fAf
has both self-injective dimensions d when e=f, and both infinite
otherwise. In the matched case the corners satisfy the full Auslander
condition. Equality e=f is also equivalent to invariance of thick(T)
under the ambient derived Nakayama functor in either direction.

For every finite A-module M and finite-pd A-module Y, naturally
Ext_Gamma^q(eM,eY)=Ext_A^q(M,Y) for all q>=0, and
id_Gamma(eY)=id_A Y, including infinity. Ordinary induction
Ae tensor_Gamma - has no higher Tor on finite-pd Gamma-modules.
It and restriction give inverse exact equivalences between those
modules and thick_A(Ae) intersect A-mod, preserving both projective
and injective dimensions. When e=f the latter category is exactly
the A-modules with both dimensions finite.

For every nonzero finite Gamma-module X, the first nonzero
Ext_Gamma^q(X,N) occurs at the minimum A-grade of its corresponding
simple composition-factor labels, at most d. This uses target N.
If A's regular resolution does not terminate and e=f, N has a
nonprojective self-orthogonal Gorenstein-projective summand over the
smaller Auslander--Gorenstein corner. No projectivity of that summand,
support equality, or termination is concluded.

Conversely, every basic self-orthogonal Gorenstein-projective generator
N over a basic d-Auslander--Gorenstein algebra Gamma gives
A=End_Gamma(N)^op satisfying the full Auslander condition, with exactly
matching canonical supports, corner Gamma, and finite parameter d.
If N is nonprojective, both self-injective dimensions of A are infinite.
Thus matched-support AGC is universally equivalent, over the same
field, to projectivity of self-orthogonal Gorenstein-projective modules
over Auslander--Gorenstein algebras. No such nonprojective module is
constructed.

Evidence:
- [Canonical corners, exact induction and the remaining module obstruction](../homological-implications/notes/2026-09-10-154626-canonical-corner-symmetry-and-exact-homological-descent.md)
- [Converse endomorphism construction and exact matched-support correspondence](../homological-implications/notes/2026-09-10-160628-self-orthogonal-generators-reconstruct-the-matched-auslander-stratum.md)

Dependencies: 23, 53.

### 55. Primitive cosyzygies and their canonical top-Ext quotients

Status: proved/agent

Statement: Let A be nonzero basic finite-dimensional over any field and
satisfy pd_A I^q(A)<=q for 0<=q<N, where N>=1. Use left modules and
primitive representatives e_i. Put t_i=id_A(Ae_i), allowing infinity,
f_<n=sum_{t_i<n}e_i, and let C_n(P) be the actual n-th minimal
injective cosyzygy of P. For every 1<=n<=N, C_n(Ae_i)=0 iff t_i<n;
otherwise it is indecomposable, has pd n, and its actual n-th syzygy
is Ae_i. Distinct surviving labels give nonisomorphic modules.

The module C_n=C_n(A) is basic. Its minimal projective resolution has
P_n=A(1-f_<n) and id_A P_j<=j for 0<=j<n. The Yoneda connecting map
from the truncated regular injective resolution induces
Ext_A^n(C_n,A)=A/Af_<n A as A-bimodules, with the target right action
and the left action from comparison maps of the regular resolution.

Under the full Auslander condition, let f be the finite-id projective
support and d=id_A(Af)=pd_A T as in claim 54. For every n>d,
Omega_A^n C_n=A(1-f) and Ext_A^n(C_n,A)=A/AfA; all earlier minimal
projective terms lie in add(Af). More generally, put
R=cone(Af tensor^L_(fAf) fA -> A), with its multiplication map.
For d<p<=n there is a canonical A-bimodule isomorphism
Ext_A^p(C_n,A)=H^(p-n)(R), with the same comparison-map source action.
These formulas do not bound earlier terms or force R to vanish.

Evidence:
- [Finite-stage support, essentiality and canonical bimodule action](../homological-implications/notes/2026-09-10-160814-canonical-cosyzygies-and-the-top-regular-ext-quotient.md)
- [All high-degree Ext groups and the actual derived quotient](../homological-implications/notes/2026-09-10-162601-canonical-cosyzygies-recover-the-derived-quotient.md)

Dependencies: 54.

### 56. Resolution support and the common mixed-Tor obstruction

Status: proved/agent

Statement: For the two-fold transfer F in `homological-implications:27` over any field, the injective
envelope of FX is supported in add(T_2(Gamma)e) iff X is torsionless;
under Ext_Gamma^{>0}(X,Gamma)=0, the whole minimal injective resolution
has this support iff X is Gorenstein-projective. Nonprojective FX is
not stably its Nakayama transform.
Under that regular-Ext hypothesis, X*=Hom_Gamma(X,Gamma) and
Y=T(Gamma) tensor_Gamma X satisfy, naturally for n>=0,
Ext^n(Y,Y)=Ext_Gamma^n(X,X) direct_sum D Tor_n^Gamma(X*,X).
Symmetric induction preserves nonprojectivity; cyclic pushdown and the
cyclic crossed-product construction give this same module. For full ARC
input X the positive Yoneda ideal of Y is square-zero.
For Frobenius Lambda and finite self-orthogonal U=Lambda direct_sum M,
put A=End_Lambda(U)^op and nu=D Hom_Lambda(-,Lambda). Then
Ext_(Aop)^n(DA,A)=Ext_Lambda^n(U,nu^-1 U) and
Ext_A^n(DA,A)=Ext_Lambda^n(nu U,U). For Lambda=T_2(Gamma), M=FX and
full ARC input, both positive families equal D Tor_n^Gamma(X*,X).
Universally over each fixed field, TC1 implies TC2 for symmetric algebras.
For arbitrary finite X,Z and n>=1,
Tor_n^Gamma(X*,Z)=Hom_st(X,Omega^(n+1)Z), with the natural evaluation
sequence 0->Hom_st(X,Omega Z)->X* tensor Z->Hom(X,Z)->Hom_st(X,Z)->0.
For nonprojective full ARC input, M[a] direct_sum nu M[b] is presilting
iff all positive Tor_n(X*,X) vanish and either a=b, or |a-b|=1 and the
evaluation kernel is zero; larger differences never work.
In claim 54's matched case, N=eA, N*=Ae and R=cone(Ae tensor_Gamma^L eA->A)
satisfy Tor_n(N*,N)=H^(-n-1)R as bimodules. Every surviving group is
regular-orthogonal and has infinite pd on both A sides.

Evidence:
- [Actual injective envelopes and complete-resolution support](../homological-implications/notes/2026-09-10-165729-complete-resolution-support-and-gorenstein-projectivity.md)
- [Cyclic symmetric completion and the mixed Tor formula](../homological-implications/notes/2026-09-10-170058-cyclic-symmetric-completion-retains-the-mixed-tor.md)
- [Both endomorphism regular-Ext families and the orbit sum](../homological-implications/notes/2026-09-10-170058-the-endomorphism-core-retains-the-mixed-nakayama-defect.md)
- [Negative Tate degrees and the actual canonical quotient](../homological-implications/notes/2026-09-10-170058-mixed-tor-and-the-negative-canonical-quotient.md)
- [Arbitrary-module Tor identity and exact shifted-orbit obstruction](../homological-implications/notes/2026-09-12-232235-induced-self-orthogonality-and-the-two-orbit-obstruction.md)
- [Group-graded Yoneda products and the square-zero ideal of the symmetric induced module](../homological-implications/notes/2026-09-13-082944-finite-covers-cohomology-operators-and-square-zero-yoneda.md), sections 2 and 6.

Dependencies: homological-implications:27, 54.

### 57. Symmetric pretilting transport preserves noncompletion

Status: proved/agent

Statement: Let A be finite-dimensional over any field, C a perfect
pretilting complex of finite right A-modules, E=End(C), and
P=C tensor_A^L T(A). Then P is pretilting, End(P)=T(E), |P|=|C|,
and P generates per(T(A)) iff C generates per(A). Here pretilting
means Hom(C,C[i])=0 for every nonzero integer i.

Over the complex numbers there is a connected symmetric algebra B and
a basic pretilting complex P with as many indecomposable summands as B has simple types,
with symmetric End(P), and with no tilting-complex completion.
In particular Nakayama stability and these two symmetry hypotheses
do not imply completion. No three-term bound or End(P)=B is asserted
for this example.

For the actual C=DA with pd(DA_A)=n<infinity, the induced P is a
minimal (n+1)-term pretilting complex with End(P)=T(A) and full summand
count. It is tilting iff id(A_A)<infinity. More generally, for connected
symmetric B and nonzero perfect pretilting P with symmetric E=End(P),
P generates per(B) iff P is perfect as a left E-complex under the
derived endomorphism action. This additional perfection is not proved
for the actual DA construction.

Evidence:
- [Symmetric transport, noncompletion and the actual dual-regular complex](../homological-implications/notes/2026-09-10-165729-symmetric-pretilting-completion-and-the-actual-dual-regular-complex.md)

Dependencies: homological-implications:67.

### 58. One-point self-orthogonality retains the regular-dual cost

Status: proved/agent

Statement: Let Gamma be finite-dimensional over any field, X a nonzero
finite left module, F a unital subalgebra of End_Gamma(X)^op, and
B=[Gamma X;0 F]. For S=(0,F), End_B(S)=F^op,
Ext_B^{>0}(S,S)=0 and pd_B S=1+pd_Gamma X, including infinity.
As vector spaces,
Hom_B(S,B)=0,
Ext_B^1(S,B)=Hom_Gamma(X,Gamma) direct_sum (End_Gamma(X)/F^op),
and Ext_B^(n+1)(S,B)=Ext_Gamma^n(X,Gamma) direct_sum
Ext_Gamma^n(X,X) for n>=1. The quotient is by the evaluation
subspace. If RHom_Gamma(X,Gamma)=0, the largest corner F removes
only degree one; every positive self-Ext survives in regular Ext.

For this full regular-orthogonal X, ordinary symmetric induction to
R=T(Gamma) is inflated X. For every inflated Z and n>=0,
Ext_R^n(X,Z)=Ext_Gamma^n(X,Z) and Hom_st-R(X,Z)=Hom_Gamma(X,Z).
For m>=1, Tate Ext_R^(-m)(X,X)=D Ext_Gamma^(m-1)(X,X).
With X in internal degree zero, its induced minimal projective
resolution is generated in degree zero; its actual first injective
envelope is generated in degree -1. The uniformly coinduced Gamma
injective resolution is exact with augmentation X precisely when
RHom_Gamma(DGamma,X)=0, including Hom. This additional vanishing
and self-orthogonality of X are not asserted.

Evidence:
- [One-point resolutions and the entire regular dual](../homological-implications/notes/2026-09-10-173025-one-point-self-orthogonality-and-the-regular-dual.md)
- [Symmetric inflation and the actual first injective envelope](../homological-implications/notes/2026-09-10-173025-symmetric-inflation-and-the-first-injective-envelope.md)

Dependencies: homological-implications:27, 20, 56.

### 59. Finite-group lifts and tensor permutations of full self-orthogonal modules

Status: proved/agent

Statement: Let A be finite-dimensional symmetric over k and M an
indecomposable nonprojective finite left module with Ext_A^{>0}(M,M)=0.
Put E=End_st-A(M) and assume E/rad E=k. Let a finite group G act on A
and give M an actual compatible linearization, defining an A⋊G-module.
Then A⋊G is Frobenius and M remains indecomposable and nonprojective.
It is fully self-orthogonal over A⋊G exactly when |G| is invertible
in k. In that case End_st-(A⋊G)(M)=E^G, so it is a stable brick
exactly when (rad E)^G=0. An invariant symmetrizing functional on A
makes A⋊G symmetric. A nonmodular action trivial on A acts on M
by scalars and preserves E.

If rad E is nonzero, for every r>=1 and G<=S_r the literal permutation
lift M tensor_k^r over (A tensor_k^r)⋊G has a nonzero nilpotent stable
endomorphism, including after character twists. The host is symmetric.
For nonmodular G the module retains all positive self-Ext vanishings;
for modular G some positive self-Ext is nonzero. These constructions
therefore do not extract a stable brick from such an input. Existence
of another compatible action with (rad E)^G=0 is not asserted.

Evidence:
- [Full group-cohomology calculation and the surviving stable tensor radical](../homological-implications/notes/2026-09-10-183117-finite-group-lifts-and-the-stable-endomorphism-radical.md)

Dependencies: boundedness-counterexample:59.

### 60. Finite-pd brick reductions and their repair obstructions

Status: proved/agent

Statement: Over every field, B=A tensor_k k[epsilon]/epsilon² has findim B=findim A
and no nonzero ordinary brick of finite pd. Hence same-algebra extraction
of unbounded finite-pd ordinary bricks from unbounded finite pd has full
universal FDC strength. For each A, positive left findim is equivalent
to a projective-free stable brick of pd one, and to A not being right Kasch.
Stable bricks attain pd n over radical-square-zero lines tensored with
dual numbers, for every n>=1.
For finite-pd M of pd d>=1, stably nilpotent alpha and a projective
epimorphism p:P->M, ker(alpha,p) retains pd d; the induced lift of alpha
factors through P. For finite commutative local R, the minimal number
of single-endomorphism repairs making (R->0) a stable brick over
k(0->1) tensor R is the minimal generator number of rad R.
Simultaneous repairs can instead increase the stable radical: for
R=k[x_1,...,x_e]/(x_1,...,x_e)², e>=2, the repaired stable endomorphism
ring is k direct_sum k^(e³-e) with square-zero radical. General repair
termination and higher-pd same-algebra extraction remain unproved.

Evidence:
- [Tensor elimination and the ordinary/stable distinction](../homological-implications/notes/2026-09-10-191201-finite-projective-dimension-and-the-ordinary-brick-obstruction.md)
- [Exact iteration and the simultaneous-repair obstruction](../homological-implications/notes/2026-09-10-193751-iterated-repairs-and-the-number-of-radical-generators.md)

Dependencies: 21.

### 61. Stable bricks from projective quotients and triangular algebras

Status: proved/agent

Statement: For finite left modules over any finite-dimensional algebra,
let P be indecomposable projective and 0!=U⊂rad P. If U is an ordinary brick or is a direct summand
of rad P, then P/U is a projective-free stable brick. If pd U=t is
finite, pd(P/U)=t+1. In the ordinary-brick case restriction of lifts
embeds End_st(P/U) unitally into End(U).

For every radical-square-zero finite-dimensional algebra, each positive
finite projective dimension is attained by a stable brick.

Let R,H be nonzero finite-dimensional algebras with findim_left R=0
and gl.dim H=g<infinity, and let W be any finite H–R bimodule.
For Lambda=[[R,0],[W,H]], findim_left Lambda=g if W=0 and equals
max(g,pd_H W+1) otherwise. Whenever this value is positive it is
attained by a projective-free stable brick. In particular the
hypothesis on R allows every finite-dimensional local algebra.
No bimodule projectivity or split-field hypothesis is required.

Evidence:
- [Projective quotients and exact triangular attainment](../homological-implications/notes/2026-09-10-193751-stable-brick-quotients-and-triangular-finitistic-dimension.md)

Dependencies: 60.

### 62. Fixed faithful-brick and semibrick reductions of finitistic dimension

Status: proved/agent

Statement: For every nonzero finite-dimensional A over a field k there are fixed
algebras Lambda_2,Lambda_3 with center k, dimensions 2 dim A+4 and
2 dim A+5, and left findim max(1,findim A). Every nonzero finite left
A-module M gives an ordinary Lambda_2-brick of pd max(1,pd_A M),
preserving self-Ext in degrees >=2. The same pd is attained by a
faithful ordinary brick of grade one.
Every nonempty finite or countable sequence M_i gives a semibrick of
faithful grade-one Lambda_3-bricks N_i with End(N_i)=k and these same pd
values. For finite-pd inputs, Filt{N_i} is length wide with those simples,
all objects of finite ambient pd, and pd supremum sup_i max(1,pd M_i).
Every nonzero object is faithful of grade one; Ext^1 between any two
nonzero objects is nonzero and agrees intrinsically and ambiently.
The framing has Omega N=i(Omega M) up to a projective summand and
Omega^q N=i(Omega^q M), q>=2, where i(U)=(0,U); resolving closure
recovers i(res_A{M_i}) at this corner.
Universally over each k, FDC is equivalent to bounded finite pd on
ordinary bricks, on projective-free stable bricks, or on every semibrick
of faithful grade-one ordinary bricks over algebras with center k.

Evidence:
- [Fixed framing, regular grade, Ext and minimal syzygies](../homological-implications/notes/2026-09-10-202227-fixed-kronecker-framing-and-finite-projective-dimension.md)
- [Faithful semibricks, wide categories and resolving recovery](../homological-implications/notes/2026-09-10-202227-faithful-semibricks-wide-categories-and-resolving-recovery.md)

Dependencies: none in this catalog.

### 63. Triangular gluing preserves all-degree derived-delooping finiteness

Status: proved/agent

Statement: For finite right modules over a finite-dimensional algebra R,
put G_q(R)=sup_X q-ddell_R(X), for q>=1. If R is right Kasch
(every simple right R-module embeds in R_R) of Loewy length ell,
then G_q(R)<=ell^q-1 for every q>=1. For
Lambda=[[R,M],[0,S]], with the R-S bimodule M projective as a left
R-module, one has
G_q(Lambda)<=max(G_q(R),G_q(S))+G_(q+1)(S)+2 whenever the right side
is finite. In particular, finiteness of every G_q for both corners
implies finiteness of every G_q for Lambda.

If instead R is right Kasch and G_q(S)<=b_q<infinity for every q>=1,
then every finite R-S bimodule M satisfies
G_q(Lambda)<=b_q+ell(a_q+1), where ell=LL(R), a_1=b_2+2 and
a_(q+1)=ell(a_q+1)+b_(q+2)+1. No flatness assumption on M is required.
Consequently every finite upper triangular block algebra with right-Kasch
diagonal algebras has all positive G_q finite, with arbitrary connecting
bimodules and off-diagonal multiplication.

The forty-dimensional characteristic-five tensor algebra C of claim 50
satisfies G_q(C)<=25*4^q+2 after every extension of the coefficient field.
Thus every finite right C-module has ddell at most 102. This does not
determine its exact low derived-delooping levels or resolve universal DDLC.

Evidence:
- [Flat-gluing proof and exact host identification](../homological-implications/notes/2026-09-10-205257-flat-triangular-gluing-and-derived-delooping.md)
- [Nonflat right-Kasch gluing proof](../homological-implications/notes/2026-09-10-214031-nonflat-triangular-gluing-from-a-right-kasch-corner.md)
- [Independent full audits](../homological-implications/notes/2026-09-10-214031-endomorphism-quotient-and-delooping-proof-audits.md)

Dependencies: 50 (concrete host only).

### 64. Finite endomorphism and endpoint-quotient repairs of the squaring family

Status: proved/agent

Statement: Let k be any field and let A have basis 1,a,b,c,w0,w1, with
only nonzero radical products ac=ba=w0, bc=ca=w1. Let M_t have basis
e,f,g and actions ae=tf, be=f+tg, ce=g, Jf=Jg=0. For every finite
Sigma subset k, and either G=A direct_sum sum_(s in Sigma) M_s or
G=A direct_sum DA direct_sum sum_(s in Sigma) M_s, put E=End_A(G)
with ordinary composition. Then Hom_A(G,M_t), a right E-module by
precomposition, has finite projective dimension if and only if t belongs
to Sigma; that dimension is zero. In characteristic different from two,
Hom_A(G,V_h) has infinite projective dimension for every sufficiently
large h, for the scalar-family modules V_h of `homological-implications:73`.

Put I=span(a-b+c,w0,w1). For every nonzero quotient C=A/K,
C tensor_A M_1 is projective over C exactly when I is contained in K.
For every such C and every primitive 2^h-th root t in k, with h>=1,
Tor_i^A(C,M_t) is the left regular C-module for every i>h.
Each such C has little finitistic dimension zero on both sides.

Evidence:
- [Finite endomorphism enlargements, with and without DA](../homological-implications/notes/2026-09-10-214031-finite-endomorphism-enlargements-retain-infinite-projective-dimension.md)
- [All endpoint quotients and the exact Tor tail](../homological-implications/notes/2026-09-10-214031-endpoint-quotients-retain-infinite-tor.md)
- [Independent full audits](../homological-implications/notes/2026-09-10-214031-endomorphism-quotient-and-delooping-proof-audits.md)
- [Bounded GF(17) relative-kernel verification](../../results/homological-implications/squaring-relative-kernels-gf17.md)

Dependencies: homological-implications:73 (notation only).

### 65. Squaring endomorphism hosts have finite derived delooping

Status: proved/agent

Statement: Let A and M_u be as in claim 64, over any field and for any
u in k, and put E=End_A(A direct_sum M_u), with ordinary composition.
Then E has dimension sixteen and Loewy length five, and every finite
right E-module X satisfies q-ddell_E(X)<=14 for every q>=1.
The two simple right E-modules satisfy q-ddell<=1 and q-ddell<=2,
respectively, for every q>=1.

For E'=End_A(A direct_sum DA), one has dim E'=24, Loewy length five,
and ddell E'<=3. Every finite right E'-module X satisfies
q-ddell_E'(X)<=19*(5^q-1)/4 for every q>=1, in particular ddell X<=19.
No optimality or general DDLC assertion is made.

Evidence:
- [All-parameter proof with a uniform bound in every degree](../homological-implications/notes/2026-09-10-222052-uniform-derived-delooping-for-every-squaring-endomorphism-host.md)
- [Independent verification and root audit](../homological-implications/notes/2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md)
- [Generator-cogenerator proof and all-degree induction](../homological-implications/notes/2026-09-10-225237-derived-delooping-for-the-generator-cogenerator-host.md)
- [Independent full audit of the generator-cogenerator proof](../homological-implications/notes/2026-09-10-225237-generator-cogenerator-independent-proof-audit.md)

Dependencies: 63, 64.

### 66. One-sided diagonal splitting characterizes selfinjectivity

Status: proved/agent

Statement: For a nonzero finite-dimensional algebra A over any field,
A is selfinjective if and only if there is a bimodule map A->P to a
finite projective A^e-module admitting a left A-linear retraction,
if and only if there is one admitting a right A-linear retraction.
The retraction need not be bimodule-linear. Equivalently, the diagonal
is Gorenstein-projective in the inherited exact category of bimodules
projective on both ordinary sides exactly when A is selfinjective.

If A is not selfinjective and 0->Z_i->P_i->Z_(i+1)->0, i>=0,
is an infinite coresolution by finite projective A^e-modules with Z_0=A,
then pd_A Z_i=pd_(A^op) Z_i=i for every i>=1.

Evidence:
- [Centralizing tensors, trace ideals, and the two coresolution sides](../homological-implications/notes/2026-09-10-222052-one-sided-diagonal-splitting-characterizes-selfinjectivity.md)
- [Independent full audit](../homological-implications/notes/2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md)

Dependencies: none in this catalog.

### 67. First self-extension after deleting the last annihilator layer

Status: proved/agent

Statement: Let T be a finite self-orthogonal tau-tilting right module
over a finite-dimensional k-algebra A, put I=Ann_A(T)!=0 and B=A/I,
and let L=I^r!=0 with I^(r+1)=0. Set C=A/L and
g=inf{j>=0:Ext_B^j(L,T)!=0}. Then T is tau-tilting over C and g>=1
when finite. For finite g, let H=Ext_B^g(L,T), with right B-action
induced by left multiplication on L. Then Ext_C^i(T,T)=0 for
1<=i<=g+1, Ext_C^(g+2)(T,T)=Hom_B(T,H), and Ext_B^1(T,H) embeds
in Ext_C^(g+3)(T,T). The first positive self-Ext is exactly in degree
g+2 when that Hom group is nonzero, and in degree g+3 otherwise.

T remains self-orthogonal over C exactly when g=infinity. The right
Strong Nakayama condition for B forces g finite, so under that condition
last-layer deletion cannot preserve self-orthogonality. No general
nilpotent-to-square-zero counterexample reduction is asserted.

Evidence:
- [Full proof with the coinduction action and lowest hyper-Ext edges](../homological-implications/notes/2026-09-10-224927-the-last-annihilator-layer-controls-quotient-self-extensions.md)

Dependencies: self-orthogonal-tau-tilting:1,6.

### 68. Compact detection of HRS aisles and infinite-dimensional bricks

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field and (T,F)
a torsion pair in the category of arbitrary left A-modules. Its HRS aisle
U={X in D(A-Mod): H^{>0}(X)=0, H^0(X) in T} is detected, by degree-zero
Hom, by a set of ambient compact objects in U if and only if T is the
smallest module torsion class containing its finite-dimensional objects.

If G is an infinite-dimensional A-module with division endomorphism ring,
take F={Y:Hom_A(G,Y)=0} and T={X:Hom_A(X,F)=0}. The right orthogonal
U^perp is coproduct-closed, but G is a nonzero object of U with
Hom_D(C,G)=0 for every ambient compact C in U. Such G exists over the
Kronecker algebra over every field.

Evidence:
- [Criterion, explicit construction, independent audits and telescope source-scope correction](../homological-implications/notes/2026-09-10-231305-compact-detection-of-hrs-aisles-and-the-telescope-scope.md)

Dependencies: none in this catalog.

### 69. Lowest negative cohomology of a connective Calabi--Yau algebra

Status: proved/agent

Statement: Let Gamma be a smooth connective dg algebra over a field with
inverse dualizing bimodule Gamma[-n], n>=0. Finite-dimensional total
negative cohomology forces all negative cohomology to vanish. If
inf Gamma=-a<0 is finite, H^(-a)(Gamma) has no nonzero finite-dimensional
H^0(Gamma)-submodule on either side.

In particular, let A be d-representation infinite over a perfect field,
d>=1, and T d-silting. For F=nu^(-1)[d], the internally graded algebra
Gamma=direct_sum_(r>=0) RHom_A(T,F^r T) is connective and has bounded
cohomology. If inf Gamma=-a<0, every nonzero homogeneous element of
H^(-a)(Gamma) has nonzero successive products by internal-degree-one,
cohomological-degree-zero elements on either side, for every number
of factors. Thus its lowest negative orbit Hom group remains nonzero
in every subsequent internal degree. The factors may vary.

Evidence:
- [Full proof, source scope and independent audits](../homological-implications/notes/2026-09-10-235938-higher-hereditary-silting-persistence-and-shift-rigidity.md)

Dependencies: none in this catalog.

### 70. Shifted projective d-silting generators have constant shifts

Status: proved/agent

Statement: Let A be a basic connected d-representation-infinite algebra
over an algebraically closed field, with d>=1 and indecomposable right
projectives P_i. If direct_sum_i P_i[s_i] is d-silting, then all integers
s_i are equal. Equivalently, every such object is A[s] for one integer s.

Evidence:
- [Strong-connectivity proof and independent audits](../homological-implications/notes/2026-09-10-235938-higher-hereditary-silting-persistence-and-shift-rigidity.md)

Dependencies: none in this catalog.

### 71. Proper relative resolutions over short-local one-point extensions

Status: proved/agent

Statement: Let k be any field, S a finite-dimensional split local
k-algebra with (rad S)^3=0, C any finite left S-module, and
B=[[S,C],[0,k]]. Every finite right B-module N satisfying
Ext_B^{>0}(DB,N)=0 and having a finite proper
add(B direct_sum DB)-resolution is injective. If S is not
selfinjective, an ordinary finite exact relative resolution already
forces injectivity.

The ordinary assertion fails in general: over the complex numbers there is a
seven-dimensional such B with radical cube zero and a two-dimensional
noninjective semi-Gorenstein-injective module whose ordinary relative
resolution dimension is at most two and whose proper relative
resolution dimension is infinite.

Evidence:
- [Full one-point-extension proof, general sufficient condition and independent audits](../homological-implications/notes/2026-09-11-005703-proper-relative-resolutions-over-short-local-one-point-extensions.md)
- [Seven-dimensional ordinary-resolution example and integral obstruction](../homological-implications/notes/2026-09-11-005703-ordinary-relative-resolutions-do-not-suffice.md)

Dependencies: none in this catalog.

### 72. Exact delooping for finite quantum-exterior endomorphism families

Status: proved/agent

Statement: Let k be a field, q in k* have infinite order, and
S=k<x,y>/(x^2,y^2,xy+qyx). Choose nonzero t_1,...,t_r in distinct
q^Z-orbits, r>=1, and let C(t_i) be the LEFT S-modules with basis e,f
and xe=t_i f, ye=f, xf=yf=0. For G=S direct_sum_i C(t_i) and
E=End_S(G), using ordinary composition,
findim_L(E)=BigFindim_L(E)=ddell_R(E)=dell_R(E)=2.
For every h>=1, the simple right E-module at S has h-delooping level
at most one and each simple at C(t_i) has h-delooping level at most two;
the maximum is exactly two. For r>=2 the Gabriel quiver of E has no
loops. For every r>=1, E satisfies the Extension Conjecture, and
E/EeE is isomorphic to k^r for the idempotent e corresponding to S.

Evidence:
- [One-orbit proof and independent audits](../homological-implications/notes/2026-09-11-012953-exact-delooping-of-a-quantum-exterior-endomorphism-algebra.md)
- [Arbitrary finite orbit families and nonclassical target tests](../homological-implications/notes/2026-09-11-095041-quantum-orbit-endomorphisms-and-nonclassical-conjectures.md)

Dependencies: homological-implications:41, 75.

### 73. Derived delooping for Ringel--Zhang endomorphism algebras

Status: proved/agent

Statement: Over every field k, let q be nonzero and different from one,
let t be arbitrary, and put

    A=k<x,y,z>/(x^2,y^2,z^2,yz,xy+qyx,zx-xz,zy-xz).

Let M_t be the LEFT A-module with basis e,f,g, actions xe=tf, ye=f,
ze=g, and the radical killing f,g. For E=End_A(A direct_sum M_t), with
ordinary composition, every finite RIGHT E-module has h-ddell at most
15 for every h>=1. If t differs from q, the bound is 14 and the two
simple bounds are respectively one and two. At t=q, E is derived
equivalent to End_A(A direct_sum M_(q^2)) through a tilting module of
projective dimension one.

Evidence:
- [Full proof and exact transport sources](../homological-implications/notes/2026-09-11-020208-derived-delooping-for-ringel-zhang-endomorphism-algebras.md)

Dependencies: 63.

### 74. Diagonal Gorenstein-projectivity and derived transport

Status: proved/agent

Statement: Let A and B be derived-equivalent finite-dimensional k-algebras.
If A is Gorenstein-projective over A^e and RHom_A(DA,A) is isomorphic to
A as a bimodule complex, then B is Gorenstein-projective over B^e and
RHom_B(DB,B) is isomorphic to B. In particular every algebra derived
equivalent to a gendo-symmetric algebra of infinite dominant dimension
is diagonal Gorenstein-projective.

For any diagonal-Gorenstein-projective A, using LEFT modules, let
0->A->I->Z->0 begin its minimal injective resolution, T=I direct_sum Z,
and B=End_A(T)^op. Then T is a classical tilting module of projective
dimension at most one, and B is diagonal Gorenstein-projective exactly
when the Nakayama functor permutes the projective-injective A-modules.
If that condition fails, Gpd_(B^e)(B)=1.

Evidence:
- [Complete proof and source scope](../homological-implications/notes/2026-09-11-020208-diagonal-gorenstein-projectivity-under-derived-equivalence.md)
- [Independent full audit](../homological-implications/notes/2026-09-11-020208-diagonal-gorenstein-projectivity-independent-audit.md)

Dependencies: homological-implications:12.

### 75. Arbitrarily large Grothendieck ranks over a fixed selfinjective algebra

Status: proved/agent

Statement: For k with q in k* of infinite order, put
S=k<x,y>/(x²,y²,xy+qyx). For every r>=1, the inverse image T_r in
Db(S-mod) of the thick stable closure of r distinct nonzero regular
q^Z-orbits is proper, contains per(S), and has K0=Z^(r+1).
Its quotient by per(S) has no nonzero presilting object. Over C one
fixed four-dimensional local self-injective algebra realizes all r.
The inclusion has K0 kernel of rank r and neither adjoint; standard
truncations do not preserve T_r. It has a classical but no strong
generator, whereas Db(S-mod) has Rouquier dimension at most two.
Thus T_r is not Db(B-mod) for any finite-dimensional B.
Every nonprojective N in T_r intersect S-mod has Ext_S^1(N,N)!=0 and
domdim End_S(S direct_sum N)=2. This refutes the Iyama--Yang rank bound;
the general refutation already follows from prior Xi--Zhang examples.

Evidence:
- [Complete characteristic-zero and selfinjective construction](../homological-implications/notes/2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md)
- [Independent full proof audits](../homological-implications/notes/2026-09-11-085419-grothendieck-rank-independent-audits.md)
- [Prior-literature implication and target exclusion](../homological-implications/notes/2026-09-11-085419-iyama-yang-rank-bound-already-follows-from-xi-zhang.md)
- [Literature comparison and embedding consequences](../homological-implications/notes/2026-09-11-092657-rank-subcategory-literature-and-pathologies.md)
- [Further-conjecture transfer obstructions](../homological-implications/notes/2026-09-11-093952-quantum-rank-example-transfer-obstructions.md)
- [Nonclassical target tests and the exact stable telescope source](../homological-implications/notes/2026-09-11-095041-quantum-orbit-endomorphisms-and-nonclassical-conjectures.md)

Dependencies: none in this catalog.

### 76. An infinite proper relative coresolution over the quantum source extension

Status: proved/agent

Statement: Over Q, let B and L be the algebra and right simple from `homological-implications:78`
with q=2,t=1. Let A=[[B,0],[L,Q]], regard L as an inflated right A-module,
and put X=Ω_A²L. Then dim A=12, Ext_A^n(X,A)=0 for every n>0,
X is not Gorenstein-projective, and X has infinite proper
add(A⊕DA)-coresolution dimension. Here proper means that the coresolution
remains exact after applying Hom_A(−,A⊕DA). In particular DX satisfies
the semi-Gorenstein-injective relative-resolution conjecture over A^op;
this is a statement about this module, not all modules over A^op.

Evidence:
- [Finite prefix and symbolic infinite-tail proof](../homological-implications/notes/2026-09-11-115044-quantum-source-extension-and-infinite-relative-coresolutions.md)
- [QPA certificate and reproduction record](../../results/homological-implications/quantum-source-extension.md)

Dependencies: homological-implications:78.

### 77. Higher representation infiniteness under d-silting mutations

Status: proved/agent

Statement: Let k be algebraically closed, d≥1, and A a basic
finite-dimensional d-representation-infinite k-algebra. Every d-silting
object in the component of A under irreducible left and right silting
mutations staying d-silting is tilting and has d-representation-infinite
endomorphism algebra. For an irreducible left mutation T of A that is
d-silting, T and all ν_A^(-m)T[dm], m≥0, are A-modules.

More generally, write A=P⊕Q, put B=A/Ae_QA, F=ν_A^−1[d],
G=F^−1, L=H^0G, and let T be the simultaneous left mutation at P.
If T is d-silting, it is tilting with d-representation-infinite
endomorphism algebra whenever at least one of these conditions holds:

- The torsionfree classes
  W_n={X∈mod B | H^−d(F^rX)=0 for 0≤r≤n}
  are eventually stationary; this holds if B is τ-tilting finite.
- A finite additive category containing DB is preserved by L.
  Here finite means generated by finitely many finite B-modules.
- The ordinary higher preprojective algebra Π_(d+1)(A) is semiprime.

The first two conditions also make T and every F^mT modules.
The semiprime condition gives no such module assertion.

Over every field, every nonzero finite-dimensional d-representation-infinite
algebra A with d≥1 is τ-tilting infinite: with B=A in the displayed
definition, its torsionfree classes satisfy W_n⊋W_(n+1) for every n≥0.

Evidence:
- [Proof, exact source scope and independent audit](../homological-implications/notes/2026-09-11-161956-higher-hereditary-d-silting-mutation-components.md)
- [Simultaneous mutation criteria and the strict torsionfree chain](../homological-implications/notes/2026-09-11-170132-simultaneous-mutation-and-torsionfree-chains.md)

Dependencies: none in this catalog.

### 78. Equivariant cluster-summand counts and cyclic-action obstructions

Status: proved/agent

Statement: Let k be algebraically closed, d>=2, and G a finite group of
invertible order acting strictly on a Hom-finite idempotent-complete
k-linear triangulated category C, with triangulated equivariant category
and exact induction/forgetting. For a G-invariant d-cluster-tilting
brick T with scalar cocycle alpha, its induction is d-cluster-tilting
and has as many summand types as k_(alpha^-1)G has simples.
If the action factors through a cyclic group, alpha is a coboundary.
If a linearized cluster-tilting brick generates K0(C)=Z/N, N>=2,
the gcd of the twisted group algebra's simple dimensions is coprime to N.
For `homological-implications:80`'s graded Hopf algebra E and an odd-order grading- and
trace-preserving action, S(E#kG) has a smooth connective 8-CY realization
with H^0=k^r, r=#Irr(G). Every induced cluster-tilting brick has r
summands; the two canonical families have this count. Finite odd-order
strict automorphism images of the explicit cobar model fixing the linear
degree -7 generator class are cyclic. The C3 example has dimension 24
and singular K0=Z/2 direct_sum Z/2 direct_sum Z/8.

Evidence:
- [Proof, source scope and fixed-pool allocation](../homological-implications/notes/2026-09-11-174154-equivariant-cluster-summand-counts.md)
- [Independent audit and repaired K0 justification](../homological-implications/notes/2026-09-11-174154-equivariant-cluster-summand-independent-audit.md)

Dependencies: homological-implications:80.

### 79. Graded cluster-tilting bricks have unit Hilbert classes and linearize

Status: proved/agent

Statement: Let k be a field and A a finite-dimensional nonnegative graded
Frobenius algebra with A_0=k, A_1=0 and homogeneous socle A_L=k, L>=2,
viewed as a dg algebra with zero differential. Put S(A)=pvd A/per A.

If a projective-free graded module M has image a d-cluster-tilting
object with End_S(A)(M)=k, d>=2, its Hilbert polynomial h_M(t) is a
unit in Z[t,t^-1]/(h_A(t)), and gcd_j dim_k M^j=1. Any finite group
of grading-preserving k-algebra automorphisms fixing M up to isomorphism
in S(A) fixes it up to actual graded isomorphism. If its order is
invertible in k, M admits a genuine graded linearization.

If additionally k is algebraically closed, L>=3, DA=A[L] as dg
bimodules, and a finite nonmodular graded action G preserves the
symmetrizing trace, then S(A#kG) has a smooth connective L-CY
cluster realization with H^0=k^r, r=#Irr_k(G). Every cluster-tilting
induction M tensor_A (A#kG) from an arbitrary (L-1)-cluster-tilting
brick of S(A) has exactly r distinct indecomposable summands.

Evidence:
- [Proof and exact construction scope](../homological-implications/notes/2026-09-11-181003-graded-cluster-bricks-and-linearization.md)
- [Independent audits and repaired integration review](../homological-implications/notes/2026-09-11-181003-graded-cluster-linearization-independent-audit.md)
- [Rigid-object grading removes the representative assumption](../homological-implications/notes/2026-09-11-191132-rigid-perfect-gradability-and-positive-singularities.md)

Dependencies: 78, 81.

### 80. Cluster-tilting tensor units determine summand counts

Status: proved/agent

Statement: Let C be a nonzero k-linear Hom-finite Krull–Schmidt rigid
symmetric monoidal triangulated category, with exact k-bilinear tensor
compatible with suspension and d-cluster-tilting unit 1, d>=2. Write
R=End_C(1), and let r be its number of local factors. Every basic
d-cluster-tilting object has r indecomposable summands. If R is local,
every nonzero d-rigid object is isotypic and d-cluster-tilting. If the
residue fields of R are algebraically closed, the basic cluster-tilting
objects are precisely the tensor-invertible objects and have endomorphism
algebra R. Here d-rigidity and cluster orthogonality use degrees 1,...,d-1.

In particular, over every field, pvd E/per E has one summand in every
basic (L-1)-cluster-tilting object when E is a finite-dimensional
nonnegative graded cocommutative dg Hopf algebra with zero differential,
E_0=k, E_1=0 and DE=E[L] as dg bimodules, L>=3. Hopf cocommutativity
uses the dg Koszul signs; no graded-module representative is required.

For every strictly graded-commutative smooth connective (d+1)-CY dg
algebra Pi with finite-dimensional H^0 Pi, every basic d-cluster-tilting
object in per Pi/pvd Pi has as many summands as H^0 Pi has local factors.
Over algebraically closed k its basic cluster-tilting objects are its
tensor-invertible objects. Nonzero differentials are allowed.

Evidence:
- [Proof and fixed-conjecture scope](../homological-implications/notes/2026-09-11-184003-cluster-tilting-tensor-units-and-summand-counts.md)
- [Independent categorical, local-base and dg-application audits](../homological-implications/notes/2026-09-11-184003-cluster-tilting-tensor-unit-independent-audits.md)

Dependencies: none in this catalog.

### 81. Rigid perfect objects admit compatible weight gradings

Status: proved/agent

Statement: Let k be any field and A a unital dg k-algebra with an
additional direct-sum Z weight grading preserved by differential and
multiplication. If every H^i(A) is finite-dimensional and M belongs
to per A with Hom_D(A)(M,M[1])=0, then M is the image, after forgetting
weights, of a weight-graded perfect A-module. Perfectness with weights
means membership in the idempotent-complete triangulated category
generated by cohomological and weight shifts of A. No cohomological
boundedness, scalar endomorphism or algebraic closure is required.

Let E be finite-dimensional nonnegative graded with zero differential
and E_1=0. Assume either E is Frobenius with E_0=k and one-dimensional
homogeneous socle in degree L>=2, or E_0=k^r and DE=E[L] as dg
bimodules, L>=2. Write S(E)=pvd E/per E and F=Omega(1) on finite
graded stable modules, where N(s)^i=N^(i+s). The canonical orbit
functor identifies Hom_S(E)(X,Y) with the finite-support direct sum
of Hom_grstab E(X,F^nY), n in Z, compatibly with composition and
suspension. Every X in S(E) with Hom_S(E)(X,X[1])=0 has a finite
graded zero-differential E-module representative in S(E). For any
prescribed additional Z^s grading of E compatible with its cohomological
grading and multiplication, with E_0 in extra weight zero, that
representative can also carry the prescribed extra grading.

Evidence:
- [Proof and singularity consequences](../homological-implications/notes/2026-09-11-191132-rigid-perfect-gradability-and-positive-singularities.md)
- [Independent proof audit and semisimple-base extension](../homological-implications/notes/2026-09-11-191132-rigid-perfect-gradability-independent-audit.md)
- [Prescribed finite-rank multigradings](../homological-implications/notes/2026-09-11-193335-quantum-exterior-cluster-counts-and-classification.md)
- [Independent finite-cover multigrading audit](../homological-implications/notes/2026-09-11-193335-rigid-object-multigrading-independent-audit.md)
- [Original connected positive orbit calculation](../homological-implications/notes/2026-09-11-181003-graded-cluster-bricks-and-linearization.md)

Dependencies: none in this catalog.

### 82. Braided Hopf covers determine cluster counts

Status: proved/agent

Statement: Let E be finite-dimensional nonnegative graded with zero
differential, E_0=k, E_1=0 and DE=E[L] as dg bimodules, L>=3.
Suppose an extra Z^s grading makes E a Hopf algebra with bijective
antipode in colored complexes braided by a bicharacter and the
cohomological signs, with E_0 in extra degree zero. Put d=L-1 and
C=pvd E/per E. Every nonzero d-rigid object is isotypic and has
separable endomorphism algebra; every basic d-cluster-tilting object
has one summand. The braiding need not be symmetric and E need
not be cocommutative. Rigidity uses Hom_C(X,X[i])=0 for 1<=i<d.

In particular, let k be any field, r>=2, a_i>=2, q_i positive even,
and c_ij in k^times with c_ji=c_ij^-1 and
product_(j!=i)c_ij^(a_j-1)=1 for every i. The conclusion holds for
E=k<x_1,...,x_r>/(x_i^(a_i), x_i x_j-c_ij x_j x_i), |x_i|=q_i,
differential zero and L=sum_i(a_i-1)q_i, without a root-of-unity
hypothesis on k. Its C is the cluster category of a smooth connective
L-CY dg algebra with H^0=k.

When all a_i=2 and k is algebraically closed of characteristic zero,
every nonzero d-rigid object is a finite sum of one shift k[j]; the
basic d-cluster-tilting objects are precisely these shifts. No
root-of-unity restriction on the c_ij is imposed.

Evidence:
- [Braided cover criterion and all-field arbitrary-exponent proof](../homological-implications/notes/2026-09-11-195202-braided-hopf-covers-and-quantum-complete-intersections.md)
- [Independent integrated audit, including scalar descent](../homological-implications/notes/2026-09-11-195202-braided-hopf-cover-independent-audit.md)
- [Exponent-two characteristic-zero classification](../homological-implications/notes/2026-09-11-193335-quantum-exterior-cluster-counts-and-classification.md)
- [Independent classification audit](../homological-implications/notes/2026-09-11-193335-quantum-exterior-cluster-independent-audit.md)

Dependencies: 80, 81.

### 83. Bicharacter twists preserve ARC; rigid quantum complete intersection modules are projective

Status: proved/agent

Statement: Let k be any field, B a finite-dimensional Z^r-graded
k-algebra, and c:Z^r x Z^r -> k^times a bicharacter. Give B^c the
product b_s*b_t=c(s,t)b_s b_t. Then ARC(B) holds if and only if
ARC(B^c) holds, where ARC tests all finite ordinary left modules.

For every r>=1, integers a_i>=2, parameters q_ij in k^times for i<j,
and the quantum complete intersection
A=k<x_1,...,x_r>/(x_i^(a_i), x_i x_j-q_ij x_j x_i for i<j), every
finite left A-module M with Ext_A^1(M,M)=0 is projective. In particular
A satisfies Tachikawa II and ARC. Separately, if M admits the fine
Z^r grading deg(x_i)=e_i, Ext_A^(2d)(M,M)=0 for any one d>=1
forces projectivity without a rigidity assumption. No characteristic,
algebraic-closure, or root-of-unity assumption is imposed. This does
not assert GARC for arbitrary ungraded modules or resolve the
universal class in `homological-implications:27`.

Evidence:
- [First-degree criterion from the classification of rigid modules over toral truncated extensions](../homological-implications/notes/2026-09-13-080318-rigid-modules-over-toral-truncated-extensions.md)
- [All-field grading proof, ordinary Ext comparison, and complete-intersection self-test](../homological-implications/notes/2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md)
- [Paper attribution, 1 October 2026](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#arc): Xia proves the two-degree test; this does not source the stronger Ext¹-only or twist-invariance assertions; no proof audit in this update.

Dependencies: 88 (first-degree criterion only).

### 84. A common-denominator criterion for rigid self-Ext detection

Status: proved/agent

Statement: Let A be a commutative local Frobenius k-algebra of finite
dimension, with residue field k. Write P_X(t)=sum_i beta_i(X)t^i
for the Poincare series of a finite A-module X. Suppose uv P_X is
a polynomial for every X, where u,v lie in Q[t], u=1 or u is
irreducible, v divides 1-t^h for some h>=1, gcd(u,v)=1, and
u(0)v(0)!=0. Then Ext_A^1(M,M)=0 together with Ext_A^i(M,M)=0
for all sufficiently large i forces M to be projective. In
particular A satisfies Tachikawa II and ARC. The same self-Ext
test holds for bicharacter twists when A is Z^r-graded.

Over any finite-dimensional self-injective algebra over any field,
a rigid module with bounded minimal syzygy dimensions and eventual
self-Ext vanishing is projective.

Evidence:
- [Denominator proof, bounded rigid syzygies, and the already-known exact-zero-divisor family](../homological-implications/notes/2026-09-13-050726-one-noncyclotomic-factor-and-rigid-self-ext-detection.md)

Dependencies: 83 (twist corollary only).

### 85. Tachikawa II for all short commutative Gorenstein algebras

Status: proved/agent

Statement: Over any field k, let A be a finite-dimensional commutative
local Gorenstein k-algebra with residue field k and radical m
satisfying m^4=0. Every finite ordinary A-module M with
Ext_A^i(M,M)=0 for all i>0 is projective. No grading of A or M,
embedding-dimension or module-dimension bound, exact zero divisor,
Koszulity, or rationality assumption is imposed. In particular A
satisfies Tachikawa II and ARC.

ARC also holds for every bicharacter twist when A carries a
finite-rank free-abelian grading. If that grading
coarsens to a positive Frobenius grading, the twist satisfies
Tachikawa II as well.

Evidence:
- [Codimension-two incidence proof, complete-local deformation, and exact literature inputs](../homological-implications/notes/2026-09-13-052312-codimension-two-specialization-for-cubic-frobenius-algebras.md)
- [Unbalanced normal form, all-module generic denominator, and specialization to every short target](../homological-implications/notes/2026-09-13-061034-tachikawa-for-all-short-commutative-gorenstein-algebras.md)

Dependencies: 86; 83 (twist corollary only).

### 86. Codimension-one detection and deformation descent for symmetric orders

Status: proved/agent

Statement: Let R be a commutative regular local ring of dimension
d>=2 and Lambda a finite free central R-algebra with
Hom_R(Lambda,R) isomorphic to Lambda as a bimodule. A finite
R-free Lambda-module L is projective if L_p is projective at all
primes p of R of height at most one and Ext_Lambda^i(L,L)=0
for 1<=i<=d-1. In particular ARC(Lambda_p) at those primes
implies ARC(Lambda), testing all finitely generated modules.

If R=k[[t_1,...,t_d]] over any field and every fibre
Lambda tensor_R kappa(p) at ht(p)<=1 satisfies Tachikawa II,
then A=Lambda/(t_1,...,t_d)Lambda satisfies Tachikawa II.
Without the fibre hypothesis, any nonprojective self-orthogonal
finite A-module would give a nonprojective self-orthogonal module
of the same dimension over some such fibre's residue field.

For an R-Frobenius order whose R-dual is a twisted regular
bimodule, write nu for its Nakayama functor. The first projectivity
criterion holds with Ext_Lambda^i(L,nu L)=0 in place of self-Ext
vanishing. In particular stable isomorphism nu L=L permits the
self-Ext hypothesis in this case as well.

Evidence:
- [Minimal-support duality, module lifting, and the noncommutative parameter obstruction](../homological-implications/notes/2026-09-13-054705-symmetric-order-descent-and-the-nakayama-twisted-boundary.md)

Dependencies: none in this catalog.

### 87. Graded Tachikawa counterexamples violate finite-global-dimension boundedness

Status: proved/agent

Statement: Let A be a basic finite-dimensional self-injective algebra over any
field, graded in [0,L], L>=1, with gldim A_0 finite and r=|A|.
An indecomposable nonprojective graded self-orthogonal module of width w
gives a basic self-orthogonal module with r(W+1)+1 summands over the
graded-window algebra B_W with r(W+1) simple types, W=w+rL.
The algebra B_W has finite global dimension. If A_0 is semisimple,
gldim B_W<=W and input self-Ext vanishing only through W suffices.
Thus boundedness for self-orthogonal modules over all finite-global-
dimension algebras implies ordinary TC2 for every A in this graded class.
No counterexample or universal conjecture resolution is asserted.

Evidence:
- [Window Ext comparison, projective-injective count, and the exact boundedness gap](../homological-implications/notes/2026-09-13-064903-finite-window-transfer-to-pretilting-boundedness.md)

Dependencies: 83 (ordinary-module implication only).

### 88. Rigid modules and ARC under toral truncated extensions

Status: proved/agent

Statement: Let k be any field, R a finite-dimensional Z^r-graded
k-algebra, λ∈(k×)^r, and φ(a)=λ^v a for a∈R_v. For n≥2 set
B=R[t;φ]/(t^n), with ta=φ(a)t, and use finite ordinary left modules.
Induction I(X)=B tensor_R X gives a bijection on isomorphism classes
of rigid R-modules and rigid B-modules, with inverse M↦M/tM.
Here rigid means Ext¹(M,M)=0. The bijection preserves and reflects
indecomposability and projectivity. For every finite X,
pd_B I(X)=pd_R X, including infinity. For rigid X and every i≥0,
as vector spaces,

    Ext_B^i(I(X),I(X)) ≅ Ext_R^i(X,X)^(⊕n),
    Ext_B^i(I(X),B) ≅ Ext_R^i(X,R)^(⊕n).

Consequently ARC(R) iff ARC(B), over the same field. If R is
Frobenius, then B is Frobenius and TC2(R) iff TC2(B).
No module grading or equivariant linearization is assumed.

Evidence:
- [Explicit finite induced resolution, end-term splitting and all-field rigidity classification](../homological-implications/notes/2026-09-13-080318-rigid-modules-over-toral-truncated-extensions.md)

Dependencies: none in this catalog.

### 89. Finite-cover self-Ext detection for twists of complete intersections

Status: proved/agent, with source-matched cohomology-operator ingredients

Statement: Let k be any field, G a finite abelian group, F=Z^r, and
C=k[x_1,...,x_s]/(f_1,...,f_s) finite-dimensional, where the f_j form
a regular sequence of positive ordinary-degree homogeneous polynomials.
Give the variables compatible F and G degrees and assume every f_j is
homogeneous for both, with G degree delta_j. For a bicharacter c on F,
set A=C^c and define its G-cover B by e_h B e_g=A_(h-g), with inherited
multiplication. Let d>0 satisfy d delta_j=0 for every j. Then every
finite ordinary left B-module M with

    Ext_B^1(M,M)=Ext_B^(2d)(M,M)=0

is projective. More strongly, every nonprojective rigid M has a
nonnilpotent element in Ext_B^(2d)(M,M). If M admits an F grading as
a B-module, or if c=1, rigidity is unnecessary for both assertions.
The algebra B is self-injective and satisfies ordinary ARC and
Tachikawa II. No assumption on char k,
|G|, algebraic closure, or the orders of c's values is imposed.

In particular, for any quantum complete intersection with exponents
a_i>=2 and arbitrary nonzero parameters, assign generator degrees g_i
in G and put D=lcm_i ord_G(a_i g_i), with ord_G(0)=1. Every
nonprojective rigid module over its G-cover has a nonnilpotent
self-extension of degree 2D, hence nonzero self-Ext in every degree
2mD for m>=1. This is not a universal TC2 resolution.

Evidence:
- [Returning cohomology operators, cover comparison and all-field twist transport](../homological-implications/notes/2026-09-13-082944-finite-covers-cohomology-operators-and-square-zero-yoneda.md)

Dependencies: 83.

### 90. Rigid square-zero-extension modules split above indecomposable quotients

Status: proved/agent

Statement: For a finite-dimensional split square-zero extension B=R direct_sum I
over any field, let Z be finite rigid on the left and X=Z/IZ indecomposable
over R. Then 0->IZ->Z->X->0 splits over R, and Z admits a compatible
grading in two consecutive degrees for B_0=R,B_1=I. If the natural
I tensor_R X->IZ is an isomorphism, Z is induced from X.
Equivalently, every nonzero R-extension class with indecomposable quotient
and fixed surjective ideal action gives a nonrigid B-module.
No flatness or self-injectivity is required.

Evidence:
- [All-field graded splitting and the fixed-quotient induced-module obstruction](../homological-implications/notes/2026-09-13-085434-square-zero-yoneda-boundary-and-rigid-extension-splitting.md), sections 4-5.

Dependencies: 83.

### 91. Formal deformations of induced modules retain higher mixed Ext

Status: proved/agent

Statement: Over any field k, let B=R direct_sum I be a finite-dimensional
split square-zero extension and let X be a finite left R-module with
Tor_n^R(I,X)=Ext_R^n(X,X)=0 for all n>0. Put W=I tensor_R X and
E_n=Ext_R^n(X,W). For xi in E_1, let Z_xi be the R-extension of X
by W with class xi, with ideal action i z=j(i tensor p(z)). Then
Ext_B^n(Z_xi,Z_eta)=E_n for n>=2, and Ext_B^1(Z_xi,Z_eta) is the
cokernel of End_R(X)->E_1, f |-> f^*eta-(I tensor f)_*xi.
All positive Yoneda compositions between these modules are zero.
Their minimal B-projective terms are the inductions of the minimal
R-projective terms of X; in particular pd_B Z_xi=pd_R X.

The family Z_xi is formally versal at Y=Z_0=B tensor_R X, with tangent
space E_1: every finite-free deformation over a commutative Artinian or
complete Noetherian local k-algebra C with residue field k is, up to
a change of basis inducing the identity on the residue, a member with
xi in E_1 tensor_k m_C. For n>=2 its relative self-Ext over B tensor C
is E_n tensor_k C. Parameters need not be unique. If X is indecomposable
and E_1 is nonzero, no finite-free deformation of Y over k[[t]] has
rigid generic fibre. These statements keep the algebra B fixed.

Evidence:
- [Deformed resolutions, formal normal form and the no-rigid-generic-fibre theorem](../homological-implications/notes/2026-09-13-090817-formal-deformations-retain-the-mixed-ext.md).

Dependencies: 90, 56.


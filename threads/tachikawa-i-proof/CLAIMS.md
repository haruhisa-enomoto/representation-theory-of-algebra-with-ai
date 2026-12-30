# Durable claims: Tachikawa I proof campaign

### 1. Diagonal approximation and the injective-cogenerator Tor kernel

Status: proved/agent

Statement: Let A be finite-dimensional over any field, B=A tensor_k A^op,
and f:A->P a left add(B)-approximation with P B-projective. Put
J=ker f, C=coker f, and K=ker(DA->(DA)**), with regular left-module
duality in the last expression. Then f tensor_A DA is a left
add(A)-approximation into a projective left module and has kernel K.
There is a natural exact sequence
0->Tor_2^A(C,DA)->J tensor_A DA->K->Tor_1^A(C,DA)->0.
Writing tau_L,tau_R for the two traces of DA in A, one has
J={a:a tau_L=0} and K=D(A/tau_R). If f is monic, then both one-sided
projective dimensions of C are at most one and Tor_1^A(C,DA)=K;
this Tor group vanishes exactly when A is self-injective. If additionally
Ext_A^{>0}(DA,A)=0, then Ext_B^{>0}(C,B)=0. A hypothetical non-self-injective
A satisfying these hypotheses would give C of projective dimension
exactly one on both sides.

Evidence:

- [Proof, action conventions and tensor-injectivity test](notes/2026-09-13-191531-diagonal-approximations-and-the-canonical-tor-kernel.md)

Dependencies: classical-conjecture-campaign:28 for the ordinary trace-kernel identity.

### 2. Canonical rigid cosyzygies and their exact mixed Ext boundary

Status: proved/agent

Statement: Let A be finite-dimensional over any field and satisfy
Ext_A^{>0}(DA,A)=0. Let C_n be the n-th minimal injective cosyzygy of
the left regular module, C_0=A, and Q=A/tr_A(DA). For n>=1,
Ext_A^n(C_n,A)=Q as right A-modules and Ext_A^p(C_n,A)=0 for p>n.
For n>=1, DA direct_sum C_n is self-orthogonal, and C_n has no nonzero
injective summand. For m>=1,n>=0,p>0,
Ext_A^p(C_m,C_n)=0 when p>m-n; when m>n,
Ext_A^(m-n)(C_m,C_n) is isomorphic to Q as a k-vector space.
The canonical resolution segments correspond to 1+tr_A(DA), and
their Yoneda splices remain nonzero if A is not self-injective.
In that case the C_n are pairwise nonisomorphic and both
dim_k C_n and dim_k Omega_A^n(DA) tend to infinity.

Evidence:

- [Direct proof, rigid-orbit argument and limits of the construction](notes/2026-09-13-194053-the-canonical-rigid-cosyzygy-sequence.md)

Dependencies: none; the note proves the trace and Ext identities directly.

### 3. Dual syzygy prefixes and the delayed evaluation defect

Status: proved/agent

Statement: Let A be finite-dimensional over any field, W=DA, and
Ext_A^{>0}(W,A)=0. Put K=ker(W->W**), X_m=(Omega_A^(m+1) W)*
for m>=1, using regular duality. Each X_m is reflexive and has no
nonzero projective summand. Put E=W* and B=coker(W->W**).
Then Ext_(Aop)^i(X_m,A) is zero for 1<=i<m, is K for i=m,
is B for i=m+1, and is Ext_(Aop)^(i-m-1)(E,A) for i>=m+2,
as left A-modules. If A is not self-injective and pd_(Aop) E=d
is finite, then m<=pd_(Aop) X_m<=m+1+d for every m>=1;
when E=0 the upper bound is read with d=0. Thus the full hypothesis
implies self-injectivity if both fin.dim(Aop) and the left injective
dimension of W tensor_A W are finite. Put
V_r=stable Hom_A(W,Omega_A^r W) for r>=0. For m,n>=1 and 1<=i<m,
Ext_(Aop)^i(X_m,X_n) is V_(m-n-i) if i<=m-n and zero otherwise,
as k-vector spaces. The canonical dual-resolution splice from X_n
to X_m, m>n, induces the identity on K under the successive
dimension-shifting identifications of Ext_(Aop)^j(X_j,A). Moreover
Ext_(Aop)^m(X_m,X_m)=Hom_A(Omega_A^(m+1) W,K) as k-vector spaces.
This self-Ext group vanishes exactly when P_(m+1)* is an injective
right module, where P_(m+1) is the corresponding minimal projective
term of W.
For F_m=[P_0*->...->P_m*] in degrees -m,...,0 from the minimal
resolution of W, its degree-m self-Hom in K^b(proj A^op) has
k-dimension dim_k Omega_A^(m+1) W. If beta_i denotes the k-dimension
of the top of the i-th minimal projective term, then
beta_j^R(X_m)=beta_(m-j)^L(W) for 0<=j<m. If A is not self-injective,
then for every p>0 there is r>p such that
beta_(m-r)^R(X_m)>beta_(m-r+p)^R(X_m) for every m>=r.
If some a>=0,p>0 satisfy beta_(j+p)^R(Y)>=beta_j^R(Y) for every
finite rigid right module Y and j>=a, then A is self-injective.
In particular the full vanishing hypothesis implies self-injectivity
whenever Omega_A^a(A/rad A) is a direct summand of
Omega_A^(a+p)(A/rad A) for some a>=0,p>0.

Evidence:

- [Proof, commutative-source comparison and uniformity countertest](notes/2026-09-13-201200-reversed-betti-prefixes-and-the-delayed-evaluation-defect.md)
- [Exact boundary self-Ext and the perfect-truncation obstruction](notes/2026-09-13-203216-the-boundary-self-extension-and-the-perfect-truncation.md)
- [Projective-injective term criterion and the dual-closure audit](notes/2026-09-13-205744-projective-injective-terms-and-the-dual-closure-gap.md)
- [Mixed Ext, canonical unit classes and their action on the kernel](notes/2026-09-13-211504-mixed-extensions-and-persistent-transition-classes.md)
- [Complete dual-Ext tail, the Nakayama unit and the finite-id square obstruction](notes/2026-09-13-222653-the-nakayama-unit-and-the-finite-id-square-obstruction.md)

Dependencies: 2 for unbounded canonical syzygies;
classical-conjecture-campaign:25 for the transpose evaluation sequence;
classical-conjecture-campaign:28 for the trace, stable quotient and syzygy full faithfulness.

### 4. Derived trace duality and finite-pd reduction

Status: proved/agent

Statement: Let A be finite-dimensional over any field. Put W=DA,
E=Hom_A(W,A), I=tr_(Aop)(W,A), J=tr_A(W,A), Q=A/I,
K=DQ and U=W/K=DI. Assume Ext_A^{>0}(W,A)=0. For every r>=0,
Ext_A^r(K,A)=Ext_(Aop)^(r+1)(W,I) as k-vector spaces.
In the derived category of right modules,
RHom_A(U,A)=E direct_sum RHom_A(K,A)[-1]. For a left
add(A)-approximation W->P with P finite projective and cokernel C,
RHom_A(C,A)=Hom_A(C,A) direct_sum RHom_A(K,A)[-2].
With canonical bimodule actions, RHom_A(U,J)=E direct_sum S[-1],
where S is the homotopy fiber of
RHom_A(K,A) direct_sum RHom_A(W,A/J)->RHom_A(K,A/J),
given by postcomposition minus restriction; H^r(S)=0 for r<0.
Assuming only Ext_A^1(W,A)=0, Ext_A^1(U,J) is the fiber product
Hom_A(K,A) times_(Hom_A(K,A/J)) Hom_A(W,A/J), and Hom_A(K,A/J)
modulo maps through add(A direct_sum W) injects into Ext_A^2(U,J)
by the double Yoneda boundary. Without any Ext hypothesis,
Tor_1^A(DJ,DI) surjects onto
(D(A/J) tensor_A DI) direct_sum (DJ tensor_A K).
For every local non-self-injective A this Tor is nonzero and
dim_k Ext_A^1(U,J)>=2 dim_k(A/rad A).
Under full vanishing, for any finite right module Y of finite
projective dimension, Ext_(Aop)^{>0}(W,Y)=0, and Y is
generated by DA exactly when its projective cover is injective.
With E's canonical bimodule actions, one also has
Y tensor_A^L E=RHom_A(DY,A), concentrated in degree zero.
If pd(I_A)<infinity, equivalently pd(Q_A)<infinity, then I=AeA,
where e sums the primitive idempotents whose right projectives
are injective. Moreover Ext_(Aop)^i(DA,Q)=Ext_A^i(K,A)=0 for all
i>=0, and id_A K<infinity. Then Q tensor_A^L E=0, every term
of a minimal left projective resolution of E belongs to add(Ae),
and J=AfA for f indexing the injective left projectives.
Writing C=eAe and B=fAf, one has E=Ae tensor_C^L eE;
every term of its minimal right resolution belongs to add(fA).
For E!=0, pd_A E=pd_C(eE)=pd_B(fA) and
pd_(Aop) E=pd_(Cop)(Ae), allowing infinity. Moreover
E tensor_A^L W=Ae tensor_C^L eA and
W tensor_A^L E=Af tensor_B^L fA, compatibly with evaluation
and corner multiplication. If I is additionally stratifying,
then I_A is projective-injective and Q_A,E_A are projective;
unless A is self-injective, the modules X_m of Claim 3 have
pd_(Aop) X_m=m for all m>=1, so fin.dim(Aop)=infinity.
Independently of the Ext hypothesis,
if A is left Kasch, then pd(Q_A)<infinity exactly when A is
self-injective.

Evidence:

- [Cover lifting, trace idempotence, the orthogonal kernel and the Kasch boundary](notes/2026-09-13-213915-finite-projective-dimension-of-the-canonical-trace.md)
- [Derived splittings and the exact trace-orthogonality criterion](notes/2026-09-13-221037-derived-splitting-of-the-evaluation-defect.md)
- [Finite-pd tensor evaluation, supported resolution and both idempotent traces](notes/2026-09-13-224623-both-traces-and-the-supported-dual-resolution.md)
- [Both supported resolutions, corner products and the remaining bidual defect](notes/2026-09-13-230805-the-two-corners-and-the-remaining-derived-defect.md)
- [Two-sided trace tensor, the derived summand and first-Tor contributions](notes/2026-09-14-012244-the-two-sided-trace-tensor-and-its-first-tor.md)
- [The explicit positive summand, first-Ext fiber product and double boundary](notes/2026-09-14-014106-the-trace-comparison-square-and-its-double-boundary.md)

Dependencies: 3 for the finite-pd modules in the stratifying branch;
classical-conjecture-campaign:28 for the canonical trace-kernel
identity; classical-conjecture-campaign:52 for the Kasch/finitistic-zero fact.

### 5. Tensor-square annihilators and stationary ordinary powers

Status: proved/agent

Statement: For any finite-dimensional algebra A over any field, put
W=DA, N=W tensor_A W, and let tau_L,tau_R be the two traces of W
in A. Then ann(_A N)={a:tau_L a=0} and ann(N_A)={a:a tau_R=0}.
If A has no nonzero projective-injective modules and radical nilpotency
index ell, both one-sided Loewy lengths of N are at most ell-1.
For B=k<x,y>/(x^2,y^2,yx), W=DB and N=W tensor_B W, all ordinary
tensor powers W^(tensor_B n) for n>=2 are isomorphic to N as ungraded
bimodules, and N tensor_B N is isomorphic to N. The one-sided Loewy
lengths are three for W and two for N. Nevertheless
dim_k Tor_i^B(W,N)=8i-4 for every i>=1, and dim_k Ext_B^1(W,B)=3.
For every n>=2, let A_n be the oriented n-cycle algebra with all
length-(n+1) paths and the length-n cycle at vertex 1 zero, and put
W_n=DA_n, e=e_2+...+e_n, I=A_n e A_n. Then dim_k A_n=n^2+n-1,
A_n is not self-injective, and both canonical traces equal I=I^2.
As bimodules, E_n=Hom_(A_n)(W_n,A_n) is A_n and
W_n tensor_(A_n) W_n is W_n. Nevertheless I E_n!=E_n and
E_n/I E_n=A_n/I=k. Positive Ext_(A_n)^i(W_n,A_n) and
Tor_i^(A_n)(W_n,W_n) have dimension one exactly for
i=2n-3,2n-2 and vanish in all other positive degrees.
A_n is a projective-injective socle quotient of the symmetric
algebra kQ_n/(all length-(n+1) paths).

Evidence:

- [Annihilator identities, bimodule isomorphisms and all-degree obstruction](notes/2026-09-13-215630-the-tensor-square-loses-faithfulness-but-need-not-keep-shrinking.md)
- [Equal idempotent traces, a regular dual, and arbitrarily late canonical Ext](notes/2026-09-14-023239-idempotent-traces-and-arbitrarily-late-canonical-ext.md)

Dependencies: classical-conjecture-campaign:28 for the trace-kernel identity
and the trace radical criterion; classical-conjecture-campaign:30 for the
existing four-dimensional fixture and its dual actions;
classical-conjecture-campaign:8 for the symmetric cyclic source family.

### 6. Trace-quotient projectives and the first regular Ext

Status: proved/agent

Statement: Let A be finite-dimensional over any field, I the trace of
the right module DA in A, Q=A/I!=0, and K=DQ. For a minimal left
injective resolution I_A^bullet of A, Hom_A(K,I_A^bullet) is a minimal
complex of finite projective left Q-modules with cohomology
Ext_A^j(K,A). Its first nonzero term is in degree d=domdim(_A A),
or it is zero if d=infinity. Put g=inf{j>=0:Ext_A^j(K,A)!=0},
including Hom and with inf(empty)=infinity. If d<infinity, vanishing
for d<=j<d+n gives a finite left Q-module of projective dimension
exactly n. Consequently, if f=fin.dim(Q)<infinity and d<infinity,
then d<=g<=d+f; under finite f, g=infinity iff d=infinity.
If fin.dim(Q)=0, in particular if Q is right Kasch, then g=d.
Under Ext_A^{>0}(DA,A)=0 and finite fin.dim(Q), positive Ext
vanishing from the right DA to I is equivalent to domdim(_A A)=infinity.
Without any Ext or finitistic-dimension hypothesis,
grade_A Q=domdim(_A A), including infinity. Under full
Ext_A^{>0}(DA,A)=0, let 0->P->Y->Tr(DP)->0 be the almost-split
sequence starting at any indecomposable non-injective right
projective P, and put S=top Hom_(Aop)(P,A). Then
Ext_A^j(Tr Y,A)~=Ext_A^(j-1)(S,A) as right A-modules for j>=1.
Thus all these middle terms are n-torsion-free exactly when
domdim(_A A)>=n, where n-torsion-free means vanishing of
Ext_A^j(Tr Y,A) for 1<=j<=n.

Evidence:

- [Minimal quotient complex, finite-pd witnesses and trace-route scope](notes/2026-09-13-223359-the-trace-quotient-complex-and-the-first-regular-ext.md)
- [Exact grade of Q and the almost-split middle-term defects](notes/2026-09-14-033145-auslander-reiten-middle-terms-and-the-grade-of-the-trace-quotient.md)

Dependencies: 4 for the trace-orthogonality identity;
classical-conjecture-campaign:28 for the evaluation-kernel identification;
classical-conjecture-campaign:52 for the Kasch/finitistic-zero fact.

### 7. The canonical acyclic complex and its stable endomorphisms

Status: proved/agent

Statement: Let A be finite-dimensional over any field and satisfy
Ext_A^{>0}(DA,A)=0. Put W=DA, E=Hom_A(W,A), N=DE,
Q=A/tr_(Aop)(W,A), and K=ker(W->W**)=DQ. For the minimal
projective resolution P of W in degrees <=0 and a minimal
injective resolution I_N of N in degrees >=0, put
T=Cone(nu(P)->I_N)[-1], using the augmentation through N.
Then T is an acyclic complex of finite injectives and
End_K(Inj A)(T)=Q^op. For i>0, Hom_K(Inj A)(T,T[i])=0;
for r>=1, Hom_K(Inj A)(T,T[-r])=stable Hom_A(W,Omega_A^r W)
as k-vector spaces. Also H^0 Hom_A(W,T)=K. Each of the
conditions that T is contractible and that T is totally acyclic
is equivalent to self-injectivity of A.
Write H=K(Inj A), S=K_ac(Inj A), and j_lambda for the left
adjoint of inclusion S->H. Then C=j_lambda(W) is compact in S,
and Hom_S(X,T)=D Hom_S(C,X) naturally for every X in S.
For every compact U of S and every integer r,
Hom_S(U,T[r]) is finite-dimensional; in particular T is
endofinite. For every totally acyclic G and every integer r,
Hom_S(C,G[r])=Hom_S(G,T[r])=0. Each of the conditions that
T is compact in H and that nu(P) is compact in H is also
equivalent to self-injectivity of A.
If additionally E~=A as bimodules, then T~=C[-1], so T is
compact in S, and Hom_S(X,C[-1])~=D Hom_S(C,X) naturally for
every X in S. In this case End_S(C)~=Q^op,
Hom_S(C,C[-1])~=DQ as vector spaces, and
Hom_S(C,C[r])=0 for r notin {-1,0}.

Evidence:

- [Splice, stable-map comparison and the exactness obstruction](notes/2026-09-13-233031-the-canonical-acyclic-complex-and-its-stable-endomorphisms.md)
- [Brown duality, orthogonality and the compactness distinction](notes/2026-09-13-234929-the-brown-dual-and-the-compactness-gap.md)
- [The unit-case compact shift and its negative-shift duality](notes/2026-09-14-040621-the-unit-case-brown-dual-is-a-compact-shift.md)

Dependencies: 11 for the extra regular-bimodule unit case;
classical-conjecture-campaign:28 for the canonical trace kernel
and stable endomorphism quotient.

### 8. Complete injective resolutions and ambient compactness

Status: proved/agent

Statement: Let A be finite-dimensional over any field, put
S=K_ac(Inj A), U=K_tac(Inj A), and let G_M be the image of
an injective resolution of a finite left module M under the
left adjoint K(Inj A)->U. Each G_M is compact in U, and
G_(A/rad A) is a compact generator of U. Suppose additionally
Ext_A^{>0}(DA,A)=0 and put R=A/rad A. The following are
equivalent: A is self-injective; G_R is compact in S;
inclusion U->S preserves compact objects; Z^0(G_R) is stably
isomorphic modulo injectives to a finite Gorenstein-injective
module; there is a finite exact sequence 0->R->H->B->0 with
H Gorenstein-injective and Ext_A^{>0}(B,Y)=0 for every,
possibly infinite, Gorenstein-injective Y. Virtual
Gorensteinness of A implies these conditions under the stated
Ext hypothesis. If a simple M occurs in the
top of infinitely many terms of the minimal projective
resolution of DA, G_M is nonzero and not compact in S, and
Z^0(G_M) has no finite stable Gorenstein-injective representative.
Such an M exists whenever A under this Ext hypothesis is
not self-injective.

Evidence:

- [The complete resolution of the semisimple module](notes/2026-09-14-000405-the-complete-resolution-of-the-semisimple-module.md)
- [The finite special approximation gap](notes/2026-09-14-001303-the-finite-special-approximation-gap.md)

Dependencies: none; the note proves the Ext comparisons and identifies
the categorical literature inputs.

### 9. Finite-range corrections and the all-degree factorization gap

Status: proved/agent

Statement: Let A be finite-dimensional over any field, W=DA,
and Ext_A^{>0}(W,A)=0. Let P consist of all, possibly infinite,
left modules Y satisfying Ext_A^{>0}(W,Y)=0. Every finite M
admits a nested sequence of finite modules M=E_0->E_1->...
with monic maps, Ext_A^r(W,E_n)=0 for 1<=r<=n, and
Ext_A^r(W,M)->Ext_A^r(W,E_n) an isomorphism for r>n.
Its finite cokernels have filtrations by finite sums of
Omega^i W with 0<=i<n. The union H_M belongs to P, and
C_M=H_M/M satisfies Ext_A^{>0}(C_M,Y)=0 for every Y in P.
The map M->H_M factors through a finite member of P if and
only if Ext_A^r(W,M) eventually vanishes, equivalently if
and only if this construction stabilizes with H_M finite.
Let S consist of all right modules Z with
Ext_Aop^{>0}(Z,A)=0. The dual sequence
0->DC_M->DH_M->DM->0 is a special S-precover with
pure-injective middle term and Ext_Aop^{>0}(Z,DC_M)=0 for
every Z in S. Its map to DM factors through a finite member
of S if and only if the preceding equivalent conditions hold;
these factorizations use ordinary module maps.
For every finite right module N, an S-cover G_N->N exists;
its domain and kernel are pure-injective, and G_N is finite
if and only if Ext_Aop^r(N,A) eventually vanishes.
Under the stated hypothesis, A is self-injective if and only
if every member of P is a filtered colimit of finite members
of P. Otherwise H_(A/rad A) is a countably infinite-dimensional
member of P which is not such a colimit, and its constructed
embedding of A/rad A does not factor through any finite
member of P.

Evidence:

- [Descending corrections, the special approximation, and finite factorization](notes/2026-09-14-004052-descending-ext-corrections-and-the-finite-factorization-gap.md)
- [Dual special approximations and reflection of finite factorization](notes/2026-09-14-005445-dual-approximations-purity-and-the-cover-kernel.md)
- [Minimal covers and their exact finiteness criterion](notes/2026-09-14-010706-minimal-covers-and-the-eventual-regular-ext-class.md)

Dependencies: none.

### 10. Socle deletion preserves the mixed trace obstruction

Status: proved/agent

Statement: Let A be basic finite-dimensional over any field and P
an indecomposable projective-injective left module. Then S=soc P
is a two-sided ideal; put B=A/S. Set W=DA, I=tr_(Aop)(W,A),
J=tr_A(W,A), K=D(A/I), U=DI and Q_L=A/J.
Choose W=P direct_sum W_0 and A=P direct_sum A_0. Then
U=P direct_sum U_0 and J=P direct_sum J_0, with exact B-sequences
0->K->W_0->U_0->0 and 0->J_0->A_0->Q_L->0;
W_0 is B-injective and A_0 is B-projective. Inflation identifies
Hom(K,Q_L) modulo projective and injective factorizations over B
with the corresponding quotient over A. If Ext_A^1(W,A)=0,
the common quotient injects by double boundary into both
Ext_B^2(U_0,J_0) and Ext_A^2(U_0,J_0)=Ext_A^2(U,J), compatibly
with inflation. Moreover B=A_0 direct_sum (P/S) and
DB=W_0 direct_sum rad P as left A-modules.
Full canonical Ext vanishing is not preserved by this deletion:
for each q>=2 there is a commutative Frobenius C_q of dimension
q+2 whose socle quotient B_q has radical square zero and
radical dimension q, with dim_k Ext_(B_q)^1(DB_q,B_q)=q^3-2q
and dim_k Ext_(B_q)^n(DB_q,B_q)=q^(n-2)(q^2-1)^2 for n>=2.

Evidence:

- [Socle deletion, the factorization-ideal equality and the surviving extension classes](notes/2026-09-14-015921-socle-deletion-preserves-the-mixed-trace-obstruction.md)
- [All-field counterfamily to canonical vanishing transfer and its exact Ext profile](notes/2026-09-14-021038-socle-replacements-can-create-canonical-ext.md)

Dependencies: 4 for the trace double-boundary construction;
classical-conjecture-campaign:28 for the canonical evaluation kernel.

### 11. The regular-dual unit and the orthogonal quotient cone

Status: proved/agent

Statement: Let A be finite-dimensional over any field, W=DA,
and assume Ext_A^{>0}(W,A)=0 and E=Hom_A(W,A)~=A as bimodules,
where (a h b)(w)=h(w a)b. The two canonical traces coincide;
write I for their common value and Q=A/I. Every left Q-module X
has Ext_A^i(X,A)=0 for all i>=0, including Hom, and the analogous
assertion holds for every right Q-module. Both dominant dimensions
of A are infinite. For a chosen bimodule isomorphism A->E let
lambda:W->A correspond to 1 and Z=Cone(lambda). Then
ker lambda=DQ, coker lambda=Q, and in D(A^e),
RHom_A(Z,A)=RHom_A(W,Z)=0,
W tensor_A^L W~=W, W tensor_A^L Z=Z tensor_A^L W=0,
Z tensor_A^L Z~=Z, and RHom_A(Z,Z)~=Z~=DZ[1] as objects.
One has End_D(A)(Z)~=Q^op, Hom_D(A)(Z,Z[-1])~=DQ as vector
spaces, and all other shifted self-Hom groups except degree zero
vanish. The boundary Z->W[1] in W->A->Z->W[1] is the image of
id_Z under End_D(A)(Z)~=Hom_D(A)(Z,W[1]); this triangle splits
exactly when Q=0, equivalently when A is self-injective.

Evidence:

- [Quotient-amplitude proof, the nonsplit connecting class, and the known gendo-symmetric scope](notes/2026-09-14-024723-the-regular-dual-unit-and-the-orthogonal-quotient.md)

Dependencies: 4 for the unconditional two-sided trace identity;
classical-conjecture-campaign:28 for the canonical evaluation kernel.

### 12. Finite-pd regular duals and all canonical tensor powers

Status: proved/agent

Statement: Let A be finite-dimensional over any field, W=DA,
E=Hom_A(W,A) with (a h b)(w)=h(w a)b, and suppose
Ext_A^{>0}(W,A)=0 and pd_(Aop) E<=d<infinity, d>=0.
Set E_0=A, E_r=E^(tensor_A r), and W_m=W^(tensor_A m).
All these ordinary powers compute the corresponding derived
powers, and W_m~=D E_(m-1) as bimodules for m>=1.
Moreover pd_(Aop) E_r<=rd, id_A W_m<=(m-1)d, and
RHom_A(W_m,A)~=E_m, concentrated in degree zero.
For r,s>=1, all positive Tor between E_r and E_s, and
between W_r and W_s, vanishes. Define A_0=A and
A_(r+1)=End_(A_r)(A_r direct_sum D A_r)^op. Every A_r
satisfies Ext_(A_r)^{>0}(D A_r,A_r)=0 and
pd_(A_r op) Hom_(A_r)(D A_r,A_r)<=d; domdim A_r=infinity
for r>=1. More generally, put nu_A M=DA tensor_A M.
For a finite self-orthogonal generator-cogenerator M
with id_A(nu_A M)=t<infinity,
Gamma=End_A(M)^op has infinite dominant dimension,
Ext_Gamma^{>0}(D Gamma,Gamma)=0, and
pd_(Gammaop) Hom_Gamma(D Gamma,Gamma)=t.
Independently of the Ext hypothesis, if A is left Kasch then
pd_(Aop) Hom_A(DA,A)<infinity exactly when A is self-injective.
For every finite-dimensional A and finite generator-cogenerator M,
without Ext or homological-dimension assumptions, put Gamma=End_A(M)^op,
F=Hom_Gamma(D Gamma,Gamma), R=intersection_(u:M->A) ker(u),
and T=sum_(v:DA->M) im(v). Then
ann_l(F)={f^op:im(f) contained in R} and
ann_r(F)={f^op:f(T)=0}, for f in End_A(M).
Each annihilator is zero exactly when A is self-injective.
In the canonical tower, A_r is self-injective exactly when A
is; if A is not self-injective, all its regular duals for r>=1
are nonfaithful on both sides.

Evidence:

- [Pure-power induction, the endomorphism comparison, and the unconditional Kasch boundary](notes/2026-09-14-030448-finite-pd-dual-and-all-canonical-tensor-powers.md)
- [Minimal resolution of the new regular dual and persistence through the endomorphism tower](notes/2026-09-14-032106-finite-pd-duals-persist-through-the-endomorphism-tower.md)
- [Both annihilator ideals and the obstruction to reaching a regular dual](notes/2026-09-14-042602-the-endomorphism-tower-retains-both-dual-annihilators.md)

Dependencies: 4 for finite-pd tensor evaluation and the
Kasch/finitistic-zero argument; the Chen--Xi comparison has
its exact source locator in the note.

### 13. Derived transport of the canonical regular dual

Status: proved/agent

Statement: Let A and B be finite-dimensional over any field and
let X in D(A tensor_k Bop), Y in D(B tensor_k Aop) be inverse
two-sided tilting complexes. Put C_A=RHom_A(DA,A), and define
C_B similarly. Then C_B~=Y tensor_A^L C_A tensor_A^L X as
derived B-bimodules. Eventual vanishing of Ext_A^i(DA,A) is
therefore equivalent to eventual vanishing of Ext_B^i(DB,B).
If Ext_A^{>0}(DA,A)=0 and X has a finite projective left
A-model in degrees a through b, then Ext_B^i(DB,B)=0 for
i>b-a. For X represented by a classical tilting module T,
Ext_B^i(DB,B)~=Ext_A^i(T,Hom_A(DA,T)) for all i>=0.
The condition C_A~=A as derived bimodules is equivalent to
C_B~=B; equivalently the joint conditions of full Tachikawa
vanishing and a regular-bimodule isomorphism Hom_A(DA,A)~=A
are preserved by standard derived equivalences.

Evidence:

- [Bimodule conjugacy, the finite-range bound and the regular-unit subclass](notes/2026-09-14-034655-derived-transport-of-the-canonical-regular-dual.md)

Dependencies: none for the transport; 11 for the identified
gendo-symmetric scope and the retained evaluation obstruction.

### 14. Alternating dual-length defects and the reflexivity boundary

Status: proved/agent

Statement: Let A be a finite-dimensional local algebra over any field
and M a finite left module. Put delta_n=dim_k(Omega^n M)*-dim_k Omega^n M,
using regular duality. Then delta_(n+1)+delta_n=dim_k Ext_A^(n+1)(M,A).
In particular full Tachikawa vanishing implies
delta_n=(-1)^n(dim_k Hom_A(DA,A)-dim_k A) for M=DA.
For every field k and p,q>=2 there is a commutative local k-algebra R
of dimension (p+1)(q+1), with radical cube zero and socle dimension q,
and a cyclic reflexive module M with reflexive first syzygy, such that
dim_k M=1+pq, dim_k M*=p+q, Ext_R^1(M,R)=0,
dim_k Ext_R^2(M,R)=(p^2-1)(q^2-1), and
dim_k Ext_R^1(M,M)=p^2 q. Thus even in this class there is no
positive algebra-independent lower bound for dim_k M*/dim_k M.

Evidence:

- [All-field construction, canonical biduality and exact Ext calculation](notes/2026-09-14-044954-reflexive-modules-can-have-smaller-regular-duals.md)

Dependencies: none.

### 15. Finite-id regular duals and the self-injective direct factor

Status: proved/agent

Statement: Let A be finite-dimensional over any field and
E=Hom_A(DA,A) with its canonical bimodule actions. Without an Ext
hypothesis, E_A is injective iff _A E is injective iff
A=B times C with B self-injective and Hom_C(DC,C)=0; either
factor may be zero. In this case both canonical traces equal
the direct factor B and E is projective-injective on both sides.
Under Ext_A^{>0}(DA,A)=0, these conditions are also equivalent
to finite injective dimension of E on either one specified side,
and the remaining factor satisfies Ext_C^i(DC,C)=0 for every i>=0.
Thus a connected non-self-injective A satisfying full vanishing
has either E=0 or infinite injective dimension of E on both sides.
For Gamma=End_A(A direct_sum DA)^op and
F=Hom_Gamma(D Gamma,Gamma), without an Ext hypothesis, injectivity
of F on either side is equivalent to self-injectivity of A.
If Gamma satisfies full Tachikawa vanishing and A is not
self-injective, both one-sided injective dimensions of F are infinite.
In particular this holds at every new stage of Claim 12's
finite-pd canonical tower in a hypothetical counterexample.

Evidence:

- [Evaluation splitting, centrality of the trace, and the endomorphism-host obstruction](notes/2026-09-14-062627-finite-id-regular-duals-split-off-the-self-injective-factor.md)

Dependencies: 12 for the endomorphism bimodule comparison and
the finite-pd tower propagation; none for the direct-factor theorem.

### 16. Complete-resolution obstruction in the zero-dual branch

Status: proved/agent

Statement: Let A be nonzero finite-dimensional over any field,
W=DA, and Ext_A^i(W,A)=0 for every i>=0, including Hom.
Then W tensor_A^L W=0, and the symmetric trivial extension
T=A semidirect W equals the tensor algebra T_A(W). The bimodule
W is nilpotent and admissible on both sides in the sense of
Chen--Lu. There is a totally acyclic cochain complex Q of finite
projective left T-modules with Z^0(Q)~=A inflated from A, such that
the ordinary tensor complex W tensor_A Q is isomorphic in D(A)
to W[1] direct_sum A. Every term satisfies
Tor_i^A(W,Q^n)=0 for i>0, whereas Q is not K-flat over A.
Both one-sided projective dimensions of W are infinite.
This is conditional on the displayed hypothesis; it does not
assert the existence of a nonzero such A.

Evidence:

- [Explicit complete complex, tensor decomposition, and source-hypothesis audit](notes/2026-09-14-064733-the-complete-resolution-obstruction-in-the-zero-dual-branch.md)

Dependencies: none; 15 identifies the possible residual branch.

### 17. Projectivity reflection and tensor nilpotence in the canonical tower

Status: proved/agent

Statement: Let A be nonzero finite-dimensional over any field,
W=DA, E=Hom_A(W,A), M=A direct_sum W,
Gamma=End_A(M)^op, and F=Hom_Gamma(D Gamma,Gamma).
Without an Ext hypothesis, F is right projective iff E is
right projective; the corresponding assertion holds on the
specified left sides. If E is right projective, then for r>=1
the ordinary tensor power F^r is Hom_A(nu_A^r M,M) as a
Gamma-bimodule, with f^op h g^op=g h nu_A^r(f), where
nu_A=DA tensor_A -. One has F^r=0 iff E^(r-1)=0, with E^0=A.
If ell is the least positive vanishing tensor power, or infinity,
then ell(F)=ell(E)+1. Along A_(s+1)=End_(A_s)(A_s direct_sum D A_s)^op,
right projectivity of the regular dual is equivalent at every
stage, and in the projective case ell(E_s)=ell(E_0)+s.
For right-projective E, a finite ell(E) is at most the number
of isomorphism classes of simple A-modules.

Evidence:

- [Unconditional reflection, ordinary tensor powers, and the exact index shift](notes/2026-09-14-070327-projectivity-reflection-and-tensor-nilpotence-in-the-canonical-tower.md)

Dependencies: 12 for the unconditional endomorphism bimodule comparison;
12 also supplies full-vanishing propagation when that extra hypothesis holds.

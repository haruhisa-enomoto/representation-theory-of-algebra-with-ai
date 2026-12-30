# Higher-hereditary silting: persistence and shift rigidity

Date: 2026-09-10T23:59:38+09:00
Agent: /root, /root/last_layer_audit, /root/fresh_pool_selection
Status: proved/agent results; full conjecture open.

## Exact target and source scope

Ryu Tomonaga, *On silting mutations preserving global dimension*,
[arXiv:2510.26206v2](https://arxiv.org/abs/2510.26206v2), formally
conjectures at `source/On_silting_mutations_preserving_global_dimension.tex`,
lines 865--871, that if A is d-representation infinite and T is d-silting,
then T is tilting and End(T) is d-representation infinite.

Use finite right modules and cochain complexes, with
H^i(X[s])=H^(i+s)(X). Write nu for the Serre functor and
F=nu^(-1)[d]. The condition on A means gldim A<=d and F^r A is
a module for every r>=0. The condition on T means that T is silting and
T>=FT in the silting order: Hom(T,FT[i])=0 for i>0.
It bounds the global dimension of the *derived* endomorphism algebra,
not just that of End(T). These definitions are at source lines 286--290
and 824--832. We use d>=1 and a perfect field; the shifted-projective
statement below uses an algebraically closed field.

This is a source branch of the higher-hereditary/fractional-Calabi--Yau
part of the homological-implications pool. An all-thread claim, ledger,
and settled-index search found no matching closure. Focused current
searches found no resolution. The forward-citation check had incomplete
coverage: Semantic Scholar returned HTTP 429 and OpenAlex exact-title
lookup failed. These checks justify investigation, not a certified claim
of publication novelty. The symmetric-order argument in the source at
lines 1209--1240 is commented out and is not a printed appendix theorem.

## Finite negative cohomology is impossible for a connective CY algebra

Let Gamma be a homologically smooth connective dg algebra over a field
and assume

    RHom_(Gamma^e)(Gamma,Gamma^e) = Gamma[-n],  n>=0,

up to bimodule quasi-isomorphism. If its total negative cohomology is
finite-dimensional, then that cohomology is zero.

Indeed, put N=tau_<0 Gamma. For a dg module M with finite-dimensional
total cohomology and arbitrary L, relative Calabi--Yau duality is

    D Hom(M,L) = Hom(L,M[n]).

This duality follows from the inverse dualizing bimodule formula. An exact
primary locator is Lingyan Guo, *Cluster tilting objects in generalized
higher cluster categories*, arXiv:1005.3564v2, `source/arxiv-source.tex`,
lines 213--240; the finite-dimensional meaning of D^b is at 182--189.
Applying the formula to M=N and L=Gamma gives

    D Hom(N,Gamma) = H^n(N) = 0.

But a nonzero N has a nonzero truncation map N->Gamma, since this map
induces the identity on its negative cohomology. This is a contradiction.

There is a stronger statement when inf Gamma=-a<0 is finite. The
nonzero module H^(-a)(Gamma) has no nonzero finite-dimensional
H^0(Gamma)-submodule, on either side. A finite-dimensional right
submodule L would give a composite

    L[a] -> H^(-a)(Gamma)[a] = tau_<=(-a) Gamma -> Gamma

which is nonzero on H^(-a). Duality makes its entire Hom group zero:
D Hom(L[a],Gamma)=H^(a+n)(L)=0. Apply the same proof to Gamma^op
for the left assertion. A strictly nonpositive model of Gamma permits
inflating H^0(Gamma)-modules; good truncation supplies such a model.
This argument concerns the lowest cohomology, and does not assert the
same statement for a higher negative degree with lower groups present.

## Application to every potential d-silting counterexample

Let A and T satisfy the conjecture's hypotheses. Put B=REnd_A(T) and
Theta=RHom_(B^e)(B,B^e)[d]. Its derived tensor algebra is

    Gamma = T_B^L(Theta)
          = direct_sum_(r>=0) RHom_A(T,F^r T).

The sum has internal degree r, separate from cohomological degree.
It is smooth, bimodule (d+1)-Calabi--Yau and connective.
Hanihara--Iyama, *Silting correspondences and Calabi--Yau dg algebras*,
arXiv:2508.12836v2, `source/correspondence.tex`, gives the undeformed
completion at 919--930, its Morita compatibility at 1365--1380 and
1436--1459, and the silting criterion at 1462--1477. We use the
undeformed completion; no deformation parameter is asserted admissible.

There is a uniform lower bound. Represent T by projectives in degrees
[u,v]. Each F^r sends every projective to a module. Applying F^r to
the finite filtration of that complex gives F^r T in `D^[u,v](A)`.
Computing Hom from the fixed projective representative therefore gives

    RHom_A(T,F^r T) in D^[u-v,v-u](k).

Silting and T>=FT give T>=F^r T by transitivity, so the positive
cohomology is zero. Thus Gamma has bounded cohomology, and each
internal graded piece has finite-dimensional total cohomology.

If Gamma has negative cohomology, let -a be its lowest nonzero degree.
Put C=H^0(B) and E=H^0(Theta). Both are finite-dimensional, and

    H^0(Gamma) = T_C(E).

This follows because degree-zero cohomology of a derived tensor product
of connective modules over a connective dg algebra is the ordinary tensor
product of their degree-zero cohomologies. The identifications respect
concatenation. In particular H^0(Gamma) is generated in internal
degrees zero and one.

Let x be any nonzero internally homogeneous element of H^(-a)(Gamma).
Then xE and Ex are both nonzero. For if xE=0, multiplication by all
positive internal degrees vanishes, and xH^0(Gamma)=xC is a forbidden
finite-dimensional submodule of the lowest cohomology. The left argument
is identical. Iterating gives nonzero successive products

    x e_1 ... e_s,  e_s in E,

for every s>=0, with an analogous assertion on the left. The e_s may
depend on s; there is no assertion about powers of one fixed multiplier.
Consequently, once H^(-a)(Gamma)_q is nonzero, it is nonzero in
every internal degree r>=q. Every bottom-degree defect persists under
composition, rather than just being accompanied by unrelated later defects.

If Gamma is ordinary, its internal degree zero says T is tilting,
and all internal degrees say End(T) is d-representation infinite.
Conversely those two conclusions make Gamma ordinary. Thus the
infinite module described above is a necessary feature of every
counterexample, but its existence has not been excluded.

## Purity of inverse Serre powers is backward closed

There is an elementary fact stronger than an eventual-vanishing
corollary of the preceding argument. Let B be any proper smooth
connective dg algebra with dg global dimension at most d. Its inverse
Serre functor F=nu^(-1)[d] is tensoring with a connective invertible
bimodule. Therefore it preserves D^<=0, and its right adjoint F^(-1)
preserves D^>=0. Shifting this observation shows

    inf(FX) <= inf(X)

for every bounded nonzero X. All F^r B are connective. If F^N B has
cohomology only in degree zero, then so does every F^r B with
0<=r<=N: apply F^(-1) repeatedly for the lower bound and use
connectivity for the upper bound. Hence arbitrarily large pure powers
force B to be ordinary and d-representation infinite. No uniform lower
bound or Calabi--Yau completion is needed for this implication.

For the B=REnd_A(T) above, the integers inf(F^r B) form a bounded
nonincreasing sequence, so eventually stabilize. This concerns the
lowest cohomological degree, not stabilization of the objects or their
silting aisles. The stronger CY argument controls each individual
bottom class by multiplication after stabilization.

## Shifting the projectives cannot give a counterexample

Let k be algebraically closed, A basic connected d-representation
infinite, and P_i=e_i A. If T=direct_sum_i P_i[s_i] is d-silting,
then all integers s_i are equal.

Write Pi=Pi_(d+1)(A). Its quiver is strongly connected. To see this,
use its finite homogeneous generating quiver, with graded radical
rad(A)+Pi_>0 and vertex simples S_i. Each arrow i->j yields
Ext_Pi^1(S_i,S_j)!=0. Relative (d+1)-CY duality yields
Ext_Pi^d(S_j,S_i)!=0, forcing a directed path j->i. Indeed a graded
projective resolution of S_j uses only vertices reachable from j:
the projectives, their submodules and homogeneous generating sets
remain supported there. Infinite projective sums are harmless, so
no noetherian hypothesis is needed. If i were unreachable, every
Hom to S_i in that resolution would vanish. Each arrow therefore
has a return path, and connectedness implies strong connectivity.

The primary input is Herschend--Iyama--Oppermann, *n-representation
infinite algebras*, arXiv:1205.1272v1, `source/arxiv-source.tex`,
1322--1330 for Pi, 1360--1367 for finite-dimensional-module CY
duality and 1374--1391 for the preprojective correspondence over a
perfect field. A quiver with relations using finitely many homogeneous
generators exists because Pi is the tensor algebra of a finite
A-bimodule. Its degree-zero subquiver contains the connected quiver of A.

Since T>=F^r T for all r>=0, any nonzero Hom(P_i,F^r P_j) forces
s_i<=s_j: it gives a nonzero map
P_i[s_i]->F^r P_j[s_j][s_i-s_j]. The orbit Hom spaces give the
internally graded components of Pi, with one fixed reversal according
to the endomorphism convention. Thus the shifts are weakly monotone
along every arrow of its strongly connected quiver, and hence constant.
This includes all tensor products of non-Dynkin Kronecker algebras.

## Audits and canonical implications

/root/last_layer_audit established the completion reduction and checked
the target sources. /root supplied the direct truncation proof and the
lowest-submodule strengthening. /root/fresh_pool_selection independently
checked both and strengthened arbitrary far propagation to consecutive
degree-one products. /root/last_layer_audit checked that strengthening
and supplied the backward-purity argument. The shifted-projective proof
is by /root/fresh_pool_selection, independently checked by /root and
/root/last_layer_audit. /root checked the assembled proofs and source
locators. None has owner-checked or publication-novelty status.

Claims 143 and 144 record the reusable CY and shift statements. The
full conjecture remains open. The outstanding issue is an infinite
lowest-cohomology module with the stated multiplication persistence;
finite-dimensionality of its individual internal pieces does not rule
that out. The renewed resolution goal stays active with free pivots.
No computation or data/ output was produced.

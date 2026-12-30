# A smaller Tachikawa construction by extending the tensor product once

Date: 2026-10-09T09:40:49+09:00
Agent: /root
Status: proved/agent for the homological construction and size formulas; verified-computationally for the specified 200-dimensional presentation

## Result and scope

Work over Q with q=2. Let C be the ten-dimensional algebra in the
[rational indexed construction](2026-10-09-085342-indexed-tachikawa-quivers-over-q.md),
and let beta be its sign involution. The previous diagonal algebra was

    E_old=(C⋉(DC)_beta)⊗(C⋉(DC)_beta),       dim E_old=400.

It can be replaced throughout the Tachikawa construction by

    B=C⊗C,    theta=beta⊗beta,
    E=B⋉(DB)_theta,                         dim E=200.       (1)

Here D=Hom_Q(-,Q), and the subscript twists the right bimodule action.
The resulting symmetric Tachikawa II algebra still has eight vertices;
the direct endomorphism construction for Tachikawa I still has nine.
The new construction uses one polynomial Ext generator of degree five.
This is a change in the algebraic construction, not only a smaller matrix
representation of the old one.

For a connecting bimodule F, the resulting dimensions are

    dim Lambda=400+dim F,    dim A_II=800+2 dim F.            (2)

The projective-free dimension of F is not determined here. Formula (2)
does not assert a 200-dimensional final counterexample or compare the
smallest F for the two constructions. For the same explicitly specified
resolution, full-coinduction and free-cover recipe, Section 6 does prove
an actual final-algebra reduction by a factor greater than 4096.
Those representatives remain very large and are not minima.

The owner has clarified that minimizing counterexamples is the main aim;
QPA feasibility is secondary. The argument below is a constructing-agent
proof, not independently audited or owner-checked. It uses the earlier seed,
weighted-trace, triangular-complex and symmetric-transfer arguments at their
recorded evidence levels. The new finite computation concerns only (1).
No GAP computation or manuscript edit is used.

Modules in the proof are left modules; [1] denotes cosyzygy in a Frobenius
stable category. Quiver paths multiply in traversal order. The finite
verifier uses QPA right modules when reporting projective dimensions.

## 1. The seed and an explicit thirteen-arrow quiver

The quiver of C has vertices e,f and arrows

    x:e→e,    u:e→f,    t:f→e,

with relations

    x²=0,    utu=3xu,    tut=6tx.

Its sign automorphism is beta(x)=−x, beta(u)=u, beta(t)=−t.
An ordered basis is (e,x,y,z,u,v,t,j,f,n), with beta-diagonal
(1,−1,−1,1,1,−1,−1,1,1,−1). In particular beta has trace zero on
each of the four corners. The left f-simple is denoted by s, and
X=s⊗s is the one-dimensional B-character at p=f⊗f.

For the quiver of E, take the product quiver of C with itself and one
additional loop w at ee. More explicitly the four vertices are

    ee, ef, fe, ff.

For each arrow a:i→j of C and each r in {e,f}, put

    a_(1,r):ir→jr,       a_(2,r):ri→rj.

These are twelve arrows; w is the thirteenth. The 26 relations are:

1. The three C-relations in each of the four coordinate copies: 12 relations.
2. The nine commuting squares, one for each pair a:i→j, b:r→s:

       a_(1,r) b_(2,j) = b_(2,i) a_(1,s).

3. The five additional relations, writing x_i=x_(i,e), u_i=u_(i,e),
   t_i=t_(i,e):

       w²=0,
       w x_i+2 x_i w=0,                         i=1,2,
       u_i t_i w+2 w u_i t_i+6 x_i w=0,         i=1,2.       (3)

The map to (1) sends w to (z⊗z)*. To see these relations and generation
directly, embed (1) as the subalgebra

    (C⊗C) ⊕ ((DC)_beta⊗(DC)_beta) ⊂ E_old.

The new w maps to w_old⊗w_old, where w_old=z* in each 20-dimensional
factor. Relations (3) follow from its six-relation presentation. Since
z* generates (DC)_beta as a C-bimodule, w generates the whole DB summand.
The map is therefore onto.

Python QPA computes that the presented quotient has dimension 200 and
that this map has rank 200. Thus it is an isomorphism. The radical has
Loewy length 10, the dimensions of the indecomposable projectives are
(72,48,48,32), and the canonical basis has 100 paths without w and
100 paths containing w once. The certificate checks all 26 relation images
using products in the two 20-dimensional QPA quotients, and checks rank
using QPA. It does not build a second multiplication engine in Python.
See the [computation manifest](../../../results/auslander-reiten-counterexample/tensor-first-core.md).

## 2. A single self-extension generator in degree five

The [signed-seed proof](2026-10-07-202606-signed-seed-and-lifting-obstruction.md)
gives

    Ext_C^i(s,s)=0 for i>0,
    RHom_C(s,C)≃Ds in cohomological degree 2,
    pd_C DC≤2 on both sides.

Tensoring the resolutions gives

    Ext_B^i(X,X)=0 for i>0,
    RHom_B(X,B)≃DX in degree 4,
    pd_B DB≤4 on both sides.                             (4)

In particular both self-injective dimensions of B are at most four.
Put L=(DB)_theta. Since theta fixes X, dual evaluation of (4) gives

    L⊗_B^L X≃X[4].

Tensor the coefficient sequence 0→L→E→B→0 with a projective
B-resolution of X. If J=E⊗_B^L X, the resulting triangle is

    X[4]→J→X --tau→X[5].                                (5)

Derived adjunction gives Hom_D(E)(J,X[a])=Q for a=0 and zero otherwise.
The degree-zero map induced by J→X is the identity under adjunction.
The long exact sequence of (5) therefore gives zero Ext in degrees 1–4
and isomorphisms given by multiplication by tau thereafter. In degree
five the identity maps to tau. Consequently

    Ext_E^*(X,X)=Q[tau],       |tau|=5.                  (6)

This is an associative graded algebra, without a graded-commutativity
assertion. In particular X is not projective.

The algebra E is Frobenius with functional (b,phi)↦phi(1) and
Nakayama automorphism

    nu(b,phi)=(theta^(-1)(b), phi∘theta).

Thus nu²=1 and the Nakayama functor fixes X. For H≠0 let sigma_H fix B
and multiply L by H, and put U_H=E_(sigma_H). Tensoring with U_H fixes X
under its character identification. Naturality of (5) gives

    U_H(tau)=H^(-1)tau.

Write H^a=stableHom_E(X,X[a]). Frobenius stable duality has Serre
functor nu[-1]; thus the complete groups and their twist weights are

    H^(5m)=Q tau^m,          U_H acts by H^(-m),    m≥0,
    H^(-5m−1)=D(Q tau^m),    U_H acts by H^(m+1),  m≥0,      (7)

and all other groups vanish. For the negative weight, the degree −1
socle map is X→Ep, 1↦zeta, where zeta=chi_B lies in the single DB
summand. The twisted cover comparison multiplies zeta by H. The
Serre pairing then gives weight H^(m+1) in degree −5m−1, exactly as
in Section 2 of the
[negative-degree proof](2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md).
The exponent is m+1 here, rather than the old construction's m+2.

The same pairing identifies multiplication by tau on negative groups
with the dual of right multiplication by tau on Q[tau]. Hence it is
an isomorphism between consecutive negative groups until the endpoint
H^(-1)→H^4=0. This specifies the maps needed below, not only dimensions.

## 3. The evaluated induction object has the required gap

Let I be the stable image of E⊗_B^L E and let Y represent I[-1] by a
finite bimodule projective on each E-side. Such a Y exists exactly as
in the earlier construction: induce a B-bimodule projective resolution,
put N_0=coker(K_6→K_5), and take four cosyzygies over E^e.
The side projective-dimension bound four in (4) makes N_0 and these
cosyzygies projective separately on both E-sides.

Now IX=J, so YX=J[-1]. For W^a=stableHom_E(X,YX[a]), (5) gives

    0→coker(tau:H^(a−2)→H^(a+3))→W^a
      →ker(tau:H^(a−1)→H^(a+4))→0.

Using (7) and its multiplication statement, the cokernel is Q only at
a=−3 and the kernel is Q only at a=0. Therefore

    W^a=Q for a=−3,0, and W^a=0 otherwise.                (8)

This is precisely the gap used by the successful two-factor construction.
It differs from the failed substitution E=C⋉(DC)_beta, which has its
extra W-group in degree −1. Moving the tensor product inside the single
extension raises the seed's regular-Ext degree from two to four.

## 4. Nonzero evaluated bimodule lifts still exist

The weighted-trace proof in Sections 5–6 of the
[Frobenius construction](2026-10-07-205211-quartic-twist-arc-construction.md)
applies to this new E with the following explicit substitutions.

First, gamma=theta^(-1)=theta has trace zero on each B-corner: these
traces are products of the zero C-corner traces. It preserves the positive
grading. Consequently

    eta_gamma:B→(DB)_gamma,     b↦chi_B(b)chi_B

does not factor through a perfect B^e-complex. Indeed id_B B≤4 converts
any such factorization into one through add(DB⊗B). Its value at p is
a weighted trace tr(L_d R_p gamma), which is zero: radical d raises
degree, and vertex d selects one of the zero corner traces. The value
eta_gamma(1)(p)=1 gives the contradiction.

For completeness, the bimodule duality step has the same target as before.
For R=E^e, Frobenius duality sends U_H to

    nu_R(U_H)≅E_(nu sigma_H nu)=E_(nu² sigma_H)=U_H.

The character bimodule S=Hom_Q(X,X) maps into this target by 1↦zeta.
Compose this inclusion with I→E→S. If the resulting stable map vanished,
restriction to B^e would preserve its perfect factorization, since each
side of E has B-projective dimension at most four. Including Bar(B) in
the induced complex and projecting onto its single dual summand would
give precisely eta_gamma. The right twist on that summand is

    (DB)_theta_(theta^(-2))=(DB)_(theta^(-1))=(DB)_gamma.

This contradicts the preceding paragraph. Serre duality over R and the
stable tensor–Hom adjunction for side-projective bimodules now give, for
every H≠0, an actual bimodule map

    g_H:U_H→Y

whose evaluation X→YX is nonzero stably. By (8) it can be normalized to
any fixed generator of W^0. This verifies the load-bearing lift hypothesis
for (1); its validity is not inferred merely from the Ext algebra (6).

## 5. Cancellation and the two Tachikawa algebras

Normalize g_2 and g_4 to have the same nonzero stable evaluation, and take

    0→F→U_2⊕U_4⊕P→Y→0,

where P is projective over E^e and the last map is onto. The free choice
P=E^e⊗Y is sufficient. Projective covers and removal of E^e-projective
summands remain valid size reductions from the
[compression note](2026-10-09-091251-compression-and-single-factor-obstruction.md).

Put V^a=stableHom_E(X,FX[a]). Equation (8) gives

    V^0=Q v, with branch projection (1,−1),
    V^(-2)=Q,
    V^a≅(H^a)² for a>0, a≤−3, and a=−1.

Form the triangular algebra Lambda=[[E,0],[F,E]] and its module

    Z=(X,N,inclusion),
    N=(FX⊕Ep)/{(v_0(x),−j(x)):x∈X},    j(1)=zeta,

where v_0 represents v. The earlier signed complete-resolution construction
applies because F is side-projective. Its comparison maps
Delta^a:(H^a)²→V^a have projected matrices, up to invertible signs,

    [[2^(-m),1],[4^(-m),1]]       in degree 5m,       m≥1,
    [[2^(m+1),1],[4^(m+1),1]]     in degree −5m−1,   m≥0.

All these determinants are nonzero. In degree zero Delta is onto with
kernel Q; in degree −2 it is the injection 0→Q. In every other degree
it is an isomorphism. The complete-resolution exact sequence

    0→coker Delta^(a−1)→H^a Hom_Lambda(P_Z,Z)→ker Delta^a→0

therefore proves

    H^a Hom_Lambda(P_Z,Z)=Q for a=−1,0, and zero otherwise.   (9)

The upper component X makes Z nonprojective. Remove its projective summands
to obtain Z_0 and put

    A_II=Lambda⋉D Lambda,       M=A_II⊗_Lambda Z_0.

The symmetric transfer from the cited negative-degree proof now applies
to (9). Thus A_II is symmetric, M is nonprojective, and Ext^n(M,M)=0 for
every n>0. Stable End(Z_0)=Q makes Z_0 indecomposable. As in Section 5
of the indexed rational construction, M is indecomposable with endomorphism
residue field Q. This gives eight vertices for A_II and nine for

    A_I=End_(A_II)(A_II⊕M)^op.

The direct endomorphism transfer proved in Section 7 of that note gives
domdim A_I=infinity and Ext^n_(A_I)(D A_I,A_I)=0 for n>0, while A_I is
not selfinjective. Its literature input is unchanged: Enomoto–Marczinzik,
arXiv:2609.19172v2, Proposition 2.3 and Lemma 2.4, with the same left-module
translation and recorded source locators.

An explicit finite indexed presentation of each final algebra is obtained
from Sections 1 and 3–7 of the earlier rational presentation by substituting
(1), R of dimension 40000, zeta=chi_B, and the single-dual scaling sigma_H.
In particular the selection of the first nonzero evaluated lift by rational
kernels and column selection is still defined by Sections 3–4 above.
No expanded final matrix computation is needed to specify this construction.

## 6. Exact size comparisons and what is still unknown

The following homology dimensions make the comparison quantitative. The
two-step resolution of D(fC) in the signed-seed note, after applying
Hom_C(-,C), has terms eC,eC,fC of dimensions 6,6,4. Its differentials
are left multiplication by ell_(-2)=x−y/4 and by t, each of rank three.
Their composite is zero, so its Hom dimension is three, Ext^1 is zero,
and Ext^2 has dimension one. The projective summand D(eC)≅Ce contributes
six more Hom dimensions and no positive Ext. Thus

    dim Ext_C^i(DC,C)=9,0,1 for i=0,1,2,

with no other degrees. Kunneth gives dimensions 81,18,1 for
Ext_B^i(DB,B) in degrees 0,2,4. Twisting by theta does not change these
dimensions. Dual tensor–Hom evaluation consequently gives

    dim H_i(E⊗_B^L E)=(381,0,18,0,1),       0≤i≤4.       (10)

In degree zero the contributions are 100+100+100+81. For E_old the
corresponding list is (1521,0,78,0,1): one factor contributes (39,0,1),
and these tensor. The respective alternating sums are 400 and 1600.

Use the already certified C-bimodule projective prefix, of dimensions
52 in degree zero and 84 in each degree 1 through 6. Its tensor product
resolves B. Each induced E-bimodule projective has four times the dimension
of its B-bimodule counterpart; with E_old that factor was sixteen.
The induced term dimensions are therefore:

| Degree | New E, dimension 200 | Old E, dimension 400 |
|---:|---:|---:|
| 0 | 10816 | 43264 |
| 1 | 34944 | 139776 |
| 2 | 63168 | 252672 |
| 3 | 91392 | 365568 |
| 4 | 119616 | 478464 |
| 5 | 147840 | 591360 |
| 6 | 176064 | 704256 |

Exactness above degree four and (10) give

    dim N_0=dim coker(K_6→K_5)=66864,
    dim N_0,old=267456=4·66864.                         (11)

For example the new differential ranks in degrees 1 through 5 are
10435,24509,38641,52751,66864. These are consequences of the known term
dimensions and (10), not computed ranks of the large induced matrices.

Choose four full coinductions Hom_Q(E^e,-), followed by the free cover
E^e⊗Y→Y. The exact dimensions of the two resulting symmetric algebras are

    dim A_II,new=1600+2·39999^5·66864,
    dim A_II,old=3200+2·159999^5·267456.                    (12)

The old number is strictly greater than 4096 times the new number.
These use the same minimal-resolution prefix and the same subsequent
finite recipe. For the fully indexed bar prefix the same comparison holds:
replace 66864 by

    40000·(100^4−100^3+100²−100+1)−400
      =3960396039600,

and replace 267456 by four times this integer. Thus the reduction also
compares literal instances of the previously specified bar recipe.

There is further immediate padding in (12). The injection
N_0=im d_5→K_4 is an allowed projective-injective embedding over E^e.
It can supply the first cosyzygy with dimension 119616−66864=52752,
instead of using a full coinduction. The subsequent minimal-envelope
and projective-cover reductions remain applicable. No dimension for
the final projective-free F is inferred from this observation.

In particular, (12) is a rigorous comparison of specified representatives,
not a comparison of optimized representatives or an optimality theorem.
It does not determine the dimension of the new nine-vertex A_I; that also
depends on M and its endomorphism space. No final algebra or module has
been materialized in the present finite computation.

## Canonical implications

The rational Tachikawa constructions now admit the 200-dimensional
diagonal algebra (1), with a complete proof of the degree-five replacement
and explicit verified quiver. The previous obstruction to using one copy
of C⋉DC remains valid: the new construction instead extends C⊗C once.
Claims 3–4 retain their field scope and evidence level, and acquire this
smaller rational construction as additional evidence. This note establishes
no new minimum dimension and makes no new field-uniform assertion.

The current minimization problem is the size of the projective-free F for
this new core, or a further structural reduction of the seed or transfer.
Computational feasibility is a secondary consideration, in accordance with
the owner's latest direction. No independent audit has been performed.

# A second probe excludes every scalar correction of the coordinate maps

Date: 2026-09-09T08:06:10+09:00
Agent: /root/boundedness_construction, following the new W_k test of /root
Independent parallel check: /root/gsc_n2 obtains the same proof
Status: proved/agent
Audit: /root, /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit
independently checked the exact-zero-divisor maps, operator transport,
highest-index argument and rank contradiction.
Scope: every field, m>=5, p=m-2, q=p+1. This excludes the entire specified
affine family of maps, not arbitrary maps from first-shifted E middles.

## 1. The maps and the necessary omitted-arrow identity

Put B=k[x,y]/(xy,x^p-y^q), A=B^(tensor m). Let Y=B/(x-y),
U_i=B in factor i and Y elsewhere, E_i=rad U_i, and

    M=direct-sum_i Omega E_i.

The preceding coordinate and noncoordinate constructions give maps

    f_i=gamma_i+sum_(s!=i)c_(i,s)g_(i,s):M->E_i,

supported on Omega E_i. Here all coefficients are arbitrary, including
the possibility that a whole row of coefficients is zero. The map
gamma_i adds the two covering coordinates X_i,Y_i, while g_(i,s) is
the lift of the unit s-th factor self-extension of U_i. No assumption
on the number of nonzero coefficients is made.

Suppose there were a common module L and maps B_i:M->L whose i-th
omission has kernel C_i and cokernel E_i, and with quotient map
pi_i:L->E_i satisfying pi_i B_i=f_i. Here

    C_i=(B/xB) in factor i, (B/yB) elsewhere.

For any target W with Ext_A^n(C_i,W)=0 for every i and n>0, put

    e_i(n)=dim Ext_A^n(E_i,W),
    h_i(n)=rank Ext_A^n(f_i,W), n>=2.

The exact omitted-arrow identity gives, for all i,j and n>=3,

    e_i(n)-e_j(n)
       =h_i(n-1)+h_i(n)-h_j(n-1)-h_j(n).                 (1)

This identity permits arbitrary total cokernel coker(B_1,...,B_m).
To recall its origin, let D_n be the full Ext map into
Ext_A^n(M,W)^m. The i-th coordinate intersection of im D_n has
dimension h_i(n). Projection away from coordinate i decreases rank
by exactly h_i(n). The two short exact sequences obtained from
0->C_i->M^(m-1)->L->E_i->0 give the two adjacent omitted-map rank
terms in e_i(n). Subtracting the expressions for i and j proves (1).

### Actual noncoordinate maps and preservation of the frame

The [augmentation theorem](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md)
shows that every map from a minimal syzygy of E_i to U_l already
has image in E_l. Here the needed maps are explicit. Put
K_i=ann U_i=(x_s-y_s:s!=i), and use the minimal cover
P_i=A^(m+1)->E_i with coordinates X_i,Y_i,Y_s, s!=i, mapped to
x_i,y_i,y_s. Its generator row lifts inclusion into U_i to
dtilde_i:P_i->A.

For s!=i, define alpha_s:K_i->U_i by x_s-y_s mapped to1 and the
other linear generators mapped to0. The tensor product of the
rank-one Y resolutions shows that its defining relations have
coefficients x_r-y_r or x_r^(p-1)+y_r^(q-1), all zero on U_i.
Thus alpha_s is an actual A-map. Since the linear generators of
K_i are independent modulo J^2, K_i intersect J^2=J K_i. On
Omega E_i the row dtilde_i lands in this intersection, so

    g_(i,s)=alpha_s dtilde_i|_(Omega E_i)

has image in E_i. The relation vector with Y_s-coordinate x_s-y_s
is sent to y_s, nonzero in U_i. Every map P_i->U_i kills that vector.
Because A is self-injective, a map out of Omega E_i factoring
through projectives extends to P_i. Hence the composite of g_(i,s)
with E_i->U_i is nonzero modulo projectives.

The earlier [kernel embeddings and frame](2026-09-09-073714-shifted-radical-middles-and-the-unrepairable-frame.md)
remain exact for arbitrary scalar coefficients. The map beta_j^i
has only the X_i coordinate when j=i and the Y_i coordinate when
j!=i; its row dtilde_i is zero already in A. The relation vectors
that gave epimorphisms likewise have zero row. Thus every g_(i,s)
vanishes on those vectors, and all f_i remain epic, with

    f_l beta_j^k=delta_lk theta_jl.

Multiplication of the embeddings by the central projective-frame
coefficients preserves this equality. Over C the full chain-level
Hom-basis formulas therefore remain valid. The obstruction below
concerns the missing simultaneous cokernels, not these verified maps.

## 2. The probe and its one-factor operators

Set

    Z=B/(x+y^(q-1)),
    W_k=B in factor k, Z in all other factors.

The exact-zero-divisor pair

    u=x+y^(q-1), v=y-x^(p-1)

gives a minimal rank-one resolution of Z with alternating maps u,v.
Indeed uv=0, dim uB=p, dim vB=q, and p+q=dim B. The quotient Z is
k[y]/(y^q), with x=-y^(q-1), so it is self-dual as a B-module.
Consequently Ext_B^n(k,Z) is one-dimensional in every degree n>=0.

Let xi_x,xi_y in Ext_B^1(k,k) be represented respectively by the
length-two modules K_x and K_y, on which only x, respectively only y,
acts as the nonzero nilpotent 2-by-2 matrix. Let eta=xi_x+xi_y,
represented by 0->k->Y->k->0. We check their actions on Ext_B^*(k,Z)
directly, with no cohomology-algebra presentation.

All three length-two modules are self-dual. Hence Ext^n(K_x,Z),
Ext^n(K_y,Z), Ext^n(Y,Z) have the dimensions obtained by applying
the rank-one resolution of Z to K_x,K_y,Y. Since p>=3, the two maps
u,v act as follows, with epsilon the radical generator:

    target K_x: epsilon,0;
    target K_y: 0,epsilon;
    target Y:   epsilon,epsilon.

Thus the middle Ext dimensions are respectively

    K_x: 1 in every degree;
    K_y: 2 in degree zero, 1 in every positive degree;
    Y:   1 in degree zero, 0 in every positive degree.

For any of these source extensions let r_n be the rank of its
connecting action Ext^n(k,Z)->Ext^(n+1)(k,Z), and put r_(-1)=0.
The source long exact sequence says that the middle dimension in
degree n is 2-r_(n-1)-r_n. Therefore

    xi_x: rank 1 in even degrees, 0 in odd degrees;
    xi_y: rank 0 in even degrees, 1 in odd degrees;
    eta:  rank 1 in every degree.                        (2)

In particular eta is an isomorphism in every local degree. These
arguments and ranks work in characteristic two as well.

The already established one-factor exact-zero-divisor calculations
give

    Ext_A^n(C_i,W_k)=Ext_A^n(U_i,W_k)=0
       for every i,k and n>0.                            (3)

For completeness, the alternating x,y maps on Z have ranks 1,p;
the Y resolution maps x-y and x^(p-1)+y^(q-1) on Z have ranks p,1.
These complementary ranks prove all the positive one-factor Ext
vanishings used in (3). The free/injective factor B_k causes no
positive Ext. Tensor Kunneth then proves (3).

## 3. Transporting the corrected map to a Tate degree-one direction

Write tau_i:Omega k=J->E_i for the quotient map. The exact generator-row
identity from the noncoordinate construction is

    f_i Omega(tau_i)=tau_i Omega(zeta_i),
    zeta_i=eta_i-sum_(s!=i)c_(i,s)xi_(x_s).               (4)

Here xi_(x_s):J->k selects x_s in J/J^2, while eta_i selects both
x_i and y_i. One direct check uses the lift from the cover of J
to the cover of E_i: it combines the x_s and y_s coordinates for
s!=i. On a relation w in Omega^2 k the lifted row has value
-sum_(s!=i)(x_s-y_s)w_(x_s). This contributes the negative xi terms;
the two coordinate projections contribute eta_i. This proves (4).

By (3), the connecting maps for 0->E_i->U_i->k->0 are isomorphisms

    Ext_A^n(E_i,W_k) ~= Ext_A^(n+1)(k,W_k), n>=1.         (5)

Naturality and (4) identify the action of f_i under (5), up to the
irrelevant connecting sign, with the action of zeta_i. Thus ranks
may be computed entirely on Ext_A^*(k,W_k).

Put b_n=binom(n+m-2,m-2). Tensor Kunneth and the injective factor k
show that

    dim Ext_A^r(k,W_k)=b_r,
    e_i(n)=b_(n+1) for all i and n>=1.                   (6)

The tensor decomposition has one one-dimensional index space in
each nonnegative degree in every factor s!=k; factor k contributes
only Hom_B(k,B), in degree zero. Operators on distinct factors carry
the usual tensor Koszul signs.

## 4. Unequal adjacent ranks contradict the common omission identity

First fix i!=k. The eta_i term of zeta_i raises the i-th tensor index
by one and is an isomorphism at every value of that index, by (2).
Every other term of zeta_i preserves the i-th index. For a nonzero
homogeneous vector, choose its largest occupied i-th index. Its
eta_i image at the next index cannot cancel with any other summand.
Thus zeta_i is injective in every degree, for arbitrary coefficients:

    h_i(n)=b_(n+1),
    h_i(n-1)+h_i(n)=b_n+b_(n+1), i!=k, n>=3.             (7)

For i=k the eta_k action vanishes because its target factor B_k is
injective. The remaining action is a linear combination of the xi_x
operators on the other m-1 factors. Each is the alternating complex

    k --iso--> k --0--> k --iso--> k --0--> ...

by (2). If at least one c_(k,s) is nonzero, their tensor sum is
acyclic. One factor supplies the contracting homotopy; its Koszul
signs cancel the cross terms with operators in other factors.
This proof is characteristic-free. Hence

    h_k(n-1)+h_k(n)=b_(n+1)                             (8)

if that row has a nonzero coefficient. If all c_(k,s) vanish, both
ranks are zero instead.

But (6) makes the left side of (1) zero for any comparison of colour
k with a colour i!=k. Their adjacent ranks would have to agree.
Equations (7) and (8), or the zero-row alternative, contradict this:
the gap is b_n>0 in the nonzero-row case, and b_n+b_(n+1)>0 in the
zero-row case. The contradiction holds for every n>=3.

Therefore no common B-half realizes these prescribed maps f_i, for
any coefficient matrix (c_(i,s)), over any field and for any m>=5.

## Canonical implications

For p>=4 with at least two coefficients in each row, the actions on
the original targets U_l are square-zero and acyclic. Their exact
adjacent-rank identities therefore do pass, as proved by the
[second-order deformation and exact-complex argument](2026-09-09-080610-exact-colour-ext-complexes-from-second-order-deformations.md). The present W_k computation is consistent with
that result: W_k is a different target, and the eta_i action for i!=k
is injective, with nonzero square. The curved second-order argument
had only proved square-zero action on the specified targets U_l.

This closes the fixed scalar-correction family while preserving that
earlier positive numerical result at its stated scope. It does not
exclude arbitrary noncoordinate maps Omega E_h->E_l, arbitrary mixed
colour supports, or general omitted-map constructions.

This proves the fixed-family exclusion recorded in claim 100.
No algebra computation or data output was used.

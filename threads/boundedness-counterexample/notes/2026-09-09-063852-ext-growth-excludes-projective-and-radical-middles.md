# Ext growth and coordinate intersections exclude projective and radical middles

Date: 2026-09-09T06:38:52+09:00
Agent: /root, with /root/boundedness_construction
Status: proved/agent. Independently audited by /root/gsc_n2,
/root/gsc_n2/tau_orbit_transport_audit and the lead.
Scope: the prescribed polarized Q=k construction, over every field;
arbitrary total-map cokernel F is allowed.

## 1. The exact omitted-map identity

Use m>=5, p=m-2, q=m-1, D=2m-3 and

    B=k[x,y]/(xy,x^p-y^q),    A=B^(tensor m),    J=rad A.

The prescribed modules C_i have B/xB in factor i and B/yB elsewhere;
U_i have B in factor i and Y=B/(x-y)B elsewhere. Put E_i=rad U_i.
Suppose finite A-modules M,L and maps B_i:M->L, i=1,...,m, satisfy

    ker B_-i=C_i,    coker B_-i=E_i,

where B_-i:M^(m-1)->L omits column i. No hypothesis on
F=coker[B_1,...,B_m] is imposed.

Fix a target U_l. Write

    V_n=Ext_A^n(M,U_l),       W_n=Ext_A^n(L,U_l),
    mu_n=dim V_n,            w_n=dim W_n,
    e_i,n=dim Ext_A^n(E_i,U_l).

The polarized pairings give Ext_A^n(C_i,U_l)=0 for n>0. Factoring
B_-i through its image R_i and applying Hom(-,U_l) gives

    Ext_A^n(R_i,U_l) ~= V_n^(m-1)          for n>=2.

The induced map from W_n under this identification is exactly

    d_i^n=(B_k^*)_(k!=i):W_n->V_n^(m-1).

Consequently the long exact sequence of
0->R_i->L->E_i->0 gives, for n>=3, the short exact sequence

    0 -> coker d_i^(n-1) -> Ext_A^n(E_i,U_l)
      -> ker d_i^n -> 0.

In particular,

    e_i,n=(m-1)mu_(n-1)-rank d_i^(n-1)
                   +w_n-rank d_i^n.                         (1)

This identity uses the actual common columns. Estimating two long exact
sequences independently loses that common-column information.

## 2. Coordinate intersections survive acyclic stabilization

Define the total Ext map and its image by

    D_n=(B_1^*,...,B_m^*):W_n->V_n^m,
    T_n=im D_n,             t_n=dim T_n.

Let V_n[i] be the ith coordinate subspace of V_n^m, and put

    h_i,n=dim(T_n intersect V_n[i]).

Projection away from coordinate i has kernel V_n[i], so

    rank d_i^n=t_n-h_i,n,          0<=h_i,n<=mu_n.           (2)

Substituting into (1) and subtracting two indices gives the exact
identity

    e_l,n-e_i,n
       =h_l,n-1+h_l,n-h_i,n-1-h_i,n            (n>=3).      (3)

In particular,

    h_l,n-1+h_l,n >= e_l,n-e_i,n,
    mu_(n-1)+mu_n >= e_l,n-e_i,n.                          (4)

Equivalently, two omitted Ext maps share m-2 coordinates, so their ranks
differ by at most mu_n. Formula (3) identifies where that difference
occurs, rather than only bounding it.

The integers h_i,n are invariant under addition of ANY diagram whose
every omitted map is an isomorphism. Indeed, direct sums of diagrams
give direct sums of D_n and their coordinate intersections. In an
acyclic diagram every omitted d_i^n is an isomorphism, hence the image
of its total D_n meets every coordinate subspace trivially. Thus its
contribution to every h_i,n is zero.

This applies in particular to the stabilization with source N, target
N^(m-1), first m-1 columns the coordinate inclusions and final column
their sum. Arbitrarily large Ext(N,U_l) can be added without changing
any h_i,n. Hence the first inequality in (4), unlike a bound phrased
only in terms of mu_n, cannot be satisfied by appending these blocks.

## 3. Exact Ext dimensions

Write

    b_n=binom(n+m−2,m−2),
    a_n=binom(n+m−3,m−3),
    c_0=D·2^(m−1).

For every n≥0,

    dim Ext_A^n(k,U_l)=b_n,
    dim Ext_A^n(U_l,U_l)=c_0 b_n,
    dim Ext_A^n(U_i,U_l)=2^m a_n             if i≠l.       (E1)

Here is an all-degree verification. The base algebra B is symmetric.
The module Y is self-dual and has the minimal rank-one 2-periodic
resolution with maps x−y and x^(p−1)+y^(q−1). Both maps act by zero
on Y because p≥3 and Y has x=y=ε, ε²=0. Hence

    dim Ext_B^n(Y,Y)=2                 for every n≥0.

Self-duality and the same minimal resolution give
dim Ext_B^n(k,Y)=1 for every n≥0. The B factor contributes only
Hom: dim Hom_B(B,B)=D, dim Hom_B(B,Y)=dim Hom_B(Y,B)=2,
and dim Hom_B(k,B)=1. Künneth now gives (E1), by counting weak
compositions of n among m−1 or m−2 nonprojective factors.

Apply Hom_A(-,U_l) to 0→E_i→U_i→k→0. For n≥1 this gives the bounds

    dim Ext_A^n(E_l,U_l) ≥ (c_0−1)b_n,
    dim Ext_A^n(E_i,U_l) ≤ 2^m a_n+b_(n+1)       (i≠l).  (E2)

No rank of a connecting map is assumed. These are the direct lower and
upper dimension bounds from the exact sequence and (E1).

## 4. The polarized obstruction

Combining the Ext bounds in section 3 with the common-column identity
(3) gives, for every target l and n>=3,

    h_l,n-1+h_l,n
       >= (c_0-1)b_n-2^m*a_n-b_(n+1),                   (5)

and hence the stronger common-middle inequality

    mu_(n-1)+mu_n
       >= (c_0-1)b_n-2^m*a_n-b_(n+1).                   (6)

No factor m-1 is needed on the left. The right side has leading coefficient
(c_0-2)/(m-2)! in degree m-2. In particular the coordinate-intersection
groups associated to the lth column must themselves supply that
growth. The mere presence of a middle with large Ext groups is not
enough.

For M=J plus a projective, mu_n=b_(n+1). Using
a_n<=b_n and b_(n+1)<=(m-1)b_n, the difference between the required
right side of (6) and its proposed left side is at least

    [c_0-2^m-2m]b_n
       =[(2m-5)2^(m-1)-2m]b_n >0          for m>=5.

Projective M has mu_n=0 for n>0 and is also excluded. At m=5,n=3,
the required right side is 1865, while for J plus a projective the
left side is b_3+b_4=20+35=55. These are symbolic dimensions.

More generally, suppose M is a projective plus s syzygies or cosyzygies
of k, counted with multiplicity. Since A is self-injective, for large
n each such summand contributes b_(n+t) for a fixed integer t. Taking
leading coefficients in (6) forces

    2s >= c_0-2,    or    s >= D*2^(m-2)-1.              (7)

At m=5 this is s>=55 for arbitrary F. For a stabilized diagram,
the stronger condition (5) must still be checked; adding 55 invisible
summands does not produce the required coordinate intersections.

## 5. Exact remaining gap

The invariant (5) is a necessary condition on the coupled maps, not
an existence theorem or a universal contradiction. It excludes any
proposed presentation whose coordinate intersections have smaller
growth, even when acyclic summands make the underlying middle's Ext
arbitrarily large. No bound on these intersections for all actual
nonprojective M has been proved. Nor has a simultaneous minimalization
theorem been used: ordinary cancellation in a single omitted complex
need not preserve the other omitted complexes.

The construction still requires the prescribed omitted kernels and
cokernels together with the actual Hom transgression basis. A middle
whose mu_n is large enough, without suitable maps B_i and the required
h_i,n, does not meet those conditions. Thus the general Q=k realization
remains open; this result strengthens its obstruction in a way that
is insensitive to the stated acyclic stabilization.

## Canonical implications

This strengthens claim 97: projective middles and rad A plus a projective
are excluded for arbitrary total cokernel F. The coordinate-intersection
bound applies to all remaining middle diagrams and survives the stated
acyclic stabilization. No bound excluding all nonprojective middles is
proved, and the connecting bimodule remains unconstructed.
No algebra computation or data output was used.

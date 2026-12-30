# Domain subspaces and the two-head comparison

Date: 2026-10-25T04:06:37+09:00
Agent: /root. Status: proved/agent at the argument scope below;
not independently audited or owner-checked. Current fixed source over Q, as specified in the [cyclic-domain construction](2026-10-25-034759-cyclic-domain-cuts-have-an-exact-incidence-corrected-cartan-factor.md).

Let 0!=V_a subset D_(i_a) be an arbitrary vector subspace, r_a=dim V_a.
Set N_a=e_(i_a)B/(ann(V_a) tensor K). Its ordinary restriction is
P_(i_a)+Hom_Q(V_a,K), with action p theta(v)=theta(vp). The action image
is the full Hom(V_a,K), the ordinary quotient is P_i, and its annihilator
is C_a+K^r_a, C_a={p:V_a p=0}. Its B-top is the vertex simple, hence
N_a is split indecomposable. It is noninflated and distinct from E.

The induced-projective adjunction identifies N_a->E with U_i+V_a.
For E->N_a the full rank-one equations give a functional lambda on V_a
and b:D->P_i with v b(w)=lambda(v)w. A nonzero lambda would split D
from P_i, impossible since D has top S0+S2². Therefore every E->N_a
is annihilator-valued and the entire space is Hom_R(W+D,C_a+K^r_a).

For the mutual space let Q_ab be the dimension of the space of maps
V_b->V_a, v->vp, realized by p in (P_(i_b))_(i_a) with V_b p subset V_a.
Then h(N_a,N_b)=dim(C_b)_(i_a)+r_b dim K_(i_a)+Q_ab. Indeed this is
exactly the descent condition through ann(V_a) tensor K, and its kernel
in the p coordinates is (C_b)_(i_a). The K corrections are arbitrary.

Retain a pairwise nonisomorphic list, so the Hom matrix is basic. In the
old/new full matrix subtract old row P_(i_a) from row N_a. Its old part
is r_a e_E^tr. Add r_a times row_Z-row_P1+row_P0, whose old part is
-r_a e_E^tr. The new block is therefore

    S_ab=Q_ab+r_a*(delta(C_b)-r_b),
    det End(G+sum N_a)=(d-m-2) det S.

No inverse is used, including m=d-2. This contains both the full induced
projective and cyclic-cut formulas. No Hom-basis computation is used.

## V=span(c,d) at vertex two

Here r=2. Its annihilator C_V is C2=J_Q+S2_z, Q=ker L_f intersect
ker L_h, by the earlier exact induced annihilator computation (z notin hT).
Thus delta(C_V)=1. A p in e2Re2 carrying V into itself has only its
scalar identity action on V: radical images are coefficient-valued and
can belong to V only if zero. Consequently Q_11=1 and the new factor
is 1+2*(1-2)=-1. The seven-object algebra has determinant m+2-d,
negative unit at m=d-3. No finite-global-dimension assertion follows.

There are two operator maps beta_c,beta_d:N_V->E, taking respectively
(p,kc,kd) to (kc,cp) and (kd,dp). The map
C_A+N_V^(2n)->C, n=m+1, given by these two maps in each coordinate and
the C_A inclusion, is full under Hom from G+N_V. It need not be epic:
its second image is (cR+dR)^n. Every N_V map into C has a generator's
second coordinate in span(c,d), so beta_c,beta_d exhaust it; the residual
map is annihilator-valued. Old source maps already land in C_A.

Its ordinary kernel has coordinates (L_cd+K^4)^n. Here
L_cd=ker[P2+P2->D,(pc,pd)->cpc+dpd]. The old L_D coordinates give

    L_cd=X+Jrest+S2_z,
    (pc,pd)=(j-h eta+t z,eta).

The four K actions in order (first copy c,d; second copy c,d) are

    (-theta(h eta), theta(h j), theta(f eta), theta(h eta)).

The selected first and fourth coordinates sum to zero, so an inflated
K splits. A shear identifies the remaining kernel as

    K+S2_z+T_Xpair+T_J,
    T_Xpair=X+K², action eta->(theta(f eta),theta(h eta)),
    T_J=Jrest+K, action j->theta(hj).

All maps from the retained generator into these two active terms are
annihilator-valued. For E, each scalar component would require a right
inverse to a coefficient-image map onto D, which has independent c,d
heads and is not such an image. For N_V the possible coefficient images
must belong to span(c,d), so they vanish. Their annihilators are
(C2+K²) and (J_Q+K). Hence the represented comparison kernel is

    H(2 J_Q+2 S2+K³)^n.

Under finite projective dimensions write a=pd HA, r=pd HR0=pd HK,
u=pd HU. The retained ordinary full covers still imply r>=a+1>=2,
u=pd HX+1>=r+2 and pd HCA=u; the minimal E^n->A gives pd HC=a-1.
The comparison therefore forces pd HJ_Q=u. The graded constructing
companion [AUGMENTATION-ZERO-ROW-COVER.md](2026-10-25-040637-augmentation-zero-coefficient-rows-have-an-explicit-full-cover.md) gives an exact full cover with
kernel R0+B01^(dimQ-1)+S2, so pd HJ_Q<=pd HX=u-1. Contradiction.
This closes the specified subspace addition for every positive m.

The argument does not cover deleting inflated projectives, including
the current eight-object source with P0 removed.

## Provenance

Promoted by /root from the constructing proof. Original SHA256: `7618e6bee229a34f14602948ddbd00f2f5bf830ff18e995f9635cead88548cc9`. No independent mathematical audit was performed.

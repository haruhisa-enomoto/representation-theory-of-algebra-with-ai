# Actual annihilators of the induced projectives

Date: 2026-10-25T03:44:00+09:00
Agent: `/root/field_reductions`.
Coauthor construction: `/root` proposed adjoining the actual induced
projectives and supplied the ensuing Schur reduction; the evaluator
operator border is separately owned by `/root/geometric_orientation`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
Only the final scalar determinant expansion uses exact arithmetic.

## 1. Modules and the annihilator identity

Use the current identity-domain host

    D=A_C=A/kz_2,       K=B_b,
    M=Hom_k(D,K),       B=R semidirect M,
    G=R+Z+S2+E,

with E=U_r+D from the constructing note
[IDENTITY-DOMAIN-HOM-AND-LOOPLESS-EVALUATOR.md](2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md).
The three actual B-projectives are F_i=e_iB. Their ordinary restrictions
and actions are

    F_i=P_i+Hom_k(D_i,K),
    (p,m)theta=(0,p theta),
    (p theta)(d)=theta(dp).                              (1)

Here d=dim T=318351, s=dim fT=297, and

    n=(dim D_0,dim D_1,dim D_2)=(s,s,s+1).

Let J_D=Ann_R(D), the actual two-sided annihilator ideal, and put
C_i=e_i J_D. Since all k-linear maps D->K occur and K is nonzero,
equation (1) gives

    ann_M F_i=C_i + Hom_k(D_i,K)
             =C_i + K^(n_i)                            (2)

as an actual inflated R-module direct sum. A vector p belongs to
C_i precisely when Dp=0. Thus maps from any inflated source Y are

    Hom_B(Y,F_i)=Hom_R(Y,C_i)+Hom_R(Y,K)^(n_i).            (3)

The computations below determine the modules C_i themselves, rather
than replacing (2) by a dimension assertion.

## 2. The first two annihilator rows

The D_0 and D_1 parts are fT coefficient rows. At the final vertex
the row is fT/kz, and the additional heads c,d have coefficient
multipliers f,h. The action of the directed maps a',c,d on a row
vector t is respectively t,tx,ty, followed by the final cut.

No nonzero scalar combination of these three operators vanishes
on the whole fT modulo kz. Indeed, suppose

    A*t+C*t*x+D0*t*y in kz for every t in fT.

Taking t=f gives A=0. Take t=z*x0inv, where x0inv is the inverse
of x on 1-f. The actual encoding proves z*x0inv*y is not in kz,
so D0=0. Finally right multiplication by x on fT has rank s-1>1,
so C=0. The needed reserved-column fact is the constructing result
in [ONE-LINE-SOCLE-CUT-AND-Z-MAP.md](2026-10-25-013222-one-coefficient-socle-cut-creates-exactly-one-new-path-carrier-map.md).

It follows that

    C_0=J0 + k b + k ba',
    C_1=J1.                                             (4)

The first is a genuine nonsplit row extension, with the inherited
actions b a'=ba', b J(t)=J0(xt), b c=J02(1), b d=J02(y), and
ba' J(t)=J0(xt). Its dimension vector is (d,d+1,d+1).
The second is the full coefficient row (T,T,T), of dimension
vector (d,d,d). The primitive identities, a, and the remaining
directed terminal combinations do not annihilate D.

## 3. The third annihilator row and the exact hT image

Define the right T-module

    Q={t in T:ft=0 and ht=0}.                            (5)

At coefficient positions (2,0) and (2,1), annihilation of the two
D heads requires exactly the two equations in (5). Such a t already
belongs to I, so the ambient I restriction at (2,0) adds nothing.
At (2,2), the necessary and sufficient conditions instead are

    ft in kz,       ht in kz.                            (6)

The actual element z does not belong to the right ideal hT. To see
this at the original Gamma69 source, h:P0->Q_f is its chain quotient.
The image of postcomposition with h is one-dimensional at each of
the P0,P1,P2 source objects, represented by h,ha,haa'. It is zero
at J_e, Z and Q_f. At Z, every map Z->P0 is coefficient-valued,
so h kills it, while the actual radical-chain inclusion Z->Q_f is
nonzero. At Q_f, maps into P0 are also coefficient-valued and killed
by h. The new one-point vertex contributes no column to fT.

After the specified amplification, therefore,

    dim hT=3*74=222.                                    (7)

The encoded z=fy has a nonzero entry in a Z source-copy corner,
where hT is zero. This proves z notin hT by an actual corner map,
not by comparing dimensions.

Since hf=0 and hz=0, (6) now implies ht=0 and permits exactly
t=alpha*z+q with q in Q. Consequently

    C_2=J_Q + S2_z,
    J_Q=(Q,Q,Q).                                        (8)

The extra terminal z line is a literal R-direct summand: Q is a
right T-ideal, its row is stable under x,y, and all coefficient
ideal products are zero. There is no directed e2 head in C_2.

The right-linear map t->(ft,ht) has image fT+hT in the separate
two coordinates. The fT coordinate is obtained from fT, and hT
from (1-f)T. Thus, writing b=s+dim hT=519,

    dim Q=d-b=317832,
    dimvec C_2=(d-b,d-b,d-b+1).                          (9)

One may also write Q=(1-f-e_p)T plus the actual kernel of
h:e_pT->fT, where e_p is the chosen P0 copy supporting h. No
projectivity of that latter kernel is asserted here.

## 4. Inflated-source maps and all corresponding columns

The unique augmentation-socle vector zeta lies in Q: its left
support is the new vertex g, so f zeta=h zeta=0. Hence the usual
Z coefficient chain occurs in every C_i. There are no other Z
maps. For C_0 a directed b image would have nonzero coefficient
multiplier x, so it is impossible; all remaining parameters are
coefficient vectors annihilated by right x and y. For C_1 and
J_Q the same coefficient condition leaves just k zeta; Z has no
map to the additional S2 in (8). Therefore

    h(Z,C_i)=1 for all i,
    delta(C_0),delta(C_1),delta(C_2)=(0,1,1).              (10)

The terminal socles are equally literal:

    h(S2,C_0)=d,       h(S2,C_1)=d,
    h(S2,C_2)=d-b+1.                                    (11)

The directed ba' vector in C_0 is not a socle vector, because its
coefficient multiplier is x!=0. All the other spaces in (11) are
coefficient-terminal rows, with the extra z line in (8).

Let c_ij be the j-th component of dimvec C_i. The known kernel
K=B_b has dimvec (d,d+2,d+5), h(Z,K)=1 and h(S2,K)=d+1.
Equation (3) gives the complete inflated part of each new Cartan
column:

    h(P_j,F_i)=c_ij+n_i*(d,d+2,d+5)_j,
    h(Z,F_i)=1+n_i,
    h(S2,F_i)=h(S2,C_i)+n_i*(d+1).                      (12)

The E->F_i entries require the additional operator argument and
are separately constructed by the geometric agent. They are not
deduced from (12).

## 5. The induced projectives are new split basic summands

The corner e_iBe_i has square-zero ideal e_iMe_i and quotient
e_iRe_i, which is split local. Thus each F_i is split indecomposable.
They have different ordinary vertex-simple tops, so are pairwise
nonisomorphic. Each F_iM=e_iM is nonzero because n_i>0 and K!=0;
therefore none is isomorphic to any inflated retained object.

Finally E has B-top

    top_B(E)=S0^2 + S2^(m+4),

computed from the actual quotient W_m+A_C. It cannot be isomorphic
to any F_i, whose top is a single vertex simple. Thus adjoining
these three objects to G gives an actual basic nine-object list.

## 6. The quotient Cartan and the specified all-projective gate

Subtracting (4), (8) from the old ordinary projective dimensions
gives the three right projectives over R/J_D:

    dimvec(P0/C0)=(1,1,3),
    dimvec(P1/C1)=(0,1,3),
    dimvec(P2/C2)=(b-1,b,b).

Thus its source-Hom Cartan matrix is exactly

    C_(R/J_D)=[1,0,b-1; 1,1,b; 3,3,b].                  (13)

The parent supplies the induced-projective Schur reduction: after
eliminating the old generator, the added three-object block is

    C_(R/J_D)+n*a,
    n=(s,s,s+1)^tr,
    a=(delta(C_i)-n_i)_i=(-s,1-s,-s).                    (14)

Using (13)--(14), exact scalar expansion gives

    det(C_(R/J_D)+n*a)=bs-2b+2s^2+s-1=329819.             (15)

The old actual Cartan determinant is -1 at the selected identity-source
m=d-1. Therefore this specified simultaneous adjunction of all
three F_i has determinant -329819 and cannot have finite global
dimension. Equation (15) is arithmetic on the proved annihilator
modules and the parent's Schur formula; it is independent of the
separately owned E->F_i operator counts. No conclusion about other
generator replacements is inferred here.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `ff7d2ed929779a49a922fc32116582545b41f3d63554b29f7be408cfd521a2e7`. No independent mathematical audit was performed.

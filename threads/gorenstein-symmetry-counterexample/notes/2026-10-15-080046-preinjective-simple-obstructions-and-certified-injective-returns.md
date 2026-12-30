# Preinjective simple obstructions and certified injective returns

Date: 2026-10-15T08:00:46+09:00
Agent: /root
Status: proved/agent for the structural statements; verified-computationally
for the four displayed splittings over GF(5). Not independently audited or
owner-checked.
Scope: all higher-preinjective contexts of claim127, a more general simple
obstruction, and the two explicit 67-dimensional inputs from the finite-source
note. No GSC counterexample or qualifying finite regular side is obtained.

## 1. A simple obstruction independent of the right coefficient

Use the base and crossed context of
[claim127's finite-source construction](2026-10-15-074447-finite-preinjective-sources-and-an-intermediate-rank-context.md).
There is a useful extension of the regular-row kernel argument of
[assistant (pi)](2026-10-15-062537-regular-row-kernel-quotients-and-the-singular-lift-obstruction.md).
That argument is used at its recorded evidence level; the generalized maps
below are new constructing-agent work, not an independent audit.

In fact let the left factor have spaces U at 0 and V at 1, left maps
A_0,A_1:V->U, and bL=0. Suppose

    (A_0,A_1):V direct_sum V -> U is onto,
    F=ker(A_0,A_1) is nonzero.

Let N be any NONZERO finite right B-module and K=L tensor N. Every
compatible crossed lift with image k a_1b gives

    pd_A S_0=pd_A F_0=infinity.                           (1)

Here S_0 and F_0 are the upper and lower vertex-0 simples. In particular
(1) holds for every higher left preinjective, every right action, and every
primitive lift. It does not by itself put these simples into an injective
resolution and therefore does not exclude all such contexts from GSC.

Write Q_i=e_iA and P_i=f_iA, and use lower arrows c_i,d, forward bridges
g,tau, and primitive reverse arrow x. Thus

    gc_i=a_i tau, tau d=bg, gx=a_1b, xg=c_1d.

An overbar denotes upper inflation of a right B-module. Set
T=F tensor N, regarded as an actual right B-module.

### The two ordinary kernels

The cover (a_0,a_1,g):Q_1^2 direct_sum P_0->rad Q_0 gives

    Omega^2 S_0 is isomorphic to Omega F_0.               (2)

The isomorphism from rad P_0 sends

    x   |-> (0,-b,x),
    c_0 |-> (-tau,0,c_0),
    c_1 |-> (0,-tau,c_1),
    z   |-> (0,0,z) for z in U tensor N.

These respect every action, using the bridge identities and bL=0.
Projection to the last coordinate is injective, and the ordinary coordinates
in the kernel are determined by that last coordinate. Surjectivity of
(A_0,A_1) ensures that x,c_0,c_1 generate rad P_0. Thus the stated maps
are minimal projective covers and (2) follows.

Write x a_i=u_i in U tensor Ne_1. Choose
Z_i=(z_i0,z_i1) in (V direct_sum V) tensor Ne_1 with
(A_0,A_1)Z_i=u_i. In the kernel Z=Omega^2 F_0 of

    (x,c_0,c_1):Q_0 direct_sum P_1^2 -> rad P_0,

the vectors eta_i=(a_i,-z_i0,-z_i1) give an injection Q_1^2->Z.
Their first coordinates a_iQ_1 are disjoint copies of Q_1. Define

    sigma:T->Z,       sigma(z)=(0,z),
    G=(g,0,-d),
    t=(z_10 b,z_11 b-bx) in F tensor Ne_0.

The compatibility a_1(bx)=(xa_1)b puts t in T, and t is a socle
vector because ba_i=0 and (bx)a_i=b(xa_i)=0. The actual products are

    Gc_i=eta_i tau,       GK=0,
    Gx=eta_1 b+sigma(t).

The quotient of Z by Q_1^2 is consequently the module W_t with upper
part bar T, one lower generator y at f_0, and sole additional action

    yx=t.

This proves exact sequences

    0 -> Q_1^2 -> Omega^2 F_0 -> W_t -> 0,
    0 -> bar T -> W_t -> F_0 -> 0.                       (3)

The description is exhaustive: dim Z=9+(2 dim V-dim U)dim N,
whereas dim Q_1^2=8 and dim W_t=1+dim T.

### Both possible positions of the extension vector

Assume pd F_0=d is finite. It is positive because P_0 is not simple,
and d cannot be one because (3) has the nonzero submodule Q_1^2 in
Omega^2 F_0. Hence d>=2, and

    pd W_t <= max(d-2,1).                                (4)

If t belongs to Tb, choose q in Te_1 with qb=t. There is a retraction
rho:Z->bar T determined on its upper coordinates by

    rho sigma=1_T,       rho(eta_0)=0, rho(eta_1)=-q,

and zero on its lower coordinates. The upper coordinates are the direct
vector-space sum of sigma(T) and the eta_i-generated upper parts.
The b-action is respected by qb=t. The remaining check is Gx: its
image is -qb+t=0. Products from eta_i tau and eta_i bg into the upper
part vanish, and all forward bridges map to zero in bar T. Thus rho
is A-linear and T splits from Omega^2 F_0. Consequently pd T<=d-2.
The second sequence in (3) and (4) imply pd F_0<=d-1, a contradiction.

If t does not belong to Tb, then kt is a simple direct summand of T:
(rad T)e_0=Tb and t is a socle vector. Write T=kt direct_sum T'.
The actual module W_t splits as X direct_sum bar T', where X has
one-dimensional spaces at f_0 and e_0 and nonzero x between them.
Its minimal covers are P_0 followed by P_1^2 with maps c_0,c_1, and

    Omega^2 X is isomorphic to bar T.                    (5)

Indeed their lower S-parts map injectively, and their negative kernel
is exactly F tensor N. Finiteness in (4) would make T and S_0 perfect.
Equation (2) gives pd S_0=d+1; since S_0 splits from T, (5) gives

    pd W_t >= pd X = 2+pd T >= d+3,

contrary to (4). This proves (1) over every field.

## 2. An Euler obstruction for the right coefficient itself

For the preinjective L of dimension (ell,ell+1), put u=ell, v=ell+1,
r=dim Ne_0 and s=dim Ne_1. If r!=s, then

    pd_A(bar N)=infinity.                                (6)

This concerns the entire coefficient N, independently of any splitting
into simples. Its proof uses the ordinary projectives, whose vectors in
vertex order (e_0,e_1,f_0,f_1) are

    Q_0: (3,2,3,2),       Q_1: (1,1,1,1),
    P_0: (1+ur,us,3,2),   P_1: (vr,vs,1,1).

A finite projective resolution of bar N would express (r,s,0,0) as an
INTEGRAL linear combination q_0 Q_0+q_1 Q_1+p_0 P_0+p_1 P_1.
The lower coordinates force p_i=-q_i. The upper coordinates then give

    (r,s)=(q_0,q_1) [[2-ur,2-us],[1-vr,1-vs]].

The displayed matrix has determinant (2v-u)(r-s). When r!=s it is
invertible and forces

    q_0=1/(ell+2),       q_1=-2/(ell+2),

which are not integers. This proves (6). In particular a finite upper
coefficient in this construction must have balanced vertex dimensions.
The existing C_ell has balanced dimensions, consistently with its pd two.

## 3. Two actual injective returns

For EACH of the two GF(5) inputs in Section 4 of the
[67-dimensional construction](2026-10-15-074447-finite-preinjective-sources-and-an-intermediate-rank-context.md),
exact module maps now certify

    S_0 is a direct summand of Omega^3 S_0,
    S_0 is a direct summand of Omega^3 I_1,
    I_1=D(Ae_1).                                         (7)

The respective third syzygies have dimension vectors (22,18,3,2) and
(182,146,8,7). Each splitting is stored as a section and retraction whose
composition is the identity on S_0. Thus (7), or (1) together with the
second splitting, proves pd I_1=infinity. Therefore id(_A A)=infinity.
The sincere-right-socle argument already gives id(A_A)=infinity for
these inputs. Both tested algebras are excluded.

This conclusion is not inferred from a finite nonprojective prefix.
It also does not quantify over other parameters of the 67-dimensional
family. The exact inputs, reconstruction, generation and verification
commands, backend version and local certificate are in the
[computational manifest](../../../results/gorenstein-symmetry-counterexample/preinjective67-recurring-simples.md).

## Canonical implications

Extend claim127 by the universal simple obstruction and the unbalanced
coefficient obstruction (6). Replace the two formerly unresolved GF(5)
points by the certified both-infinite conclusion. Keep the full
intermediate-rank family open: finite right dg dual perfection, or finite
left ordinary regular injective dimension, remains unconstructed.

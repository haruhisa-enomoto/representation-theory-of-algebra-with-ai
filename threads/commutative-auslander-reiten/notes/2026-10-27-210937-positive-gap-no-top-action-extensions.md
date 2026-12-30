# No-top-generation actions: exact cocycles and the remaining rank-nine case

Date: 2026-10-27T21:09:37.965352+09:00
Agent: /root/dg_realization, with /root contributing the monogenic calibration; promoted by /root.

Date: 2026-10-27. Constructing agent: `/root/dg_realization`.
Status: `proved/agent`, not independently audited or owner-checked.

This note treats the branch in which every extra radical action has
zero top-generating component r. It constructs simultaneous action
deformations that satisfy every relation of the acting algebra. The
argument does not infer simultaneous lifting from separate endomorphism
lifts, and it does not need to lift coefficient Ext classes.

The bounds below exclude every action in this branch except the precise
case

    e=h=3,   rank(soc_B N -> ((soc B)f)^3)=9.          (1)

That remaining rank condition is realized by three of the supplied
endomorphisms. It is not dismissed by a dimension estimate.

## 1. Supplied module and notation

Let F=Q(a), with a transcendental. Use the coefficient ring and module
of canonical notes

* `2026-10-27-203124-positive-initial-betti-gap.md`, by structural_route;
* `2026-10-27-203658-initial-gap-endomorphisms-and-actions.md`, by
  canonical_engineering, with the highest-Ext count supplied by root.

The ring is

    B=F[v,x,y,z]/(v^2,z^2,xy,vx+2xz,vy+yz,vx+y^2,vy-x^2).

The module N is the stated 20-dimensional universal extension
0->Bf->N->C->0, is projective-free, and has all positive Ext_B(N,B)
zero. We use these accepted constructing inputs without a new audit.

Put

    T=N/m_B N=F f direct_sum V,        dim T=4, dim V=3,
    A=(B_1)f,                         dim A=4,
    U=N_1=soc_B N,                    dim U=12,
    D=(soc B)f subset U,              dim D=3.

Thus N_0=A direct_sum V, N_(−1)=F f, and U/D=C_1 has dimension nine.
Write

    H=Hom_B(C,B)_1,  dim H=4.

For phi in H, the corresponding endomorphism H_phi kills f and Bf,
sends u_j to phi_j f in A, and restricts on U to a map

    h_phi:U -> D.

All products of two H_phi vanish. The supplied End profile is
5,43,12 in degrees 0,1,2, with no negative degrees.

Let R be a finite commutative local F-algebra containing B and acting
on N compatibly. Its residue field is F: the action factors through
the local algebra End_B(N), whose residue is F. Finite B-freeness is
allowed but is not needed for the two principal bounds.

Assume that the action of every element of rad R has r=0, where r is
the V-component of the degree-one image of f. This means that every
radical action maps N into m_B N. In particular

    (rad R)N=m_B N.

We retain all degree-two maps f->U; their images can leave Bf. Thus
no invariance of the embedded free module is being assumed.

## 2. Exact normal form and multiplication

Subtract a scalar multiplication by an element of B_1 from each
radical operator so that its degree-one image of f has no A-component.
Every resulting operator then has the unique form

    T_i=H_(phi_i)+K_i,    K_i in Hom_F(T,U),           (2)

where K_i kills m_B N. Indeed its value on f is the arbitrary
degree-two image in U, and its values on V are the arbitrary
degree-one images in U. These assignments are B-linear because U
is the B-socle.

The multiplication rules are

    H_phi H_psi=0,   K_i K_j=0,   K_i H_phi=0,
    H_phi K_i=h_phi K_i in Q:=Hom_F(T,D).             (3)

Consequently the commuting condition is exactly

    h_i K_j=h_j K_i for all i,j,  h_i=h_(phi_i).      (4)

All products land in Q, which is killed on both sides by every
radical action in this branch. Multiplication by B_1 commutes with
all the operators because they are B-linear; those scalar operators
were only subtracted to expose (2), not discarded from R.

For later gauges, every B-endomorphism with r=0 decomposes as a
scalar, scalar multiplication by an element of B_1, an element of H,
and an arbitrary member of Hom_F(T,U). Its commutator with (2)
therefore has values in Q and is

    [H_psi+K,T_i]=h_psi K_i-h_i K.                  (5)

This normal form incorporates the degree-two correction explicitly.

## 3. Actual action deformations from the relative cotangent space

Set

    E=rad R/((rad R)^2+m_B R),   e=dim_F E,
    Phi=span_F{phi_i},                         h=dim Phi,
    h_stack:U -> D^h,                          t=rank h_stack,
    U0=ker h_stack.

Here m_B R can equivalently be replaced by m_B in the denominator,
since their difference is contained in (rad R)^2. The H-component
of a radical product is zero, and elements of m_B have zero
H-component, so it factors through E. Thus

    h<=e,  h<=4,  t<=min(3h,9),  D subset U0,
    dim U0=12-t.                                   (6)

Every endomorphism in

    J=Hom_F(T,U0)

is annihilated on both sides by rad R. On the target side, B_1 kills
U and H_phi kills U0; K_i kills U. On the source side, each radical
operator has image in m_B N, which J kills.

Therefore every F-linear map delta:E->J is an actual B-linear
derivation R->End_F(N), where R acts on J through its residue field
on both sides. It yields an action on N tensor_F F[epsilon]/epsilon^2
by

    rho_delta(r)=rho(r)+epsilon delta(r).             (7)

The Leibniz identity holds for all r,s because delta vanishes on
radical products, while the radical annihilates J on either side.
Thus every multiplication relation of R holds in (7), including
arbitrary higher relations of a finite B-free presentation. These
are simultaneous action deformations with the coefficient B-action
fixed.

Two such infinitesimal actions define the same split-B extension
class only if their difference is an inner derivation [Z,rho(-)]
with Z in End_B(N). Hence dimension estimates on these explicit
derivations give genuine lower bounds for Ext_R^1(N,N).

## 4. The common-socle bound

Project the values of (7) to U/D. Since D subset U0, the projected
cocycle space has dimension

    e*dim T*dim(U0/D)=4e(9-t).                       (8)

The projection of an inner commutator to U/D depends only on the
three coordinates r_Z in V of Z. Indeed every Z with r_Z=0 has
commutator (5), whose image lies in D. The full End algebra has
only these three additional coordinates outside that normal form.
Thus the projected inner space has dimension at most three. It
follows that

    dim_F Ext_R^1(N,N) >= 4e(9-t)-3.                 (9)

We use (9) when t<9 and e>=1, when its right side is positive.
In particular every action with t<9 is nonrigid, regardless of
B-freeness or relative Frobenius properties of R.

This argument does not require every inner commutator to take values
in J. Restrict to those that do. Their projected space remains of
dimension at most three, so the quotient of the projected cocycles
by that space gives the stated lower bound.

For h=0 the same result gives Ext_R^1 dimension at least 36e-3.
Keeping the full J rather than projecting gives the stronger
48e-7 bound: inner commutators depend only on the four H-coordinates
and three r_Z-coordinates, since the other positive-degree gauges
commute with every K_i. The latter observation agrees with the
parallel action-cocycle development by root and canonical_engineering.

## 5. The D-valued bound

Assume h>0 and use only Q=Hom_F(T,D) as the derivation target. It has
dimension twelve, so this supplies 12e cocycles.

If a B-endomorphism Z has commutator with every action taking values
in Q, then r_Z=0. To see this, project its commutator with an action
having nonzero H-component to C on the three generators V. The
result is the tensor r_Z tensor phi. The supplied injection

    V tensor H -> Hom_B(C,C)_1

from canonical note 203658 forces r_Z=0. The K corrections contribute
no such component on V.

Thus all relevant gauges have form (5). The K-gauges contribute at
most 4t dimensions: their values are obtained by applying h_stack
independently to each of the four columns of K. Modulo those gauges,
the H-gauges contribute at most 4-h dimensions. Indeed if psi lies
in Phi, choose the same linear combination of the K_i; commutativity
(4) makes the corresponding combination H_psi+K an actual centralizer
element. Its H-gauge is therefore already represented by a K-gauge.
Consequently

    dim_F Ext_R^1(N,N) >= 12e-4t-(4-h),    h>0.       (10)

This is a second bound, independent of (9). For h=4 it is at least
12, since e>=4 and t<=9. If t=9,h=3 and e>=4, it is at least 11.
Together (9)--(10) exclude every case with e>=1 except (1).

If e=0, relative Nakayama gives R=B: the finite local fiber R/m_B R
has embedding dimension zero and residue F, so 1 generates R as a
B-module; B is injective in R. The supplied 19-dimensional
Ext_B^1(N,N)_0 therefore gives nonrigidity in this case as well.

An independent monogenic calibration, proposed by root, applies if
R is B-free and e=1. Its fiber is F[t]/t^l; a lift of t gives a
B-basis 1,t,...,t^(l-1), hence R=B[t]/(g) for a monic g. Canonical
claim 51 then gives Ext_R^1 dimension at least 19, because the entire
End_B(N) radical annihilates the nineteen highest coefficient Ext
classes. This calibration is not needed for (9), which already
excludes e=1 without a B-free hypothesis.

## 6. The rank-nine residual exists

The remaining condition is not empty even at the level of a finite
B-free action. Use the explicit rows phi_1,phi_3,phi_4 from note
203658, and let Phi be their three-dimensional span. Their stacked
map U/D=C_1 -> D^3 is invertible over F.

Here is a scalar elimination proving this last assertion from the
given multiplication table; it is not a numerical specialization.
Use xV,yV,zV as the nine coordinates of C_1, denoted X_j,Y_j,Z_j,
and put k=21+24a, l=7(5-16a). The vx,vy,vz coordinates of the three
maps are

    h_1:
       ( (7/2)X_3-3Z_1, 6X_1+6Y_3, Z_3 ),
    h_3:
       ( (5k/2)X_2-228Y_1-(l/2)Z_3,
         lX_3+4kY_2-228Z_1, kZ_2 ),
    h_4:
       ( -6X_1-(a+4)Z_2-(2-a)Y_3,
         -6Y_1+2(a+4)X_2-(2-a)Z_3, -6Z_1 ).          (11)

If all entries vanish, the last coordinates force Z_1=Z_2=Z_3=0.
Then h_1 forces X_3=0 and Y_3=-X_1; h_3 gives Y_2=0 and
Y_1=5kX_2/456. The first coordinate of h_4 yields
(a+4)X_1=0, and its second gives

    (32a+503)X_2/76=0.

Transcendence of a makes all these scalars nonzero. Hence every
coordinate is zero, proving t=9 without an all-degree rational
specialization claim.

For a concrete finite B-free action realizing (1), take

    R0=B tensor_F F[t_1,t_2,t_3]/(t_1,t_2,t_3)^2,

and let the three variables act by H_(phi_1),H_(phi_3),H_(phi_4).
All required products are zero by H^2=0. This has e=h=3 and t=9.
No regular-target Ext assertion over this larger R0 is made here.

The saturation of the cocycle argument is exact in the residual:
h_stack:U->D^3 is onto, so the K-gauges already cover all Q-valued
relative derivations, column by column. Thus merely enlarging the
same D-valued cocycle count cannot settle (1). A coefficient
deformation, other action degree, or regular-target argument is
needed. The remaining interface is preserved in the accompanying paused handoff.

## Scope

The results apply to arbitrary numbers of extra generators and all
higher corrections in the all-r=0 branch. They do not discard the
degree-two f->U maps or assume that Bf is action-invariant. Every
cocycle used above satisfies the full multiplication law of R.
The source all-degree regular-Ext result remains over Q(a); the
new scalar calculation (11) has that same field scope. No native
calculation, canonical edit, commit or data artifact was produced.

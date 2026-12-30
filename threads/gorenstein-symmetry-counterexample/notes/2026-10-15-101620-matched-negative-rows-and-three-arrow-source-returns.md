# Matched negative rows and three-arrow source returns

Date: 2026-10-15T10:16:20+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: necessary finite-side tests with an invertible right arrow, a general
unpaired-arrow syzygy projection, and two uniform coupled-family exclusions.
No finite regular side or GSC counterexample is obtained.

## 0. The primitive normalization and a correction

Whenever right a_0:Ke_0->Ke_1 is invertible, every primitive lift x
of the paired path can be normalized in one step. Let

    y=(right a_0)^(-1)(xa_0),       x'=x-y.

Here xa_0 and bx belong to K. Since right a_0 commutes with the left
b-action, (by)a_0=b(xa_0)=(bx)a_0. Its injectivity gives by=bx.
Thus bx'=x'a_0=0. Afterwards b(x'a_i)=0, so every remaining primitive
right arrow value lies in ker(left b).

This replaces an incorrect sentence in Section 5 of
[the preceding note](2026-10-15-095755-regular-pencils-and-surviving-largest-jordan-blocks.md):
right b=0 does not by itself force a_i(bx)=0 for an unpaired a_i.
Those left products cannot be identified with x(a_i b) by the Peiffer
identity. The one-step argument above proves the same normalized form
and retains every claimed primitive lift. No theorem or computational
certificate is withdrawn.

## 1. The negative rows must match as actual right modules

Use the base of claim131 with m>=2 forward arrows, one reverse arrow b,
and pairing image k a_(m-1)b. Assume right a_0:Ke_0->Ke_1 is invertible
and bK!=0. Its theorem already gives id(A_A)=infinity. Identify the
columns with H=Ke_0, put u=dim e_0H and v=dim e_1H, and define the
actual RIGHT B-modules

    V=e_1K, W=ker(b:e_0K->e_1K).

If id(_A A) is finite, then

    u-v=m-1, soc(_B H) is supported only at 0,
    V^p is isomorphic to W^q for some positive integers p,q.    (1)

The last assertion concerns the full right actions, not just dimensions.

The proof of the two-arrow necessary condition in
[the preceding note](2026-10-15-095755-regular-pencils-and-surviving-largest-jordan-blocks.md)
extends through its lowest-block argument. The right dg projective Euler
vectors are (m-u,m-u) and (1-v,1-v), while the dual has vector
(2m-2u,2-2v). Thus u-v=m-1. A sincere left socle contradicts claim131
via claim89; a socle supported only at 1 would make b injective and
u<=v. Hence the left socle is supported only at 0.

A model with no negative cells has only e_1E cells in degree zero and
e_0E cells in degree one. Its K-map is injective, so the scalar forward
matrices are jointly injective. The bottom B-kernel is supported only
at vertex 0. The K-cokernel would therefore embed in DB with its full
vertex-1 dimension two, contradicting the vertex-1 socle multiplicity
one of DB. This is the same argument for every m.

Let g<0 be the lowest cell degree. Its cells are (e_1E)^p. If q counts
the e_0E cells in degree g+1, the first K-map is injective and has image
inside W^q. Every vector of W^q is a cycle in negative total degree g,
with no possible incoming d_2. Therefore its image is exactly W^q,
proving (1). The bottom B-kernel is a sum of the vertex-0 simple and
cannot map into any K-row cohomology, which has invertible right a_0.
Thus the stacked UNPAIRED scalar matrices are injective as well.
For m=2 this recovers the stronger rank-one and regular-pencil result.

This closes the new dimension-40 coefficient with right core
V=J_2(lambda), W=J_2(lambda) direct_sum J_1(lambda), irrespective of
its coupled top actions and lifts. Equation (1) would imply both
2p=3q from dimensions and p=q from the rank of a_1-lambda a_0.
The noncommuting actions on its top do not change this contradiction.

## 2. An unpaired zero arrow exposes a whole negative row

Here the right a_0 hypothesis is unnecessary. Retain any crossed h with
image k a_(m-1)b. Suppose for an UNPAIRED index j<m-1 that

    a_j K=0, e_1K!=0, e_0 soc(_B K e_1)!=0.                  (2)

Then the upper inflation of the right B-module e_1K is an actual direct
summand of

    Omega_A^2 D(Ae_1).                                      (3)

This holds for every compatible primitive lift.

Write Q_i=e_iA, P_i=f_iA, lower arrows c_i,d, and bridges g,tau.
Select a P_0 summand in the first cover of I=D(Ae_1) corresponding to
one negative left-socle vector at f_0. The c_j vector in that coordinate
is a first-kernel f_1 top class: it acts as zero on e_1K by (2), and its
constant c_j coefficient cannot be produced by a radical action. Select
the corresponding P_1 in the second cover. Its entire negative row e_1K
lies in the second kernel, since c_j(e_1K)=0.

We show that projection to this P_1 coordinate has no ordinary d part
on the second kernel. Complete the first-kernel top basis after the
selected c_j classes, removing their c_j coordinates from every other
f_1 top vector. Remove c_jd from each f_0 top representative by subtracting
the radical vector c_j times d. Every upper top representative can only
produce the PAIRED c_(m-1)d under a bridge: the primitive x has
xg=c_(m-1)d, while every negative K element has zero bridge product.
Upper vertex-1 representatives also have zero tau product in these
selected coordinates. Consequently no other cover coordinate can
produce the selected c_jd coefficient. The selected P_1 d coefficient
must vanish in any kernel vector.

Minimality already removes its f_1 top coordinate. The projection hence
lands entirely in the negative submodule e_1K of P_1. It is A-linear and
retracts the copy above, proving (3). Unlike a projection defined on all
of rad P_1, this restricted projection need not kill bK: the ordinary d
coordinate is absent in the actual kernel. The distinction is essential.

## 3. Arbitrary coupled short strings over at least three arrows

Assume m>=3 and fix r>=1. Let H have bases p_i,w_i at 0 and v_i at 1,
with left action

    bp_i=v_i, a_0v_i=w_i, b w_i=0, a_j v_i=0 for j>=1.

Set Ke_0=Ke_1=H, right a_0=1 and b=0. Every remaining right action has
the form, for arbitrary r by r matrices C_j,T_j,

    Phi_j|_(V,W)=C_j,
    Phi_j(p)=p C_j+w T_j,       1<=j<m.                     (4)

No commutativity among these operators is assumed. Primitive lifts
normalize to bx=xa_0=0, with arbitrary xa_j in W for j>=1.
The algebra has dimension 6m+10+6r and satisfies

    id(_A A)=id(A_A)=infinity.                              (5)

Let Q be the upper right module of vector (r,r), with a_0=1,
a_j=C_j and b=0. It is the row e_1K. Since the unpaired arrow a_1
vanishes on the left, Section 2 splits Q from Omega^2 I.
We prove pd Q=infinity for every choice in (4).

All four ordinary projective vectors annihilate (1,-1,-1,1), so the
upper simple L_0 has infinite pd. Put U=e_0K. It is an extension of
Q by Q, and the actual sequence

    0 -> U -> P_0 --g--> Q_0 -> bar(e_0B) -> 0              (6)

will be used if Q is assumed perfect.

If C_(m-1) is singular, the kernel of the inflated B-cover
bar(e_0B)^r->Q has only its b-action nonzero. That map has rank
(m-2)r+rank C_(m-1), so the kernel has a direct L_0 summand of multiplicity
r-rank C_(m-1)>0. This follows equally by reducing its arrow matrix:
the unpaired relations are a_j-a_0C_j, and the paired one is
 a_(m-1)-a_0C_(m-1). If Q were perfect, so would U, bar(e_0B), and
that kernel. Its L_0 summand is the contradiction.

If C_(m-1) is invertible, the minimal cover of Omega Q is
P_0^r direct_sum Q_1^((m-1)r). The relations between g and
 a_j-a_0C_j give a map P_1^((m-1)r)->Omega^2 Q. Its lower ordinary
part is injective through the tau coordinates. Its negative map onto
W^r has blocks -1 tensor C_j; the last block is invertible. Its kernel
is Q^((m-2)r), and its remaining quotient is the p-top Q^r. Thus

    0 -> Q^((m-2)r) -> P_1^((m-1)r) -> Omega^2 Q -> Q^r -> 0. (7)

All T_j and primitive lifts disappear only in this final W quotient;
they have not been set to zero in the algebra.
If pd Q=n>=2 were finite, the image of the middle map would have pd n+1
from the first short exact sequence, but at most n-1 from the second.
For n=1 the second syzygy is zero and cannot contain that nonzero image.
The module Q is nonprojective because it has only upper support.
This proves infinite pd. Equation (3) gives the left regular infinity;
claim131 gives the right infinity, proving (5).

The dimension-40 example with m=3,r=2, C_1=E_12,C_2=E_21 and arbitrary
T_1,T_2 is therefore closed, including genuinely noncommuting operators.
Noncommutativity by itself does not remove this ordinary kernel projection.

## 4. Three-arrow preprojective cores with arbitrary paired-arrow action

Now set m=3 and ell>=2. Let V=span(v_0,...,v_(ell-1)) and
W=span(w_0,...,w_ell). Put H_0=kp direct_sum W, H_1=V, with

    bp=v_0, bW=0,
    A_0v_i=w_i, A_1v_i=w_(i+1),
    A_2:V->W arbitrary subject to A_2v_0=0.                (8)

Take Ke_0=Ke_1=H, with right a_0 invertible. Then for EVERY remaining
right action and primitive lift, both regular dimensions are infinite.
The ordinary dimension is 32+4ell.

After identifying columns, every right endomorphism is scalar on V,W.
Indeed the overlapping equations for A_0,A_1 force their common
endomorphism to be scalar: comparing the w_i expressions kills the
upper and lower off-diagonal entries of its V matrix and identifies
all diagonal entries. The b-action gives the same scalar on the p-top.
Consequently the two remaining right actions have the form

    Phi_1|_(V,W)=lambda, Phi_2|_(V,W)=mu,
    Phi_1(p)=lambda p+beta_1, Phi_2(p)=mu p+beta_2,          (9)

with beta_1,beta_2 arbitrary in W. The normalization bx=xa_0=0 leaves
arbitrary xa_1=alpha_1, xa_2=alpha_2 in W.

Let N be the upper rank-one coefficient with a_0=1,a_1=lambda,a_2=mu,
b=0. It has infinite pd. If mu=0, assuming it perfect makes U=e_0K
perfect through its N-filtration, hence bar(e_0B) perfect by (6).
The kernel of bar(e_0B)->N is

    bar(e_1B) direct_sum L_0 direct_sum L_1,

again contradicting the projective Euler obstruction for L_0.

If mu!=0, cover Omega N by P_0 direct_sum Q_1^2. The two relation
vectors give P_1^2->Omega^2 N, with negative map

    F=[A_1-lambda A_0, A_2-mu A_0]:V^2->W.

Put s=rank F. Its kernel is N^(2ell-s), with 2ell-s>=ell-1>0.
Its lower ordinary part is injective. The remaining quotient T fits

    0 -> N^(ell+1-s) -> T -> N -> 0,
    0 -> N^(2ell-s) -> P_1^2 -> Omega^2 N -> T -> 0.       (10)

The module T need not split: the coupled beta_i may survive modulo
im F. If N had finite pd n, it would still have pd T<=n. For n>=2,
the image of P_1^2 would again have pd n+1 and at most n-1. The cases
n=0,1 fail by upper support and a nonzero second-kernel image as above.
This proves pd N=infinity without imposing any rank condition on A_2.

## 5. A dimension argument gives an actual source section

In I=D(Ae_1), select the ell+1 P_0 covers corresponding to W^*.
Their first-kernel f_1 top vectors are indexed by

    R=ker(V^* <- W^* direct_sum W^* direct_sum W^*),
    (f_0,f_1,f_2) maps to sum_i A_i^* f_i.

The map is surjective because A_0 is injective, so dim R=2ell+3.
Their selected P_1 coordinates send negative vectors by

    D:V tensor R -> W tensor W^*,
    v tensor (f_i) maps to sum_i A_i v tensor f_i.

Consequently

    dim ker D >= ell(2ell+3)-(ell+1)^2 = ell^2+ell-1.

On v_0 tensor R, the images A_0v_0=w_0 and A_1v_0=w_1 are independent,
while A_2v_0=0. Its kernel therefore has dimension
ell+1-rank A_2 <=ell+1. Since ell>=2, ker D contains a vector z
outside k v_0 tensor R.

By (9), z and its a_0 mate generate a copy of N in the actual second
kernel. Choose one selected coordinate and a functional on V killing
v_0 but nonzero on the corresponding component of z. Applied to that
P_1 radical, and killing d, it is an A-linear map to N: right actions
on V are scalar, dp=v_0 is killed, and dx=0. Minimality lets it be
restricted to the full second kernel. Rescale z to make the composite
one. Thus N splits from Omega^2 I. Its infinite pd gives the left
regular infinity, and claim131 gives the right one.

This proof covers nonzero A_2 and every beta_i,alpha_i, not just the
initial zero-paired-action probe.

## 6. Computation scope and remaining construction requirement

All probes used qpa-rust 0.2.1 over exact GF(5), after the successful
preflight. They are disposable diagnostics, not the proofs above.

* three_arrow40.py completed 16 degree-five right-injective profiles for
  ell=2,A_2=0, lambda,mu in {0,1}, beta_1=w_0,beta_2=w_2, and four
  specified primitive-lift pairs. Two injectives remained nonprojective
  in each prefix; the other two had pd one and two.
* Six new summand checks used A_2v_1=w_0,w_2,w_0+w_1+w_2, lambda=1,
  mu=0,1, alpha_1=w_0,alpha_2=w_2. Each found N in Omega^2 I.
* noncommuting40.py completed 12 degree-five prefixes with V a size-two
  right Jordan block and W that block plus a simple. The module mismatch
  in Section 1, not these prefixes, excludes the whole displayed family.
* two_frame40.py completed nine degree-six profiles for Section 3 with
  m=3,r=2,C_1=E_12,C_2=E_21, three choices of T_1,T_2 and three lifts.
  Section 3 excludes all their parameters, not just those nine points.

All jobs exited zero. Scratch lives in this thread's
2026-10-15-internal-jordan-dual directory. No data/ files were produced.

A further invertible-right-arrow construction must match its negative
rows as right modules and supply the missing finite LEFT dual. If an
unpaired arrow exposes a row by (3), that actual row must be perfect.
A candidate outside these conditions may instead avoid the projection.
The two-arrow unique-largest-block boundary remains open on its finite
LEFT side. These are unresolved construction tasks, not finite-side claims.

## Canonical implications

Strengthen claim131 by the actual right-module matching condition (1).
Record the unpaired-arrow source projection and its fully coupled
short-string consequence, and the independent three-arrow preprojective
family with arbitrary paired action. Close the new matched-column and
noncommuting diagnostic proposals at the scope actually proved.
Keep the goal active: no qualifying finite regular side is established.

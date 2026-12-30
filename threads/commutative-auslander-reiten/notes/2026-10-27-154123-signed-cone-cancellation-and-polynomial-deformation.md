# Signed cone interactions: the first unweighted terms cancel

Date: 2026-10-27 15:41:23 JST
Agent: /root/dg_realization and /root, with the constructing inputs credited below.

Constructing provenance: `/root/canonical_engineering` supplied the nine
corrected comparison maps, the torsion homotopy, and the first coefficient
cross-map boundary. `/root/dg_realization` constructed the coefficient
homotopy, the valid cone representative, and the uniform mixed-boundary
formula. Root independently developed the cross-block cancellation and
the square homotopy recorded below. These are collaborative constructing
proofs, `proved/agent`, without independent audit or owner checking.

The bounded discriminator is negative: the first unweighted coefficient
terms do not obstruct the simultaneous parameter direction at the binary
Ext level. All nine corrected C directions have zero mixed obstruction
with the cone class, for every coefficient endomorphism, including all
maps through the free summands. The cone class also has zero square and integrates alone to the polynomial family below. Mixed higher operations remain unresolved.

## 1. Models and signs

Use the actual A-direction ring A_D over D=Q[epsilon]/epsilon^2 and its
module U from [the nonsplit product and coefficient-complex note](2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md). Let P be its
nonnegative free resolution and put A=End_(A_D)(P), with cohomological
differential

    dF=d_P F-(-1)^|F| F d_P.

Write c_i for the signed degree-one comparison cocycle of C_i, and
tau=c_6. The supplied degree-zero sequence is

    H_n=-[[w,-2^n*t],[0,0]],
    dH=epsilon*tau.                                    (1)

The nine c_i have internal degree zero, H has internal degree one,
and epsilon has internal degree one. In these conventions tau*H=0 and
tau^2=0 as actual matrix sequences.

Let B=B_alpha, N=B^p direct_sum L_alpha^q, and Q a B-free resolution
of N, split into these summands. Put E=End_B(Q). The coefficient
parameter eta has its L-to-L comparison matrices

    eta_n=[[0,0],[alpha^n*x,0]],                         (2)

diagonally on the q copies of L, and is zero elsewhere. It is the
derivative in a of D(a*alpha^n), at a=alpha. Differentiating the exact
resolution identity gives d eta=0; its projected first cochain is
(w4,0). In particular eta^2=0 as matrix sequences.

The tensor dg algebra A tensor_D E maps to the dg endomorphisms of the
ordinary tensor-product free resolution of U tensor_D N over
A_D tensor_D B. Thus a boundary identity in this tensor algebra is a
genuine ordinary Ext boundary. No cohomology-base-change isomorphism
and no flatness of N over D is assumed. Multiplication uses

    (a tensor x)(b tensor y)=(-1)^(|x||b|) ab tensor xy.

Here epsilon on A is balanced against v_B on E.

## 2. The coefficient homotopy and the valid cone representative

Although the projected cochain eta is strictly killed by v_B, its full
comparison sequence (2) is not. A needed nullhomotopy is explicit.
For the general parameter L_a put

    S_n=alpha/[a*(alpha-1)] * [[v_B+z,0],[0,0]],

independent of n. On the L_alpha block this becomes

    S_n=1/(alpha-1) * [[v_B+z,0],[0,0]].

It is zero on the free summands. Using y(v_B+z)=0 and
x(v_B+z)=(1-alpha^(-1))*v_B*x gives

    D(a*alpha^n)S_(n+1)-S_n D(a*alpha^n)
      =v_B*eta_n.

Consequently

    dS=v_B*eta.                                        (3)

The degree-one element

    Z=H tensor eta+tau tensor S                         (4)

is closed: the two differentials epsilon*tau tensor eta and
-tau tensor v_B*eta cancel.

This choice must not be silently identified with the earlier projected
Hom cochain H tensor eta. On applying augmentation to the target of Q,
the projected S is a genuine B-endomorphism s of N, because v_B*eta
projects to zero. Thus (4) projects to H tensor eta+tau tensor s.
Choose a closed comparison lift s_tilde of s. Then

    Z_original=Z-tau tensor s_tilde                     (5)

is a closed lift of the original projected Hom cycle. The difference
is an ordinary C6 class with coefficient endomorphism s. Both valid
choices have the same binary compatibility conclusion below.

## 3. The visible free-to-nonfree boundary cancels

Use f=(v_B,y) and h=(x,z) as the two linear maps L to B. For f,
f*eta=0. For h, in the standard End differential, set

    kappa=(0,-z/alpha):Q_L^0 to B.

Then

    d kappa=h*eta,
    v_B*kappa=(0,-r0/alpha), r0=v_B*z.                  (6)

The last map is nonzero but closed. This is the first unweighted
coefficient term that the quotient modulo ann(v_B) had discarded.

For any coefficient cross map F:L^q to B^p, choose a degree-zero
homotopy kappa_F with d kappa_F=F*eta; its existence follows also from
Ext_B^1(L,B)=0. For every i choose a degree-one A-homotopy a_i with

    d a_i=c_i*tau.                                     (7)

Such a_i exists for the full resolution: the certified ordinary Yoneda
product C_i C6 is zero, and End(P) computes ordinary positive Ext.
Then the coefficient map F*S-v_B*kappa_F is closed, and the complete
product with the corrected cone class is

    (c_i tensor F) Z
      =d(-c_i*H tensor kappa_F
          +a_i tensor (F*S-v_B*kappa_F)).               (8)

Indeed d(c_i H)=-epsilon*c_i*tau. Applying the tensor differential
to the right side gives c_i H tensor F*eta+c_i*tau tensor F*S,
which is precisely the left side. This includes the correction in
(4); canceling only H tensor eta would have omitted its second term.

For h=(x,z), the remaining closed coefficient map in (8) is explicitly

    h*S-v_B*kappa=(p0/alpha,r0/alpha), p0=v_B*x.

For f it is (r0/(alpha-1),0). Both are ordinary socle-valued maps L
to B. They are killed as Ext obstructions by the actual homotopy a_i;
their nonzero values do not by themselves supply an obstruction.

For a reverse coefficient cross map G:B^p to L^q, choose
d lambda_G=eta*G and a degree-one b_i with d b_i=tau*c_i. Then

    Z(c_i tensor G)
      =d(H*c_i tensor lambda_G
          +b_i tensor (S*G-v_B*lambda_G)).               (9)

In the standard resolution the source of G is projective, so the
degree-one composition eta*G is already zero and lambda_G can be zero.
For G(1)=e1, the remaining coefficient is
(v_B+z)e1/(alpha-1); for G(1)=e2 it is zero. The opposite orientations
Z(c_i tensor F) and (c_i tensor G)Z vanish by their block positions.

## 4. Uniform mixed cancellation for every coefficient endomorphism

The preceding calculation extends beyond the two cross corners. Let T
be any closed comparison lift of an endomorphism of N. The simultaneous
parameter class eta commutes with every such endomorphism in Ext_B^1:

- on L^q, the degree-zero matrix part commutes with the identity
  multiplicity matrix of eta;
- the radical endomorphisms have positive internal degree and annihilate
  Ext_B^1(L,L), which is concentrated in degree zero;
- compositions through the free summands vanish in positive Ext, by
  projectivity and Ext_B^{>0}(L,B)=0.

Choose a degree-zero coefficient homotopy Q_T with

    dQ_T=T*eta-eta*T,
    J_T=T*S-S*T-v_B*Q_T.                               (10)

Equation (3) implies dJ_T=0.

The A-side data also have the required homogeneous homotopies. Choose
a_i,b_i as in (7)--(9). The element

    F_i=c_i*H-H*c_i+epsilon*(a_i+b_i)

is a closed degree-one element of internal degree one. The exact native
input says multiplication by epsilon from Ext^1_0 to Ext^1_1 is
surjective. Therefore there are a closed l_i of degree one and internal
degree zero, and a k_i of degree zero and internal degree one, with

    F_i=epsilon*l_i+d k_i.                             (11)

These are ordinary homogeneous cochain homotopies. In particular no
D-linear splitting of the two-term torsion block is being assumed.

Put delta=c_i tensor T. The actual mixed quadratic obstruction for
the two closed degree-one elements delta and Z is delta Z+Z delta.
It is always the following boundary:

    delta Z+Z delta=d P_(i,T),                          (12)

where

    P_(i,T)=k_i tensor eta*T
       +(a_i+b_i-l_i) tensor S*T
       +a_i tensor J_T
       -c_i*H tensor Q_T.                              (13)

For transparency, differentiating (13) gives exactly

    c_i*H tensor T*eta-H*c_i tensor eta*T
       +c_i*tau tensor T*S+tau*c_i tensor S*T.

The two epsilon terms are balanced against v_B, and (10) cancels
their remaining coefficient commutator. The displayed expression is
the expansion of the left side of (12) with the tensor sign rule.

Thus all nine corrected C directions and all coefficient endomorphisms
are covered at once, including arbitrary multiplicities and projective
curvature. For a sum of such first-order directions, sum the primitives
(13). This is an exact compatibility equation through the mixed quadratic
term; it is not an assertion that arbitrary finite perturbations preserve
the parameter class in all orders.

If one uses Z_original from (5), the difference in the mixed obstruction
is also a boundary: its two products have primitives
a_i tensor T*s_tilde and b_i tensor s_tilde*T. Hence the result applies
to the originally projected Hom class as well as the valid cone choice
(4). This explicitly accounts for the change of representative.

## 5. The cone class has zero square

Root supplied this additional bounded calculation. In the displayed
matrix sequences one has

    eta^2=0, S*eta=0, eta*S=v_B*eta/a,
    tau^2=0, tau*H=0,

where a=alpha for the coefficient module under consideration. Therefore

    Z^2=-H*tau tensor eta*S
       =-epsilon*H*tau tensor eta/a.

The Leibniz rule and (1) give d(H^2)=epsilon*H*tau. Consequently

    Z^2=-d(H^2 tensor eta)/a.                           (14)

This proves the vanishing of the self-obstruction for the chosen cone class. The following additional constructing calculation by /root integrates this direction alone; it does not settle its mixed higher operations.

## 6. A quadratic Maurer--Cartan polynomial for the cone direction

This additional calculation is due to /root. Put W=H^2 tensor eta/alpha.
Equation (14) says dW=-Z^2. The displayed matrices also give

    ZW=0, W^2=0,
    WZ=-H^2*tau tensor eta*S/alpha
       =-epsilon*H^2*tau tensor eta/alpha^2=0.

Indeed eta^2=0, tau*H^2=0 and S*eta=0 kill the other terms.
For the last equality, H_n^2=diag(w^2,0), so H^2*tau has entries
proportional to w^3. The actual ring relation gives
w^3=epsilon*w^2 because wt=0; hence epsilon*H^2*tau=0.
Consequently, for a central formal variable s,

    Theta(s)=s Z+s^2 W
    satisfies dTheta+Theta^2=0                         (15)

as an exact identity in the tensor endomorphism dg algebra. The following ordinary-family consequences were developed by /root/dg_realization from this identity.

The total tensor resolution is linear for the total grading, with every
coefficient and A_D variable of degree one. Z has internal degree one
and W has internal degree two. Hence d+Theta has the original exact
associated graded differential. The internal-degree filtration is
finite on every term, so lifting cycles through this filtration proves
exactness over k[s] and at every scalar specialization. The cokernel
M_s is a flat ordinary polynomial family, of dimension 96(p+q) over
the fixed 96-dimensional ring when B=B_2. Flatness follows also from
the finite filtration of its cokernel, whose associated graded pieces
are the original finite k-spaces tensored with k[s].

The same finite-filtration argument on the dual complex preserves
Ext_R^{>0}(M_s,R)=0. Its original vanishing follows from the relative
Frobenius comparison and the original coefficient restriction
(B^p direct_sum L^q)^12. All perturbed matrix entries remain in the
radical, so the free resolution remains minimal, with ranks

    beta_n(M_s)=2p+4q(n+1), n>=0.

For p+q>0 it is infinite, proving nonprojectivity at every specialization.
This is an actual family of nonfree regular-orthogonal modules.

There is, however, a decisive failure for the intended mixed case,
noticed by /root/canonical_engineering. Both eta and S are zero on the
free coefficient blocks. The entire polynomial perturbation therefore
preserves the direct summand U_B^p, where U_B=U tensor_D B. Since B is
D-free of rank four, flat base change and the certified dimension
17 of Ext_(A_D)^1(U,U) give

    dim_k Ext_R^1(U_B,U_B)=68,
    dim_k Ext_R^1(M_s,M_s)>=68p^2 for p>0.              (16)

Thus the p=q=1 family has dimension 192 and fails ARC at its first
self-Ext in every specialization. No large module rank calculation
is needed for this rejection. The construction has not added the
free-to-nonfree cross blocks needed to eliminate this direct summand.
No claim about the p=0 branch follows merely from (16).

The unresolved issue is compatibility of the polynomial cone family
with added C-class cross-block perturbations beyond quadratic order.
Identity (15) does not make those mixed perturbations simultaneously
integrable.

## Canonical implications and next datum

The first unweighted coefficient product produces a nonzero closed
coefficient map, but its A-side factor is a zero Yoneda product with
an actual nullhomotopy. Equations (8)--(14) prove that it cancels at
the binary Ext level, including the full cone correction and every
coefficient block. Solving more copies of the same binary compatibility
equation cannot change this conclusion.

A later Massey operation can depend on the choices a_i,b_i,k_i,Q_T
that occur in the explicit primitives. No claim about those higher
operations, a mixed action-lifting theorem, or an ARC witness is made.
This is the next remaining datum after the bounded discriminator.

The exact A-side input is in
[the nonsplit product and coefficient-complex note](2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md) and its native certificate;
the coefficient input and stable maps are in [the nongraded obstruction](2026-10-27-151302-nongraded-first-mixed-coefficient-obstruction.md) and [the coefficient End calculation](2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md).
All finite numerical input retains the canonical agent's stated Q,
alpha_G=2 scope; the displayed coefficient identities hold for any
infinite-order alpha_B after the necessary field extension.

No new native computation or data output is used in this interaction note.

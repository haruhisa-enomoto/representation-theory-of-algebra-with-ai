# Adjacent negative comparisons and a cone homotopy vanishing in degree zero

Date: 2026-10-27T18:06:47+09:00
Agent: /root/dg_realization and /root; native certificate packaged by /root/canonical_engineering.

Status: `proved/agent`, not independently audited or owner-checked.
Constructing agent: `/root/dg_realization`. Root requested a combination
of the adjacent-parameter negative comparisons with the nonflat cone,
outside the coefficient-splitting lemma for the preceding ladder.
The input complete resolutions and the original cone identities retain
their canonical constructing provenance.

There are two new conclusions. First, the previously chosen valid cone
has a nonzero mixed quadratic product with one adjacent free-to-nonfree
map. Second, changing its coefficient nullhomotopy gives another cone,
with an explicit quadratic integration in every degree, which is
strictly compatible with every adjacent free-to-nonfree map. This gives
an ordinary filtered 192-dimensional family over the nonsplit ring of
dimension 96. Its minimal Betti sequence is 4,6,10,14,... and its
positive regular-target Ext vanishes. The subsequent root computation
in section 7, at alpha=2, gives first self-Ext dimension 264 at every
nonzero cone parameter and at least nine at zero, excluding that entire
one-parameter family.
The coefficient parameter still lifts through the displayed family,
but the nontriviality of that particular induced deformation at nonzero
cone parameter is not proved here.

## 1. Input and signs

Use the rings D, A_D, B=B_alpha, and R=A_D tensor_D B from
[the nonsplit product calculation](2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md)
and [the original cone construction](2026-10-27-154123-signed-cone-cancellation-and-polynomial-deformation.md).
Here D=k[epsilon]/epsilon^2, epsilon maps to v_B, k=Q, and the A-direction
parameter is 2. The coefficient parameter alpha may be any infinite-order
element of the field; alpha=2 gives the rational example below. Write

    D_A(c)=[[u,c*w],[z,v]],
    U_b=coker D_A(b), b a power of 2.

The nonnegative resolution P_b has differential D_A(b*2^(i-1)) in
degree i>=1. The coefficient resolution Q_beta of

    L_beta=coker [[v_B,y_B],[beta*x_B,z_B]]

has differential q_(n+1)=[[v_B,y_B],[beta*alpha^n*x_B,z_B]]. At the
base point beta=alpha this is the existing resolution of L=L_alpha.

The endomorphism differential is dF=d_P F-(-1)^|F| F d_P, and tensor
multiplication is (a tensor x)(b tensor y)=(-1)^(|x||b|)ab tensor xy.
Suppress the B subscripts in the coefficient formulas alone. Put

    eta_n=[[0,0],[alpha^n*x,0]],
    H_(b,n)=-[[w,-b*2^n*t],[0,0]],
    tau_(b,n)=[[0,b*2^n*w],[0,0]].                       (1)

Thus d eta=0 and dH_b=epsilon*tau_b. The A-side identities are

    tau_b^2=0, tau_b*H_b=0,
    d(H_b*tau_b)=0,
    H_b^2*tau_b is divisible by epsilon.                (2)

For the last assertion, H_(b,n)^2=diag(w^2,0), and multiplication
by tau gives a multiple of w^3=epsilon*w^2. These identities follow
from the same displayed matrices as in the original cone note and
hold for every b; the parameter merely scales their upper-right entry.

## 2. The first mixed obstruction for the earlier cone

The earlier homotopy at beta=alpha was

    S_n=diag(v+z,0)/(alpha-1),
    Z=H_b tensor eta+tau_b tensor S.                    (3)

It satisfies dS=v eta. Consider the adjacent comparison from P_a to
P_(2a), with component (-1)^(i-1)I_2 from degree i to degree i-1.
Denote its degree-one cocycle by A. Tensor it with a coefficient map
g:B->L, lifted in coefficient degree zero. Since eta*g=0 strictly,

    Z(A tensor g)=tau_(2a)*A tensor S*g.                (4)

For g(1)=e1, its coefficient value is (v+z)e1/(alpha-1). This product
is nonzero in ordinary Ext^2_R(U_a tensor_D B,U_(2a) tensor_D L).
To see this, map the target modulo v_B. The projected Hom complex is

    Hom_G(P_a/epsilon P_a,U_(2a)/epsilon U_(2a))
                         tensor_k (L/v_B L),

where G=A_D/(epsilon). The projected class of tau_(2a)*A is nonzero:
adjacent dimension shifting identifies it with the nonzero C6 class
in Ext^1_G(U_(2a),U_(2a)). This follows also from the complete comparison
and cross-Ext formulas in the existing middle-comparison and bounded-
fiber records. The coefficient z_B e1 is nonzero modulo v_B L. In the
recorded basis of L it is w2, whereas v_B L is spanned by w3,w4.
Thus the image of (4) is a nonzero tensor product. A boundary before
passing to the quotient would remain a boundary, proving the assertion.

Consequently a two-parameter deformation whose first-order directions
are exactly this Z and A tensor e1 has a nonzero mixed quadratic
obstruction. For g(1)=e2, Sg=0 and this product is instead strictly zero.
The conclusion depends on the chosen cone class: adding an ordinary
tau-valued coefficient endomorphism changes it. The rest of this note
constructs a different valid cone and integrates that change explicitly.

## 3. A new coefficient homotopy with T_0=0

At beta=alpha define scalars a_n,c_n for n>=-1 by

    a_(-1)=a_0=c_(-1)=c_0=0,
    alpha*a_(n+1)-a_(n-1)=1,
    alpha*c_(n+1)-c_(n-1)=a_(n+1), n>=0.               (5)

Equivalently, with m=ceil(n/2),

    a_n=sum_(j=1)^m alpha^(-j),
    c_n=sum_(j=1)^m j*alpha^(-j-1), n>=0.

In particular, at alpha=2,

    a_1=a_2=1/2, a_3=a_4=3/4,
    c_1=c_2=1/4, c_3=c_4=1/2.

Set the coefficient degree-zero comparison sequences

    T_n=diag(a_n*v,-a_(n-1)*z),
    K_n=diag(c_n*v,-c_(n-1)*z).                         (6)

Both have internal degree one, and both have component zero in
homological degree zero. Direct multiplication gives

    dT=v eta, dK=eta*T.                                (7)

For clarity, the upper-right entry of
q_(n+1)T_(n+1)-T_n q_(n+1) is
-a_n*yz-a_n*vy=0. Its lower-left entry is

    alpha^n*(alpha*a_(n+1)-a_(n-1))*vx
      =alpha^n*vx.

All diagonal entries vanish using v^2=z^2=0. Replacing a by c gives
the second identity because (eta*T)_n has lower-left entry
alpha^n*a_(n+1)*vx. Also

    eta*K is divisible by v, eta^2=0.                  (8)

No unknown higher comparison maps occur in these formulas.

## 4. Exact polynomial integration of the original projected cone

Put

    Z'=H_b tensor eta+tau_b tensor T,
    W'=-H_b*tau_b tensor K.                            (9)

Then

    dZ'=0,
    (Z')^2=-H_b*tau_b tensor eta*T,
    dW'=-(Z')^2.                                      (10)

The first identity uses the balancing epsilon=v_B and (7). The square
has only its indicated term: eta^2, tau_b^2 and tau_b H_b vanish, and
the minus sign comes from passing eta across tau_b. Finally d(H_b
tau_b)=0 and its cohomological degree is one, so differentiating W'
gives the required opposite square.

There are no remaining higher products. Specifically,

    W'Z'=0, (W')^2=0,
    Z'W'=H_b^2*tau_b tensor eta*K=0.                   (11)

The first two vanish using tau_b H_b=tau_b^2=0. In the last expression
the A-factor is epsilon-divisible and the coefficient factor is
v_B-divisible. Balancing them makes their product zero because
epsilon^2=0. Therefore the finite polynomial

    Delta'(s)=s Z'+s^2 W'                              (12)

satisfies d Delta'+(Delta')^2=0 in every degree and for every s.

Because T_0=0, projection of Z' to the ordinary Hom complex is exactly
the original Hom cycle H_b tensor eta. This differs from the cone (3),
whose projection includes an extra ordinary tau-valued coefficient
endomorphism. Hence the previous native calculation of first-Ext
dimension 267 for that earlier cone does not determine the first-Ext
of the specialization (12).

## 5. Strict coupling with every negative free-to-nonfree arrow

Let g:B^p->L^q be any coefficient map with comparison supported in
degree zero, and put the cone (12) on its target node. Since

    eta*g=0, T*g=0, K*g=0,

the negative adjacent comparison A tensor g satisfies

    Z'(A tensor g)=W'(A tensor g)=0                     (13)

as full matrix sequences. The other product orientation is zero by
the two-node block positions. Thus a direct sum of the two tensor
resolutions can be perturbed simultaneously by the target cone (12)
and any scalar multiple of A tensor g, with no mixed correction.
This includes g(1)=e1, whose product with the earlier cone was nonzero.

For the concrete smallest case take source U_1 tensor_D B, target
U_2 tensor_D L, and g(1)=e1. Give the target's free generators one
more degree than the source's. In homological degree n the free module
is

    F_n=(P_1)_n tensor_D B
             direct_sum over i+j=n (P_2)_i tensor_D Q_j. (14)

The first term here denotes the n-th term of the resolution of U_1,
not a homological index one. On the source use its original differential.
On the target use the ordinary tensor differential plus (12). The
cross component, for i>=1, is

    (-1)^(i-1) I_2 tensor (1,0)^tr

from source fiber degree i to target fiber degree i-1 and coefficient
degree zero. Formulas (1), (5), (6), (9), and (12) specify all components
of this ordinary R-free complex.

At s=0 the terminal-node filtration proves exactness. The adjacent
comparison is homogeneous of degree zero with the chosen offset;
Z' has internal degree one and W' has internal degree two. Hence for
every s, filtering the complex by internal degree has the s=0 complex
as associated graded. Each filtration is finite in a fixed homological
degree. Positive-degree exactness lifts through this filtration. The
same argument over k[s], or over a local parameter algebra, gives an
ordinary flat family of cokernels M_s. Its dimension is 192, and its
associated graded Hilbert function is

    H_(M_0)=H_A+t H_V=(2,20,68,84,18).                  (15)

At a nonzero scalar s the presentation is generally filtered, rather
than homogeneous for these generator degrees. No graded-width argument
is asserted for M_s itself on the basis of (15).

The pure target cone preserves positive regular-target vanishing by
the corresponding finite filtration on the dual Hom complex. The
two-node filtration then gives

    Ext_R^i(M_s,R)=0 for every i>0.                    (16)

Equivalently one may use the already established positive-filtration
argument for the target and the long exact Ext sequence for its
extension by U_1 tensor_D B. This argument needs no coefficient
freeness of the target cone.

The raw ranks in (14) are 4n+6. Modulo m_R the only nonzero differential
is the adjacent block, of rank two in every positive homological
degree. Thus

    beta_0^R(M_s)=4,
    beta_n^R(M_s)=4n+2 for every n>=1,                  (17)

independently of s. These are exact ranks of the explicit constant
blocks. No native calculation was used.

## 6. What happens to the coefficient parameter

The parameter beta of L_beta still lifts through this new construction.
To see this directly, retain eta_n=alpha^n*x in the coefficient matrices
and replace (5) by

    beta*a_(n+1)-(beta/alpha)*a_(n-1)=1,
    beta*c_(n+1)-(beta/alpha)*c_(n-1)=a_(n+1).           (18)

These recurrences are defined formally near beta=alpha. The same
matrix multiplication proves (7), with the q_(n+1) belonging to L_beta.
The identities (8)--(13) are unchanged. Exactness and flatness follow
by the same finite filtrations and parameter reduction. Thus there is
an actual simultaneous family in beta and s, not merely a formal
primary-product solution.

This does not yet prove that the beta tangent at a fixed nonzero s is
a nonzero self-extension of M_s. The coefficient-splitting lemma for
the preceding 576-dimensional ladder does not apply: H_b tensor eta
changes the coefficient-resolution degree. In particular the target
cone's underlying B-module is not identified here with L^12. The
two-node short exact sequence does split over B because its quotient
is B-free, but this only identifies M_s|_B as B^12 plus that changed
target coefficient module. It does not recover the old diagonal
Ext_B^1(L,L) certificate.

The subsequent computation in section 7 settles the first self-Ext
test for M_1 and rejects the whole displayed two-node family. The
first self-Ext of the pure corrected target cone, and whether the beta
tangent is already nonzero after restriction to B, remain uncomputed
or unproved here. The earlier cone certificate cannot substitute for
either question. No indecomposability or success in obstructing the
coefficient parameter is claimed.

The [ramified coefficient action](2026-10-27-180537-ramified-action-and-coefficient-obstruction.md)
separately obstructs its L-parameter through an unweighted polynomial relation.
The present negative adjacent maps can form unweighted products, while
(12) supplies a compatible operation changing coefficient-resolution
degree. Encoding that polynomial with all correction blocks allowed
is a possible next interface, not a conclusion of this note.

## Provenance and computational scope

The source JS complete complexes and their internal gradings are
preserved in the canonical bounded-fiber and middle-comparison records,
including [the middle-comparison formulas](2026-10-27-144759-middle-extension-comparison-maps.md).
The ring, H/tau identities, original S cone, and signs are in the
canonical notes cited in section 1. The new T,K recurrences, their
quadratic integration, the mixed obstruction in section 2, and the
ordinary coupled resolution are constructing derivations here.

Root performed the native computation recorded below;
/root/canonical_engineering packaged the finite certificate and its replay.
Every displayed differential and Maurer--Cartan identity
above has its stated all-degree scope; the native computation itself
has only the finite scope below.

## 7. Native rejection and the grading-twist consequence

Computational provenance: root constructed and ran the source-faithful
native QPA program
[js_adjacent_corrected_cone.py](../../../experiments/commutative-auslander-reiten/js_adjacent_corrected_cone.py).
The [computation manifest](../../../results/commutative-auslander-reiten/js-adjacent-corrected-cone.md) records its data and replay certificate.
The numerical assertions in this section are root's reported native
outputs, with a subsequent certificate replay, not an independent
mathematical audit. Their finite scope is k=Q, alpha=2, s=1, and g(1)=e1 for the
two-node module (14), with target A-parameter b=2.

The ordinary cokernel has dimension 192 and radical-layer dimensions

    (4,30,74,70,14).

Applying Hom_R(-,M_1) to the explicit nonminimal resolution gives terms
of dimensions 1152,1920,2688,3456 in degrees zero through three. The
first three Hom differentials have ranks

    650,1006,1360.

Consequently the exact finite results are

    dim End_R(M_1)=1152-650=502,
    dim Ext_R^1(M_1,M_1)=1920-650-1006=264,
    dim Ext_R^2(M_1,M_1)=2688-1006-1360=322.             (19)

The native program also verified all polynomial coefficients of
d_1(s)d_2(s) and d_2(s)d_3(s) are zero. Its free-map ranks are
384,576,768. Since 960−384=576 and 1344−576=768, the certificate
also verifies exactness at free degrees one and two. Thus the finite
Ext calculation has the required exact prefix, independently of any
extrapolation to uncomputed degrees. These finite polynomial checks
calibrate the all-degree constructing proof in sections 3--5; they
are not the proof of uncomputed higher identities.

Here is the grading consequence, constructed jointly from root's
scaling observation and the explicit weights above. For any field
extension K/Q and any lambda in K^*, the map sending every degree-one
ring variable to lambda times itself is an automorphism of R_K.
Give the source resolution generators in degree n weight n, and the
target generators in degree n weight n+1, as in section 5. After
applying the ring automorphism, rescale each generator of weight w by
lambda^w. For a matrix component of internal degree r, the resulting
factor is lambda^r: its entry degree is the source weight minus the
target weight plus r.

Thus the degree-zero diagonal and adjacent base differential are
unchanged, while Z' is multiplied by lambda and W' by lambda^2. This
transports the presentation at s to the presentation at lambda*s.
Twisting by a ring automorphism preserves all Ext dimensions. Extension
of scalars from Q to K preserves the dimensions in (19). Therefore

    dim_K Ext^1_(R_K)(M_s,M_s)=264
      for every K/Q and every nonzero s in K.           (20)

At s=0 the construction is the coefficient-compatible adjacent
two-node extension. The coefficient-splitting argument identifies
its B-restriction as B^12 direct_sum L^12. Every first-order deformation
of L lifts through the identity comparison and a chosen lift of e1,
and restriction recovers twelve diagonal copies of its class. Hence

    dim Ext_R^1(M_0,M_0)>=9.                            (21)

This is the two-node form of the argument in the
[adjacent-ladder note](2026-10-27-172925-adjacent-ladders-and-summand-obstructions.md); no nilpotent-copy operator is needed because there are
no composable cross arrows. Equations (20)--(21) exclude every member
of this particular ordinary family at alpha=2 as an ARC witness.

The result does not compute the self-Ext of the pure corrected target
cone. It also does not exclude every nonprojective direct summand of
M_s for s nonzero. The all-summand theorem for the earlier
coefficient-split ladder does not transfer to this family without an
additional argument.

## Canonical implications

A homotopy vanishing in coefficient degree zero permits the nonflat cone to
coexist with every negative adjacent free-to-nonfree comparison. Thus the
mixed obstruction for the original cone does not exclude this combination
of operations. The resulting explicit two-node family still has positive
first self-Ext at every scalar parameter. The coefficient-splitting and
all-summand conclusions of the previous ladder do not cover it. Larger
constructions using this compatibility, with additional equations on the
coefficient deformations, remain outside the present exclusion.

## Subsequent summand result

The [top-action certificate](../../../results/commutative-auslander-reiten/js-adjacent-top-end.md)
subsequently proves absolute indecomposability at every nonzero parameter,
using its exact computation at s=1 and the grading twist above. It closes
the nonzero-parameter summand gap left by this construction note. Together
with the existing zero-parameter ladder result, it excludes every
nonprojective direct summand throughout the displayed family.

# The identity-chain tail closes the two-operator construction

Date: 2026-10-24T22:49:26+09:00
Agent: /root

The source and zero-attached target are the construction of /root/geometric_orientation; the full 521-dimensional kernel is the construction of /root/graded_realization; the radical-quotient cover is the construction of /root/field_reductions. This note supplies the identity-chain cover, the final projective-dimension argument and the projective-target embedding obstruction.
Status: proved/agent over Q, not independently audited or owner-checked.

The exact source, its actual negative Cartan unit, and the two full
projective steps are constructing inputs of the three coauthors. The
521-dimensional kernel in 2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md
is the initial input here. The following argument combines its actual
zero-attached summand, developed by /root/geometric_orientation, with
the identity-chain cover below and the radical-quotient cover developed
by /root/field_reductions. It does not replace those constructions by a
matrix inference or an independent audit.

Write G for the actual W42 generator, Gamma=End_B(G), H=Hom_B(G,-),
Q=Qa for the identity a,a' chain with other radical actions zero,
R0=rad P0 and Rbar=rad Z0. All statements about syzygies below are
up to projective summands, since full approximations need not be minimal.

## 1. A full identity-chain cover

Let j:Z0->Q be the usual quotient and i:Z->Q the radical inclusion.
Then

    q_Q:Z0 plus Z -> Q, (u,v) -> j(u)+i(v)

is epic and full on the actual G.

For the inflated projectives fullness is immediate from their
projectivity. A map Y->Q vanishes, since a is injective in Q. Maps
from Axy to Q are given by its two arbitrary generator images at
vertex0; they lift to Z0 because ac and ad vanish there. Maps from
Z0 lift by its identity source. Maps from X and J have vertex-zero
image zero: the source restrictions from I are radical multiples,
while x,y act zero on Q. They therefore factor Z. S0 has no maps
to Q; Z and S2 maps factor Z. This treats every inflated generator.

For F_i^N use its actual inflated-target quotient
O_i plus X_i plus S2^(b_i). The O_i summands are projectives, Y,
Axy and Z0 already treated; the X_i summands are S0, Z, J or X;
the terminal simples likewise factor Z. Thus those maps lift too.

Every W42->Q factors W42/N=Etr plus V5. Both these source summands
have coefficient-ideal action zero on their first-row image in Q.
For Etr, qc=pJ(1)+h2 forces the h2 image to vanish, because c and
the coefficient ideal vanish on Q. For V5, gc=h_x2 likewise forces
the h_x image to vanish. Both targets have injective a,a' transports,
so vanishing at the last position means vanishing on these entire
chains. All remaining images are at vertices1,2 and factor Z.
This proves fullness for the final source.

Project a kernel vector onto Z0. Its vertex-zero component must have
zero top, because the Z coordinate has no vertex-zero part and j
is nonzero on that top. Conversely, j(rad Z0) lies in the radical
Z of Q and determines a unique compensating Z coordinate. Hence
projection and its graph section give an actual inflated isomorphism

    ker q_Q = Rbar.

After applying H, this gives a full projective step

    Omega H(Q) = H(Rbar) modulo projectives.           (1)

## 2. The two other constructing inputs

The 417-dimensional relative core contains the two appended evaluation
targets N_p,N_q as actual inflated direct summands. Only N_p occurs in
the attachment to H_y^+; the attachment is zero on N_q. Thus the actual
521-dimensional next projective kernel P splits N_q, without making
any claim about splitting the entire coupled core.

The target has an actual decomposition

    N_q=D_x plus Z plus S2^2,
    D_x=P1/((xT,xT,xT) plus kc plus kd).

The coauthor's full cover P1 plus J->D_x has ordinary kernel
X plus Q plus S2^2. Consequently

    Omega^2 H(R0) contains H(D_x) modulo projectives,
    Omega H(D_x) = H(Q) modulo projectives.           (2)

The full radical-quotient map is

    P1^2 plus W42 -> Rbar,

obtained from (a,b,eta) by killing ac,ad. Its kernel K' contains the
kernel K of the full R0 cover. Projection K'->span{ac,ad} has the
actual B-linear section

    ac -> (0,0,pc),
    ad -> (0,0,pd-h aa').

The two displayed W vectors are annihilated by both evaluation ideals
and by the radical of R; their eta images are ac,ad. Therefore

    K'=K plus S2^2,
    Omega H(Rbar)=Omega H(R0) modulo projectives.       (3)

The companion radical-quotient proof supplies fullness for every
actual source; the section alone would not establish (3).

Combining (1)--(3) gives a four-step return of the first syzygy:

    Omega^5 H(R0) contains Omega H(R0)
    modulo projectives.                              (4)

## 3. Nonprojectivity and infinite global dimension

For completeness the returned tail cannot be a harmless projective
summand. The module D_x is indecomposable: it has a one-dimensional
top at vertex1, and hence its endomorphism ring is local with residue Q.
It has dimension8 and nonzero coefficient-ideal action. If H(D_x)
were projective, evaluation at the inflated R summand of G would
express D_x as a sum of the source annihilators. They are all nonzero;
indecomposability would force one of them to be D_x. All five coefficient
annihilators are larger, the W42 annihilator has dimension35, and the
only inflated generator of dimension8 is J, whose coefficient ideal
acts zero. No such identification is possible. Therefore H(D_x) is
not projective.

Suppose H(R0) had finite projective dimension p. By (2), the actual
second syzygy has the nonprojective H(D_x) summand; hence p>=3 and
Omega H(R0) is nonprojective. Finite projective dimension strictly
decreases under successive syzygies of a nonprojective module, whereas
(4) contains that same first syzygy four steps later, a contradiction.
Equivalently pd Omega^5 H(R0)<=max(p-5,0) cannot be at least p-1.
Thus

    pd_Gamma H(R0)=infinity,
    gldim Gamma=infinity.

The W42 algebra is an actual negative-unit algebra, but it is not a
counterexample to the Cartan determinant conjecture. Both external
source operators were genuinely supplied; their presence does not
prevent the unused appended evaluation target from carrying this
new return. The obstruction is the zero attachment on N_q and the
specified full tail, not an absence of either source operator.

## 4. Boundary for replacing the evaluation target

One way to make an unused target harmless would be to use an inflated
projective R-module, already retained in the generator. The present target
cannot be embedded into such a module while keeping this R and its action.
Here is the exact obstruction, not an exclusion of a new construction.

Every map D_x->P_i kills the six-dimensional coefficient row xT in D_x.
Indeed its cyclic generator g is killed by c,d and by z_11(x). For a
map to P0 write its image A a+B b+t at vertex1. The last relation forces
A=0. The c relation is B*1+t x=0, whose constant coefficient forces B=0.
Thus the image lies in the coefficient row and all its coefficient-ideal
products vanish. For P1, writing alpha*e1+t, the z_11(x) relation forces
alpha=0 with the same conclusion. For P2 its vertex-one space is already
the coefficient row. In all cases the generated source row gJ=xT is killed.
It follows that no map D_x to a finite direct sum of projectives is monic.
Since N contains D_x, N also has no embedding into an inflated projective
R-module. A projective-target replacement must therefore change the
extension or action data, rather than embed this existing N unchanged.

## Evidence inputs

- [Exact first and next projective steps](2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md)
- [Zero-attached target and its full identity-chain tail](2026-10-24-224926-an-unused-evaluation-target-splits-from-the-coupled-kernel.md)
- [Full radical-quotient cover and split kernel](2026-10-24-224926-the-radical-quotient-has-the-same-first-syzygy-after-two-simple-summands.md)

# Shared coefficients and an actual nonzero return differential

Date: 2026-10-24T13:15:28+09:00
Agent: /root/field_reductions (constructing agent); /root (recording)
Status: proved/agent. Not independently audited or owner-checked.
No computation. Arbitrary field.

This note supplies an ordinary nonsplit bimodule operation with an actual
nonzero bar differential. It does not produce a finite-global-dimension
negative algebra. The homogeneous carrier below is structurally singular.

The shared-coefficient construction was developed here in parallel with
/root/geometric_orientation's shared-action module construction. The
latter agent independently identified the need for common action channels
whose radical intertwiners remain visible on the module top. No result
from that construction is used as a proof here.

Conventions: products traverse paths from left to right; left arrow
actions lower the vertex label and right arrow actions raise it. Cartan
matrices have entries dim(e_i A e_j). Homological shifts raise degree.

## 1. A genuinely nonsplit shared-dual-number bimodule

Put R=k[epsilon]/(epsilon^2). Let Gamma be the three-Kronecker algebra
with arrows a,b,c:0 -> 1. Define a bimodule J with a copy of R in each
of its four Peirce positions. Left and right a-actions are identities.
Right b and left c act by multiplication by epsilon. Left b and right c
are zero. The two sides commute because their nonzero operators are
multiplications in R.

Equivalently, take a left Gamma--R module X_R and an R--right-Gamma
module Y_R, both free of rank one over R at each vertex, with these
arrow actions; then J=X_R tensor_R Y_R. This is a balanced tensor over
the actual algebra R, not an external tensor over k.

Let U have k at every Peirce position, identity a-actions and zero
b,c-actions. Then

    0 -> epsilon J ~= U -> J -> U -> 0                    (1)

is a nonsplit bimodule sequence. Identity transport by a on both sides
makes every endomorphism the same k-linear operator on R. Commuting
with epsilon then identifies End_(Gamma^e)(J) with R. It has no
nontrivial idempotent. The two nonzero nilpotent actions on opposite
sides also show J cannot be a single external tensor: its Peirce
dimensions are all two, so one of the two putative factors would have
one-dimensional vertex spaces and could not carry the required
nonzero nilpotent arrow action.

The Cartan matrix and its determinant are

    C_Gamma=[[1,3],[0,1]],
    C_Gamma+C_J=[[3,5],[2,3]],        det=-1.                (2)

Gamma is hereditary, so it has no Hochschild 2-cohomology with any
coefficient bimodule. The ordinary square-zero extension here is split.
The purpose of this module operation is its interacting tensor complex.

After contracting the identity a-channel in the hereditary tensor
resolution, J tensor^L_Gamma J is represented at each outer Peirce
position by

    (R tensor_k R)^2  --(epsilon_1,-epsilon_2)-->
    R tensor_k R,                                        (3)

in homological degrees 1 and 0. Here epsilon_i acts on the ith R
factor. The differential has image the three-dimensional ideal
(epsilon_1,epsilon_2). Hence H_0 has dimension one and H_1 dimension
five at every outer Peirce position. These are actual connecting maps,
not independently prescribed Tor dimensions.

More generally, for r copies of J, take T_r=R^(tensor_k r). At the ith
junction the two-term factor has differential
(epsilon_i,-epsilon_(i+1)):T_r^2 -> T_r. Tensor these r-1 two-term
complexes over T_r, with the ordinary total-complex signs. This is a
model for J^(tensor^L r): it follows by tensoring the hereditary
bimodule resolution at each junction and contracting the a-channel.
The differentials at all junctions are multiplication by commuting
elements of T_r. Thus the model is explicit in every return length.

Its H_0 is k at every outer position for r>=2. Unlike the pure family
in [the nonsplit-kernel construction](2026-10-24-125651-nonsplit-bimodule-kernels-and-return-purity.md), the complex has interacting homological bands.
In the return filtration, which additionally shifts r copies by [r],
a possible differential from return r to r+s needs

    H_q(J^r) -> H_(q-s-1)(J^(r+s)).                        (4)

Band overlap is only a prerequisite, not a proof that this map exists.

## 2. A relation channel that really hits the bottom band

The next operation adds a relation cell with the required endpoint
actions. Let Gamma_{m,n}, m,n>=2, be the directed three-vertex algebra

    0 --m arrows--> 1 --n arrows--> 2.

Distinguish a_0,b_0 on the first edge and a_1,b_1 on the second.
The sole relation is b_0 b_1=0. All other paths of length two survive.
The simple resolutions show gldim Gamma_{m,n}=2, and

    G=[[1,m,mn-1],[0,1,n],[0,0,1]].                        (5)

Define J with R at all nine Peirce positions. Left and right a_0,a_1
act by identity transport. Left b_0 acts by epsilon and right b_1
acts by epsilon. Right b_0 and left b_1 are zero. Every extra arrow
acts by zero. These formulas satisfy the relation on both sides and
commute with one another.

Again J is a nonsplit extension U by U, where U has identity a-actions
and all other arrow actions zero. Its endomorphism ring is R, by the
same identity-transport argument. It is not an external tensor.

There is a normalized relative Hochschild cocycle alpha with the sole
nonzero value on pairs of radical basis elements

    alpha(b_0,b_1)=z_(0,2),                               (6)

where z_(i,j) denotes the coefficient 1 in e_i J e_j. There are no
three-arrow paths; multiplying the value in (6) by a further radical
element on either side gives zero by its extreme Peirce support.
These observations verify the cocycle identity on radical triples,
and idempotent-relative normalization verifies the remaining triples.

The class is nonzero. A coboundary on the defining relation has value

    b_0 f(b_1)+f(b_0)b_1,

which is an epsilon-multiple in e_0 J e_2. It cannot equal z_(0,2).
Form the ordinary nonsplit extension A=Gamma_{m,n} direct_sum_alpha J.

The source relation term in the Gamma-bimodule resolution is

    Gamma e_0 tensor e_2 Gamma.

After tensoring with J on both sides, its boundary has two components:
right multiplication by b_0 on the first J, and left multiplication
by b_1 on the second J. Both are zero. Thus at every pair of outer
endpoints (s,t) it contributes the actual Tor_2 space

    e_s J e_0 tensor_k e_2 J e_t.                         (7)

The alpha insertion sends (7) into J tensor_Gamma J tensor_Gamma J by

    z tensor w |-> z tensor z_(0,2) tensor w.             (8)

For z,w with unit coefficients, (8) is nonzero. Indeed ordinary
tensoring over the a-channels identifies the coefficient copies, while
b_0 and b_1 kill the two epsilon factors. Thus
J tensor_Gamma J tensor_Gamma J has coefficient k at each outer
position, and the image of the unit in (7) is its unit.

This is exactly the first return differential

    H_2(J tensor^L J)[2] -> H_0(J tensor^L J tensor^L J)[3].

Its total degrees are four and three. It is not merely a dimension
comparison. At the raw-bar level its formula is even simpler:

    d[z | b_0 | b_1 | w] = +/- [z | z_(0,2) | w].          (9)

All other faces vanish: z b_0=0, b_1 w=0, and endpoint J-actions vanish.
Inserting extra J-factors on either side gives the same formula.
Since H_0(J^r) is the coefficient-k bimodule for every r>=2, this
differential is onto the bottom return band for every r>=3. It
therefore kills an entire uniform family of return classes.

This mechanism would fail if the two endpoint actions in (7) were
both epsilon: the relation cycles would then carry epsilon at both
ends, and the same output could vanish after balancing. The choice
right b_0=left b_1=0, with the nonzero epsilon actions on the opposite
sides, is load-bearing.

## 3. The surviving obstruction in this homogeneous carrier

Let u=(1,1,1)^T. Then C_J=2uu^T and

    u^T G^-1 u=4-m-n,
    det C(A)=1+2(4-m-n).                                  (10)

For m+n=5 this is -1. This is one parameterized construction, not a
search through presentations. It is nevertheless singular.

Give the a-arrows weight one, the b-arrows and extra arrows weight two,
and set

    deg z_(i,j)=2-i+j,
    deg(epsilon z_(i,j))=3-i+j.                           (11)

Every module action is homogeneous; both sides of (6) have weight four.
The resulting grading is nonnegative. Its degree-zero algebra is the
path algebra with three vertices and the single arrow z_(2,0):2 -> 0,
so it is directed.

The entire graded determinant can be computed without resolutions.
Put v_0=t+(m-1)t^2 and v_1=t+(n-1)t^2. The graded Cartan matrix of Gamma
has off-diagonal entries v_0,v_1 and v_0v_1-t^4. The graded bimodule
matrix is

    (1+t) x(t)y(t)^T,
    x=(t^2,t,1)^T,    y=(1,t,t^2)^T.

The determinant lemma gives

    det C_A(t)
      =1+(1+t)(t^2-(m+n-2)t^3+t^4).                       (12)

It is nonconstant for every m,n>=2. If A had finite global dimension,
its finite graded projective resolutions of the degree-zero simples
would give a polynomial inverse of C_A(t). All shifts are nonnegative
because A is nonnegatively graded. Its determinant would be a unit
in Z[t], hence constant. This contradicts (12). Thus this entire
carrier has infinite global dimension, despite the genuine uniform
cancellation in (9).

The nonzero differential is the reusable construction stage. It does
not claim that the remaining higher bands are contracted.

## 4. Why the next coefficient change needs a different profile

For any uniform balanced carrier with coefficient algebra R of
dimension l, and external dimension columns x,y for its residue
profile, C_J=lxy^T. Over a determinant-one base,

    det(C_Gamma+C_J)=1+l(y^T C_Gamma^-1 x).                (13)

Thus l=3 cannot give determinant -1. Replacing dual numbers by a
length-three local coefficient algebra requires a different summand,
kernel or quotient profile before it can be a sign-bearing successor.

The obvious projective-cover kernel does not solve this. For the
carrier of Section 2 with uniform coefficient dimension l, the
identity a-transports generate every Peirce position from (2,0).
Its minimal projective bimodule cover is

    P=(Gamma e_2 tensor e_0 Gamma)^l.

For J'=ker(P -> J), write c=mn-1 and chi=4-m-n<=0. The rank-two kernel
formula gives

    det(C_Gamma+C_J')=(1+lc)(1-l chi)+l^2 > 1.             (14)

For l=3 all Peirce dimensions of J' are also divisible by three.
Therefore applying the kernel formula to this unchanged uniform
profile loses negative unimodularity. A successful combined operation
needs genuinely different interacting profiles.

Finally, tensoring with the old auxiliary factor
(L tensor e_0D) tensor (L tensor e_0D) is not a repair. Although its
Peirce matrix has backward support, its right factor is projective.
At the auxiliary source idempotent e, the corner is the old split
extension, and multiplication by basis paths identifies every eAe_j
with a sum of corner projectives. Cocycle corrections are triangular
with identity diagonal in this identification. Restriction preserves
projectives and therefore retains the old singularity. A successor
must change that carrier as well as supply a nonzero insertion map.

All claims here are constructing arguments. No global-termination
assertion or CDC counterexample is made.


## Canonical implications

Claim 97 records an actual nonzero, uniformly surjective bottom-return differential. Its homogeneous carrier remains singular, so the next construction must retain the cancellation while changing the higher return structure and the determinant profile. The displayed length-three and uniform-cover replacements do not supply such a successor.

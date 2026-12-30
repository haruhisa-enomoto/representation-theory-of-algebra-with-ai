# A different-profile kernel restores the sign but leaves an explicit cycle

Date: 2026-10-24T13:17:21+09:00
Agent: /root/field_reductions (constructing agent); /root (recording)
Status: proved/agent. Not independently audited or owner-checked.
No computation. Arbitrary field.

This constructs a genuinely nonuniform kernel combining shared coefficient
actions, two relation channels and Cartan determinant -1. The first
return map is nonzero. Its exact kernel supplies an infinite bar cycle,
so the resulting ordinary algebra is not a CDC counterexample.

Provenance: /root suggested two channels with epsilon and epsilon^2
endpoint actions sharing one cocycle output, to obstruct the uniform
weight assignment. This note supplies the coefficient-kernel operation
that restores determinant -1, and the residual cycle calculation.
The construction follows [the shared-coefficient operation](2026-10-24-131528-shared-coefficients-contract-bottom-return-bands.md).

## 1. The actual coefficient module and its kernel

Let R=k[epsilon]/(epsilon^3). Let Gamma be the directed algebra on

    a,b:0 -> 1,       a',c,d:1 -> 2,

with relations bc=bd=0. All other paths of length two survive.
There are no paths of length three. Thus

    dim Gamma=12,  gldim Gamma=2,
    G=[[1,2,4],[0,1,3],[0,0,1]],
    G^-1=[[1,-2,2],[0,1,-3],[0,0,1]].                     (1)

The projective resolution of the right simple at 0 has the two relation
terms P_2^2, the right simple at 1 has projective dimension one, and
the right simple at 2 is projective.

Define a bimodule Z with R at all nine Peirce positions. The left and
right a,a' actions are identity transport. Its other actions are

    left b=epsilon,       right b=0,
    left c=left d=0,      right c=epsilon,  right d=epsilon^2. (2)

All these are multiplication operators in R, so opposite-side actions
commute. Both defining relations act by zero on each side. Thus Z is
an actual ordinary bimodule.

The augmentation of the coefficient at position (2,0) defines a
bimodule surjection

    Z -> S_2 tensor_k S_0.

Let J be its kernel. Explicitly,

    e_2 J e_0=epsilon R,
    e_i J e_j=R                 for (i,j)!=(2,0).          (3)

It is stable under every action in (2). This gives an actual nonsplit
sequence

    0 -> J -> Z -> S_2 tensor S_0 -> 0.                   (4)

A section would require a coefficient with nonzero augmentation at
(2,0) killed by left a' and right a; both actions are identity
transport in Z, so no such coefficient exists.

The three-step epsilon filtration of Z has external-tensor factors:
each factor has k at every vertex position, identity a,a' actions
and zero other actions. Thus (4) is a kernel of a map from an
explicit iterated extension of outer products onto an outer product.

Moreover End_(Gamma^e)(J)=R. The identity a,a' transports make all
endomorphisms on the eight untruncated Peirce positions the same
operator T on R. Commutation with left b forces T to commute with
epsilon, hence T is multiplication by an element of R. The inclusions
from epsilon R at (2,0) into its neighbors force the remaining
endomorphism to be its restriction. Conversely these multiplication
maps all preserve J. Therefore J has no nontrivial projector.

Its Peirce matrix is

    C_J=3 uu^T-E_(2,0),       u=(1,1,1)^T.                (5)

This has rank two, so J is not a single external tensor.

## 2. Exact negative orientation

Equation (1) gives

    u^T G^-1 u=0,
    e_0^T G^-1 e_2=2,
    e_0^T G^-1 u=1,
    u^T G^-1 e_2=0.

First adding 3uu^T preserves determinant one. Subtracting E_(2,0)
then changes the determinant to 1-2=-1. Equivalently the actual
Cartan matrix of every square-zero extension by J is

    G+C_J=[[4,5,7],[3,4,6],[2,3,4]],     det=-1.            (6)

Here dim J=26, so the ordinary extension has dimension 38. These
dimensions are consequences of the construction, not a search bound.

This shows why the nonuniform kernel is load-bearing: the uniform
length-three coefficient carrier has determinant one, while removing
one top coefficient via (4) supplies the negative rank-one correction.
It avoids the divisibility obstruction for a uniform length-three
carrier recorded in the shared-coefficient note.

## 3. The two actual cocycle channels and their first return map

Write z_(0,2) for coefficient 1 in e_0 J e_2. There is a normalized
idempotent-relative Hochschild cocycle alpha defined on radical basis
pairs by

    alpha(b,c)=z_(0,2),     alpha(b,d)=z_(0,2),             (7)

and zero elsewhere. There are no composable three-arrow paths, and
the value at (0,2) is annihilated by any further radical multiplication.
This verifies the cocycle identity. A coboundary evaluated on either
relation is an epsilon-multiple by (2), so the unit values in (7)
cannot be a coboundary.

Form A=Gamma direct_sum_alpha J with square-zero ideal J. It is an
actual ordinary nonsplit extension with the Cartan matrix (6).

The two terms in degree two of the Gamma-bimodule resolution are both
Gamma e_0 tensor e_2 Gamma. After tensoring with J on both sides their
boundaries vanish: right b=0 and left c=left d=0. Thus at outer
endpoints (s,t) the two relation channels give

    (e_s J e_0 tensor e_2 J e_t) direct_sum
    (e_s J e_0 tensor e_2 J e_t)                          (8)

inside Tor_2^Gamma(J,J). The first return differential sends both
copies by the same actual map

    z tensor w |-> z tensor z_(0,2) tensor w              (9)

into J tensor_Gamma J tensor_Gamma J. Consequently their difference
is in the kernel. This kernel cannot be ignored merely because (9)
is nonzero.

For clarity, nonvanishing of (9) survives the truncated corner. Put
W=J/(epsilon Z); this has k in every Peirce position except (2,0),
where it is zero. Its action factors through the path algebra B on
a,a' alone. The right B-module e_0 W is e_0 B. Hence e_0 W^r is
e_0 B for every r>=1, by ordinary tensoring over B. In particular
the unit tensor at outer position (0,2) maps to a nonzero element of
e_0 W^3 e_2. The surjection J -> W therefore proves that (9), on
the unit coefficients at these endpoints, is nonzero.

The common-output choice creates an exact inactive relation channel.
Put h=d-c. Then in A,

    bh=0,       left h on J=0.                           (10)

Its right action on J is epsilon^2-epsilon, which is nonzero.
Thus the shared coefficient actions have not split into independent
type summands; nevertheless the relation difference in (10) remains.

## 4. The exact infinite survivor

Let v be the coefficient epsilon at position (2,0). It is nonzero
by (3). Equations (2) and (10) give

    vb=0,      bh=0,      hv=0.                           (11)

The three elements v,b,h are nonzero modulo rad(A)^2.

For v this follows from the extreme Peirce position:
(rad A)^2_(2,0)=0. No radical Gamma path can enter that position
from either side, J^2=0, and all cocycle outputs are at (0,2).
For b and h, their images in Gamma are independent arrow classes
modulo rad(Gamma)^2, so they cannot lie in rad(A)^2.

Let E=A/rad A=k^3. In the normalized E-relative radical bar complex
computing Tor^A(E,E), for every N>=1 the word

    [v | b | h | v | b | h | ... | v | b | h]             (12)

with N repetitions is a cycle by (11). It is not a boundary. Every
bar boundary is a sum of tensors with at least one factor in
rad(A)^2, while the image of (12) in
(rad A/rad(A)^2)^(tensor_E 3N) is nonzero. Therefore

    Tor^A_(3N)(S_2^right,S_2^left) != 0    for every N>=1. (13)

This proves infinite global dimension, with a specific survivor in
every multiple of three. It is not a bounded resolution computation.

For use in a subsequent module construction, let P_i=e_i A. Left
multiplication gives the radical maps

    P_2 --h--> P_1 --b--> P_0 --v--> P_2.                 (14)

All consecutive composites, including the wraparound, are zero.
This periodic complex is not asserted to be exact; the bar proof
(12)--(13), rather than an unproved periodic resolution claim,
certifies the infinite tail.

The right ideal hA is the simple S_2, because h has no nonzero
right Gamma radical product and left h kills J. The right ideal vA
has dimension vector (1,1,2). With basis epsilon at positions
(2,0),(2,1),(2,2), and epsilon^2 at (2,2), its nonzero actions are
the identity a,a' transports of epsilon and
epsilon_(2,1) c=epsilon^2_(2,2). Its b,d actions vanish.

## 5. What a later operation must change

This is a different-profile kernel with negative Cartan determinant
and an actual nonzero return map. The two-channel common-output
construction still has the specific inactive channel h=d-c.

Any subsequent endomorphism, pullback or module operation intended to
repair this object must change at least one of the three maps/products
in (11), or make one of the three arrow classes in (12) cease to be
indecomposable in the radical. Changing dimensions or changing the
nonzero right action of h alone does not affect the proof.

Sending the two relation channels to linearly independent return
coefficients would remove the literal scalar relation h=d-c from
the kernel of (9), but does not by itself prove contraction of
coefficient-weighted kernels or higher return powers. No such repair
or finite-global-dimension claim is made here.


## Canonical implications

The nonuniform kernel restores determinant -1 and retains a nonzero relation-channel differential. The common output leaves an explicit three-arrow zero-product cycle, so this algebra is singular. It is now a fully specified input for a composed module/endomorphism repair: that operation must alter the displayed products or factor at least one of their radical arrow classes. No finite-global-dimension repair has been constructed.

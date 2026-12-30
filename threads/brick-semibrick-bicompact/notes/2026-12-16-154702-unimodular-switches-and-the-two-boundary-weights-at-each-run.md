# Unimodular switches and the two boundary weights at each run

Date: 2026-12-16T15:47:02+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work in the eventual triangle case of
[the three chains](2026-12-16-152006-three-chains-and-synchronization-of-length-and-weight-cutoffs.md)
over ℂ. Thus at a cut which is not functorially finite in an
E-finite algebra of rank three, after possibly passing to the
opposite algebra we have the negative chain N_i and two positive
chains. Write P_i for the positive quotient N_(i+1)/N_i.
Use p for absolute weight and ℓ for the independent additive length.
Denote a module and its class by the same letter in lattice formulas.

Consider a sufficiently late maximal consecutive run

    P_(i−1) = A,      P_i,…,P_(r−1) on the other chain,     P_r = A'.

Here A,A' are on the same positive chain, called the A chain.
Call the other one the B chain. Put

    R=N_(i−1),      U=N_i,      V=N_r,      T=N_(r+1).

The signs of the mixed components of these four negatives are,
respectively, those of A,B,A,B by the three-chain result. Let D
be the longest positive label Hom-orthogonal to U. It is on the B
chain, and D,U are the stable simples at the primitive weight g
on the B boundary of U. We use the two boundaries in
[Claim 69](2026-12-12-180544-the-order-on-relative-simples-and-filtrations-at-the-two-components.md):
each is a ray annihilating the indicated negative and nonnegative
on the whole positive torsion class t.

## A basis at the switch

The positive labels D,A are Hom-orthogonal. The three weights
dual to D,A,−U form an integral basis

    h, g, x.

Here h is the other boundary of U, shared with the preceding run,
and x is the common stability weight of A,D, strictly negative on
every nonzero member of f. In particular these columns satisfy the
[signed basis condition](2026-12-12-072118-signed-brick-maps-in-generic-presentation-reductions.md)
for D,A,U[1]. This assertion does not require h and g to be
compatible presilting weights.

Indeed let B_k and B_s be the other positives at the length and
weight procedures for the step R to U. We have k≤s. Write D=B_d
and P_i=B_j. Since U is orthogonal to B_k we have k≤d. If d>s
then the kernel N_l of D→B_(d−1) has p strictly smaller than
p(B_(d−1))≤p(B_s)<p(R). Thus l≥i and U maps into D, impossible.
Also j≥s by the weight order. This gives

    k ≤ d ≤ s ≤ j.

The pairs A,B_k and A,B_s are orthogonal, so A,D are as well,
by composition with the epimorphisms. All increments between
B_k and B_s lie in the plane of R,U by (4) and its proof in the
three-chain note. Hence the length basis B_k,A,−R changes to
D,A,−U by unimodular operations, since U=R+A.

The B boundary annihilates D,U and is positive on A. Indeed it
cannot vanish there by the basis and is nonnegative on t.
The A boundary of U is inherited from R and so annihilates A,U.
Here and below we use that the coordinate of the non-record sign
stays the same in a negative step, as in the proof of (3) of the
three-chain note. This identifies the two primitive weights,
including their values one on the remaining basis elements.
The dual version of the same-sign orthogonality argument in
Claim 69 gives the description of x. To see the signed basis
condition, all quotients of D,A have nonnegative value on every
column, and every submodule of U has nonpositive value. For h,g
use semistability of U and membership of the quotients in t,
and for x use stability of D,A and the strict sign on f.
The ordinary numerical torsion tests now give the required
vanishings, and the remaining dimensions are the evaluations.

## The two-dimensional part

All N_l for i≤l≤r and P_l for i≤l<r lie in

    W = Filt(U,D).

In particular the negative labels N_l have classes m_l U+n_l D
with coprime nonnegative coefficients and m_l>0. These satisfy

    (m_i,n_i)=(1,0),       m_l n_(l+1) − n_l m_(l+1) = 1.

In the first step P_i=D+aU for some a≥0. At every step
P_l is a positive of W, and the classes P_l and N_l give
a basis of its integral plane.

Indeed the B boundary stays constant through the run, so g
annihilates all the indicated classes. The negative labels are
semistable by the proper quotient test and the positives by the
sign on t. The category at g has just U,D as stable simples.
The length basis at each step contains P_l,N_l, so the two span
the saturated integral lattice of the plane. The sign of its
determinant is positive in the order N_l,P_l by the opposite
θ-values, where θ is the strict separator. This gives all the
formulas, including the first assertion about P_i. The slopes
n_l/m_l strictly increase.

## The third position and the recurrence

List all changes along the A chain between A and A', in order,
and denote their negative kernels by N_l, with l running through
a list I, allowing repetitions. Then

    i ≤ l ≤ r          for all l∈I,
    A' = A + Σ_{l∈I} N_l,                  R+T = U+V+Σ_{l∈I} N_l.

Indeed the weight of each kernel is smaller than p(A)<p(R)
and its length is smaller than ℓ(A')<ℓ(T). This proves the bounds
and the identities follow from the sequences. In particular all
intervening A labels have g-value one. This last assertion about
total values does not require strict positivity on their quotients.

Let h' be the primitive A boundary of V, the new boundary for
the next run. Write m=m_r and n=n_r. Then

    h' = m h + n x + b g,          b=Σ_{l∈I} (n m_l−m n_l) ≥ 0.

In fact h' vanishes on V and A'. Its values on U,D are −n,m,
since they are proportional to this pair, h' is nonnegative
on D, and P_(r−1),V are a basis of the plane with h' taking
value one on P_(r−1) by the next switch. The value on A follows
from the preceding formula for A' and the weak slope inequalities.
This proves the recurrence.

## Scope

The two procedures need not have the same B position at a switch
in this argument. The actual stable neighbor D can be used between
them. The recurrence concerns a tail of triangles and does not
exclude an infinite sequence of such runs.

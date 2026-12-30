# The graded Cartan exponent as a Bott index of almost commuting matrices

Date: 2026-12-26T13:54:56+09:00
Agent: Codex /root/winding
Status: proved/agent for the operator estimates and index formula. No independent audit or owner check.

## Statement and inputs

Let D be a finite-dimensional split basic complex algebra of finite
global dimension g, graded by integers, with homogeneous primitive
vertices of degree zero giving a splitting S of the semisimple quotient.
For the Cartan matrix C(u) whose entries count homogeneous dimensions
in the corresponding corners, write det C(u)=±u^e. In (12) we give
a formula for (−1)^n e as the Bott index of a unitary and an invertible
operator on the bar boundaries of length n, for all large n. Their
commutator tends to zero in norm. Vanishing of this index is open.

Here are the precise prior agent inputs. Paths are repository-relative.

* threads/cartan-determinant-proof/notes/2026-12-12-201556-local-contractions-and-cyclic-rotation.md,
  section "A contraction on a fixed number of letters", (1) and the
  singular-value conclusion immediately after it. We use the uniform
  gap of the open bar differential on the orthogonal complement of
  its kernel in all large lengths.
* threads/resolving-pic/notes/2026-12-16-044126-logarithmic-variance-of-internal-degrees.md,
  section "Differentiating a twist", the commutator estimate immediately
  after (5) and the bound on q at the end of the section, **before**
  summing over bands. No stationary-state assertion is required.
* threads/resolving-pic/notes/2026-12-14-152412-the-graded-cartan-exponent-and-a-circle-of-bar-comparisons.md,
  section "A marked letter", through (1), for the two isomorphisms
  and the winding computation. These are also recalled below. There is
  no need for the comparisons of pairings involving cyclic boundaries.
* For the implication to resolving PIC, use
  threads/resolving-pic/notes/2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md,
  including its passage to the finite-global-dimension algebra.

We use operator norms throughout. Constants in bounds denoted by C
below may change from line to line. They depend on D, its grading and
a single fixed product metric, but never on bar length or on the circle
parameter.

## Bar spaces and the estimate with weights on both sides

Write J for the radical, V_l for J^{⊗_S l}, d_l for the open bar
differential merging adjacent letters with signs starting with plus,
and m for multiplication on J. Equip J with a Hilbert space structure
orthogonal by vertex corners and internal weights, and take product
metrics. Write

    B_l = im d_{l+1},     X_l = B_l^⊥,    P_l = projection onto B_l,
    Δ_l = d_l* d_l + d_{l+1} d_{l+1}*,      W_l = (1+Δ_l)^{1/2}.

A star denotes the Hilbert adjoint. All these maps preserve corners and
weights. For large l, ker d_l=B_l by vanishing of Tor. The restriction
d_l:X_l→B_{l−1} is an isomorphism with inverse bounded independently
of l by the first input. The Laplacian intertwines with d and d* and
commutes with the projections. In particular the inverses of d_l on
these spaces remain uniformly bounded if a factor W_{l−1} is applied
to the input. On each singular direction the resulting bound is

    sqrt(1+s²)/s ≤ sqrt(1+c^(−2))

for the common lower bound c>0 on the nonzero singular values s.
The analogous assertion holds for the inverse of d_{l+1}* on B_l.

Recall also that Δ_l is a sum of translates of fixed one- and two-letter
operators. In the two products defining Δ the disjoint merge and split
terms cancel in pairs, and the overlaps have the asserted short supports.
In particular ||Δ_l||≤C l. Leaving a fixed number of letters at either
end out of the open Laplacian changes it by uniformly bounded norm
when the shortened operator is extended by identities. We will use
the following consequence. If a map M between such strings acts only
on a bounded number of letters at their ends, with bounded norm, and
transports the remaining interior string unchanged, then

    ||W_out M W_in^(−1)|| ≤ C.                                  (1)

One can leave marked extra letters outside the W operators. Indeed,
on input and output the quadratic form of 1+Δ is uniformly equivalent
to the quadratic form of 1+Δ on the common interior, extended by
identities, since both Laplacians are nonnegative and their difference
on the given side is bounded. The map intertwines the common interior
operators. This works for rotations by one letter too, by taking the
unchanged interior in its transported position.

Write a(x) for the weight of a homogeneous letter. Let F_l be the
diagonal operator on V_l with value

    F_l(x₁...x_l) = Σ_{j=1}^l (l−j) a(x_j).

Thus F_l is the sum of the weights of all the proper nonempty prefixes.
Put D_l = d_l F_l − F_{l−1} d_l. The second input, with D_l called L_l
there, gives

    ||D_l 1_{Δ_l≤E}|| ≤ C sqrt(l) (1+E),
    ||Δ_{l−1} D_l − D_l Δ_l|| ≤ C sqrt(l).                     (2)

It follows that

    ||W_{l−1}^(−1) D_l W_l^(−1)|| ≤ C sqrt(l) log²(2+l).        (3)

Indeed split each space into spectral bands 2^j ≤ 1+Δ < 2^{j+1}
for j≥0. There are at most C log(2+l) of them. For band pairs with
indices at distance at most one the first bound in (2) gives C sqrt(l)
after multiplying by the two inverse weights. For more distant bands
the spectra are separated by at least one. Compress the second bound
in (2) to the two bands. The norm of the corresponding block of D_l
itself is at most C sqrt(l). To see this, for selfadjoint U,V with
min spec U ≥ max spec V+1 the solution of UY−YV=Z is

    Y=∫₀^∞ exp(−tU) Z exp(tV) dt,

of norm at most ||Z||, and the other order is handled by a sign.
Summing the block bounds proves (3).

Now fix a large n, put N=F_n/n, P=P_n, W=W_n, and let

    ε_n= log²(2+n)/sqrt(n).

For l=n,n+1 the right side in (3), divided by n, is O(ε_n). We claim

    ||(1−P) N P W^(−1)|| + ||P N (1−P) W^(−1)|| ≤ C ε_n.         (4)

For b in B_n one has d_n N b = D_n b/n, and applying the inverse of
d_n on X_n recovers (1−P) N b. Its product with W_{n−1} is uniformly
bounded as shown above. This proves the first bound by (3). For x in X_n
use d_{n+1}* N x = −D_{n+1}* x/n and the corresponding inverse of
d_{n+1}* on B_n to get the second. The adjoint versions with W^(−1)
on the left also follow.

## Marking a letter

For a tensor space write brackets for the sum of diagonal corners of
total weight zero. Unless noted, restrict all spaces and projections
below to these parts. Set

    U=[V_n],     B=[B_n],     I₀=[J⊗_S V_n],     I=[J⊗_S X_n],
    Π=1⊗(1−P),    V=1⊗W,      N_I=1⊗N.

Thus Π projects from I₀ onto I. On I₀, (4) applies equally to the
off-diagonal blocks of N_I for Π and 1−Π with V^(−1) on the right
or left. Write elements of I₀ as (a,x) for a marked letter a and n
following letters x. The letter and its weight will be distinguished
by writing w(a) for its weight from now on.

Define L,R on I₀ by

    L(a,x) = d_{n+1}(a x),          R(a,x)=(−1)^{n−1}d_{n+1}(x a).

We also write L,R for the restrictions to I. There they are
isomorphisms to B by the two bar reductions in the third input.
Here and below inverse symbols always use these restrictions.

For clarity on the winding computation, put J(u) for the matrix
C(u)−1. On the full spaces the reductions give B_n(u)=J(u) X_n(u)
for the graded dimension matrices. Consequently X_n(u)=J(u)^n C(u)^(−1).
The usual graded simple resolutions give det C(u)=±u^e for an integer e.
For z=exp(iθ) put Z(a,x)=z^{w(a)}(a,x). Then

    wind det(Z|I)
      = [u^0] tr(u J'(u) J(u)^n C(u)^(−1))
      = (−1)^n e.                                              (5)

In fact the first equality counts the total weights of the marked
letters. For the second, divide the scalar polynomial y^n by 1+y
and substitute J(u). Each polynomial contribution vanishes by taking
the constant coefficient of a logarithmic-variable derivative of
tr(J(u)^k)/k for k>0. The remainder gives the logarithmic derivative
of the determinant with the displayed sign.

Here are the uniform estimates on both inverses. In the notation above,

    ||V L^(−1)|| + ||V R^(−1)|| + ||L^(−1) W|| + ||R^(−1) W|| ≤ C. (6)

First, on I the operator −1⊗d_n is uniformly bounded below, and L
differs from it only by the first merge. With t₁ the signed right
rotation on U, −t₁ R differs from it only by the last merge rotated
to the front. These two endpoint terms have norms at most ||m|| and
raise the radical power of the marked first letter. To spell out
the lower bounds, split J orthogonally by its radical layers J^j/J^{j+1}.
For L or −t₁ R the diagonal layer operators are restrictions of
−1⊗d_n with common lower bound c. For input y=Σ y_j decomposed by
layers, and output v, we have successively

    c ||y_j|| ≤ ||v|| + ||m|| Σ_{k<j} ||y_k||.

There are only a fixed number of layers, so ||y||≤C||v||. The same
endpoint formulas now bound ||(1⊗d_n)y|| by C||v||. Since on I the
squared V-norm is the sum of the squared norm and this latter squared
norm, we get the first two terms in (6).

For the other two, let b lie in B. Then

    ||W b||² = ||b||² + ||d_{n+1}* b||².

For L*, project d_{n+1}* b to I. All splits except that of the first
letter combine into −1⊗d_n* applied to b split after its first letter,
hence already land in I. The omitted part therefore has norm at most
||m|| ||b||. Similarly for R* move the last letter of d_{n+1}* b to
the front with the sign (−1)^{n−1}. The splits other than that of the
last letter already land in I, and the same error bound holds. Thus
||W b||≤C||L* b|| and ||W b||≤C||R* b|| by the unweighted inverse
bounds. Taking adjoints proves (6).

## The marked transport is almost a unitary conjugate of a fixed matrix

Let t=t_z be signed right rotation on U, multiplying by z to the
weight of the last letter, and use a dot for (1/i)∂/∂θ. Set

    T_z = L Z R^(−1) : B → B,        K=K_z=L Z + t R : I₀ → U.

Because total weight is zero, we have exactly

    [N,t]=dot t.                                                (7)

On I₀ the internal merges cancel in K. Its two terms are

    z^{w(a)} (a x₁) x₂...x_n,
    (−1)^{n−1} z^{w(x_n)+w(a)} (x_n a) x₁...x_{n−1},

where the parenthesized adjacent letters are multiplied in D. Hence

    ||K|| + ||W K V^(−1)|| ≤ C,
    ||N K − K N_I − dot K|| ≤ C/n.                             (8)

The weighted estimate follows by (1). For the second bound, the change
in F_n relative to x is (n−1)w(a) for the first term and
n(w(x_n)+w(a)) for the second, using total weight zero. All derivatives
here have the displayed signs because the dot has the factor 1/i.

By T_z=−t|B+K R^(−1), and by its inverse T_z^(−1)=R Z^(−1) L^(−1),
the norms of T_z and its inverse are bounded uniformly. For the inverse
use R Z^(−1)=−t* L+t* K Z^(−1). The same identities and (1), (6), (8)
give the two off-diagonal estimates

    ||W(1−P)t P|| + ||W(1−P)t* P|| ≤ C.                         (9)

For example the first operator equals W(1−P)K R^(−1) P. For the
second use t* L=−R Z^(−1)+t* K Z^(−1), and note that Z commutes
with V, and ||W t* W^(−1)|| is uniformly bounded by (1).

Write A=P N|B and A_I=Π N_I|I, both selfadjoint. We first show

    || A_I R^(−1) − R^(−1) A || ≤ C ε_n.                       (10)

Indeed it suffices to bound

    R^(−1) (A R − R A_I) R^(−1).

In the middle, using R also on I₀, we have on I

    A R − R A_I = P (N R − R N_I) + P R(1−Π) N_I.

Here R(1−Π) has norm at most ||m|| since d_n kills B_n and only
the last merge remains. For this second term use (4) on I₀ with the
V^(−1) weight and ||V R^(−1)||≤C.

Let ρ:I₀→[V_{n+1}] move a to the end with the sign (−1)^{n−1}.
Thus R=d_{n+1}ρ. If a₀ denotes multiplication by w(a) on I₀, then
F_{n+1}ρ = ρ(n N_I−a₀), because the sum of weights on x is −w(a).
Consequently on I₀

    N R − R N_I = − D_{n+1} ρ / n − R a₀ / n.

Sandwiched between R^(−1) P on the left and R^(−1) on the right,
the first term has norm O(ε_n) by (3), (6), and
||W_{n+1}ρ V^(−1)||≤C from (1). The second term has norm O(1/n)
because a₀ preserves I. This proves (10).

We claim the following uniform approximate commutator identity,

    || [A,T_z] − dot T_z || ≤ C ε_n.                            (11)

Decompose T_z on B as −P t|B + P K R^(−1). For the first term,
(7) leaves just the two errors

    P N (1−P)t|B,          −P t(1−P) N|B

in the commutator minus derivative. Each has norm O(ε_n) by (4)
and (9), using the adjoint for the second.

For the second term the commutator minus derivative is

    (A P K|I − P K A_I − P dot K|I) R^(−1)
             + P K|I (A_I R^(−1) − R^(−1) A).

The last summand has norm O(ε_n) by (8) and (10). Inside the first
parenthesis expand the two compressions, obtaining the restriction to
I of

    P(N K − K N_I − dot K) − P N(1−P) K + P K(1−Π) N_I.

After multiplying by R^(−1), the first term is O(1/n) by (8), the
second O(ε_n) by (4) and ||W K R^(−1)||≤C, and the third O(ε_n)
by the marked version of (4) and (6). This proves (11).

## Winding and the endpoint defect

On 0≤θ≤2π consider the path

    exp(−iθ A) T_{exp(iθ)} exp(iθ A).

Differentiating and using (11), its speed in operator norm is bounded
by C ε_n. The exponentials are unitary, regardless of the size of A.
The entire path is thus within 2π C ε_n of T_1. Since ||T_1^(−1)||
is uniformly bounded, for all large n this ball consists of invertible
operators and admits a single-valued continuous logarithm of the
determinant. More directly, the path is joined to T_1 by straight
segments of invertible matrices. The two endpoints of the path have
the same determinant, but they need not be equal as matrices. In fact,
put U_B=exp(2πi A). The exact endpoint formula is

    (−1)^n e = (1/(2π i)) tr log (U_B^(−1) T_1 U_B T_1^(−1)).   (12)

The logarithm is the branch at the identity, well-defined for large n.
Indeed multiply the preceding conjugated path on the right by T_1^(−1).
It stays within norm <1 of the identity and starts at the identity.
Its determinant still winds as det T_z, which has winding given by (5).
The trace of the logarithm divided by 2πi at the endpoint therefore
gives exactly that winding. In particular, along any nonzero exponent
this sequence of pairs of asymptotically commuting, uniformly bounded
invertible matrices has nonzero Bott index in every large length.

It would suffice to join U_B to the identity by unitaries commuting
with T_1 up to error o(1) uniformly along the path. Indeed their
multiplicative commutators then remain in the logarithm ball at the
identity, and the trace logarithm is continuously integer-valued in
units of 2πi, hence zero.

One cannot conclude this from small speed alone. For instance use
cyclic shift on n vectors indexed 0,...,n−1 with the wrap entry
multiplied by z, and diagonal A with entries −j/n. Conjugation by
exp(−iθ A) as above gives the original shift multiplied by exp(iθ/n).
The speed tends to zero but the determinant winds once. More
structure of the bar matrices is needed to rule out a nonzero integer
in (12). No general vanishing claim is made here.

## Canonical implications

For the algebra of [claim 60](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md),
a discrepancy forces nonzero indices in arbitrarily large lengths.
A path as specified after (12) would exclude it over ℂ.

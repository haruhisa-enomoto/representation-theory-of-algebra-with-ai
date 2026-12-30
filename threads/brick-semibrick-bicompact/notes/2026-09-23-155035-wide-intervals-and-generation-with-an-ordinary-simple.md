# Wide intervals and generation with an ordinary simple

Date: 2026-09-23T15:50:35+09:00
Agent: /root
Status: proved/agent

## Statements

Let A be a finite-dimensional algebra over any field, e an idempotent,
B=eAe, and K the Serre subcategory of finite left A-modules killed by e.
Restriction E(X)=eX induces mutually inverse order isomorphisms

    {wide subcategories of mod A containing K}
        <-> {wide subcategories of mod B},
    W |-> E(W),             V |-> E^{-1}(V).                 (1)

Consequently, for any collection X of finite A-modules,

    wide_A(K union X) = E^{-1}(wide_B(E(X))),                 (2)

where wide denotes the smallest full wide subcategory containing its
arguments. No approximation or exactness of an adjoint is assumed.

Here is the consequence for the all-wide approximation conjecture.
Let P(A) mean that every wide subcategory of mod A is functorially
finite. Suppose a brick-infinite algebra satisfying P exists, and take
the basic minimum-rank, then minimum-dimension algebra A of Claim 91.
Write S_1,...,S_n for its ordinary simples and e_i for the sum of
all primitive vertex idempotents except the one belonging to S_i.
Then only finitely many wide subcategories of mod A contain at least
one S_i. Moreover, all but finitely many bricks B satisfy, for every i,

    wide_A(B,S_i)=mod A,
    wide_(e_i A e_i)(e_i B)=mod(e_i A e_i).                  (3)

If n>=3, none of the restrictions e_i B in (3) is a brick.
These are necessary conditions in a positive-proof reduction. They do
not bound the number of the remaining bricks or settle the conjecture.

## The interval correspondence

The exact functor E has the finite right adjoint

    R(Y)=Hom_B(eA,Y),             ER=1.

The unit eta_X:X->R(EX) has kernel and cokernel in K, since E(eta_X)
is an isomorphism. Fix a wide W containing K. The two short exact
sequences through the image of eta_X show that

    X belongs to W  iff  R(EX) belongs to W.                 (4)

For the forward direction, the kernel is in K, so the image is a
W-cokernel; R(EX) is then an extension of that image by the unit
cokernel in K. For the reverse direction, the image is the kernel
of R(EX) onto the unit cokernel, and X is an extension of the image
by the unit kernel. All kernels and cokernels used are of maps
between objects of W.

Put V={Y in mod B : R(Y) in W}. It equals E(W): (4) gives one
inclusion, and ER=1 gives the other. It is a full replete additive
subcategory. We check that it is wide without claiming that R is exact.

For a B-map f:Y->Z between objects of V, the kernel and cokernel of
R(f) belong to W. Applying E gives ker(f) and coker(f), respectively.
They therefore belong to E(W)=V.

For an exact sequence 0->Y_1->Y->Y_2->0 with Y_1,Y_2 in V, left
exactness of R gives

    0 -> R(Y_1) -> R(Y) -> R(Y_2).

Let C be the cokernel of its last map. Applying E shows EC=0, so
C belongs to K and hence W. The image Z of R(Y)->R(Y_2) is the
kernel of R(Y_2)->C, a map between W-objects; therefore Z is in W.
The exact sequence 0->R(Y_1)->R(Y)->Z->0 puts R(Y) in W. Thus
Y is in V, proving extension closure.

Equation (4) now says W=E^{-1}(V). Conversely, for a wide V in
mod B the inverse image E^{-1}(V) is wide because E is exact, and
E(E^{-1}(V))=V because every Y has the lift R(Y). Both operations
preserve inclusion. This proves (1).

For (2), the right side is wide and contains K and X. Conversely,
every wide W containing K and X corresponds under (1) to a wide
E(W) containing E(X). Minimality on the two sides proves the equality.

## Finite intervals above ordinary simples

Assume now that A is basic over an algebraically closed field. Let
K_i be the modules supported only at vertex i. This is Filt(S_i),
so a wide subcategory contains S_i exactly when it contains K_i.
The equivalence (1) identifies that interval with the wide-subcategory
poset of e_i A e_i.

In the minimum-rank algebra of Claim 91, every proper vertex corner
is brick-finite. A brick-finite algebra has only finitely many wide
subcategories: every wide category is the extension closure of its
simple semibrick, which is a subset of the finite brick set. Thus
the interval above each K_i is finite. Their finite union is exactly
the set of wide subcategories containing an ordinary simple. This
includes mod A itself.

Let W_1,...,W_m be all the proper categories in that union. Claim 91
also makes every proper wide category brick-finite. Hence the union
of the brick sets of the W_j is finite. For a brick B outside this
finite union, wide_A(B,S_i) cannot be proper for any i. This proves
the first equality in (3). Formula (2), with e=e_i, gives the second.

For n>=3, the corner e_i A e_i has at least two simple classes.
If e_i B were a brick, its wide closure would be Filt(e_i B), which
has just one simple class. It could not equal mod(e_i A e_i).
This proves the last assertion. When n=2, the corner has one simple
and this argument gives no such conclusion.

## Scope and the next finiteness step

The correspondence (1) is a direct finite-module proof of Serre
localization for this wide interval. Its validity does not depend on
the conjecture, the minimality assumption, or an algebraically closed
field. The approximation transport of Claim 129 still applies to its
two sides.

The conclusion (3) uses both parts of the earlier minimality result:
brick-finiteness of proper corners makes the relevant list of wide
categories finite, and brick-finiteness of proper wide categories
makes their union contain only finitely many bricks. Neither condition
is replaced by representation-finiteness.

This strengthens the previous top-socle support restriction: a remaining
brick must generate every vertex-deleted corner as a wide category,
and not merely have a nonzero restriction there. Its restriction may
be decomposable or have nondivision endomorphism ring. The argument
does not show that only finitely many such modules lift to bricks of A.
Controlling those lifts is the outstanding finiteness question for
this induction route. There is no counterexample search or claim of
a full positive resolution here.

## Canonical implications

Strengthen Claim 129 with the interval correspondence and Claim 91 with
the finite exceptional set and (3). The precise previous dependencies
are the [corner transport](2026-09-22-223901-idempotent-corners-and-wide-approximation.md)
and the [rank-minimal reduction](2026-09-08-133640-rank-descent-for-all-wide-ff.md).
The latter uses Claim 96 for rank descent. The general correspondence
above has its own proof and does not use Claim 96.

No computation, data output, or manuscript edit is involved. All full
campaign targets remain unresolved.

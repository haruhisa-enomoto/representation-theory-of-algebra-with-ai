# One delayed death detects every opposite unit obstruction

Date: 2026-10-13T13:32:00+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: an adjunction criterion and its application to the existing corrected
localized return. No qualifying finite return or ordinary GSC counterexample
is constructed.

## 1. An actual counit and one finite-lifetime object suffice

Work in enhanced triangulated categories, so the cones of the natural
transformations below are functorial. Let T have actual right adjoint R,
unit eta:Id->RT, and counit epsilon:TR->Id. Put

    C=Cone(epsilon).

Assume, for some a>=0, that T^a C=0 as a functor. Equivalently, the ACTUAL
map T^a epsilon:T^(a+1)R->T^a is invertible. Applying more powers of T
and iterating this identity gives

    T^(m+r) R^r = T^m                 (m>=a, r>=0),       (1)

where the displayed isomorphisms are induced by the counit, not inferred
from equality of classes or of selected object profiles.

**Proposition.** Suppose there is X with T^m X=0 for some m and
T^a X!=0. Then R^b eta fails to be invertible for every b>=0. More
precisely, if ell is the least positive integer with T^ell X=0, then
R^r X has exact T-lifetime ell+r for every r>=0.

**Proof.** Necessarily ell>a. The counit identities give

    T^(ell+1) RX = T^ell X = 0,
    T^ell RX = T^(ell-1) X != 0.

Thus RX has lifetime ell+1, and induction proves the assertion about
R^r X. If R^b eta were invertible, applying further powers of R to it
and iterating would give

    R^b X = R^(b+1) TX = ... = R^(b+ell) T^ell X = 0.

This contradicts the established positive finite lifetime of R^b X. QED.

Thus an unbounded family of finite lifetimes need not be separately
constructed once the actual eventual counit is established. ONE object
which dies later than the counit exponent produces the family by the
actual right adjoint. This is a sufficient criterion, not an assertion
that every asymmetric adjunction must have such an object in an arbitrary
ambient category.

## 2. Detecting that object from the localized counit defect

Suppose q is an exact functor to another enhanced triangulated category,
F is an exact endofunctor there, and there is a specified compatibility
qT=Fq. Assume that the actual localized counit

    q epsilon:FqR -> q

is invertible. Hence

    F^r qR^r = q                                      (2)

for all r>=0, again using these actual maps.

**Theorem.** If T^a C=0 and qRC is not the zero functor, then every
opposite eventual-unit test R^b eta fails. It suffices to check qRC(V)!=0
on one object V.

**Proof.** Set Z=C(V), and choose V with qRZ!=0. The hypotheses imply
a>=1, since a=0 would give C=0. Define the finite object

    X=R^(a+1) Z.

Equations (1) and (2) give

    T^(2a+1) X = T^a Z = 0,
    qT^a X = F^a qR^(a+1) Z = qRZ != 0.               (3)

Consequently X has a finite T-lifetime strictly greater than a and at
most 2a+1. Apply Section 1. All objects stay compact when T, R and C
preserve compact objects and V is compact. QED.

The nonvanishing qRC is a sufficient discriminator. Its vanishing does
NOT establish eventual-unit symmetry or exclude an asymmetric return.
For example, an already invertible counit has C=0 and could still have
an opposite unit obstruction in a nonproper category.

## 3. The full coefficient test in the existing finite host

Use the setup and conventions of the inherited
[finite quotient-counit correction](2026-10-10-095728-finite-phantom-correction-clears-the-actual-quotient-counit.md),
Section 7. That construction and its provenance are inherited here, not
independently audited. Write A_H for the intrinsic smooth proper host
algebra, q for its localization (including its phantom factor), and J for
the compact denominator generator. Write E=RHom_(A_H)(J,J)^op; this note
uses E rather than that section's D to avoid confusion with field duality.
All module categories in this section are left module categories. The
fully faithful functor

    i(Y)=J tensor_E^L Y

identifies D(E) with ker(q). The corrected perfect return T has actual
right adjoint R and invertible q epsilon. Its actual counit cone and
restricted return are

    Delta=RHom_(A_H)(J,C),
    U=RHom_(A_H)(J,TJ),
    C=J tensor_E^L Delta,
    Ti=i(U tensor_E^L -).

Here Delta is a perfect E--A_H bimodule. No E^e-perfection of U, or
smoothness of E, is assumed. Define the ACTUAL adjoint coefficient

    W=qR(J),                                           (4)

retaining its right E action. Unlike the similarly named coefficient in
the earlier correction note, (4) refers to the already corrected return
T and includes q. Then

    qRC = W tensor_E^L Delta.                          (5)

This is an identity of functors/kernels with the full input action, not
an equality after forgetting the E action. It follows by applying qR to
C=J tensor_E^L Delta; these enhanced functors preserve coproducts and
commute with the displayed coefficient tensor.

Combining the inherited mortality criterion with Section 2 gives a
sufficient pair of tests:

    U^a tensor_E^L Delta = 0 for some a>=0,
    W tensor_E^L Delta != 0.                           (6)

The first establishes the actual full-host eventual counit. The second
then establishes failure of EVERY opposite eventual unit. One may check
the second on the compact host generator A_H: a nonzero kernel/functor
which preserves coproducts cannot vanish there and on all its thick
closure while remaining nonzero on host compacts.

In particular, (6) avoids having to choose and terminate an independently
lifted source lifetime ladder. It also avoids requiring nilpotence on the
entire denominator category. It does not assert that (6) has been realized.

For a fixed corrected T, the new second test is a single derived tensor
nonvanishing. If T is changed, its actual right adjoint, Delta, U and W
must all be recomputed. Killing the OLD Delta under a new restriction is
not the first assertion of (6). This self-consistency is the unresolved
construction problem, not a dispensable technical check.

## 4. A transparent model, and the finite-truncation defect

This section is an explanatory model, NOT a finite algebra construction.
Let the category be bounded complexes of finite-support families of
finite-dimensional k-vector spaces indexed by 0,1,2,... . Write e_i for
the one-dimensional simple at position i. Fix a vector space V of
dimension r>=2, and define exact functors by

    T(e_0)=0,              T(e_1)=e_0 tensor V,
    T(e_i)=e_(i-1)         (i>=2),
    R(e_0)=e_1 tensor DV,  R(e_i)=e_(i+1) (i>=1).

Here D is vector-space duality. These formulas specify an adjunction
T left adjoint to R. At e_0 its counit is the evaluation
V tensor DV->k; at every e_i with i>=1 it is the identity. Thus

    C(e_0)=e_0 tensor ker(V tensor DV->k)[1],
    C(e_i)=0 for i>=1,
    TC=0.

Let q discard position 0. It induces the usual lowering functor F on
positions 1,2,... and q epsilon is invertible. Nevertheless

    qRC(e_0)=e_1 tensor DV tensor ker(V tensor DV->k)[1]

is nonzero. This realizes the sufficient criterion at a=1: the forward
functor kills its counit defect, whereas the adjoint moves that defect
out of the killed subcategory. No characteristic restriction is needed;
the evaluation is surjective and its kernel has dimension r^2-1.

Truncating to positions 0,...,N, N>=1, does not preserve this mechanism.
The actual right adjoint now has R(e_N)=0, so C(e_N)=e_N. The least
whole-category eventual-counit exponent is N+1, when T^(N+1)=0.
There is no T-mortal object with lifetime greater than that exponent,
and both eventual adjunction tests hold by nilpotence. In particular the
new terminal defect cannot be omitted by retaining the old counit table.
This is a concrete illustration of the extra-defect problem in a finite
realization, not an exclusion of realizations using infinitely many
modules over a finite-dimensional algebra.

## 5. Present construction boundary

The inherited finite correction supplies q epsilon invertible, but supplies
neither assertion of (6). This attack has not computed their truth for a
particular corrected kernel. Its new leverage is the finite opposite-side
discriminator and the automatically manufactured delayed-death object.

The next discriminating mathematical task is to control the actual
coefficient Delta of a specified correction so that it is U-mortal but
not killed by W. A finite ordinary realization must then preserve the
actual successful counit test and the opposite obstruction while checking
all added dual-regular defects. The intrinsic smooth proper dg host is
not itself the requested ordinary finite-dimensional algebra.

## Canonical implications

Add the one-object/adjoint-coefficient criterion as claim85. The active
localized-return route now has (6) as an alternative to constructing an
entire family of mortal terminal remainders. The finite-side construction
and ordinary realization remain open; the campaign is not resolved.

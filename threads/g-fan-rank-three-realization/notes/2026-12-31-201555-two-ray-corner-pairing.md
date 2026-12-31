# A multiplication pairing for a two-ray corner

Date: 2026-12-31T20:15:55+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Use R_i, m_i, D_i and right projectives as in the
[one-ray pairing](2026-12-31-200809-opposite-pairings-and-short-path-realizations.md).
We give a second necessary test over arbitrary fields, including
nonsplit basic algebras. In the following coordinates the order of
vertices is i,j,k. Assume the (+,−) part of the ij corner has precisely
the two mixed rays

    A=e_i−e_j,        C=e_i−2e_j.

Assume the extreme mixed ray of the ik corner next to e_i is 2e_i−e_k
and the extreme mixed ray of the kj corner next to −e_j is
F=e_k−2e_j. Finally suppose

    H=e_i−e_j−e_k,      U=2e_i−2e_j−e_k

are rays, and H is adjacent to both −e_j and −e_k. Then

    A is adjacent to F   ⇔   U is adjacent to −e_j.

## The pairing

Put X=A_{ij}, Y=A_{ik}, Z=A_{kj}, W=A_{jk}. By the extreme-ray
calculation X is cyclic on the left with right top dimension two,
Y has left top dimension two and Z right top dimension two. Represent
H by [p q]. Its two adjacencies give

    X=pR_j+qZ,      Y=pW+qR_k.

If X=YZ, substitution gives X=pWZ+qZ⊆X m_j+qZ, hence X=qZ by
Nakayama. The differential of H would have a redundant source
summand. Thus YZ lies in m_i X since X has simple left top. Write

    I=(YZ+X m_j)/X m_j ⊂ X/X m_j.

The first displayed equation shows dim_{D_j} I≥1. It is at most
one since the double top X/(m_i X+X m_j) is nonzero. Thus I has
right dimension one and the double top has dimension one on each
side, identifying D_i and D_j up to a choice of generator. In
particular their dimensions over the ground field are equal.
The left action of m_i on I is zero since I is right simple and
m_i is nilpotent. Hence I also has left dimension one. The product
therefore induces a pairing between two spaces of dimension two

    (Y/m_iY) × (Z/Zm_j) → I.

Choosing a generator of I identifies the respective division rings
for this pairing, possibly by a different identification than for
the double top. We show that both tests detect rank two.

## The edge A,F

Represent A by x generating X on the left, C by [x x′] generating
X on the right, and F by [z₁ z₂] generating Z on the right. The
first column of C can be taken to be x because x is nonzero on
the double top. The only nonautomatic compatibility condition is

    X² = (xR_j)² + {(y z₁,y z₂): y∈Y}.                       (1)

Modulo X m_j the x-line and I are complementary, so (1) implies
rank two. Conversely care is required since the second summand in
(1) need not be a right R_j-submodule.

Let S={s∈R_i : sx∈xR_j}. This is local with residue D_i. Indeed
for each residue class in D_i one can match its action on x in
the double top by an element of D_j. Lift this latter element to
r∈R_j and write xr=sx using left cyclicity. Then s∈S lifts the
desired class, and the kernel is nilpotent. Now Q=X/xR_j is cyclic
as a **left S-module**. This follows from the corner edge C,A:
to obtain an arbitrary array (0,v) as a homotopy boundary
s[x x′]+xN, the first entry forces s∈S, and the second gives
v∈Sx′+xR_j. Thus the nonzero simple quotient X/(xR_j+X m_j) of Q
is exactly its S-top. Rank two of the pairing says that the image
of Y in Q² surjects onto this top in both coordinates together.
This image is a left S-submodule, so Nakayama gives (1).

## The edge U,−e_j

Write the differential of U as [D B], where D is a two by two
array over X and B a column of length two over Y. The edge says

    X² = D R_j² + B Z.                                      (2)

Modulo X m_j the first term has right dimension at most two and
the full array has dimension four. The second term has dimension
at most the pairing rank, so the edge requires rank two.

Assume conversely the pairing has rank two. Since XWZ⊆X m_j,
the zero left kernel of the pairing gives XW⊆m_iY. We already have
YZ⊆m_iX. In the self-pair homotopy array for U one may now reduce
each cross block modulo its left radical. The off-diagonal source
changes disappear, and both reduced arrays have the form

    M D̄+D̄ N,       M B̄+B̄ N′,

respectively, with M a two by two matrix over D_i. In the first
array each row is in (X/m_iX)², of left dimension two. In the
second it is in Y/m_iY, also of left dimension two. Each array
must have independent rows. Otherwise a row change puts a zero
in the last row, which could then vary only in the span of the
other row, contradicting presilting. Consequently D induces an
isomorphism onto the two copies of the double top, and B Z fills
both copies of I modulo X m_j by the rank assumption. Both terms
of (2) are right R_j-submodules, so right Nakayama proves (2).
This establishes the equivalence.

The [incidence certificate](../../../results/g-fan-rank-three-realization/path-profiles.md)
uses this test and its opposite on the September list.

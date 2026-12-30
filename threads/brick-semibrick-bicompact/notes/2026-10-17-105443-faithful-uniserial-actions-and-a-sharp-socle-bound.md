# Faithful uniserial actions and a sharp socle bound

Date: 2026-10-17T10:54:43+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Let R be basic local finite-dimensional over an algebraically closed field
of arbitrary characteristic, and let M be a faithful uniserial left R-module
of length l>=2. Write

    r=dim_k R,       s=dim_k soc(_R R).

Then 1<=s<=l-1, and the following sharp bound holds:

    r <= s l-s(s+1)/2+1.                                  (1)

For the associated local framing Lambda=[[k,0],[M,R]], E-finiteness,
and hence finite-size uniqueness, consequently requires

    (l-2s)^2 < 2s^2-2s+4,
    l < 2s+sqrt(2s^2-2s+4).                               (2)

In particular the necessary length bounds for s=1,2,3 are l<=3,6,9.
These are necessary bounds only, not finiteness assertions for all inputs
below them.

## 1. A common triangular realization

By the regular-nilpotent construction in Claim 137, there is T in rad R
acting regularly nilpotently on M. Choose a basis so T is the upper shift.
Faithfulness identifies R with a matrix algebra on k^l. Since M is uniserial,
every element preserves its unique full composition flag; because R is
basic local, its diagonal entries are all the same residue scalar. Thus

    k[T] subset R subset k I + {strictly upper triangular matrices}.

Left multiplication by T defines a nilpotent linear operator L on R.
An element lies in ker L exactly when its matrix image is contained in
ker T=k e_1. Every radical element of R kills that line. Therefore

    ker L=soc(_R R).

This space consists of first-row matrices with zero first entry, proving
s<=l-1.

## 2. Counting possible Jordan blocks of left multiplication

For m=1,...,l put

    b_m=dim(ker L intersect im L^(m-1)).

This is the number of Jordan blocks of L of length at least m, so
r=sum_m b_m. For m=l one has b_l=1: T^(l-1)R=k T^(l-1), since multiplying
T^(l-1) by any strictly upper triangular matrix gives zero.

For 1<=m<=l-1, write an element of R as alpha I+Z with Z strictly upper
triangular. If T^(m-1)(alpha I+Z) lies in ker L, then

    alpha T^m+T^m Z=0.

The first summand is supported on the m-th superdiagonal, and the second
has entries only on higher superdiagonals. Since T^m!=0, alpha=0. A matrix
T^(m-1)Z lying in ker L is consequently supported in the first row, in
columns m+1,...,l. Hence

    b_m<=min(s,l-m)       (1<=m<=l-1).

Summing gives

    r <= 1+sum_(h=1)^(l-1) min(s,h)
      = s l-s(s+1)/2+1,

as asserted. No Jordan normal form for the R-action itself, beyond the
single regular nilpotent T, is assumed.

## 3. Sharpness for every permitted socle size

Fix l>=2 and 1<=s<=l-1, and put t=s-1. Let F_t be the vector space of all
strictly upper triangular matrices supported in the last t columns
(F_0=0), and define

    R_(l,s)=k[T]+F_t.

Left and right multiplication by T preserve F_t, and F_t is closed under
multiplication. Thus R_(l,s) is a local algebra, acting faithfully and
uniserially on k^l. The intersection k[T] intersect F_t is spanned by
T^(l-t),...,T^(l-1), of dimension t. Counting the entries in F_t gives

    dim R_(l,s)
      =l+t(l-1)-t(t-1)/2-t
      =s l-s(s+1)/2+1.

Its left socle consists exactly of the first-row entries in columns
l-t,...,l, and hence has dimension t+1=s. The last t entries come from
F_t. The additional entry E_(1,l-t) is obtained from T^(l-t-1) by
subtracting its entries in the last t columns. No earlier first-row entry
can occur: the corresponding power T^j would also have a nonzero entry
in its second row outside the last t columns, which F_t cannot cancel.
This also handles t=0, when the additional entry is T^(l-1).

Thus (1) is attained for each pair (l,s). This sharpness construction does
not classify all algebras attaining equality, and does not assert that any
of them is E-finite.

## 4. Consequence for the finite-size campaign

The [presentation-space inequality](2026-10-17-103633-presentation-dimension-obstruction-without-injectivity.md)
requires l^2<4r under E-finiteness. Combine this with (1):

    l^2 < 4 s l-2s(s+1)+4.

Completing the square yields (2). This improves the earlier consequence
l<4s of the injection R -> M^s. It uses the flag positions of socle
vectors, not just their total number.

For a nonfaithful uniserial input, apply the statement to the faithful image
R/ann_R M. The local framing with that old algebra is a quotient of the
original triangular algebra, so U descends to it. The socle parameter in
(1)--(2) must then be that of the faithful image, not of the original R.
The case l=1 is the already settled elementary framing case and was excluded
only to keep the range s<=l-1 correct.

## Canonical implications

Extend Claim 137 by the sharp faithful-action dimension bound and its
necessary length consequence under E-finiteness. This is a uniform input
restriction, not a bound on all brick dimensions, and it does not control
the remaining positive-form generic stabilizers. The full finite-size
implication remains open. No computation or new data file was needed.

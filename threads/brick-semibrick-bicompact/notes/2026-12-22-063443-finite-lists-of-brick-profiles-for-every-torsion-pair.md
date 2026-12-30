# Finite lists of brick profiles for every torsion pair

Date: 2026-12-22T06:34:43+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field, n its number of simple types.
Use [normalized module profiles](2026-12-21-232436-the-face-of-profiles-at-a-torsion-pair.md)
h_M(X)=hom(X,M)/|M|, h_Mᵒ(X)=hom(M,X)/|M|. Write h≤g for
coordinatewise order on all incoming Hom tests, equivalently
on all outgoing tests. In particular comparable profiles have
the same normalized composition vector. Write C_t for the
compact convex face defined by h(t)=0=hᵒ(t^⊥).

## The finite lists

Let I=[u,s] run over maximal intervals of tors A avoiding
functorially finite classes. Put F(t)={I:t∈I}, W_I=s∩u^⊥,
d_I=n−rank W_I, C_I=⋂_{t∈I} C_t. On every C_I there is a
canonical list E_I of at most 2(d_I−1) profiles dominating the
whole face by convex combinations. On every nonempty C_t there
is such a list E_t with

    E_t ⊆ ⋃_{I∈F(t)} E_I,       |E_t| ≤ 2 Σ_{I∈F(t)} (d_I−1) ≤ 2n−2.

In each case the list consists of exactly the extreme points
which are maximal for ≤ on the indicated face. Each entry of E_I
is a limit of growing positive labels simultaneous at all points
of I and also a limit of growing simultaneous negative labels.
Labels can be required to be Hom-orthogonal to W_I. In particular
each entry of E_t is a limit of either sign at t. Limits here
allow nets over the ground field itself.

Consequently the maxima of **all** increasing continuous convex
functions on each face occur on its finite list. The composition
vectors form the convex hull of the vectors on the list.
We do not conclude that all extreme profiles are maximal.

## Proof

Fix I. Use the [two cutoff semibricks](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md) at s.
At each sufficiently small r remove the W_I-simples. The remaining
two lists together have at most 2(d_I−1) members. Number them
arbitrarily keeping the signs separate and pass to a subnet r→0
with both lengths constant and all profiles converging, say to
e₁,…,e_q. These points belong to C_I.

For h∈C_I and fixed r approximate h by profiles in V_r∩G_r.
Use the ordinary filtrations there, dominating each approximant
by the mixture of its factor profiles with coefficients the
dimension fractions, by Hom subadditivity. Pass to a limit
of the coefficients and then along the chosen subnet of r,
passing to a further subnet of coefficients for this h only.
The W_I-simple contribution disappears by (2) of the relative
simple lemma. Thus h≤Σ λ_j e_j, with nonnegative coefficients
summing to one. The tuple itself is independent of h.

As in [the strictly separated case](2026-12-21-232436-the-face-of-profiles-at-a-torsion-pair.md#a-finite-list-of-maximal-profiles),
take a minimal sublist with this property. If any entry were
strictly dominated, dominate that larger point by a mixture of
the list. The coefficient of the original entry is less than
one, so cancelling makes that entry redundant. Each retained
entry must also be extreme since dominating a convex decomposition
of it by mixtures forces equality, and minimality then forces
both mixtures to use only that entry. Every maximal extreme
point must occur by domination. This gives E_I. By the
[convex join formula](2026-12-22-062053-orthogonal-products-and-convex-joins-of-profiles-at-infinity.md) the union in the
statement dominates C_t, so the same deletion proof works.
Use the [rank formula for Hasse components](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md)
for the final bound.

To obtain both signs suppose e∈E_I arises from simultaneous
positive labels. For each fixed small r, sufficiently long
members are retained at s and surject onto a member of the
fixed finite 𝒫_r. The kernels are in s^⊥ with p≤r. Filter
by s-negative labels. If e instead arises from simultaneous
negative labels, each sufficiently long such label contains
a member of 𝒩_r. The quotient lies in u by simultaneity of
the original negative label, and has p≤r. Filter by u-positive
labels. In either case at fixed r the removed term is bounded
and the remaining filtration has opposite-sign labels of
strictly positive p≤r on the lists N(s) or P(u) of the
relative simple lemma.

As r decreases, all these opposite labels grow and cluster in
C_I. Hence e is dominated by a point of the closed convex hull
of their growing cluster profiles. Indeed take cluster points
of the dimension-weighted mixtures at fixed r, then let r tend
to zero. A strict linear separation from the indicated hull
would persist uniformly on all sufficiently small-p labels by
compactness, which is impossible. By maximality the point is
e and by extremality e is itself one of those cluster profiles.
For the latter step one can cover the compact cluster set, if
it missed e, by finitely many coordinate half-spaces with
closures missing e. Grouping finite mixtures by first covering
half-space and passing to limits would give a proper convex
decomposition. Finally the bounded changes of the relative
simple lemma make all these growing labels simultaneous and
Hom-orthogonal to W_I, without changing their limits.

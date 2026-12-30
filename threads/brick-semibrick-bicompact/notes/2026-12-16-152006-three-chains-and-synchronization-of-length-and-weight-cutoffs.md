# Three chains and synchronization of length and weight cutoffs

Date: 2026-12-16T15:20:06+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the rank-three E-finite setting of the
[fixed plane theorem](2026-12-16-145820-a-fixed-plane-through-each-run-of-weight-quadrilaterals.md).
At a non-functorially finite cut let p be absolute weight. Choose an
additive length ℓ taking positive rationally independent values on
the ordinary simples. Both ℓ and p distinguish labels. Use the two
procedures of Claims 91 and 117:

* increase length, keeping the maxima among the labels already added,
* decrease weight, keeping the generators among the labels still to
  be removed.

For a negative label the order is by embedding, with the smaller
object first. For positive labels the longer one surjects onto the
shorter one. Both orders increase ℓ and decrease p strictly.

## The case of eventual triangles

The following are equivalent, up to interchanging the signs.

1. The weight procedure eventually always has two positives and
   one negative.
2. The length procedure eventually always has two positives and
   one negative.
3. All sufficiently long negatives are totally ordered by embedding.

The weight procedure always returns to triangles. Thus failure of
eventual triangles would require infinitely many changes of count.

Indeed in either triangle condition every sufficiently long negative
successively occupies the unique position on its side. In the
weight procedure a new negative contains the one just removed,
and in the length procedure the arriving negative contains the
previous maximum. Conversely the chain condition gives a single
negative position eventually in each procedure, by cofinality of
each fixed label on its own side and the escape of lengths under
both procedures. The number of positions on each side is at most
two and the total at least three, proving the assertion.

Suppose these conditions hold. Write N_i in order for the negative
chain. The sufficiently long positive labels have a common partition
into two chains A_j,B_k in both procedures, up to interchanging
the names. Every individual change in either procedure advances
just one chain by one term, after discarding finite prefixes.
There are exact sequences

    0 → N_i → N_(i+1) → P_i → 0,                                (1)
    0 → N_l → A_(j+1) → A_j → 0,                                (2)

where P_i is a member of A or B. Use the symmetric rule for B.
In particular the class increments in the three chains are labels.

To see the common partition use the two real coordinates of
[Claim 69](2026-12-12-180544-the-order-on-relative-simples-and-filtrations-at-the-two-components.md).
Each late positive is orthogonal to a different positive
since it occurs in one of the two-member lists. There is a unique
sign at which its coordinate exceeds that of **every** orthogonal
positive. This follows from the two strict opposite inequalities
for an orthogonal pair and (3) there. Partition by this sign.
Within one sign there is a total order since orthogonality
is impossible. Every two-member list uses both signs.
In the length procedure a new positive maps to just one of
the two maxima, replacing it since the list stays two, by
[the first omitted label test](2026-12-12-181957-sign-cones-for-a-length-cutoff-and-the-first-surviving-modules.md#rank-three).
In the weight procedure use the
[single removal rules](2026-12-16-143237-changing-the-cutoff-one-label-at-a-time.md).
The unchanged positive fixes the sign of the replacement in both.
Since both procedures visit all late labels in order within their
chains, their consecutive pairs are the same.

The single removal rule for the negative position gives (1)
with P_i a current positive generator, since its positive cokernel
is filtered by just the two positives. At the length step, the new
N_(i+1) receives a map from the last negative and maps to a positive
maximum. The signed
[integral test](2026-12-12-182730-integral-filtrations-at-a-cutoff-and-changes-of-a-quadrilateral.md)
gives an extension by N_i. The class difference fixes P_i,
so it is a current positive maximum there too. Also N_(i+1)
is orthogonal to the other positive maximum, by the first omitted
label test. Its mixed component is therefore that of the other
positive, meaning the sign of its component is the sign assigned
to that positive. The current negative changes component infinitely
often by Claim 69. Thus both positive chains supply P_i infinitely
often.

For (2) the single removal rule already gives the assertion.
The kernel at the length step is also a negative label by the
first omitted label test, and the class determines the same
label. All labels needed as increments escape in length, since
their p is strictly below that of the preceding term in the
chain being changed. We may therefore use the three chain
descriptions for the increments too.

## Comparing the two orders at a positive step

In (2) let N_m be current when A_j is removed by weight. Let N_t
be current just before A_(j+1) enters by length. Then

    m ≤ l ≤ t,          P_h belongs to B whenever m ≤ h < t.       (3)

Thus a discrepancy between the two negative positions is possible
only within a consecutive sequence of negative steps supplied by
the other positive chain. More precisely, throughout the index
interval from m to t all the N_h lie in one rational plane when
m<t, and all P_h for m≤h<t lie in it too.

First, p(N_l)<p(A_j) and ℓ(N_l)<ℓ(A_(j+1)) give the inequalities.
At the weight step write B_s for the other positive. The kernel
N_l is ordinarily filtered by N_m,B_s: use the filtration after
removal and the strict length bound excluding A_(j+1). For
m≤h<l every P_h is retained at this weight step since
p(P_h)<p(N_h)≤p(N_m). In the basis N_m,A_j,B_s the sum

    Σ_{m≤h<l} [P_h] = [N_l]−[N_m]

has zero A_j coordinate. All summands have nonnegative coordinates.
Any such P_h on the A chain would surject onto A_j. Its nonzero
kernel in the proper case has p smaller than p(A_j) and lies
in f, so this would contribute a positive A_j coordinate.

At the length step let B_k be the other positive. By the rank-three
length rule [N_l]=r[N_t]−q[B_k] with r≥1, q≥0. Thus

    Σ_{l≤h<t} [P_h] = q[B_k]−(r−1)[N_t]

has zero A_j coordinate in the signed basis A_j,B_k,−N_t.
All summands are already added by length since
ℓ(P_h)<ℓ(N_(h+1))≤ℓ(N_t). They have nonnegative coordinates
by the signed filtration theorem. Any P_h on the A chain would
be a quotient of A_j, contributing a positive A_j coordinate
by the same theorem applied to the shorter kernel with its shift.
This proves (3).

For the plane take the sign opposite that of the B chain,
that is, the sign of A. Every N_(h+1) in (3) has this mixed
component by (1). The other coordinate is unchanged from N_h
to N_(h+1): it cannot decrease by the Hom order, and a strict
increase would be a strict record for that sign also, since the
negative chain covers the entire tail. Here the earlier finite
exceptions have bounded coordinates, and both coordinates tend
to infinity by Claim 69. So all N_m,…,N_t are semistable at the
same nonzero boundary weight for the other coordinate, and the
class differences lie in its plane too. Two successive N_h have
independent classes by (1), giving rationality of the plane.

## Comparing the two orders at a negative step

Take P_i=A_j in (1). Let the other positive be B_k just before
adding N_(i+1) by length and B_s just before removing N_i by
weight. Then

    k ≤ s.                                                       (4)

If equality holds, the only positive labels X satisfying

    ℓ(X)<ℓ(N_(i+1)),               p(X)<p(N_i)                      (5)

are A_j and B_k. If k<s, the only one is A_j, and every
B_h→B_(h−1) for k<h≤s has a negative kernel in the same plane
as N_i,N_(i+1).

Indeed in the respective bases A_j,B_k,−N_i and A_j,B_s,N_i,
a label satisfying (5) has nonnegative integral coordinates.
If k≥s then B_s has length at most that of B_k and B_k has p
at most that of B_s. Thus each is covered by both tests.
Writing the B vectors in the opposite bases, their respective
B coefficients must be one by unimodularity and nonnegativity.
The A_j coefficients are opposite and hence zero. This gives
[B_k]=[B_s]+b[N_i] for some b≥0. Since p(B_s)<p(N_i), the
positive sign of B_k forces b=0. This proves (4).

With equality, (5) forces zero N_i coefficient by the two
bases. An ordinary filtration by just A_j,B_k for a positive
label has only one factor. If k<s, then B_k is too heavy and
B_s too long for (5) by their positions. The chain orders prove
the assertion on X. Each indicated transition on B takes place
before removing N_i by weight, and after adding N_(i+1) by length.
Thus its version of the interval [m,t] in (3) contains both i
and i+1. This proves the claim about the kernels.

These restrictions allow changes of positive chain in (1), and
the general case may also have arbitrarily many runs of four
generators.

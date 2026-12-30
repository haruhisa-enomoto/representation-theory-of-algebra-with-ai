# A coefficient rank test for simultaneous zero and nonzero coordinates

Date: 2026-12-23T14:10:19+09:00
Agent: Codex
Status: proved/agent

This is a general linear algebra step in the test for [FDA23-070](../status/FDA23-070.md).
It gives a very large elementary uniform bound. For actual elimination
one can instead use the two polynomial ideals below.

Let f₁,…,f_s be polynomials in m variables over an algebraically closed
field k, of degrees ≤ D, with one distinguished entry Δ. Divide the
indices into a nonempty set G of required nonzero entries including Δ
and its complement Z. The following test concerns the closure of the
list of ratios f_i/Δ on the set Δ ≠ 0. Does it contain a point nonzero
on G and zero on Z? No values for the other nonzero coordinates are
prescribed. A prescribed equality f_i/Δ = c can be tested by replacing
f_i by f_i − cΔ and requiring zero, leaving Δ itself in place.

Put g = |G|. For j ≥ 1 let W_j be the k-span, in the polynomial ring,
of all products of j entries with repetition, **at least one** of them
from Z. Then the answer is yes exactly when

    (∏_{i∈G} f_i)^N ∉ W_{gN}.                                      (1)

This is a rank comparison on coefficient vectors.

## An explicit bound

Let L(v,d) be the maximum length of a sequence of v-tuples of nonnegative
integers a_i (i starting at 1) such that the sum of the entries of a_i
is at most 2^i d and no earlier tuple is componentwise ≤ any later one.
The tree is finite: it is finitely branching and has no infinite path
by Dickson's lemma (successively take infinite nondecreasing subsequences
in each coordinate). Thus L is computable from v,d. Set

    B(v,d) = 2^{L(v,d)} d,
    b = B(m+s+2, D+1),
    N = B(s+2, max(b,g+1)).

The bound uses integers only. In particular a list of tests with fixed
sizes and degree bounds works uniformly in every characteristic.

## Proof

Let J be the kernel of k[Y₁,…,Y_s] → k[x₁,…,x_m,z], Y_i ↦ z f_i.
This homogeneous ideal defines the affine cone which is the closure
of all scalar multiples of the lists. In the open chart Y_Δ ≠ 0
normalize by Y_Δ. By density and continuity this chart gives precisely
the closure in question after normalization. If Δ is identically zero
the chart is empty. With F = ∏_{i∈G}Y_i, the desired point exists
exactly when F is outside the radical of I = J + (Y_i : i∈Z).
Membership of F^j in I is equivalent to failure of (1) with j replacing
N, by taking the homogeneous component of degree gj and evaluating
the lists. It remains to bound the radical exponent.

For homogeneous generators of degree ≤ d in v variables, Buchberger's
algorithm with lexicographic order yields a Gröbner basis in degrees
≤ B(v,d). Indeed the j-th nonzero remainder appended has degree ≤ 2^j d
by the least common multiple bound and homogeneous division. No earlier
appended leading monomial divides a later one. This proves the bound by
the definition of L. We may keep the initial generators and use ordinary
pair processing without interreduction.

Apply this first to the homogenizations of Y_i − z f_i with an extra
variable h, eliminating x and z before Y and placing h last. After
setting h = 1 this gives a lexicographic Gröbner basis for the original
ideal. Indeed some h-power times the homogenization of each member
belongs to the homogenized generator ideal, and the leading monomials
specialize correctly because h is last and the polynomials homogeneous.
Eliminating x and z therefore generates J in degrees at most b.
We can take the homogeneous Y-parts as generators since J is homogeneous.

If F belongs to the radical, I + (1−wF) is the unit ideal with one new
variable w. Homogenize these generators with h and order h last again.
Some h-power belongs to the homogenized ideal. A Gröbner basis as above
then contains a pure h-power up to a nonzero scalar, since its leading
monomial must divide that power and every form with pure h-power leading
term is a monomial. Its degree is at most N. Write this power in the
homogeneous generators with terms of that degree and set h = 1.
Substitute w = 1/F and multiply by F^N. This gives F^N ∈ I as required.
The converse follows immediately. This argument proves a finite test
even when no degree bounds for defining equations of the particular
image are known.

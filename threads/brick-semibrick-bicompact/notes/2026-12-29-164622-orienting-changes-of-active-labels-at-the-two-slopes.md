# Orienting changes of the two sets of active labels

Date: 2026-12-29T16:46:22+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [the two slopes at a mixed point](2026-12-29-161257-unbounded-vertices-with-two-separated-sets-of-labels.md). Take any sufficiently
far such point z with both signs active and finite local constraints,
and let W₀ and W₁ denote the semistable categories for z and z−d.
Write slope for z/d. All the objects of W₀ and W₁ lie in K.
Indeed K={}^⊥N for a fixed N∈f, so all nonzero submodules of
N have strictly negative θ-value. The same applies to z and z−d
sufficiently far along a sequence converging in direction to a
strict separator, by the finitely many submodule classes. An
image in N of a semistable object of either slope would give a
quotient violating this inequality. Here the
[minimum-rank theorem](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
ensures strictness at every limiting direction.

## An orientation

Order positives by the reverse of surjection and negatives by
embedding. Write 𝒫,𝒩 for the maxima among the two current sets of
active labels. There is a nonzero weight w with

    w[P]=w[U]=0             (P∈𝒫, U∈𝒩),
    w[X]≥0                  (X∈t, Hom(X,𝒫)=0),
    w[Y]≤0                  (Y∈f, Hom(𝒩,Y)=0).                 (1)

The inequalities can simultaneously be made strict on any
prescribed finite list of nonzero objects satisfying the respective
conditions. In particular they can be made strict on all proper
nonzero submodules of the P and all proper nonzero quotients of
the U. For any such choice all other active labels have strict
inequality in the original direction, so that z+sw lies in C(d)
for all sufficiently small s>0, retaining precisely 𝒫 and 𝒩.

Here is a qualification on the strict conditions just stated.
A proper submodule of P belongs to f and receives no map from 𝒩,
by Hom(𝒩,P)=0. Dually any proper quotient of U has no map to 𝒫.
One can impose these infinitely many conditions by imposing them
on representatives of their finitely many classes.

The maxima are a semibrick taken together. Indeed this uses the
two label orders and the crossing Hom vanishing at the mixed
point. By the [oriented equal-class test](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
their classes are independent. For any finite list of the
conditions on X,Y in (1), pass to the quotient by the span of
the maximal labels. In that quotient the vectors [X] and −[Y]
on the list admit no nontrivial dependence with nonnegative
coefficients. Otherwise use rational coefficients by rational
polyhedrality and clear denominators. Reintroducing the maximal
labels, the two sides have the form

    [X′]+[P⁺]+[U⁺] = [Y′]+[P⁻]+[U⁻],

where X′ and Y′ are sums from the finite list, and no maximal
type occurs on both sides. The source belongs to K, since 𝒩
is active. Every Hom from left to right is zero by the hypotheses
in (1), Hom(t,f)=0 and the semibrick. This contradicts the test.
Separation thus gives a weight with all these finite inequalities
strict.

For the full infinite family one may use the fact that both

    d₀=t∩{}^⊥𝒫,               f₁=f∩𝒩^⊥

are functorially finite. Indeed 𝒫 and 𝒩 consist of sufficiently
long labels, so use the
[finite endpoint formulas](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md#two-finite-orders).
A finite generator of d₀ and cogenerator
of f₁ reduce (1) to the finitely many classes of their nonzero
quotients and submodules respectively. Thus the weight can be
made rational and strict on all nonzero X,Y in (1).

Every positive active label not in 𝒫 is a proper quotient of some
P∈𝒫. Its kernel is a proper nonzero submodule of P, giving a
strictly positive w-value on the quotient. Dually all negative
active labels outside 𝒩 have strictly negative w-value.
If there are no such nonmaximal labels and the point is a vertex,
then the semibrick of maxima would span, impossible by the same
minimum-rank theorem on semibricks in K. The general mixed case
also allows a nonzero weight, since the span of these sufficiently
long maxima is proper.

## The first new active labels

The face keeping 𝒫 and 𝒩 active is compact. Thus the segment
z+sw has a last point z′, with at least one new active label
by local finiteness there. Any new positive label X has w[X]<0,
so by (1)
Hom(X,P)≠0 for some P∈𝒫. This map is epic, and proper since X
is new. Dually every new negative label properly contains a
member of 𝒩. At least one of the two downward closures of the
maximal lists strictly grows and neither shrinks. Here a new
positive X could not already be below a different P′ in 𝒫,
since the composite P′→X→P would contradict the semibrick.
The same holds for negatives.

This direction argument does not by itself give a global weak
separator. In particular the kernel of a quotient of an arbitrary
positive label onto an active P need not belong to t, even if it
has only strictly positive slopes.

## An infinite sequence with stable numbers of maxima

In fact one can choose a single strictly positive real length d
and a sequence of the preceding segments so that exactly one
sign changes at each step and, on a tail, each of 𝒫 and 𝒩 keeps
constant size. Both signs change infinitely often.

Start as far out as desired with the given integral d. Move as
above to a mixed point whose active labels are precisely the
maxima. Now perturb d slightly to have rationally independent
values on the ordinary simples. One can keep the active labels by
changing z slightly, since their classes are independent.
All other constraints remain strict, using the uniform margins
on long labels in the local finiteness argument. These margins
are open in z,d jointly. The subsequent uses of compactness and
local finiteness work for real d by the same proofs.

Fix also a short positive label D. Choose the starting point
so that z[D] is arbitrarily large, using strictness on D at
every limiting direction. Then at every step w[D]>0 since D
has no maps to the long maximal positives. These conditions
persist throughout, since all maximal lengths remain at least
the initial minimum and z[D] only increases. In particular all
the mixed points stay sufficiently far out.

Choose w in the open cone described by (1), in the annihilator
of the maxima, generic over the rational vector space of ordinary
classes in the following sense. For any two possible new active
labels whose classes are linearly independent modulo the span of
𝒫∪𝒩, avoid the equality of their parameters for reaching the
new wall. Each exclusion removes at most one proper hyperplane,
since their initial margins are positive. Countably many such
exclusions are possible.

It follows that all new classes are proportional modulo the old
maxima. No new positive X and negative Y can occur simultaneously.
Indeed that would give, with rational coefficients,

    [X]+c[Y] = Σ a_i[P_i]+Σ b_j[U_j],       c>0,

so evaluating at z′ gives c d(Y)=Σ b_j d(U_j). Rational
independence for d implies c[Y]=Σ b_j[U_j], impossible since
w[Y]>0. Likewise, if there are several new positive classes, their
proportionality already holds modulo the span of 𝒫 alone, since
the difference after scaling pairs to zero with z′. The dual
argument for new negative classes uses z′−d.

## The category at a positive change

Suppose now that the new active labels are positive. In the
semistable category W at z′, let W* be the Serre subcategory
supported on the simple factors of the new and retained positive
active labels. All these categories are inside K, by the argument
at the start. In particular classes of their simple objects are
independent, by the equal-class test.

The torsion pair restricts to W and W*. Indeed for X∈W the
t-radical is a subobject with z′-value both nonnegative and
nonpositive, hence of value zero. Both it and the f-quotient
therefore belong to W. Similarly in W*. The positive labels of
the restricted pair are precisely the active positives. To see
this, any t-subobject of an object of W has zero z′-value and
belongs to W. The assertion for W* follows by the Serre condition.

All the simple objects of W* have nonpositive w-value. Indeed
on the t-part use the filtration by the active positives, both
the old maxima of w-value zero and the new types of negative
w-value. On the f-part the inequality in (1) is strict as
Hom(𝒩,W)=0 by slopes. Each old maximum P_i is therefore simple
in W*: any proper nonzero subobject would belong to f and have
strictly negative w-value, forcing a strictly positive quotient.

Moreover the rank of W* is exactly |𝒫|+1. The active positive
classes span that dimension by genericity and the existence of
a new label. Each simple factor of an active positive has class
in their span, since it is the difference of two successive
quotients in a W*-composition series and these both belong to
t∩W*. Thus there is exactly one additional simple R of W*.
It lies in f, since all new positive labels are nonsimple in W*
by their surjections onto old maxima.

In particular the new list 𝒫′ of maximal active positives has
size at most |𝒫|. Otherwise these mutually orthogonal bricks
would span the entire space of classes of W*. Each member of
𝒫′ is simple in the tilted heart of the restricted torsion pair.
Indeed a nonzero heart subobject would come from a map of a
t-object to this label with kernel in f. Such a map is epic
ordinarily. A minimal nonzero t-subobject of its source still
maps onto the label, hence is isomorphic to it by maximality.
This splits the map, leaving a summand in t∩f, necessarily zero.
The tilted heart has at least one additional simple of the form
M[1] with M∈f, giving the bound.

For clarity, this use of a finite heart is justified as follows.
The semibrick of simples of W* belongs to K, so W* is a finite
module category, using the
[simultaneous stable weight and integral coverage](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md#preliminaries)
and taking the Serre subcategory supported on the chosen simples
in the covered semistable category. Its rank is less than n
since z′ is nonzero. The equal-class test is inherited by W*,
so the minimum rank assumption gives brick-finiteness in W*.
Thus the restricted torsion pair is functorially finite and
the tilted heart is a finite module category. A simple quotient
of R[1] there must be shifted, by vanishing of negative
extensions.

Dually a negative change gives |𝒩′|≤|𝒩|. Iterating therefore
makes both sizes constant after finitely many steps. The
downward closures still grow strictly at each change. If one
list changed only finitely often, the other could involve only
finitely many types by finite orthogonal partners, which is
impossible. In fact every length on both lists tends to infinity,
by the same argument on any subsequence with a recurring type.

At each sufficiently late positive change the tilted heart of
W* has precisely one shifted simple M[1], its other simples being
the members of 𝒫′. There is a dual description at each negative
change. This conclusion uses no fixed upper bound on the rank.

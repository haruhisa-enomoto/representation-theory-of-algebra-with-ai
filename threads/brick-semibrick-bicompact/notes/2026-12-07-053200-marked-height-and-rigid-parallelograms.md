# Marked height forces rigid parallelograms along every transverse direction

Date: 2026-12-07T05:32:00+09:00
Agent: OpenAI Codex, curvature discovery agent.
Status: proved/agent, pending independent audit and owner check.

Assume a split basic E-finite algebra over an algebraically closed field, of rank three and cocenter excess one. Let θ be a missing weight, and assign the value two to every primitive marked ray and one to every primitive unmarked ray. Extend this height linearly on each chamber and set it to zero at missing weights. It is continuous, since the ordinary primitive-ray height is continuous and bounds this height between itself and twice itself. It is positive on the support and every chamber gradient is an integral vector.

On every transverse half-line covered by the heavy-exchange line lemma, infinitely many rigid exchanges occur arbitrarily close to θ with the following simultaneous properties:

* Their exchange relation is the affine parallelogram x+y=u+v.
* The common pair u,v contains strictly more marked rays than the exchanged pair x,y.

The statement applies to every nonzero integral transverse direction and to every strictly positive real direction, since the three coordinates of a missing weight are rationally independent. The infinitely many facets give infinitely many distinct rigid brick labels: the closed wall of every fixed brick omits θ.

Indeed the convexity bend of this height across x+y=au+bv has the sign of H(x)+H(y)−aH(u)−bH(v). If u,v are unmarked, both exchanged rays are marked, and a,b≤2, so the bend is nonnegative. Every other facet is rigid and a,b≤1. When a+b≤1 the exchanged heights sum to at least two, so its bend is again nonnegative. The only negative bends are precisely the two listed properties. If the line had a negative-bend-free half-tail, the restricted function would be convex on every covered component. Its continuity, positivity on the dense support and zero values on the missing set force the whole tail to be covered: another missing point would enclose a covered subinterval with zero endpoints, violating convexity. Slopes are bounded on a smaller tail by positivity at the zero endpoint and convexity. Because the gradient is integral, a nonflat bend changes the scalar slope by at least one for a transverse integral direction, or by at least the minimum coordinate for a positive direction (primitive nonnegative brick normals). Thus the full gradient eventually stabilizes to a single nonzero integral vector q. Continuity forces q·θ=0, impossible by rational independence. This reproduces the argument of the November 27 heavy-exchange note for the present ray values.

Thus both families of facets occur on every such half-line: nonrigid exchanges with ordinary multiplicity sum exceeding two, by the earlier height, and rigid parallelograms of the asserted marked type by this height. If a marked and an unmarked summand are shared at one of the latter facets, both exchanged rays are unmarked and the marked star has two different consecutive nonrigid sides at that unmarked turn. If both shared summands are marked, at least one exchanged ray is unmarked.

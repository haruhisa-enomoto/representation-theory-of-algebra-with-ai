# Extending families in one hull and extending a weight from fewer vertices

Date: 2026-12-27T20:35:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. No size gaps above a finite input in its own hull

Use the AR hypotheses.
Let T be a finite deflation-closed family and B its hull. If T is a
proper subcategory of B, it extends by **one** indecomposable in B to
another deflation-closed family, with unchanged hull. This holds also
in the inflation version. No approximation hypothesis on B is needed.

Indeed the [torsion class description](2026-12-27-172101-a-torsion-class-detects-one-sided-hulls.md)
gives an additive equivalence B/[T] ≃ U with a torsion class in mod T.
This class is nonzero since an identity factoring through T makes its
source a summand in T. Take an ordinary simple quotient of any nonzero
member of U. It belongs to U and lifts to an indecomposable x outside T.
Here passage to the ideal quotient preserves locality of endomorphism rings
off T and reflects isomorphisms on indecomposables off T, since maps
through T are radical there. Every indecomposable deflation target of
a sum from T and x belongs to B. Its image in U is a quotient of a
sum of copies of the chosen simple by
[the epimorphism test](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md#1-deflations-between-members-of-t).
It therefore vanishes or is that simple, as required.

Consequently for a finite n any infinite cardinal of distinct finite
inputs of size at most n whose hulls have at least n indecomposables
is a lower bound on the count at n on the same side. Extend repeatedly
and use that a given output has only finitely many subsets. If those
hulls are functorially finite this is a lower bound on **both** counts
by [claim 114](../CLAIMS.md#114-equidistribution-with-full-hull-under-ar-duality).
For instance, an infinite collection of distinct hulls with a finite
input on one side and none on the other contributes at least that
cardinal on the given side at every finite size above a common bound
on the inputs, whenever such a bound exists. Indeed a finite hull is
functorially finite.

## 2. The weight test

Use a basic finite-dimensional algebra A over a field k with right
modules and a sincere W. We work in ordinary composition coordinates,
so a rational weight can always be scaled to be integral in the
projective pairing. Use the following conditions from
[the splitting theorem](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md).

1. θ is rational, outside the two-term silting fan and nonpositive
   on all submodules of W.
2. A linear form v nonnegative on all θ-semistable modules and zero
   on all θ-tight submodules of W must be proportional to θ.

Here a submodule is tight if its weight is zero. We give two ways
to transfer both conditions from fewer vertices. Write e for a sum
of primitive vertex idempotents.

### Vertex quotients

Take B=A/A(1−e)A and let W₀ be the largest submodule of W supported
on e, that is, annihilated by A(1−e)A. If a weight ψ over B passes
the two tests with W₀, then a weight θ over A passes them with W.
The assertion about the tests does not require sincerity of W₀.

Keep the coordinates on e equal to ψ. Each submodule L⊆W gives
a linear inequality θ[L]≤0 in the other coordinates. They are jointly
feasible since the rows with zero in those coordinates are already
satisfied, and sufficiently negative entries satisfy all remaining
rows. Only finitely many different rows occur. Their restrictions to
the other coordinates span by a composition series of W and sincerity.
Take a rational vertex of this polyhedron. Indeed starting with a
rational point one can move in a rational direction annihilated by
the active rows, choosing the sign to reach a further row, until the
active rows span. At this vertex θ, the tight rows projected to the
omitted coordinates therefore have full rank.

Every ψ-semistable over B remains θ-semistable since all its submodules
are the same. The same holds for stability. Infinitely many stable
types therefore persist, proving that θ is missing by
[brick-semibrick-bicompact:23](../../brick-semibrick-bicompact/CLAIMS.md#23-stability-at-the-prescribed-rational-weight),
over any field. If v satisfies the second test's antecedent, its
restriction is proportional to ψ, since all tight submodules in W₀
are also tight in W. Subtract that multiple of θ. The remaining form
vanishes by the projected full rank just proved.

### Corners

Take B=eAe and W₁=We. Assume that the largest submodule of W killed
by e has **every** omitted simple among its composition factors.
If ψ over B passes the two tests with W₁, its extension θ by zero
passes them with W. The hypothesis on the omitted vertices holds
in particular for deletion of a single vertex in the socle of W.

Indeed restriction M↦Me is exact, so θ[M]=ψ[Me]. Submodules of W
restrict to submodules of W₁. Every submodule U of W₁ lifts to UA⊆W,
with (UA)e=U. For every B-module Y the induced module Y⊗_B eA restricts
to Y, so ψ-semistability of Y implies θ-semistability of this lift.
For stable Y, remove the largest submodule killed by e from the lift.
The result still restricts to Y, has no nonzero submodule killed by
e, and has no nonzero quotient killed by e since it is generated
on e. Thus it is θ-stable. This preserves distinctness and proves
missingness as before.

All terms of a composition series of the largest submodule of W
killed by e are tight. Hence v in the second test vanishes on every
omitted simple by differences. Now apply the two lifting observations
to the restriction of v to e. It is proportional to ψ, proving the
second condition.

## 3. Application

These steps can be iterated. In particular, if a sequence of the
indicated operations on the algebra and test module of
[claim 117](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md)
over a field reaches a sincere two-vertex pair with noncompact left
Hom-perpendicular, [the rank-two argument](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#2-two-surviving-vertices)
as extended [to arbitrary fields](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#6-consequences-for-counting)
gives such a weight there. Hence the original algebra supplies
max(ℵ₀,|k|) mutually compatible inflation labels outside S(0), by
claims 118 and 119. This works also when the operations start after
the central radical reduction in the descent note. The dual gives
the other orientation.

## Canonical implications

The counting argument of §1 works at every finite size and the
weight test can be used on vertex quotients and on the indicated
corners without transporting individual complexes. There is no
claim that an arbitrary noncompact perpendicular remains noncompact
after either operation.

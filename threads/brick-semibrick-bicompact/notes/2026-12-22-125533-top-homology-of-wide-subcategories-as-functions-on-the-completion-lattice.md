# Top homology of wide subcategories as functions on the completion lattice

Date: 2026-12-22T12:55:33+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field. Use W<V in the poset
of wide subcategories of mod A and d=r(V)−r(W).
All the wide categories have E-finite finite-dimensional
algebra models. Write S_W for the simples of W and

    C(W,V) = { b∈tors V : S_W⊆P(b) },

where P(b) denotes the finite modules that are degree-zero
simples in the small tilted heart. Use membership topology.
By [Claim 187](2026-12-22-031924-completion-lattices-and-a-brauer-thrall-test-for-mixed-semibrick-pairs.md)
this is a compact space, identified by upper endpoints with
the wide intervals of category W in tors V. Its isolated
points are exactly the functorially finite b. Use L(W,V)
for its group of continuous functions to discrete ℤ. For
every Serre subcategory Y of V containing W there is a
restriction b↦b∩Y to C(W,Y). Indeed the
[positive simple test](2026-12-22-031814-cofinal-completion-of-finite-simples-in-both-tilted-degrees.md)
persists on restriction, since Y is closed under subobjects
and quotients. Write ρ_Y for pullback on functions.

**Theorem.** After orienting the real weight spaces of W and
V there is an isomorphism

    L(W,V) / Σ_{W⊆Y⊊V, Y Serre in V} ρ_Y L(W,Y)
            ≅  H̃_{d−2}((W,V),ℤ).                                (1)

On the right take the order complex of the open interval of
**wide subcategories**. The test f_T(b)=[T⊆b] goes to the
[cycle c_T](2026-12-22-125316-an-integral-cycle-basis-from-semibricks-by-signed-flags-of-wide-subcategories.md) for each finite semibrick T
in V containing S_W. In particular there is no denominator
on the left when W is sincere in V.

## A basis of functions

The f_T for all such T form a ℤ-basis of L(W,V). Use length
in V. For m large enough to include S_W, let b_m be generated
as a torsion class by the bricks of b of length at most m.
It is functorially finite by E-finiteness. Every object of b
of length at most m belongs to b_m by a brick filtration in b,
using images and cokernels of nonzero nonunits.

We have S_W⊆P(b_m). For a map from a generating brick of
b_m to a member of S_W, when nonzero, the map is epic
and the kernel belongs to b by the positive simple test,
hence to b_m by the length bound. The property persists
under quotients of the source and filtrations by such
quotients. This proves the assertion. Also every member
of P(b_m) is a quotient of a generating brick, by taking
a nonzero map from such a brick and applying the same
epimorphism test. Since b_m is functorially finite it equals
tors P(b_m), by the finite semibrick correspondence used
in Claim 187.

Conversely for every T with S_W⊆T and all lengths at most
m, the class tors T has P-list T and occurs as b_m.
Consequently the possible b_m form a finite poset indexed
exactly by those T. Its principal upper indicators pull
back to the f_T in this size range. They form a basis by
triangularity. All continuous integer functions factor at
some finite stage by compactness and the brick tests, and
the bases are nested. This proves the assertion even for
W=V.

The pullbacks from Y use precisely the same indices with
T⊆Y. Their sum over proper Y therefore spans exactly the
nonsincere indices. This proves (1) by the cycle basis.

## The coefficient at a chain

There is an intrinsic formula for (1). A saturated chain
γ from W to V with signs as in the cycle construction
gives an element b_γ of C(W,V) for each sign choice.
Start at the top torsion class of W. On a cover X<Y
and a chosen ray θ form its strict and weak torsion
classes a⊆b in Y, testing positive and nonnegative
weight on nonzero quotients respectively. The semistable
category is exactly X. Indeed its simple list contains
S_X and has rank at most r(Y)−1. By the wide interval
correspondence, embed tors X into [a,b] by t↦a∨t.
Use that embedding for the step.

These embeddings have functorially finite endpoints. One
can use a rational ray, so this follows from E-finiteness
and the numerical interval description. Equivalently
there are only finitely many completions in corank one
by [Claims 184 and 187](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md)
and compactness. By the same correspondence and Claim 187
the translated intervals still have category W, and the
upper endpoints remain functorially finite.

A module M lies in a∨t exactly if M∈b and its greatest
quotient of weight zero belongs to t. Indeed that quotient
is M modulo the a-radical. This is precisely the recursive
test in [the signed flag construction](2026-12-22-125316-an-integral-cycle-basis-from-semibricks-by-signed-flags-of-wide-subcategories.md).
Thus the coefficient at γ of the image of any function f
is

    Σ_{sign choices} σ f(b_γ).                                  (2)

In particular these finite differences vanish on the
denominator in (1), and despite the possible infinitude
of the poset, only finitely many chains have a nonzero
coefficient for a given continuous f.

Dually the integral top cohomology is the group of finitely
additive integer measures on clopens of C(W,V) whose
pushforwards under restriction to all proper Y vanish.
Indeed integration identifies these measures with the dual
of the left side of (1), and the preceding homology is free
or zero by [Claim 300](2026-12-22-123937-a-recursive-atom-ordering-for-wide-subcategories-and-sincere-semibricks.md). In these coordinates
evaluation on a chain is the signed atomic measure of (2).
No countable additivity is intended.

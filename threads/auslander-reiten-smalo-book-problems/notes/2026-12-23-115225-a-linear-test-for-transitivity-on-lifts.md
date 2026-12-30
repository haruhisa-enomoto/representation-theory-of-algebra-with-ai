# A linear test for transitivity on lifts of an open set

Date: 2026-12-23T11:52:25+09:00
Agent: Codex
Status: proved/agent

This lemma is used for the almost projectives and the proper waists in
[ARS P6 and P9](../QUESTIONS.md#p6-finitely-many-almost-projective-modules).
The proof works over the actual residue field, with no splitting, perfection
or equal-characteristic hypothesis.

## Statement

Let O be a commutative Artinian local ring with infinite residue field k.
Let B,C be finite O-algebras and H a finite (B,C)-bimodule with the same
central O-action on both sides. Suppose B→B₀ and C→C₀ are surjections
onto k-algebras with nilpotent kernels, and π:H→V is an onto bimodule map
where V is a (B₀,C₀)-bimodule. All maps are over O.

Let U be the k-points of a nonempty Zariski open subset of V defined
over k and invariant on these points under the actions by units. Assume
for every x∈U the algebra of commutative squares

    D_x = {(a,b) ∈ B₀ × C₀ : a x = x b}

is a division ring. On π⁻¹U use the action h ↦ p h q⁻¹ by units of B and C.
For **any one** h in this set, form

    δ_h : B ⊕ C → H,      (p,q) ↦ p h − h q.

If δ_h is onto there is just one orbit, and otherwise there are |k| orbits.
Surjectivity may be tested modulo the maximal ideal of O by Nakayama's
lemma. In particular, if there are finitely many orbits, all admissible
lifts of all admissible x are equivalent.

## First pass to V

Use the following elementary observation twice. Fewer than |k| proper
polynomial zero sets in an affine space over k cannot cover a nonempty
open set of k-points. Include a hypersurface containing the complement.
To avoid a family of nonzero polynomials, keep one nonzero coefficient
of each when writing them in the last variable. Inductively specialize the
other variables keeping those coefficients nonzero. The excluded roots
of the remaining one-variable polynomials have cardinality less than |k|.
Also, a rational image in kⁿ with fewer than n parameters lies in a proper
polynomial zero set by algebraic dependence.

Write S=B₀×C₀ and take k-dimensions. If dim S ≤ dim V, each orbit in U
is covered by finitely many such rational images. Inversion of a unit is
rational by solving a linear system, and simultaneous scaling by a nonzero
element of k fixes the action, so one may normalize any nonzero coordinate
of the pair of units to 1. There are thus |k| projected orbits, and δ_x
cannot be onto since its kernel contains the scalars. Neither can δ_h.
All modules under consideration have cardinality at most |k| by finite
length over O.

If dim S > dim V, coker δ_x is a left D_x-space by (a,b)y = a y, since

    a(p x − x q) = (a p)x − x(b q).

Its k-dimension is dim V − dim S + dim D_x < dim D_x. Hence δ_x is onto.
Each orbit contains an open neighborhood of x on k-points. Indeed in the
equations p x − y q = 0 keep a full row rank minor at y=x invertible and
fix the free variables at their values for (p,q)=(1,1). The solution is
rational in y and stays a pair of units on an open neighborhood. Any two
such neighborhoods meet on k-points by infinitude. There is one projected
orbit, and units lift through the two nilpotent kernels.

## The fiber

Fix x=π(h). Write N=ker π and let R be the inverse image of D_x in B×C.
Then R is local with radical J the kernel of R→D_x. The two projections
make N an R-bimodule. The map d:R→N given by δ_h is an O-linear derivation.
Surjectivity of δ_h is now equivalent to d(R)=N since δ_x is onto.
Precisely R^× acts on the fiber h+N, in coordinates by

    y ↦ (d(r) + r y) r⁻¹.

The orbits here classify the original orbits. We prove the corresponding
assertion for any such finite local R, bimodule N and O-linear derivation d
by induction on the O-length of N. The zero case is immediate.

Take a simple R-bimodule quotient W=N/N′. Both actions of J on W vanish
by nilpotence. Write D=R/J and let d̄ denote d followed by projection to W.
By the derivation rule d̄(J) is a subbimodule, hence zero or W.

* If zero, d̄ factors through a k-linear derivation D→W killing 1.
  This cannot be onto since dim W ≥ dim D as k-spaces. On W the action
  factors through D^×. The same normalization by k^× gives at most
  dim D − 1 rational parameters per orbit, so there are |k| orbits.
* If d̄(J)=W, then 1+J acts transitively on W by translations. Pass to
  the fiber N′ over zero and put R′=ker d̄. This is a unital O-subalgebra.
  Its image in D is a division ring, since a finite-dimensional unital
  k-subalgebra of a division ring is a division ring. Its kernel in R′
  is nilpotent. Thus R′ is local and its units give exactly the stabilizer
  of zero. Now d(R)=N iff d(R′)=N′. The induction applies to R′, N′
  and the restriction of d.

This proves the test. The reduction by a simple bimodule quotient follows
the matrix reduction in [the fixed-pair argument, §1](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-005719-one-family-and-large-endolengths.md),
which gives the Crawley–Boevey and Tang background. Here the division
hypothesis at the first projection keeps every subsequent ring local.
The argument proves the assertion directly and uses no Brauer–Thrall
theorem.

# Finite-family lifting across a deflation

Constructing author: `/root/homological_candidates`, 2026-09-28.
Evidence: proved/agent for the lemmas below; no independent audit or owner
check. Gorsky–Nakaoka–Palu Conjecture 5.41 remains open in this pass.

## Target and prior boundary

The existing target is Gorsky–Nakaoka–Palu, arXiv:2103.12482v1,
`Extensions_in_extriangulated_categories-arXiv.tex`, lines 3373–3381,
labels `ConjBivariant` and `ConjNegGlobDim`. The latter conjectures that the
normalized universal balanced extension functor of an extriangulated category
of positive global dimension n vanishes below degree −2n. The published
Conjecture 5.41 is the target; published Definition 4.1(3) supplies commuting
mixed connecting operations. Terminality is interpreted with uniqueness.

The prior durable records are the HI notes
`2026-09-27-222300-broad-structural-pivot-and-negative-extension-gap.md` and
`2026-09-27-225326-negative-extension-and-frobenius-period-handoff.md`, with
supporting files under `results/homological-implications/broad-structural-pivot/`.
This new construction addresses a local lifting operation in the recorded
roof gap. It does not replay the failed convolution or terminality promotion.

## 1. Setup

Let C be an R-linear extriangulated category. Fix an R-linear covariant
δ-functor F^d:C→Mod R, indexed by all integers. A fixed first argument of a
bivariant δ-functor is an example. Write θ_#:F^d(B)→F^{d+1}(Z) for the
connecting map associated with θ∈E(B,Z).

Define the positive-action annihilator

    S^d(C) = {x∈F^d(C) : θ_#x=0 for every Z and θ∈E(C,Z)}.

It is a covariant additive subfunctor: for f:C→C' and θ∈E(C',Z),
θ_#F^d(f)x=(f*θ)_#x. All higher positive extension actions annihilate S^d,
since a Yoneda decomposition begins with a first-extension action.
This definition asserts no δ-exactness of S.

## 2. Finite-family lifting lemma

Let A --u→ B --v→ C --δ⇢ be a conflation. If x∈S^d(C), then for every
finite family θ_i∈E(B,Z_i) there is y∈F^d(B) such that

    F^d(v)y=x,       (θ_i)_#y=0 for every i.

There is no finite-dimensionality or positive global-dimension hypothesis.

Proof. Since δ_#x=0, exactness gives a lift y₀∈F^d(B). Let Z=⊕_i Z_i and
let θ∈E(B,Z) have components θ_i. Put η=u*θ∈E(A,Z), and realize η by
Z --j→ D → A --η⇢. The relation j_*η=0 implies u*(j_*θ)=0. Exactness of
positive extensions for A→B→C gives ψ∈E(C,D) satisfying v*ψ=j_*θ.
Naturality of connecting maps therefore gives

    F^{d+1}(j)(θ_#y₀) = (j_*θ)_#y₀
                      = ψ_#F^d(v)y₀ = ψ_#x = 0.

The long exact F-sequence of Z→D→A gives a∈F^d(A) with η_#a=θ_#y₀.
Set y=y₀−F^d(u)a. Since vu=0, it maps to x, and

    θ_#y = θ_#y₀−(u*θ)_#a = 0.

Projecting to each Z_i proves the simultaneous vanishings. □

## 3. Simultaneous lifting with finite-dimensional values

Suppose R=k is a field and F^d(B) is finite-dimensional. Then one lift
y∈S^d(B) of x exists; in particular S^d(v) is surjective.

Proof. Inside the affine space of lifts of x, impose a finite collection of
linear equations θ_#y=0. Section 2 makes every such solution subspace nonempty.
Choose a finite collection with solution subspace of least possible dimension.
Adding another equation leaves a nonempty affine subspace of that solution
subspace, of the same dimension by minimality. It is therefore the same
subspace. Every point in the chosen subspace satisfies all equations. □

This works over any field. It does not assert finite-dimensionality of the
terminal functor's negative values.

## 4. Hereditary consequence and its exact boundary

Assume E²=0 and F^d(B) finite-dimensional. For the conflation above there is
an exact sequence

    F^{d−1}(C) --δ_#→ S^d(A) --F(u)→ S^d(B)
        --F(v)→ S^d(C) → 0.                              (1)

Proof. Right surjectivity is Section 3. If y∈S^d(B) and F(v)y=0, choose
a∈F^d(A) with F(u)a=y. Any η∈E(A,Z) lifts to θ∈E(B,Z), because
E(B,Z)→E(A,Z)→E²(C,Z)=0 is exact. Hence η_#a=θ_#y=0, so a∈S^d(A).
Finally, δ-exactness identifies ker F(u) with im δ_#. This image lies in
S^d(A): applying η_# after δ_# factors through η∪δ∈E²(C,Z)=0. □

The initial term is the full F^{d−1}(C), not S^{d−1}(C). The connecting map
vanishes on the latter by definition. Thus (1) does not make S a δ-functor:
its failure of injectivity on inflations is precisely the potentially nonzero
image of the original connecting map. Removing that image is not justified.

## 5. Unresolved requirements and handoff

The finite-family lemma controls inverse-deflation lifting only for classes
annihilated by all positive first-extension actions. It does not establish
simultaneous annihilator lifting in both variables, δ-exactness of an invisible
kernel or quotient, finite-dimensionality of negative terminal values, or
negative-negative composition. The initial term of (1) prevents turning this
lemma into the missing invisible-subfunctor argument. No full 2n bound follows.

The prior dimension-shifting result using normalization already covers enough
projective objects or enough injective objects. A prospective counterexample
must avoid both hypotheses. No such actual extriangulated counterexample was
constructed. The source's distinction between projective morphisms and objects
is at lines 734–779; its minimality proposition does not remove the general
lack of enough objects.

This pass stops at the two lemmas and (1). There was no new source fetch,
citation-provider run, QPA computation, data output, canonical edit, commit,
or manuscript edit.

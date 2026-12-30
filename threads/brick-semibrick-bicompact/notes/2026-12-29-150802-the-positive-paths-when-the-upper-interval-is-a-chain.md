# Exactly n−1 infinite paths when the upper torsion interval is a chain

Date: 2026-12-29T15:08:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the [descending path and its positive forest](2026-12-29-140751-a-descending-path-with-persistent-positive-labels.md) and suppose
that from i₀ onwards Sᵢ∩f is a singleton. Recall from
[the upper interval](2026-12-29-140751-the-upper-interval-and-the-trace-at-a-single-negative.md) that these singletons are negative
labels Iᵢ and that with Qᵢ=Iᵢ₊₁/Iᵢ we have

    0 → Iᵢ → Iᵢ₊₁ → Qᵢ → 0,            Qᵢ∈Sᵢ₊₁∩t.               (1)

The Qᵢ here are ordinary positive labels. We allow repetitions. For
positive labels write X→Y if Hom(X,Y)≠0. These maps are epic. A
maximal element is one that receives no proper arrow. The positive
forest assigns to each new t-vertex the parent in its birth
sequence, and the arrows to ancestors are epimorphisms. Descendants
are understood inclusively, allowing the same vertex.

We prove that on a tail there are exactly n−1 maximal elements of
Sᵢ∩t, one of which is Qᵢ₋₁. They belong to n−1 disjoint infinite
paths in the positive forest. At a step from i to i+1 each stays
fixed or moves along its own path, adding a nonnegative integral
multiple of [Iᵢ]. One of the resulting maximal elements is Qᵢ and
every path is selected in this way infinitely often. The classes
of Iᵢ and these n−1 maximal t-elements form an integral basis.
Among the latter, only Qᵢ₋₁ receives a nonzero map from Iᵢ.

## The negative classes alone

In any minimum model, the negative label classes of every tail
generate the integral lattice. Indeed fix a length cutoff. For
every sufficiently long positive label P choose a still longer
negative N with a nonzero map to P using
[linear growth](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
The map is epic by the two label properties and size. Its kernel
K belongs to f and satisfies p(K)=p(N)+p(P). Thus in a filtration
of K by negatives all factors exceed the chosen length cutoff,
by strictness and the uniform decay of p. This expresses [P] in
the required lattice. Now use [generation by both signs](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md).
The dual argument also works. In the present situation all
sufficiently long negatives lie in gᵢ for every fixed i, by
embedding Iᵢ in them and using the positive quotient. Thus every
tail of the Iᵢ generates the integral lattice.

## A kernel property and the first subsequent map

Fix a≥i₀ and abbreviate U=Iₐ, V=Iₐ₊₁, Q=Qₐ. Every epimorphism
X→Q with X∈gₐ₊₁ and Hom(X,V)=0 has kernel in gₐ₊₁.
Indeed pull it back against V→Q. The resulting extension of X
by U is nonsplit, so its middle E belongs to gₐ₊₁ by
Hom(X,U)=0 and brickness of U. The projection E→V has kernel
in gₐ₊₁ since V is simple in the tilt at gₐ₊₁. Indeed E→V is epic
there by simplicity of V, so its ordinary kernel is in gₐ₊₁.
The latter follows from taking cohomology of the heart kernel
sequence of this ordinary epimorphism. In particular Q is maximal
in Sₐ₊₁∩t, since the kernel property applies to every arrow from t.

Define σ(a) to be the least b>a with Q_b→Qₐ. It exists by linear
growth, since p(Q_b)<p(I_b) tends to zero, forcing |Q_b|→∞.
We have

    Hom(I_j,Qₐ)=0             for a+2 ≤ j ≤ σ(a).                 (2)

For if Iₐ₊₂→Qₐ is nonzero, it is epic, since Qₐ persists as
a member of Sₐ₊₂. Its pullback E as above is an extension of
Iₐ₊₂ by Iₐ. By [intervening filtrations](2026-12-29-140751-the-upper-interval-and-the-trace-at-a-single-negative.md) it belongs
to Filt V. Hence

    [Qₐ₊₁]−[Qₐ] ∈ ℤ[V].

The mutation rule at V has Qₐ₊₁ on the chain above some
R∈Sₐ₊₁∩t, so [R]−[Qₐ]∈ℤ[V]. Neither R nor Qₐ has class
decomposable into a sum of two nonzero gₐ₊₁-classes. Indeed
a direct sum realizing the class would map nontrivially to
that positive label at gₐ₊₁ by the equal-class test, hence a
single summand would surject onto it, impossible by dimension.
Thus their classes agree, giving R≅Qₐ. In particular
Qₐ₊₁→Qₐ, as needed. For j>a+2 the first nonzero map in (2)
would factor through Q_(j−1) by (1), again impossible.

For every Y∈S_(σ(a)+1)∩t with Y→Qₐ, the vertex Y is a descendant
of Qₐ. Indeed for births at a step r with a+2≤r≤σ(a) the map
kills the kernel I_r by (2), so descends to the parent. For a
birth at step a+1 a proper arrow Y→Qₐ has nonzero kernel in
gₐ₊₁∩f by the kernel property and positivity of Y. This kernel
contains V by the singleton result. As hom(V,Y)=1 by the
mutation rule, the map kills precisely the indicated copy of
V in the sense that it factors through its quotient by that
copy. Repeat to reach Sₐ₊₁, where maximality gives the claim.
In particular Q_(σ(a)) is a descendant of Qₐ.

## The number of paths

The function σ is injective. If a<b have the same image, their
vertices Qₐ and Q_b are both ancestors of the same vertex, so
are comparable by ancestry. A map Q_b→Qₐ contradicts b<σ(a).
A map Qₐ→Q_b is invertible by maximality of Q_b in S_(b+1)∩t,
since Qₐ persists, giving the same contradiction.

At stage i retain the indices

    a<i with a≥i₀ and σ(a)≥i.

Their Qₐ form an antichain by definition of σ and maximality
at each appearance. Their count is nondecreasing, since each
step adds one index and can remove at most one. They are a
semibrick in 𝒦, so their count stabilizes at some r≤n−1,
using the [oriented semibrick theorem](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
and the growth of the lengths. Indeed every fixed index ceases
to be retained after finitely many steps. Thus the indices on
the tail belong to r infinite sequences of successive values
along σ. The corresponding Q-vertices lie along r disjoint
positive paths on a tail by the descendant assertion and
antichain condition. None is eventually stationary by the
growth of |Qᵢ|.

For each retained a at such a stage i let Rᵢ(a) be the last
vertex already in Sᵢ along its path. This lies between Qₐ and
Q_(σ(a)) inclusively. In fact no proper descendant of the
latter can yet be present, by maximality when it appears.
These r vertices are pairwise incomparable. If Rᵢ(a)→Rᵢ(b)
for distinct retained indices, composition to Q_b would make
Rᵢ(a) a descendant of Q_b by the preceding section. Its ancestors
Qₐ and Q_b would be comparable, which is impossible.

From i to i+1 the last present vertex on each path advances by
adding a nonnegative integral multiple of [Iᵢ] to its class.
Indeed all new edges have this kernel by the mutation rule.
One resulting vertex is Qᵢ, so [Iᵢ₊₁]=[Iᵢ]+[Qᵢ] also belongs
to the lattice generated by the r vertices at stage i and
[Iᵢ]. Thus that lattice contains every subsequent [I_j].
By the negative generation above r+1≥n, and we have equality
and the integral basis assertion.

## Exhaustion of the maximal positive elements

Suppose a positive Y∈Sᵢ admits a proper map to Rᵢ(a).
Write c=σ(a). Then Y is a descendant of Qₐ. We have i>a+1,
since Qₐ is maximal at a+1. At stage c+1 the active indices
now include c, with last present vertex Q_c. The vertex Y cannot
map nontrivially to Q_c, by maximality and the fact that Y was
already present at i but is strictly larger than Rᵢ(a).
Nor can Q_c map nontrivially to Y. At every step r from i
through c a map I_r→Y would compose nontrivially to Qₐ,
since Y and Qₐ belong to S_r and the maps are epic. This is
excluded by (2). Thus a map Q_c→Y descends along its path
to a map Rᵢ(a)→Y, impossible by dimension.

Every other last present vertex at c+1 is also orthogonal to Y.
Such a vertex lies on another path, so is a descendant of Q_b
for a distinct index b retained at i. A map from Y to this
vertex composes to Q_b and would make Y a descendant of Q_b.
A map in the other direction composes to Qₐ and would make
this other vertex a descendant of Qₐ by the assertion through
stage c+1. Both contradict incomparability of Qₐ and Q_b.
Consequently Y would enlarge the antichain of size n−1 at
stage c+1 to a semibrick of size n, impossible by the oriented
semibrick theorem.

Thus the r last present vertices are maximal. Every additional
maximal vertex at i would be orthogonal to all r, giving the
same contradiction. At stage i the vertex Qᵢ₋₁ receives the
projection from Iᵢ. All other last present vertices have
retained indices a≤i−2 and cannot receive a map from Iᵢ by
composition and (2). In particular the sources of Sᵢ are Iᵢ
and the n−2 other maximal t-vertices. In the tilt at gᵢ these
are exactly the ordinary simple objects. The one remaining
simple object is Iᵢ₋₁[1], by the cover mutation.

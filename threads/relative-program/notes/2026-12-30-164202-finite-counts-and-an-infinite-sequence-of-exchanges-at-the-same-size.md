# Finite counts and an infinite sequence of exchanges at the same size

Date: 2026-12-30T16:42:02+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## The example

Take finite dimensional representations over an infinite field k
of the alternating square. The two sources s₀,s₁ each have one
arrow to each of the two sinks t₀,t₁. In this module category
the numbers aₙ,bₙ of quotient-closed and submodule-closed families
of size n are

    n             0   1   2   3   4     n≥5
    aₙ=bₙ         1   4  10  20  36     |k|.

Yet the size-four component of the injectives in the [graph of
hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
has infinitely many vertices. There is an infinite strictly
increasing sequence of single exchanges starting at the injectives.
Taking the maximal step s instead gives the projectives in just
one step. The counts through size four and the infinite sequence
work over every field.

## 1. Counting through size four

Taking the opposite square and using vector space duality proves
equality. For a quotient-closed family mark all vertices and
arrows which are nonzero in some member. All objects of the
family are modules on this marked subquiver. Every such family
contains **all injectives of its marked subquiver**.

Indeed for a marked source take its simple quotient. For any
marked sink choose a member with the arrow into it nonzero
for each marked incoming arrow, using separate summands for the
different arrows. Via a functional at the sink nonzero on each
arrow image, take the resulting map to the indecomposable
injective at the sink. Its components at the neighbouring
sources are given by composing with the arrows. This is onto
at every vertex of that injective. For an isolated sink use
any nonzero functional there. Conversely the family of injectives
on any marked subquiver realizes those markings and is quotient-
closed since the path algebra is hereditary. Quotients preserve
the imposed zero spaces and zero arrows.

Thus if there are r marked vertices, size r is achieved in
exactly one way for each marking of arrows. If r≤3 the quiver
has at most one fork, and every indecomposable is projective
or injective. To see this for a fork pointing to a common sink,
split the kernels off the source spaces, then decompose the
two images by their intersection, complements in the two
images and a complement of the sum. This gives the three
simples, the two representations on one edge and the full
thin representation. They are all projective or injective.
The other orientation follows by duality. Thus one may add
any subset of the noninjective projectives independently,
since a quotient onto a projective splits.

The contributions for a **fixed** choice of marked vertices,
summing over the allowed arrows, are as follows. Use z for size
and retain only terms up to degree four.

* One vertex contributes z.
* Two vertices on the same side contribute z². An adjacent
  pair contributes z²+z²(1+z).
* Three vertices contribute z³(1+2(1+z)+(1+z)³), before
  truncation. There are two possible arrows. With neither
  there is no extra type, with one there is one, with both
  there are three.
* All four vertices contribute 16z⁴ up to the indicated degree.

Thus a₄=4(2+3)+16=36. The same calculation gives the smaller
counts in the table.

## 2. Where the first infinite count occurs

Take a representation R_λ with one-dimensional spaces and with
the four arrow scalars 1,1,1,λ in a fixed order, λ∈k×. These
are indecomposable and pairwise nonisomorphic, by commutation
along the three arrows set to 1. The quotients of sums of
R_λ give precisely the four injectives and R_λ up to additive
closure.

For the proof identify the four spaces of a power with one
space V. In taking a quotient let K₀,K₁ be the two source
kernels and L₀,L₁ the two sink kernels. The only requirements
are Kᵢ⊆L₀∩L₁, since the arrows are invertible scalars. Write
W=L₀∩L₁ and choose a decomposition

    V = W ⊕ V₀ ⊕ V₁ ⊕ Z,          Lⱼ = W ⊕ Vⱼ.

The W-parts give source simples, the Vⱼ-parts give injectives
at the opposite sinks, and Z gives copies of R_λ. This proves
the assertion. Each of these size-five families has the whole
category as hull by the presence of the injectives. Thus they
extend to every finite size above five by the [one-object
enlargement lemma](2026-12-27-203506-extending-a-family-and-extending-a-weight.md#1-no-size-gaps-above-a-finite-input-in-its-own-hull).
A given finite family contains only finitely many subfamilies.
The resulting lower bound |k| is also an upper bound by counting
the possible finite matrices.

## 3. An infinite exchange sequence at size four

Think of the square as the two-arrow quiver with spaces graded
by ℤ/2. The first arrow preserves degree and the second changes
it, so they comprise exactly the four original arrows.
For m≥0 use the two projections from kᵐ⁺¹ to kᵐ, dropping
the last and first coordinates respectively. Give coordinate i
on either side, numbered from zero, the degree ε+i modulo two.
Call this object I_m^ε.

Forgetting degrees gives the Kronecker indecomposable I_m of
[the two chains](2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md#3-a-component-where-the-cover-graph-is-disconnected).
Thus the graded objects remain indecomposable. The two shifts
are distinct, since one of the space dimensions is odd.
The families

    A_m = add(I_m⁰,I_m¹,I_{m+1}⁰,I_{m+1}¹)

are rigid. This follows from rigidity of the ungraded adjacent
pair. An ungraded section of a graded surjection gives a
graded section by taking its degree-zero part. Also A₀ is the
injectives.

Here are the single exchanges from A_m to A_{m+1}. For each
ε we have the sequence

    I_{m+2}^ε → I_{m+1}^ε ⊕ I_{m+1}^{ε+1} → I_m^{ε+1}.

The first map uses the two projections and the second takes the
difference of the two overlapping blocks. Both are homogeneous
of degree zero. Exactness follows at each vertex, and even the
ungraded sequence is nonsplit by Hom(I_m,I_{m+1})=0. Its
ungraded Ext¹ space has dimension one, by the formula of the
two chains. This leaves zero Ext¹ for the other degree shift.
Indeed the two-term calculation of Hom and Ext¹ by vertex
maps and arrow squares is graded, with its degree-zero part
computing the graded groups and its degree-one part those for
the shifted target. The reverse Ext¹ is zero already ungraded.

Replace I_m^{ε+1} by I_{m+2}^ε for ε=0, then ε=1.
The intermediate family is rigid by the preceding calculation.
The extension group from the later family to the earlier vanishes
at each step. The [rigid interval theorem](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#6-the-order-inside-one-arrow)
applied to the entire hereditary module category gives these
arrows, which are covers by the [single exchange theorem](2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md).
This gives the promised infinite sequence. The direct arrow
from injectives to projectives represents the whole category.

## Canonical implications

Finiteness of both counts at a prescribed size, even for a
module category over an algebraically closed field, does not
force finiteness of the components at that size or termination
of arbitrary single exchanges. The maximal step in the
matching works independently of those two finiteness questions.

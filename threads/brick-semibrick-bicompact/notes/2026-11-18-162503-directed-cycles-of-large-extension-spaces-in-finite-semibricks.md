# Directed cycles of large extension spaces in finite semibricks

Date: 2026-11-18T16:25:03+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be any finite-dimensional algebra over an algebraically closed
field. Let S₁,…,Sₘ be a nonempty finite semibrick. Form the matrices

    Eᵢⱼ = dim Ext¹_A(Sᵢ,Sⱼ),       Rᵢⱼ = dim Ext²_A(Sᵢ,Sⱼ).

If W=Filt(S₁,…,Sₘ) is functorially finite, then for each 0<t≤1
there is a column vector h with positive entries satisfying

    (I−tE+t²R)h ≥ 1                                                (1)

entrywise, where 1 denotes the all-ones column. The same statement
holds for every principal sublist with its own h. Thus a nonzero
row vector u≥0 with u(I−tE+t²R)≤0 on any sublist proves that W
fails functorial finiteness. This tests mixed extensions between
different bricks and specializes to the usual single-vertex
Golod–Shafarevich inequality.

## The filtered projective resolutions

If W is functorially finite, it is equivalent to mod B for a basic
finite-dimensional algebra B and the Sᵢ become its ordinary simples.
Ext¹ between them is unchanged in A by extension closure, and
Ext²_B(Sᵢ,Sⱼ) injects into Ext²_A(Sᵢ,Sⱼ) by the Yoneda lifting
argument. Every sublist is a finite-dimensional Serre module category
in W, so the same comparisons apply there.
[Projective generators and the Ext² injection](2026-11-18-162340-completing-the-simples-of-a-wide-subcategory-in-a-hereditary-derived-category.md).

Let Pᵢ be the projective cover of Sᵢ in mod B. For a filtered
finite module with descending filtration F, define its Hilbert
polynomial as the sum of tⁿ times the composition length of
Fⁿ/Fⁿ⁺¹. Let hᵢ(t) be this polynomial for the radical filtration
of Pᵢ. Write rᵢⱼ=dim Ext²_B(Sᵢ,Sⱼ). A minimal projective
presentation of rad Pᵢ consists of

    ⊕ⱼ Pⱼ^{rᵢⱼ} → Vᵢ=⊕ⱼ Pⱼ^{Eᵢⱼ} → rad Pᵢ → 0.

Let Kᵢ be the kernel of the second map. The radical filtration
of Vᵢ surjects degreewise onto that of rad Pᵢ. Writing kᵢ(t)
for the polynomial of Kᵢ with the filtration induced from Vᵢ
therefore gives

    hᵢ = 1 + t Σⱼ Eᵢⱼ hⱼ − t kᵢ.                                  (2)

Since the cover Vᵢ→rad Pᵢ is minimal, Kᵢ lies in rad Vᵢ.
Consequently radⁿ Kᵢ lies in Kᵢ∩radⁿ⁺¹ Vᵢ. For 0<t≤1 this
gives kᵢ(t)≤t times the radical-filtration polynomial of Kᵢ.
Indeed the latter radical filtration, shifted up one degree,
lies in the induced filtration at every stage. Enlarging a
descending filtration moves composition length to equal or higher
degrees, which can only decrease its value at t≤1. The projective
cover of Kᵢ surjects on its radical layers, so its own polynomial
is at most Σⱼ rᵢⱼ hⱼ. Substitution in (2) and rᵢⱼ≤Rᵢⱼ prove
(1). Multiplying by u proves the stated exclusion test. This
projective argument directly handles inhomogeneous relations.

## A universal bound on extension multiplicities around a cycle

Write D=dimₖ A and dᵢ=dimₖ Sᵢ. Suppose a directed cycle uses
distinct members of the semibrick, with maximum dimension L and
sum of dimensions s. Include a loop as a cycle with one member.
If the extension closure is functorially finite, some edge i→j
of this cycle satisfies

    Eᵢⱼ < 2 D √(sL).                                               (3)

Indeed Rᵢⱼ≤D² dᵢdⱼ. The projective cover of Sᵢ in mod A has
dimension at most Ddᵢ, and the next projective has dimension at
most D²dᵢ. Thus Hom_A(Ω²Sᵢ,Sⱼ), which surjects onto Ext², has
dimension at most D²dᵢdⱼ. On the cycle sublist take
t=1/(D√(sL)) and take u to have every entry one. In column j
the positive contribution t²Σᵢ Rᵢⱼ is at most dⱼ/L≤1.
The diagonal identity contributes one more. If every cycle edge
had multiplicity at least 2D√(sL), the negative contribution
from its predecessor alone would be at least two in each column.
This contradicts (1) and proves the strict bound.

In particular let A have n simple classes and suppose every wide
subcategory is functorially finite. Each semibrick has at most n
members, since its dimension vectors are linearly independent by
the [equal-class Hom test](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).
On any semibrick of maximum member dimension L, retain the arrows
whose Ext¹ multiplicities are at least 2D√n L. They form an
acyclic directed graph by (3), and can therefore all be made
strictly forward by ordering the members. Two Hom-orthogonal bricks
in a functorially finite wide closure, even without the global
assumption, must have the smaller of their two cross-extension
dimensions less than 2D√((d₁+d₂) max(d₁,d₂)). The test does not
require either brick to be individually rigid.

## A two-brick test using the actual second extensions

For two distinct members put aᵢ(t)=1−tEᵢᵢ+t²Rᵢᵢ. The singleton
tests force a₁(t),a₂(t)>0. If W is functorially finite then

    t² (E₁₂−tR₁₂)₊ (E₂₁−tR₂₁)₊ < a₁(t) a₂(t),                  (4)

where x₊=max(x,0). When both off-diagonal factors are positive,
the two rows of (1) give
a₁h₁>t(E₁₂−tR₁₂)h₂ and a₂h₂>t(E₂₁−tR₂₁)h₁. Multiply them.
If one factor vanishes the inequality follows from the singleton
tests. Thus a bidirectional pair can exclude all-wide approximation
even when both single-brick tests hold. More generally, on a
sublist with all mixed Rᵢⱼ zero, (1) says the nonnegative matrix
with off-diagonal entries tEᵢⱼ/aᵢ and zero diagonal has spectral
radius strictly less than one. Indeed it takes the positive vector
h strictly below h, and its operator norm in the supremum norm
weighted by h is then strictly less than one.

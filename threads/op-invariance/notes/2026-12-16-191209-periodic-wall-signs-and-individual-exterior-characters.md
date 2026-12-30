# Periodic wall signs and individual exterior characters

Date: 2026-12-16T19:12:09+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The extra states have a geometric meaning

Fix a Coxeter system of finite rank. At a letter s in a word R
a mask either tests whether s can be appended reducedly and stays,
or tests this and appends s. Denote the two partial maps on the
states of a reduced-word automaton by E_s and U_s. A mask on R
gives a partial map on the states by composing in reading order.
Its **recurrent part** is the permutation on the union of its
cycles. This is nonempty precisely for a right sorted periodic
mask, by [§7 of periodic sorting](2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md#7-the-cyclic-0-hecke-character).
For left sorted masks read in reverse order.

**Theorem.** Take the canonical Brink–Howlett automaton. For
each pair matched by [unrestricted middle sorting](2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md),
the recurrent permutations of the two masks, starting at the
corresponding cuts, are inverse to one another under a specified
bijection. In particular the complete cycle types agree. This
holds also on every n-canonical automaton, compatibly for all
n ≥ 0, and on the minimal automaton.

Consequently the trace of every product of the operators

    B_s^(k) = Λ^k E_s + q_s Λ^k U_s,       k ≥ 1,

is invariant under reversing the word. The parameters q_s can
vary by conjugacy class of simple reflections. The representation
in **each degree separately** has the same simple constituents,
with multiplicities, as its reversal-transpose dual, even after
specialization over any algebraically closed field.

This proves the cycle-type assertion proposed by Claude in
[the exterior transfer note, §8](2026-07-27-215419-cyclic-zero-hecke-action-and-character-reduction.md#8-the-sharpened-frontier-cycle-type-reversal-invariance).
The [earlier correction of Codex](2026-07-29-090036-cyclic-exterior-reduction-correction.md)
is important here. Duality in exterior degree one alone does not
give the result, since the choice to skip or take must be made
on the whole wedge.

The proof has two parts. A wall of finite orbit that can be
tested alongside the selected gallery gives two adjacent copies
of the interval of that gallery. On the enlarged interval the
greedy adjunction forces precisely the same such tests on the
two masks. Only finite-orbit walls can
retain information about a starting chamber.

## 2. The two galleries

Use [§§2–6 of the sorting proof](2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md#2-bruhat-order-viewed-from-the-two-ends).
We allow a diagram automorphism σ as there, grouping blocks into
one period. Put g(z) = d σ(z), d the selected product in the
original left sorted block. The two paths use a common interval
of chambers X, defined by their common pair of limiting wall
signs. The chambers at cut zero are x = 1 on the left sorted
gallery and y on the right sorted gallery. The chambers at the
next cut are g x and g y.

Toward the future, the greedy map f_s takes an s-step if the
limiting sign on its adjacent wall is on the other side. Let
p_s use the past. The products F in forward order and P in
backward order satisfy

    D = P g     left adjoint to     A = g⁻¹ F,
    A x = x,    D y = y,    D^j x = y,    A^j y = x     for j large.   (1)

The two galleries are obtained by following F from x and P
from g y and translating. We call a wall **tested** when it
is the wall of the s-edge at a position with letter s, whether
the step is taken or skipped. For a taken step this is simply
the wall crossed. Let a wall be **periodic** if its orbit under
g is finite. No periodic wall is crossed, as each crossing
occurs just once and so has an infinite orbit. All chambers
in X are on the same side of any periodic wall.

If the mask is empty, take both galleries constant with X = {1}
and g = σ. All comparisons below are then immediate or work
unchanged.

## 3. The same periodic walls are tested

**Lemma.** The two complete galleries, including skips, test
the same set of periodic walls.

Fix a periodic wall M tested on at least one side, at a chamber
z in X. Group enough periods that t = g^r fixes M. It fixes
its sides because it preserves X, and it commutes with reflection
b across M. The chambers z and b z are adjacent. In fact z is
the position of a skip. The limits of the reflected gallery
are obtained by changing just the common sign on M at both
ends. Indeed t^j z and t^j b z differ only there, for every j.

Take now the two limits given by the original past and the
**reflected future**. They are realized by the gallery
following the original path containing z up to z, crossing
the edge to b z and continuing on its reflected path. This
is a shortest gallery. Each wall crossed before z has its
future sign at z and already at b z. Reflection changes the
future limit only on M, so none of these walls can be crossed
again. Conversely no crossed wall is missed.

Its interval X⁺ therefore consists of two disjoint copies

    X⁺ = X ⊔ b X.

Indeed the two choices for the sign at M, together with the
other common signs, specify the two copies. The new order
restricts to the old one on X. For any two original positions
take a sufficiently far common past on the gallery through z
to make the Bruhat comparison. The same reasoning from the
future works on b X. In particular y ≤ x on X⁺ as well.
The height of b u is one greater than that of u for every u
in X. It is so at z, and b identifies the internal oriented
steps of the two copies. Each copy is connected by shortest
galleries within it.

The greedy operators on X⁺ project by folding b X onto X to
the original operators. In fact at any tested wall other
than M, the appropriate limiting sign is unchanged within
the copy, using b to identify the second copy. At M the
original test stays, but on X⁺ the forward test moves from
the lower copy to the upper one if necessary. The backward
test moves the other way. All these comparisons apply equally
to steps along the reflected path. The adjunction proof of
[§2](2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md#2-bruhat-order-viewed-from-the-two-ends) on
exhausting intervals applies here as well. Thus on r blocks,
normalized by t, we have D⁺ left adjoint to A⁺. The maps
project respectively to D^r and A^r.

Suppose the left sorted path never tests M, while the right
sorted one does. Then A⁺ x = x. For sufficiently large j,
(D⁺)^j(b x) projects to y by (1). During one more application,
even if still in the upper copy, it must reach the lower one
since the backward scan on the right path tests M in those
r blocks. The scan ends at y. Consequently for some N,

    (D⁺)^N(b x) = y ≤ x,      whence      b x ≤ (A⁺)^N x = x.

This contradicts the height difference. Interchange past and
future for the converse. This proves the lemma.

The lemma itself did not use finite rank. All actual crossings
also agree as sets since those are precisely the walls with
opposite limiting signs. Each orbit of crossed walls contributes
one crossing per period to either path. The weights q_s of
the theorem therefore agree over the period for σ the identity,
or if they are σ-invariant as well. Indeed the reflection at
an s-edge is conjugate to s.

## 4. The automata in chamber language

For a chamber u let Σ_n(u) consist of those walls M such that
at most n other walls separate u from the whole opposite side
of M. This is the definition by root dominance of n-small
roots based at u. On moving away from a fixed chamber a toward
u the n-canonical state is the signature

    {M ∈ Σ_n(u) : M separates a and u},                               (2)

using left multiplication by u⁻¹ to put it in standard
coordinates. Every state occurs for some a, and every adjacent
wall is among those recorded. An s-step is legal precisely when
its wall is absent from (2). When taken, add the crossed wall,
retain the previously recorded walls still in Σ_n at the new
chamber, and change coordinates. In fact no other wall separating
a from the new chamber could become newly recorded. It had to
separate a from u. Any wall separating u from its entire far
side separated a and u as well, so could not be the wall of
the legal s-step.

Here n = 0 gives the canonical small-root automaton. We use the
usual **all reduced words** version. For the finiteness theorem
of Brink–Howlett and its extension by Fu, definitions and the
all-words convention see
[Parkinson–Yau](https://arxiv.org/abs/2107.09962v3)
(lines 591–615, 1136–1150)
and [Hohlweg–Nadeau–Williams](https://arxiv.org/abs/1510.01607v2)
(lines 782–839).
The conventions there can be converted by inversion. In (2)
we append on the right to the displacement a⁻¹u.

For a periodic wall M, membership in Σ_n(u) is constant over
u in X. To see this, no crossed wall separates X's side at a
given chamber from the entire far side of M. More explicitly,
choose a chamber a on that far side. Translate it by powers
of t = g^r fixing M and its sides. At both infinities, on any
given crossed wall these translates eventually have the same
sign as the corresponding translates of x. Indeed a and x
differ on finitely many walls and the crossed wall has infinite
orbit. Thus both signs occur on the far side of M. All walls
that can enter the dominance count at M consequently have a
fixed sign throughout X.

We have obtained a single finite g-invariant set

    Θ_n = {periodic walls in Σ_n(u)},       u ∈ X,

the same for the two paths. It contains K, the common set
of tested periodic walls from §3. Define

    C_n = { {M ∈ Θ_n : M separates a from X} : a any chamber }.
    Z_n = {C ∈ C_n : C ∩ K = ∅}.

These are g-sets. The action on walls and sides suffices to
define them, even though g need not fix a chamber.

## 5. Exactly the recurrent states

**Claim.** Restriction of (2) to Θ_n identifies the recurrent
states in the forward scan on the right sorted mask with Z_n.
The permutation of a period is g⁻¹ on these patterns. For
the backward scan on the left sorted mask it is g.

For σ nontrivial the forward scan is followed by the relabelling
σ⁻¹, and the reverse scan by σ. Thus a state for (a,u) at the
starting cut u of the forward scan, after a legal period, becomes
the state for (g⁻¹a,u). This follows by identifying the chamber
g u with u using g⁻¹. The reverse scan uses g a, with starting
cut g x. Hence the formulas for restriction. In any recurrent
state the scan can continue indefinitely. All tested periodic
walls must then have their X-side signs, since the future tests
already include all their g-translates. This proves necessity.

To see injectivity, suppose two recurrent states for a fixed
scan agree on Θ_n and use chambers a and a′ to realize them.
The set of walls on which these chambers differ is finite.
After enough periods their differences have left every
nonperiodic wall in the fixed finite list Σ_n at the cut.
They agree on the entire signature. Recurrence gives equality
already at the start.

Conversely realize a pattern in Z_n by a chamber a. Consider
the forward scan at cut u. Replace a by g^{−N} a for large N
a multiple of the order of g on Θ_n. This keeps its pattern.
It gives a legal history for the entire future. Periodic
tests pass by the condition on K. For each tested nonperiodic
wall M in the first block, all its future tests g^i M,
i ≥ 0, avoid the finite differences of g^{−N} a and g^{−N} u
when N is large. Indeed g^{N+i} M eventually misses every
fixed finite set. And g^{−N} u is a genuine earlier point of
the same right sorted gallery, so it passes every test.
There are only finitely many positions to consider.
Iteration from this state eventually reaches a cycle. The
pattern returns unchanged on multiples of its period, so
there is a recurrent state with the specified pattern.
Reverse time for the other scan. This proves the claim.
Projection from level n to any smaller level is simply
restriction in these same coordinates.

In particular the canonical cycle type can be computed from
a finite wall arrangement and a permutation, with the tested
walls giving the prescribed side conditions.

## 6. The minimal automaton

The states of the minimal reduced-word automaton are the
possible languages of continuations of a reduced word,
equivalently its cone types. See [Parkinson–Yau](https://arxiv.org/abs/2107.09962v3)
(lines 209–228).
It is a quotient of the canonical automaton. The quotient
preserves and reflects legality of each step including a
skip. Hence its recurrent part on a fixed decorated period
is the image of the canonical recurrent part. Every cycle
lifts to an indefinitely legal run, eventually on a cycle.

The equivalence on Z₀ induced by this quotient is the same
in both directions. It identifies C and C′ exactly when

    {B ∈ C₀ : B ∩ C = ∅} = {B ∈ C₀ : B ∩ C′ = ∅}.                     (3)

Here C₀ is the entire pattern set from §4. To check this, a
reduced continuation from u to v is legal after a history
from a precisely when no wall separates u from both a and v.
It is enough to check Σ₀(u). If they share a separating wall,
choose a minimal one in dominance among the finitely many
shared walls. Any wall it strictly dominates would also be
shared.

The two recurrent histories for C,C′ agree off Θ₀ in this
finite test. For instance translate them back by an arbitrarily
large common return time in the forward scan and compare on
the fixed nonperiodic walls. Thus (3) suffices. Conversely,
if some pattern B distinguishes the two sets, choose a chamber
v giving B and translate it by a large positive power of g
preserving B, in the forward scan. It gives a continuation
with **no** common nonperiodic obstruction. In fact on any
fixed nonperiodic small wall its sign is eventually the future
limit, whereas the recurrent history has the past limit by
taking large return times as above. For a wall with equal
limits both agree with u. For a crossed wall at least one
does. Reverse the time directions for the other scan. Thus
the same pattern distinguishes the two continuation languages.
This proves (3) and the claim about the minimal automaton.

## 7. Exterior powers and simple constituents

Take first σ the identity. Expand the product of the B_s^(k)
in §1. Each term is the weight of the selected subword times
Λ^k of the composite partial map. Its trace is determined by
the recurrent permutation alone. Indeed a basis wedge can
contribute a diagonal term only on an invariant subset where
the map is a permutation, and then contributes its sign.
For k ≥ 1 there is no contribution if the recurrent part
is empty. By §§3–6 paired masks on the two scans have equal
weights and mutually inverse recurrent permutations. This proves
the trace identity in each k, including all words with skips.
The same argument with σ-invariant parameters compares the
twisted traces including the two relabellings from §5.

Write B_s for the degree-k operators. For every word the
representation s ↦ B_s and the representation s ↦ B_sᵗ
therefore have identical traces. The statement is about the
generators of a free associative algebra, and hence also
applies when the actions factor through its quotients. In
particular at equal q we have the 0-Hecke action by
[Claude's termwise braid theorem](2026-07-27-215419-cyclic-zero-hecke-action-and-character-reduction.md).
Their semisimplifications are isomorphic over any algebraically
closed field after specialization of the parameters.

Indeed take an arbitrary formal linear combination of finitely
many words. Traces of all its powers agree by expanding into
words. Newton identities over characteristic zero give equal
characteristic polynomials. This is an identity over the
integer polynomial ring in the coefficients and parameters,
so it specializes to every characteristic. Take the image
algebra on the sum of the two representations. Modulo its
radical it is a product of matrix algebras over the given
algebraically closed field. Lift one diagonal matrix unit
of any one factor to the image algebra. It is a linear
combination of words. The multiplicity of 1 in its characteristic
polynomial on either representation is precisely the multiplicity
of the corresponding simple constituent, by taking a composition
series. This proves the assertion without a characteristic
restriction. No nondegenerate intertwiner on the original
modules is asserted.

## Canonical implications

The complete periodic cycle types agree, including on the
minimal and all n-canonical automata. The individual exterior
characters and the multiplicities of the corresponding simple
constituents agree under reversal. The extra recurrent information
is exactly the indicated choice of signs on finite-orbit walls,
modulo (3) for the minimal automaton.

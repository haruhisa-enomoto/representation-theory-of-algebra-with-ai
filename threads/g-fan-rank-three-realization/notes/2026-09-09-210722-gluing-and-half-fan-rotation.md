# Gluing, arrow insertion, and rotation of half-fans

Date: 2026-09-09T21:07:22+09:00
Agent: Codex
Status: proved/agent for the gluing consequences and constructions;
proved/literature for the stated half-fan mutation correspondence;
verified-computationally for the explicitly bounded diagnostics.

## Scope and source inputs

The owner asked to continue the directed investigation through gluing,
rotation, and additional operations. This does not authorize a full
campaign or program. The main positive result is a gluing theorem that
produces connected nonconvex rank-three examples of unbounded size.
A second construction handles the fork obstruction from the first note.
No novelty claim is made for these consequences of known methods.

Conventions are elementary finite-dimensional k-algebras with identified
semisimple quotient kⁿ and compatible ordered primitive idempotents,
right modules, and `g(T)=[T⁰]−[T⁻¹]`. The new gluing theorem uses
elementary algebras; arbitrary nonsplit basic algebras are not silently
included in that scope. Fields k are arbitrary.

The load-bearing source is Aoki–Higashitani–Iyama–Kase–Mizuno (AHIKM),
*Fans and polytopes in tilting theory II: g-fans of rank 2*,
[arXiv:2301.01498v2](https://arxiv.org/abs/2301.01498v2):

- `source/arxiv-source.tex:2800–2822`: sign decomposition and the
  quotient by diagonal radical ideals annihilating the cross bimodule,
  explicitly stated for arbitrary rank n.
- `3170–3176, 3250–3279`: the rank-two fiber-product gluing theorem
  and its proof. The argument below extends this mechanism under a
  stated non-overlap hypothesis.
- `3486–3493`: the rank-two Rotation Theorem;
  `3558–3577`: its arbitrary-rank half-fan mutation input.
- `4348–4375`: realization of arbitrary complete rank-two sign-coherent
  fans by elementary algebras.

The half-fan theorem was also checked in AHIKM I,
[arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4),
`source/arxiv-source.tex:2890–2913`, including the interval comparison.
The theorem relates a part of two fans, not their entire fans.

For the radical-square-zero specialization, Aoki,
*Classifying torsion classes for algebras with radical square zero via
sign decomposition*, [arXiv:1803.03795v2](https://arxiv.org/abs/1803.03795v2),
`source/arxiv-source.tex:2090–2142`, gives the Dynkin criterion on
signed separated subquivers, over arbitrary fields. Its scope includes
the elementary algebras below. For explicit small pieces we use AHIKM III,
[arXiv:2508.18678v1](https://arxiv.org/abs/2508.18678v1), Table entry 10
and its opposite: `Tables/Figures_61alg_poly/poly10v14-5.tex`.
The full 61-class catalog is used only for the finite comparisons.

## Gluing when the active sign regions do not overlap

Let A and B be elementary k-algebras of rank n, with residue maps to
`S=kⁿ` identifying the labelled primitive idempotents. Define

```text
Γ = A ×ₛ B = {(a,b) ∈ A×B : a and b have the same image in S}.
```

For a sign vector ε, let e₊ be the sum of positive idempotents and e₋
the sum of negative idempotents, in each algebra. Assume that for every ε,

```text
e₊ A e₋ = 0   or   e₊ B e₋ = 0.                 (*)
```

These are entire Peirce spaces, not merely spaces of arrows modulo
radical square. Under (*), Γ has the following exact g-fan description:

- If `e₊ B e₋=0`, then `Σ(Γ)ε=Σ(A)ε` in the identified projective
  coordinates.
- If `e₊ A e₋=0`, then `Σ(Γ)ε=Σ(B)ε`.
- When both vanish, these coincide with the unsubdivided coordinate
  orthant and its faces.

In particular, Γ has a complete g-fan if and only if both A and B do.

**Proof.** The radical of Γ is `rad A ⊕ rad B`, with quotient S.
Its ordered primitive idempotents are the matching pairs of those of A
and B. Fix ε with `e₊ B e₋=0`. In the triangular sign algebra Γε,
projection to Aε is surjective. Its kernel consists precisely of the
B-radical parts in the two diagonal blocks. Those parts annihilate the
cross block `e₊Γe₋=e₊Ae₋⊕0`, since multiplication in the fiber
product is componentwise. Thus this kernel is contained in the
annihilator ideal permitted by AHIKM's sign-decomposition theorem.
The quotient is Aε, giving the first equality. Exchange A and B for
the second. If the cross block vanishes, killing both diagonal radicals
leaves the semisimple algebra, whose piece is the coordinate orthant.

If A and B are complete, each selected piece covers its orthant, so Γ
is complete. Conversely, suppose Γ is complete. Any orthant where A's
cross block vanishes is already complete for A. In every other orthant,
(*) forces B's block to vanish and Γ inherits precisely A's piece,
so that piece is complete too. Hence A is complete; likewise B. ∎

This is a gluing theorem with explicit algebraic hypotheses. It does not
say that arbitrary compatible-looking patches can be glued.

## Connected nonconvex fans with arbitrarily many rays

Take arbitrary elementary triangular rank-two algebras

```text
A = [ R  X ]       B = [ T  Y ]
    [ 0  S ]           [ 0  U ],
```

where R,S,T,U are local with residue field k. Put A on vertices 1,2
and B on vertices 2,3. Apply the preceding theorem to `A×k` and `k×B`
over their common quotient k³. The result is

```text
Γ = [ R       X       0 ]
    [ 0    S×ₖT       Y ]
    [ 0       0       U ],
```

with X using the projection to S, Y using the projection to T, and
the product XY defined to be zero. A cross block from the first factor
can be active only when `ε₁=+, ε₂=−`; one from the second can be
active only when `ε₂=+, ε₃=−`. These conditions cannot hold together.

Writing L for the one-dimensional coordinate fan, the resulting formula is

```text
Σ(Γ) = (Σ(A)×L)|{x₂≤0}  ∪  (L×Σ(B))|{x₂≥0}.
```

The two pieces agree on `x₂=0`, where both restrict to the coordinate
fan in the remaining two coordinates. If X and Y are nonzero, Γ is
connected: the two nonzero bimodules connect all three primitive
idempotents. This construction therefore produces connected examples,
not a direct product of a rank-two algebra with k.

For a concrete infinite family, choose a rank-two fan with the chain

```text
(1,0), (1,−1), (1,−2), …, (1,−m), (0,−1)
```

in the fourth quadrant and the other quadrants unsubdivided. AHIKM II
constructs an elementary realizing algebra Aₘ. The unsubdivided second
quadrant implies `e₂Aₘe₁=0`: the stalk pair `P₁[1]⊕P₂` is presilting
exactly when `Hom(P₁,P₂)=e₂Aₘe₁=0`. Thus Aₘ is triangular in the
required direction. Take B to be the path algebra of `2→3`.

The resulting Γₘ has exactly `m+7` rays and `2m+10` maximal cones.
Its rays are the six coordinate rays, the m rays `e₁−j e₂`, and
`e₂−e₃`. For the cone count, the negative-x₂ half contributes
`2(m+2)` cones and the positive-x₂ half contributes six.
For every `m≥1`, the algebra is connected and its g-fan is complete.

For `m≥3` the g-polytope is nonconvex. Its intersection with `x₃=0`
is the rank-two g-polytope. That section contains `−e₁` and
`e₁−m e₂`, but not their midpoint `−(m/2)e₂`, since its negative
e₂-axis segment ends at `−e₂`. Sign-coherence ensures that taking this
coordinate section intersects each g-simplex in its corresponding face.
Consequently the section, and hence the full g-polytope, is nonconvex.

Different m give different numbers of rays. This proves infinitely many
inequivalent connected complete nonconvex rank-three g-fans over every
field. The realizing inputs Aₘ come from the constructive rank-two
theorem; their internal algebra presentations are not newly classified.

## Arrow insertion as a simultaneous change of two orthants

Let Q be a directed quiver on three vertices, with no loops or parallel
arrows, and put `A_Q=kQ/J²`, where J is the arrow ideal. For a sign ε,
sign decomposition kills the radicals in the diagonal sign blocks,
because radical products vanish. It leaves the hereditary quiver Qε
consisting exactly of arrows `i→j` with `εᵢ=+, εⱼ=−`.

There are only three possible forms for Qε:

1. No arrows: an unsubdivided orthant, with one maximal cone.
2. One arrow: a rank-two A₂ piece times the remaining axis, with two
   maximal cones.
3. Two arrows sharing a source or sink: the appropriate A₃ fork piece,
   with five maximal cones, from source entry 10 or its opposite.

All pieces are finite and cover their orthants. This supplies a complete
g-fan for every Q and an exact operation for adding a missing arrow i→j:
replace the templates in the two orthants with `εᵢ=+, εⱼ=−` and
retain the other six. Within an affected orthant, two existing cones can
be replaced by five; this is not asserted to factor through g-fans by
successive stellar subdivisions.

In particular, starting with k³, add `1→2` and then `1→3`. The second
operation introduces both `e₁−e₃` and `e₁−e₂−e₃`, yielding the
nine-ray fork fan that defeated subdivision-only generation.

The exact enumeration gives 64 labelled fans, 13 classes under coordinate
permutations and simultaneous sign reversal, and 192 arrow insertions.
All 13 classes are convex; their source table numbers are
`1,2,4,5,9,10,14,20,25,26,30,44,59`.

This is also the complete list of g-fans of elementary radical-square-zero
rank-three algebras that have complete fans. Loops have no effect on any
piece, as they belong to the annihilating diagonal radicals. Two or more
arrows in any ordered pair give a signed separated subquiver with a
multiple edge of equal valuation in both directions, which fails Aoki's
Dynkin criterion in the elementary case. Conversely, without repeated
arrows between distinct vertices, every signed cut is one of the three
finite types above. This assertion does not cover nonsplit valued species.

Adding these 13 starting classes to the preceding subdivision diagnostic
reaches 44 of the 61 convex classes. This is a finite catalog statement:
each subdivision endpoint is matched to a known realizing class. It is
not a general algebraic theorem realizing all subdivisions that pass
local tests, and it does not resolve nonconvex survivors.

## What rotation already provides, and what remains missing

AHIKM's arbitrary-rank result says the following. Let T be the left
silting mutation of the stalk complex A at its i-th projective, and set
`E=End_{Kᵇ(proj A)}(T)`. The induced integral change of basis identifies

```text
Σ(A)|{xᵢ≤0}  ≅  Σ(E)|{xᵢ≥0}.
```

Thus a rigorous half-fan rotation already exists in rank three. This
correspondence does not determine the opposite half of Σ(E), nor does
the quoted result alone assert that E is g-finite when A is g-finite.
In rank two the final triangular-algebra step preserves the needed
single mixed quadrant. In rank three a half-space contains four
orthants, and preserving all of them needs further control of the
diagonal-block actions. A global rotation rule was not proved here.

An arbitrary change of projective marking is not a substitute. The
diagnostic considers every cone C of each published fan for which −C
is also a cone, and sends a primitive basis of C to the standard basis.
There are 610 choices. Of these, 482 retain sign-coherence and the
wall-normal condition; 372 match the classified marked fans and 110 do
not. A simple counterexample starts from source entry 14 and uses

```text
C = cone(−e₁+e₂, e₃, e₂),
(x₁,x₂,x₃) ↦ (−x₁, x₃, x₁+x₂).
```

The transformed fan is convex, nonsingular, flag, pairwise positive,
and has the required wall normals. With the new coordinate cone pair
designated as projective, it matches none of the 61 classes and therefore
is not realizable as a marked g-fan. Its ten rays and sixteen cones are
in the exact certificate, together with the original source fan and
coordinate matrix. This does not mean that an ordinary change of
coordinates destroys a g-fan: an ordinary coordinate change transports
the original projective marking too. The counterexample changes which
pair of cones is designated as projective.

## Evidence and next mathematical question

The [computation manifest](../../../results/g-fan-rank-three-realization/gluing-rotation-probe.md)
records the exact finite scopes, commands, output, and witness verifier.
No QPA computation was needed: all algebraic inputs are justified through
the cited sign-decomposition theorem, and the diagnostic concerns fan
combinatorics only.

The useful next question is whether one can control overlapping cross
bimodules beyond radical square zero. The non-overlap theorem proves
gluing when at most one factor is active in an orthant; the fork templates
handle a first overlap where radical actions vanish. General overlap
introduces interactions not captured by these templates. Half-fan
rotation could supply additional pieces once their complementary
orthants can be controlled. These are precise remaining steps, not a
claim that this operation set is exhaustive.

## Canonical implications

Add the general gluing theorem and the elementary radical-square-zero
rank-three classification to the claim catalog. Record the connected
nonconvex family and the literature half-fan rotation in the ledger.
The unrestricted complete rank-three classification remains open, and
the thread remains a directed investigation.

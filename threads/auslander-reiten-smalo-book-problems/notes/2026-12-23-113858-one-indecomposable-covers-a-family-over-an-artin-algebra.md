# One indecomposable surjects onto a full family over an Artin algebra

Date: 2026-12-23T11:38:58+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner checking.

## Answer to ARS P8

Let A be an Artin algebra. Use finite left modules and count isomorphism classes. The following are equivalent.

1. Each indecomposable has only finitely many indecomposable quotients.
2. Each length supports only finitely many indecomposables.
3. Every block with infinite underlying set has finite representation type.

In a representation-infinite block with infinite central residue field k there is one indecomposable M with |k| pairwise nonisomorphic indecomposable quotients of one composition vector. Dually one indecomposable contains |k| pairwise nonisomorphic indecomposables of one composition vector.

This answers [P8](../QUESTIONS.md#p8-finite-factor-module-sets) including mixed characteristic and inseparable division algebras. A finite block can have infinite representation type without affecting the answer. The [split-field result](2026-09-06-074728-finite-indecomposable-factor-modules.md) gives more in its scope, including a common indecomposable kernel.

The implication 2 ⇒ 1 follows by the length bound on quotients. For 2 ⇔ 3 use [ARS claim 11](../CLAIMS.md#11-ordinary-brauerthrall-families-are-detected-blockwise), based on [the Artin Brauer–Thrall theorem](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md). An Artinian local center is finite exactly when its residue field is finite, by its finite radical filtration. Indecomposables are supported on one block.

We prove the contrapositive of 1 ⇒ 2 independently of that theorem. Pass to a block with infinitely many indecomposables of bounded length. Its center O is local Artinian with infinite residue field k, as a finite ring has only finitely many modules of bounded length. Bounded module length gives bounded O-length. We will construct the fixed source over O itself.

## The pencil and its equations

We use the [fixed-pair reduction, §1](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-005719-one-family-and-large-endolengths.md) and [the transverse pencil, §§1–2](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-042355-every-multiple-of-one-endolength.md). These are constructing-agent arguments. We recall the precise data because the finite number of reduction steps matters for a rectangular presentation.

Start with a pair of projectives P,Q occurring in infinitely many minimal presentations of distinct classes. There are boundedly many possible multiplicities since the modules and their first syzygies have bounded length. Start the reduction with

    R₀ = End(P) × End(Q),    H₀ = rad(P,Q),    b₀ = 0.

Use the Q-component on the left of arrows and the P-component on the right. At stage i, Rᵢ is a unital O-subalgebra, Hᵢ an Rᵢ-bimodule of arrows, and [r,bᵢ] = r bᵢ − bᵢ r belongs to Hᵢ for r ∈ Rᵢ. At a reduction choose a simple bimodule quotient with kernel Hᵢ₊₁, fixing one class modulo that kernel with infinitely many lifts. The next constant bᵢ₊₁ differs from bᵢ by a member of Hᵢ, and

    Rᵢ₊₁ = {r ∈ Rᵢ | [r,bᵢ₊₁] ∈ Hᵢ₊₁}.

Stop after m reductions when the simple quotient has infinitely many classes. Put R = Rₘ, H = Hₘ. One may translate bₘ by an element of H so that it commutes with the lifted primitive diagonals. The transverse pencil uses a fixed sum of some of those diagonals, with repetitions allowed. Take enough matrix copies of the entire chain and denote the selected idempotent by e ∈ R. The symbols for the chain now include that matrix enlargement. Use P′,Q′ for the selected summands.

Here is the output used below. There are radical maps b,w from P′ to Q′, extended by zero on the complementary pair, with w ∈ eHe, and b differing from the selected final constant by an element of eHe. Write

    B(t) = b + t w,          X(a) = coker B(a).

On the selected pair, U = eRe / rad(eRe) is a finite-dimensional k-algebra. Denote the selected corner of the last simple quotient by V, a U-bimodule, and the image of w by w̄. For |k| labels λ in k with chosen lifts a in O the following hold.

* The X(a) are nonzero, indecomposable and pairwise nonisomorphic. Their composition vectors may be taken equal by a finite partition.
* The projected square equation L(h) = image of [r,B(a)] for a lift r of h ∈ U gives a well-defined k-linear map U → V. Its kernel K is a division subalgebra. The map
  `K → V/im L, h ↦ h w̄ mod im L` is injective.

Indeed, in the cited construction the projected derivation kills the radical, the projected endomorphism algebra is division on the chosen open locus and w̄ is outside im L. The identity L(hg) = L(h)g + hL(g) makes im L stable under multiplication by K on **both** sides. This gives the stated left-multiplication version of the transverse condition. No coefficient field in O is used.

## A finite recurrence

Let d = dim_k U. For this λ set W(h) = h w̄. There exist scalars c₀,…,c_d in k, with c₀ = 1, such that every sequence h₀,…,h_{d+1} in U satisfying

    L(hᵢ) + W(hᵢ₊₁) = 0       (0 ≤ i ≤ d)

satisfies Σ_{i=0}^d cᵢ hᵢ ∈ K.

To see this put E = W⁻¹(im L). It meets K trivially, so choose T from V to E with TL the identity on E. For i ≥ 1 the entries hᵢ belong to E. Thus hᵢ = C hᵢ₊₁ for 1 ≤ i ≤ d, where C = −TW on E. Write the characteristic polynomial of C on E, multiplied by the power of z giving degree d, as z^d + c₁ z^{d−1} + ⋯ + c_d. Cayley–Hamilton applied to h_{d+1} gives Σ cᵢ hᵢ₊₁ = 0. The equations give the assertion. Crucially the same coefficients work for all sequences at this label.

## Truncation and projection onto a summand

Take N = m+d+2. Form the single map of A-modules

    D : P′[t]_{<N} → Q′[t]_{≤N},      p(t) ↦ B(t)p(t).

The notation denotes finite sums indexed by polynomial degree. For each a, evaluation is a square from D to B(a). Decompose D in the category of arrows of finite projectives. This category is Krull–Schmidt by finite length of endomorphism rings and componentwise splitting of idempotents. Let E_j be the projections onto its finitely many indecomposable summands, viewed as orthogonal endomorphisms of D.

Fix a and use the polynomial basis in u = t−a. Compose E_j with evaluation. In degree i < N let the two entries of that square be rᵢ = (pᵢ,qᵢ), with q_N also defined. The equation is

    [rᵢ,B(a)] + qᵢ₊₁ w = 0         (0 ≤ i < N).

Here the square maps in degree i take values in P′ and Q′. Extend each rᵢ by zero outside e. We claim rᵢ ∈ eRₗe for i < N−l at every stage l. The initial assertion holds by construction. Suppose it holds at l and i < N−l−1. In the full matrix pair we have

    [rᵢ,bₗ₊₁] = [rᵢ,bₗ₊₁−B(a)] − rᵢ₊₁ w.

In this formula extend B(a) by the translated final constant on the complementary pair, with zero cross terms. That extension differs from bₗ₊₁ by an element of Hₗ₊₁, because the translated final constant commutes with e and all subsequent changes lie in Hₗ₊₁. Also w ∈ Hₗ₊₁. Both terms are in Hₗ₊₁ by the induction hypothesis. This proves the claim. Losing one index at each step avoids any constraint on q_N.

Consequently r₀,…,r_{d+1} project to a sequence as in the finite recurrence. Denote their images by hᵢ(j). The sum over j of the squares is evaluation itself, so

    Σ_j h₀(j) = 1,        Σ_j hᵢ(j) = 0       (1 ≤ i ≤ d+1).

Hence the elements Σ cᵢ hᵢ(j) of K sum to 1. For at least one j this element is a unit. Lift the coefficients cᵢ to O. The same combination of the rᵢ is then invertible in eRe, since it is invertible modulo its radical. In particular the corresponding combination of the qᵢ is onto Q′. It factors through the target of the j-th summand followed by evaluation. So that target already maps onto Q′, and the induced map on its cokernel surjects onto X(a).

The nonzero cokernel of an indecomposable radical presentation is indecomposable. Indeed the target covers the cokernel, and one can split off any redundant source by taking the projective cover of the image. Minimal presentations respect direct sums by uniqueness of projective covers. These facts also show why decomposing the whole arrow, rather than its separate terms, works here.

There are only finitely many choices of j. One summand therefore supplies an indecomposable source for |k| different quotients. Applying the theorem to the opposite algebra and dualizing gives the assertion about submodules. This proves all claims.

## Source check

The book statement and its infinite-ring qualifier were checked in the [original split case](2026-09-06-074728-finite-indecomposable-factor-modules.md). A December 23 forward search on the book DOI 10.1017/CBO9780511623608 returned the correct book and 1,883 records from OpenAlex. Semantic Scholar did not resolve the DOI. The search and [earlier source comparison](2026-09-06-075748-p8-publication-novelty-audit.md) do not certify novelty for the full Artin argument.

## Canonical implications

ARS P8 is settled in the full Artin scope at proved/agent. The argument from a single infinite bounded family needs only the fixed-pair and transverse-pencil parts of the Brauer–Thrall proof. The structural description by blocks additionally uses the Artin first-family theorem. No claim of publication priority is made.

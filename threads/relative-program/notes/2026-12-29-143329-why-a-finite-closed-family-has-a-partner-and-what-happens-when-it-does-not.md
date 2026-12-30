# Why a finite closed family has a partner, and what happens when it does not

Date: 2026-12-29T14:33:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There are two independent questions.

* Inside a fixed hull, what could identify two finite generating families?
* In infinite type, does a hull generated on one side even admit a
  finite closed generator on the other?

The first has an answer in terms of maps between the families.
The second leads to a theorem on variation of stable factors.
This guide gives the central argument with links to the separate
lemmas. In particular the proof of equal sizes below can be used
directly in the construction, skipping the general basis theorem
for torsion classes.

Use an essentially small idempotent-complete extriangulated category
C, Hom-finite over a commutative Artinian ring with bilinear
extensions. All families are full, replete, additive and closed
under summands. Size counts indecomposable isoclasses. Let Q,S
denote closure under deflation targets and inflation sources,
respectively. A hull is the smallest family closed both ways.

## 1. One space of maps gives two inverse bases

For two families T,U consider conflations

    u ─iᵤ→ aᵤ ─fᵤ→ bᵤ,      aᵤ,bᵤ∈T,
    cₜ ─gₜ→ dₜ ─pₜ→ t,      cₜ,dₜ∈U.

Ask that for all u∈U and t∈T the following two groups coincide.

    J(u,t) = maps u→t extending across iᵤ
           = maps u→t lifting along pₜ.

These groups form a subbifunctor of Hom. Require also that

    J(−,aᵤ) → J(−,bᵤ),             J(dₜ,−) → J(cₜ,−)                (1)

are onto. This just asks for lifts and extensions inside J.

**The families have the same hull and the following changes of
basis on the split Grothendieck groups are inverse.**

    u ↦ [aᵤ]−[bᵤ],                t ↦ [dₜ]−[cₜ].

Indeed minimal generators of each row and each column are unique
by minimality and factorization. Redundant components add an
identity pair, so the differences are well defined and additive.
Write c=cₜ, d=dₜ. By (1) extend i_c along gₜ to h∈J(d,a_c).
The [common first term construction](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations)
gives a conflation

    d ─(h,pₜ)ᵗ→ a_c ⊕ t → b_c.

Its first map generates J(d,−). Indeed restrict to c, factor through
i_c, subtract the corresponding map through h and the rest factors
through pₜ. Thus the difference for d minus that for c is [t].
The other identity is dual. This works even before knowing U is
finite. In particular **equal size follows from the common maps**.

In an exact category this has a familiar meaning. The rows and
columns of J have projective resolutions of length at most one.
Condition (1) kills their first self-extensions and the other
conflations coresolve the projectives. So J is a classical tilting
bimodule. For finite families this condition is equivalent to an
[equivalence of Kᵇ(T) and Kᵇ(U) over Dᵇ of the hull](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#1-a-symmetric-condition-without-closure-assumptions)
sending T to degrees −1,0.

## 2. Which maps should one keep?

Fix a finite Q-closed T. Its [hull B is S(T)](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md).
It has enough injectives I⊆T. Every X∈B occurs in

    X ─i→ a ─f→ b,        a,b∈T.

Work in A=mod T, the finite contravariant modules. Let D denote
Artin duality. Put

    M_f = coker T(−,f),           V = {M_f | f a deflation in T},
    H_X = B(X,−)|T,               N_i = im(T(a,−) → H_X).

V is a torsion class and M_f∈V detects deflations for any
presentation. Read a conflation from the other end by the right
exact functor

    F(M)(t) = D Hom_A(M,𝔼_B(−,t)|T).

The extension sequence says F(M_f)=D(H_X/N_i). Thus we can ask
whether the other defect is again a defect, and keep going. Take

    Λ = {M | FʲM∈V for all j≥0},        so Λ = V ∩ F⁻¹(Λ).

In covariant modules let R=D(Λ^⊥), using Hom-perpendicularity.
Equivalently R consists of the N with M⊗_T N=0 for all M∈Λ.
Keep the largest submodule K_X of H_X in R. Set

    Φ(T) = {X∈B | K_X agrees with H_X on I}.

This is S-closed. A submodule of H_X has a generator i:X→a with
a∈T. The generator is an inflation precisely when the submodule
agrees on I, by factoring an inflation into an injective.
Precomposing with an inflation gives another inflation and a
quotient of the submodule. R is closed under quotients.

Here is the main identity, using N_i=coker T(f,−).

    N_i = K_X   ⇔   M_f∈Λ and M(b)→M(a) is onto for all M∈Λ.         (2)

Indeed the second test says N_i∈R. The first says H_X/N_i∈DΛ
by the fixed point equation. These are exactly the two halves of
the torsion decomposition of H_X.

**Why this is finite.** There are at most |T| tests in Λ.
For L=V∩ker F the [two defects of a conflation in T](2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md#1-separating-the-parts)
give an exact equivalence Ψ from S₁={N | N(I)=0} onto the wide
subcategory V∩L^⊥, with ΨFM=M/t_L M on V. Here t_L is the torsion
radical for L. The domains of Ψʲ are
descending Serre subcategories. On the stationary one Ψ takes
injectives to projectives, because

    D Ext¹_A(ΨX,Y) ≅ Ext¹_A(Y,X)

by computing both sides with the three terms of the very same
conflation. Hence its wide image there contains all projectives
and is the entire stationary category. F acts there as an
autoequivalence. Each successful test moves into the next domain
by the quotient formula. This proves [the bound](2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md).
When V is functorially finite so is Λ, since [one step preserves
finite generation by quotients](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md#1-a-quotient-on-modules).

## 3. The minimum gives the inverse

Suppose B has enough projectives, or equivalently [V is
functorially finite](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives).
Then

    Φ(T) = min { S(U) | U⊆B admits the two systems of §1 with T }.

It is itself a choice of U. Consequently it is the unique S-closed
choice, since all choices have the same size. Applying uniqueness
in the opposite category gives the inverse, since T is Q-closed
and B already has enough injectives. Conversely if any finite
S-closed family generates B then B has enough projectives, by
radical nilpotence on a finite deflation generator.

**Existence.** Use J(u,−)=K_u for u∈Φ(T). The generators give the
first system by (2). For each t take a minimal left Λ-approximation
of T(−,t), say with target M_c for a minimal presentation c:A₀→B₀
and lift w:t→B₀. Both

    c   and   (c,w):A₀⊕t→B₀

pass (2). For c this follows from Ext-projectivity of the minimal
approximation target and the [radical argument](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md#2-a-change-of-basis-for-a-torsion-class).
For (c,w) solve first on A₀, then correct on t by the approximation.
Taking first terms gives cₜ→dₜ→t by the common target B₀.

The first surjectivity in (1) is the tensor test in (2) for
two selected presentations. The second uses the split inclusion
A₀→A₀⊕t. A map αiᵤ:u→t lifts to dₜ since wα=cβ+γfᵤ by (2)
on M_c, so the column (−β,α)ᵗiᵤ factors through dₜ. Conversely
pₜ itself belongs to K by projection to t. Thus §1 applies.

**Minimality.** For any other J as in §1 write J_u=J(u,−).
Writing Fac for closure under sums and quotients, one has

    Fac{M_{fᵤ}} = {M | M⊗J_u=0 for all u},
    Fac{J_u} = {N | M_{fᵤ}⊗N=0 for all u}.

Indeed the generators pass by (1). Divide a passing module by
the trace of the generators. The quotient evaluates every fᵤ
bijectively. Surjectivity persists and any kernel element lifts
to one upstairs by correcting in the trace, which itself passes.
Hence the element vanishes by the definition of trace. The basis
in §1 applied to lengths now gives zero. This works on both sides.

Every map J_v→H_u/J_u is zero. It is represented by h:u→aᵥ with
fᵥh∈J(u,bᵥ). Subtract a lift in J by (1). The difference factors
through iᵥ and so also belongs to J. Thus F(M_{fᵤ}) belongs to
Fac{M_{fᵥ}} by the first equality. Right exactness gives stability
under F and hence M_{fᵤ}∈Λ for every u. The second equality now
gives R⊆Fac{J_u}.

For X∈Φ(T) this says K_X is generated by rows J_u. Each map
J_u→H_X comes from some X→u by the presentation of J_u and
exactness of the conflation for u. Thus the inflation generating
K_X factors through an object of U. By cancellation X∈S(U),
proving the minimum. See [all the intermediate choices](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md).

**Example.** For 1→2→3 take T all indecomposables except the
simple 3 and U all except 1. Keep every map except the diagonal
entry at the simple 2. The nonsplit conflations on each side
are 3→23→2 and 2→12→1, using interval notation. The [common
hereditary category](2026-12-29-135003-a-hereditary-exact-category-over-the-common-hull.md)
explains the omitted identity. The simple 2 has [two different
lifts](2026-12-29-135003-splitting-one-role-into-two-in-type-a3.md), one projective and one injective.
In general the construction takes maximal pairs of families of maps
U→X and X→T whose composites lie in J, using the least possible J.
For exact B this gives a hereditary exact category with projectives U
and injectives T. There is a [version for a dg realization](2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md).

## 4. What infinite type adds

If B lacks enough projectives, (2) still makes sense. The selected
presentations give [part of a basis](2026-12-29-142306-the-partial-basis-of-a-torsion-class-and-the-rank-after-reduction.md).
The missing rank counts simple types in the wide category on which
the selected arrows evaluate bijectively. One simple is impossible
since its only torsion classes would be zero and the entire category,
both giving finite generation back upstairs. Thus [Φ always has
finite size, and any drop is at least two](2026-12-29-142306-the-defect-rule-never-loses-just-one-type.md).

Write r=|Q(0)|=|S(0)| by [partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).
Consequently at finite size r+1 the bijection holds **without
further hypotheses**, since Φ contains S(0).

Now suppose C has enough projectives and injectives. For n>r
suppose there are only finitely many S-closed families of size n.
**One hull as above lacking enough projectives would contradict
this, whatever the size of T.** Here is the additional argument
over an algebraically closed field.

1. Take a projective p deflating onto a generator of T. Deflations
   in T are detected by injectivity on W=D C(p,−)|T. Thus V={}^⊥W.
   Remove Q(0) to make W sincere. The perpendicular still fails
   functorial finiteness.
2. The [stable factor theorem](2026-12-29-121443-the-stable-factors-of-all-multiples-of-one-composition-vector.md)
   and [face argument](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md)
   give a weight and two independent extensions of V₀ by U₀ for
   which all nonzero linear combinations have semistable middle terms. The two
   connecting maps of the pencil give an operator on U₀⊗− for this
   fixed right module U₀. One semistable tensor test suffices.
   It has the same composition vector as a submodule of a power
   of W, so bijectivity on it passes by dimensions to all quotients
   whose minimal presentation remains injective on W.
3. On [general presentations of large prime multiplicity](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation)
   the operator has irreducible separable characteristic polynomial
   over the function field. Thus its space is simple there.
   [Localization of products](2026-12-29-143329-splitting-all-powers-by-localization-at-the-generic-point.md) turns this into arbitrarily
   long finite lists of bounded dimension on whose mixed sums
   every such quotient splits, with arbitrary repetitions.
4. Return by N_i=im(T(a,−)→H_X) from §2. Precomposing an inflation
   gives exactly the kind of quotient just controlled. The
   [summand and diagonal argument](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md#every-subset)
   therefore gives arbitrarily long lists of distinct indecomposables
   outside S(0) for which **every subset with S(0) is S-closed**.
   Take n−r at a time.

This excludes the obstruction for every finite T. Section 3 injects
the Q-side at size n into the finite S-side. Now apply the same
argument dually. We get a hull-preserving bijection at **all** finite
sizes. Below r both lists are empty and at r each is a singleton.
The [Artin-base theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md)
also states local hypotheses replacing ambient projectives and
injectives. Without such hypotheses [Kronecker preprojectives](2026-12-27-154317-kronecker-preprojective-finite-size-failure.md)
already give counts 0 and 1 at every finite size at least two.

There is more structure in step 2 than the counting argument needs.
The single test cuts out a [thick hereditary category](2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md)
in which every nonzero object has a nonsplit self-extension.
[The same torsion radical construction](2026-12-29-120620-recovering-a-subcategory-of-the-hull-by-a-torsion-radical.md)
recovers it inside an exact hull with arrows reversed. Thus the
two alternatives naturally lead to hereditary categories, one with
finite generating families on both sides, the other without any
nonzero rigid objects.

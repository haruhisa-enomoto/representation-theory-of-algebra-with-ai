# Bounded local conditions and the full section description over every field

Date: 2026-12-22T17:38:03+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Continue with the [finite list of lattices](2026-12-22-173644-rationality-and-the-finite-list-of-bundles-for-large-negative-labels.md#a-finite-list-for-any-central-parameter)
at a maximal non-functorially finite class t in the generic
case. The ground field k is arbitrary, Δ=End_A G, z any
transcendental central element of Δ, C=ℙ¹_k with coordinate
z, and b=dim_{k(z)} G. We first give a description for the
chosen z, then obtain full section spaces by changing z.

**Theorem.** There is a central parameter y for which all
but finitely many negative labels, up to isomorphism, form
a disjoint union of finitely many sequences

    Nᵢ(m) = H⁰(ℙ¹_k, ℬᵢ(m)),        m sufficiently large.

The ℬᵢ are A-stable lattices with generic fiber G over
k(y). All maps between these modules are given by

    Hom_A(Nᵢ(m),Nⱼ(l)) = {a∈Δ : aℬᵢ(m)⊆ℬⱼ(l)}.           (1)

Thus for a fixed i,j this space depends only on l−m.
Composition is multiplication in Δ. The dimensions in
each sequence increase by dim_{k(y)} G at every step and
the composition vectors also have constant first difference,
the same for all the sequences.

## The scalar stabilizer on a finite quotient

Use (1) of the preceding note,

    L ⊆ N ⊆ P=Pᵢ(m),   T=P/L=H⁰(𝒯),   W=N/L.

Here N generates 𝒱ᵢ(m) as a sheaf, L is the section space
of a full rank subbundle in the sense of a locally free
subsheaf with torsion quotient 𝒯, and its first cohomology
vanishes. Let R be the structure algebra of the annihilator
subscheme of 𝒯. This is the algebra of a finite effective
divisor on C, a product of quotients of the local discrete
valuation rings. We can omit the case N=P. We have W∈t
and RW=T. For every unit u∈R the inverse image Nᵤ of uW
in P is negative and generates the same lattice. Since
its composition class is the same, it is isomorphic to N,
by [the free-side bound](2026-12-22-172329-semibricks-on-the-free-side-and-countable-simples-at-a-maximal-class.md#the-free-side).
The isomorphism is multiplication by a unit of

    Γᵢ = {a∈Δ : a𝒱ᵢ⊆𝒱ᵢ} = End_A P,

a finite-dimensional division algebra independent of m.
Indeed a multiplier preserving P preserves the generated
lattice, and conversely. Let g=dimₖ Γᵢ. In particular all
Nᵤ are among the translates γN with γ∈Γᵢ×. We do not
assume that Γᵢ preserves L.

Set

    B = {r∈R : rW⊆W},   J = {r∈R : rR⊆B},
    R′ = R/J,   B′=B/J,    h=dimₖ R′.

Then J is the largest ideal of R in B, so B′ contains
no nonzero ideal of R′. Moreover JT⊆W since RW=T.
We claim

    h ≤ 10(g+3),     and h ≤ 2g if k is infinite.             (2)

First dim B′≤h/2. We can extend scalars to an algebraic
closure as the condition on the largest ideal is the
vanishing of the kernel of the linear map

    R′ → Homₖ(R′,R′/B′),     r ↦ (s↦rs mod B′).

Every ideal quotient of R is again the algebra of a finite
divisor. Over the algebraic closure it is a product of
truncated polynomial rings. None of their individual
socle lines lies in B′. Thus there is a linear form λ
vanishing on B′ but nonzero on each such line, by avoiding
finitely many proper subspaces. The pairing λ(xy) is
nondegenerate since every nonzero ideal contains one of
the lines. The subalgebra B′ is totally isotropic, proving
the assertion.

Over infinite k the family uW has at least dim R−dim B
parameters and at most g. Here are direct details. For
a fixed translate γN arising from some u₀, the equations

    rW ⊆ (γN)/L

are linear in r with solution space u₀B. For varying γ use
the condition that lifts in P of a basis of rW (or of the
images of a fixed basis of W) lie in γN, by applying γ⁻¹.
This gives a linear system on r with coefficients rational
in the g coordinates of γ. On the stated translates its
kernel has dimension dim B. Gaussian elimination with the
finitely many possible pivots therefore covers all units
of R by finitely many rational images with at most g+dim B
parameters. The units are a nonempty principal open by the
regular representation of R. Algebraic dependence gives
dim R≤g+dim B. Now h/2≤dim R−dim B gives (2).

Over a finite field of cardinal q, the orbit has at most
qᵍ elements, hence |R′×|/|B′×|≤qᵍ since units lift from
a quotient of this product of local rings and the stabilizer
maps into B′×. A local factor of R′ of residue degree f
contributes a unit proportion 1−q^{−f}≥q^{−2f/5} if qᶠ≥3
(raise to the fifth power and check at 3). The exceptional
residue field of size two can occur at most three times,
at the rational points of ℙ¹ over 𝔽₂. The sum of residue
degrees is ≤h. Therefore

    q^{3h/5−3} ≤ |R′×| ≤ q^{g+h/2},

which proves (2).

## Finitely many local conditions

Write D for the divisor with coordinate algebra R′. The
condition JT⊆W says precisely that N contains
H⁰(𝒱ᵢ(m)(−D)). Indeed on 𝒯 the ideal sheaf of D has
image JT on sections, and the kernel of P→T is L.
The surjectivity onto T identifies

    T/JT = H⁰(𝒱ᵢ(m)|_D).

Thus N is obtained by prescribing a subspace U=W/JT of
these sections. It is an A-module in t, it spans the
restriction as an 𝒪_D-module, and it contains no space
I·H⁰(𝒱ᵢ(m)|_D) for a nonzero ideal I of R′. For the last
assertion lift the ideal. Its product with T would be
in W, so it would lie in the conductor J. For N=P take
the empty divisor. Choose an identification of 𝒪(1)|_D
with 𝒪_D and use its powers for all twists.

Conversely fix i, any D within (2), and an A-submodule
U⊆H⁰(𝒱ᵢ|_D) with these three properties. For every
sufficiently large m take the preimage of U in Pᵢ(m)
under restriction, using the chosen trivialization. This
gives a negative module with lattice 𝒱ᵢ(m). The kernel
of restriction is a translate of Pᵢ(m−deg D) since every
divisor of degree a on ℙ¹ is linearly equivalent to a∞,
including over a nonclosed field (use its affine polynomial).
It is negative, and the quotient by it is U∈t. This proves
negativity. Generation of the kernel bundle and the spanning
condition for U give the full lattice, by Nakayama at the
points of D. All cutoffs can be uniform in D because its
degree is bounded and only the finite list of bundles occurs.

There are only **finitely many** such D and U up to Γᵢ×
for each i. To prove this, take one common m large enough
that all the assertions hold and restriction to the union
of any two of the indicated divisors is onto. This again
uses the bound on degree. If two resulting modules are
isomorphic, multiplication by an element of Γᵢ× gives
the isomorphism. The divisor D is intrinsic at this m.
Indeed, if the module contains also all sections vanishing
on D′, restriction to the union shows that U contains
the product of the ideal of D′ on D with the restricted
bundle. The condition on ideals implies D⊆D′. Applying
this in both directions gives equality since the multiplier
preserves vanishing along every divisor. The subspaces U
are then translates by the same multiplier. At the one
chosen m there are only finitely many negative types by
dimension. This proves finiteness of the list of local
conditions, and the same multipliers work in all higher
twists. This argument includes the case of empty conditions.

## One rational parameter absorbs all the conditions

Take a nonconstant rational function y on C which vanishes
on all the finitely many D to the indicated orders.
For instance take the product of the defining affine
polynomials of the supports to sufficient powers, divided
by a coprime polynomial of sufficiently high degree to
arrange enough vanishing at infinity. Write π:C→ℙ¹_y
for the resulting finite map of degree a. In particular
π*𝒪(1)≅𝒪(a), where π* here denotes pullback.

For each i,D,U and residue 0≤r<a consider the direct image
of 𝒱ᵢ(r). Within it impose the condition at 0 given by U
on D with the chosen twist at r. More precisely take the
kernel of restriction modulo U. This is a map of sheaves
over ℙ¹_y since y acts as zero on the quotient of sections
on D. The kernel is a lattice ℬ, locally free by torsion
freeness on a smooth curve. Twisting by 𝒪(l) on ℙ¹_y
gives the same construction with m=r+al, by the projection
formula, provided the trivializations on D agree.

There is some freedom here. Choose trivializations for
each i,D and residue r first at r, then extend by the
pullback of a local generator at 0 of 𝒪(1) on the target,
using one fixed isomorphism π*𝒪(1)≅𝒪(a). This can replace
the earlier choices: multiplying U by any unit on D
preserves all three defining properties, and all their
possibilities up to Γᵢ× were included. Thus the resulting
finite list still exhausts the negatives in every large
degree. Identifications of line bundles in rational
coordinates only multiply the subspaces by elements of
k(z)×⊂Δ×, which does not change the A-isomorphism types.

Finally delete repeats under twist and Δ×. For all large l
the new lattices twisted by l are generated by sections.
Any isomorphism of their section modules is multiplication
by a∈Δ×, and consequently identifies the lattices, proving
disjointness. This also gives (1). Applying primitive
idempotents of A to the bundles, the first difference in
k-dimensions of sections is the corresponding generic rank.
Dividing by the dimensions on the associated simple modules
gives the composition vectors and proves the theorem.

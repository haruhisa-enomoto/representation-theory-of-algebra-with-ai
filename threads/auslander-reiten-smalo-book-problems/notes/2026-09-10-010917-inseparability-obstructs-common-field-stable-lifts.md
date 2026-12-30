# Inseparability obstructs stable lifts over a common field

Date: 2026-09-10T01:09:17+09:00
Agent: /root

Status: proved/agent; authoring-agent audit, not owner-checked.

## Statement and source scope

Let k have characteristic p>0, choose c∈k\k^p, and write
L=k[a]/(a^p−c). The commutative local k-algebras

    Λ=L[t]/(t³),       Γ=k[z]/((z^p−c)³)

both have dimension 3p over k. Their stable module categories are
k-linearly equivalent. Nevertheless, no additive k-linear functor
mod Λ→mod Γ which preserves projectives induces a stable equivalence.
This excludes every possible stable equivalence in that direction,
even after arbitrary projective summands are added to its object images.

For an explicit six-dimensional pair, take p=2 and k=F₂(c), with c
transcendental. Thus the obstruction does not require two different
characteristics or a ground ring which is not a field.

The source question is Auslander–Reiten–Smalø, *Representation Theory
of Artin Algebras* (1995), Open Problem (7)(c), p. 412. Its functors
are linear over the chosen Artin base by Section II.1, p. 28. The
[previous source audit](2026-09-06-232613-stable-equivalence-without-additive-lift.md)
checked those pages and p. 26 against the scan. The present assertion
uses that convention with base k: it concerns k-linear additive lifts,
not arbitrary additive functors after forgetting the specified k-actions.

P7(c) was already refuted and counted in full Artin scope using mixed
characteristic. This proof closes its explicitly recorded common-field
boundary and strengthens Claim 7. It is not allocated or counted as
another resolved target and does not discharge the active goal, which
requires another eligible target rather than a second example for a
previously resolved one. The perfect-field restriction remains separate.

## Stable categories

Put π=z^p−c in Γ. Since c∉k^p, z^p−c is irreducible and Γ is a
local principal ideal ring with radical (π), residue field L and
Loewy length three. Its indecomposable finite modules are

    U₁=Γ/(π),       U₂=Γ/(π²),       U₃=Γ.

The corresponding list over Λ is V_i=Λ/(t^i), i=1,2,3. These lists
and direct-sum completeness follow from the elementary divisor theorem
over k[z] and L[t], respectively. Projectives are sums of the length-three
modules. For either ring R, with radical generator ρ, a map
R/(ρ^i)→R/(ρ^j) is specified by the image of 1 in
ρ^max(0,j−i)R/(ρ^j). Those factoring through a projective have image
of 1 in ρ^(3−i)R/(ρ^j).

Hence all four stable Hom spaces between the two nonprojective
indecomposables are L. The two endomorphism rings are L, and generators
of the off-diagonal spaces are the socle inclusion and the top quotient.
Both off-diagonal composites vanish stably: one vanishes already as a
module map, and the other is multiplication by ρ on the length-two
module and factors through R. The left and right L-actions agree,
since R is commutative. The embeddings of k into these endomorphism
fields agree under Γ/(π)≅L, z↦a.

Both stable categories are therefore the additive closure of the same
k-linear category: two objects with endomorphism fields L, one
L-dimensional arrow space in each direction, and zero products of the
off-diagonal arrows. In particular, the two objects are distinct stable
indecomposables. This proves the asserted k-linear stable equivalence.

This stable-category calculation is classical for length-three
commutative uniserial rings. See Fuller–Haack–Hullinger (1978), as
audited in the [source intake](2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md#checked-source-and-canonical-intake),
or Gao–Külshammer–Kvamme–Psaroudakis, arXiv:2303.07753v3,
`main.tex` lines 1994–2017. The calculation above also checks the
specified k-linearity directly.

## All possible lifts of the scalar field

Suppose F:mod Λ→mod Γ is additive and k-linear. The central action
of L on every Λ-module X induces an action of L on F(X): apply F
to its scalar endomorphisms. Preservation of compositions, identities,
addition and k-scalars makes this a unital k-algebra homomorphism
L→End_Γ(F(X)). Naturality of scalar multiplication says that every
F(f) commutes with these L-actions. Thus all object images and all
image maps lift to modules and maps over

    C=Γ⊗_k L ≅ L[w]/(w^(3p)),       z=a+w,       π=w^p.

This is an equality of the relevant scalar-extension algebra, not an
assumption that F is exact or given by a tensor functor. Every finite
C-module is a sum of C_l=C/(w^l), 1≤l≤3p.

Write l=qp+r with 0≤r<p. With U₀=0, restriction to Γ gives

    C_l|_Γ ≅ U_(q+1)^r ⊕ U_q^(p−r).                 (1)

When l=3p, the expression means U₃^p, with the first summand omitted.
To verify (1) without choosing a coefficient-field splitting in Γ,
observe that ker(π^j:C_l→C_l) has L-dimension min(jp,l).
Every composition factor of a Γ-module has k-dimension p, so the
Γ-length of this kernel is also min(jp,l). These kernel lengths
determine all three elementary-divisor multiplicities over Γ.
The right side of (1) has exactly those lengths, proving the formula.

Formula (1) classifies every possible C-module whose underlying Γ-module
is a single nonprojective indecomposable modulo projectives:

- If it is stably U₁, the C-module is C₁⊕C_(3p)^b for some b≥0.
- If it is stably U₂, the C-module is C_(3p−1)⊕C_(3p)^d for some d≥0.

Indeed, for 1≤l≤p restriction contributes l copies of U₁. For
p<l<2p it contributes positive numbers of both U₁ and U₂. At l=2p
it contributes p copies of U₂; for 2p<l<3p it contributes 3p−l
copies of U₂ and projectives. Only l=1 and l=3p−1 yield one
nonprojective summand. Only l=3p yields projectives alone.
These multiplicities cannot cancel in a direct sum. The stable
Krull–Schmidt decomposition applies because the displayed stable
endomorphism rings of U₁ and U₂ are fields.

## The map obstruction

Every C-linear map C₁→C_(3p−1) has image in the C-socle
w^(3p−2)C_(3p−1). Since p≥2, we have 3p−2≥2p, so this image
lies in π²C_(3p−1). A Γ-map from U₁ to any Γ-module whose image
lies in π² of the target factors through Γ: this follows from the
projective-factorization calculation above, extended to direct sums.
Consequently every such C-linear map is zero in the Γ-stable category.

The additional C_(3p) summands in the two preceding forms restrict to
projective Γ-modules. Maps to or from them are zero stably as well.
It follows that every C-linear map from a module stably U₁ to one
stably U₂ induces the zero stable Γ-map.

Now assume that F preserves projectives and induces a stable
equivalence. Its images of V₁ and V₂ must be, in some order, stably
U₁ and U₂. Both directions of stable Hom between V₁ and V₂ are
nonzero. But every image map is C-linear, and the direction from the
image stably U₁ to the image stably U₂ is necessarily zero stably.
This contradicts faithfulness of the induced equivalence. Both
possible permutations and all projective summands have been covered.

## Audit and consequences

The proof is analytic. The elementary-divisor formula verifies all
finite C-modules, rather than a bounded set of candidate functor images.
No QPA computation or numerical certificate is used. Exactness of F,
preservation of simple objects, and absence of projective summands in
F(V_i) are not assumed. The essential k-linearity requirement is
explicit. For k=F_p(c), forgetting that requirement even makes the
two rings abstractly isomorphic: send a↦z and t↦π, extending rational
functions over F_p. Its inverse sends z↦a and c↦a^p−t. These maps
do not respect the specified k-actions.

The existing local source catalog and targeted public searches for
inseparable or imperfect-field stable lifting obstructions did not
identify a matching nonlifting theorem. This was a focused screening
check, not an exhaustive citation audit or a claim of publication
priority. No new full-resolution allocation is made.

## Canonical implications

The previously open common-field boundary of P7(c) is refuted at
proved/agent, already for six-dimensional algebras over F₂(c).
Retain the mixed-characteristic result, which excludes arbitrary
additive lifts, beside this common-field k-linear result in Claim 7.
General lifting criteria and the perfect-field boundary remain open.
The existing P7(c) resolution is strengthened without a new allocation
or resolution count. AUS-047 and the renewed campaign goal remain active
and unresolved, with the parallel pool excluded.

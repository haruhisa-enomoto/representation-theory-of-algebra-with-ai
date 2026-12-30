# Discrete modules and the first limit of the extension categories

Date: 2026-12-22T10:03:00+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use either sequence of rings in the [extension theorem](2026-12-22-095406-extensions-of-the-simple-corner-in-the-common-quotient.md),
writing B_n for R_n in Q or L_n in H_u. Write 𝒜 for that
ambient category, 𝒞_n for the image of B_n-Mod there. We can
also take the sequence of the [general filtration theorem](2026-12-22-095251-finite-filtrations-of-a-subcategory-of-shifts-and-powers-of-an-ideal.md)
with 𝒜 the corresponding heart. All inclusions in the sequence
are full, exact, closed under subquotients and preserve sums
and filtered colimits.

Let B̂=lim B_n be the inverse limit with the inverse limit
topology for discrete B_n, and write I_n=ker(B̂→B_n).
The class

    𝒞_ω = {directed unions of subobjects from ⋃_n 𝒞_n}

is exactly the category of discrete left B̂-modules, via a
fully faithful exact functor preserving colimits with image
closed under all subobjects and quotients. Discrete here
means that every element is annihilated by some I_n. We
have I_n=closure(I₁^n). In the case B_n=R_n, I₁ is the
Jacobson radical of B̂.

For any X∈𝒞_ω let X_n be its largest subobject belonging to
𝒞_n. We have X=⋃ X_n. For any finitely generated object
P∈𝒞_d the ordinary comparison

    colim_n Ext¹_𝒜(P,X_n) → Ext¹_𝒜(P,X)                        (1)

is injective and has image exactly the extensions with
middle term in 𝒞_ω. The class 𝒞_ω is extension closed in 𝒜
iff (1) is onto for P the regular module at the **first**
stage, for every X∈𝒞_ω. This criterion avoids any assumption
about commuting Ext¹ from a finitely generated object with
an arbitrary union.

If the sequence does not stabilize, 𝒞_ω is not product
closed in 𝒜. In fact the ambient inverse limit of the
regular modules has a finitely generated subobject outside
𝒞_ω, and the countable power of the direct sum of those
regular modules is outside 𝒞_ω. In this case dimₖ B̂=|k|^ℵ₀.

## The correspondence

The projections from the inverse limit are surjective
by successive lifting, so the finite power formula gives
the assertion about closures. For the Jacobson radical in
the R case, I₁ is contained in it by the geometric series
inverse, which exists since I₁ maps to a nilpotent ideal at
every stage. Equality follows since R is simple.

The largest subobject from a given stage exists by sums
and quotients. On a fixed later stage it is computed by
taking the annihilator of the kernel ideal down to that
stage. Thus the system of X_n for X∈𝒞_ω gives a discrete
module with those ordinary modules as the corresponding
annihilators. Conversely for a discrete module take the
directed union in 𝒜 of the B_n-modules obtained by taking
annihilators. Each term is still the largest subobject
from its stage. Indeed intersect such a subobject with
each term of the union and use the finite-stage assertion,
then take the directed union of the intersections. This
proves that the functors are inverse, including on maps
by functoriality of the annihilators.

Sums of such unions are again such unions, by using finite
partial sums of finite-stage subobjects. The class is
closed under subobjects by intersections and under
quotients by images. It is therefore abelian with the
induced exact structure, and its colimits are ambient.
This proves the assertions on the functor.

## The extension test

A splitting of a pushout from X_n to X factors through a
finite stage by finite generation of P, since this pushout
is the union of the intermediate pushouts. This proves
injectivity in (1). If an extension is obtained by pushout,
the middle term is in 𝒞_ω by the filtration bounds at the
finite stages and closure under sums and quotients.
Conversely if the middle term is in 𝒞_ω, some finite-stage
subobject maps onto P. Using a largest such stage subobject
at an adequate index n, the intersection with X is exactly
X_n. The original extension is the required pushout.

Here finite generation of an object of 𝒞_d is the same
internally and in 𝒜 by subobject closure and preservation
of unions. Suppose now that the test on B₁ holds. For a
quotient in 𝒞₁, pull back an extension by X along maps
from B₁ generating the quotient. The resulting middle
terms are in 𝒞_ω, so their images together with X generate
a middle term in 𝒞_ω. Induction on d gives the assertion
for a quotient in 𝒞_d by taking successive preimages of
its filtration. For any quotient in 𝒞_ω take the union of
the preimages of its stages. Necessity follows from (1).

## A finitely generated subobject in the inverse limit

The regular modules are understood via the indicated
embeddings in 𝒜. There are compatible epimorphisms to
them all from one finitely generated object. In the
filtration theorem use (A/τ_t A)[1]. For R_n use
q((A/τ_u A)[1]), composing the corresponding epimorphisms
to L_n[1] with right multiplication onto L_n p_n and
applying q. The corner formula gives the regular R_n.
The source is finitely presented by the small quotient
description.

The image into the inverse limit is therefore finitely
generated and surjects onto every regular module. If the
sequence does not stabilize, those modules have unbounded
minimum filtration lengths, so the image belongs to no
finite stage. As a finitely generated object it cannot
belong to 𝒞_ω either. Since the inverse limit embeds into
the product, the product lies outside. The power in the
statement contains this product as a summand.

Finally split the successive surjections as vector spaces.
In the nonstabilizing case the limit contains k^ℕ and
embeds into a countable product of at most countably
dimensional spaces. Both bounds give dimension |k|^ℵ₀.
For the lower bound use cardinality if this cardinal
exceeds |k|, and otherwise the independent sequences
(1,a,a²,…) for a∈k by the Vandermonde determinant.

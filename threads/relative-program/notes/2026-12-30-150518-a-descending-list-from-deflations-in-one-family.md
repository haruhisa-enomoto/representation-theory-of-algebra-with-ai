# A descending list from deflations in one family

Date: 2026-12-30T15:05:18+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The construction

Let C be essentially small, idempotent complete and extriangulated,
Hom-finite over a commutative Artinian ring with bilinear extensions.
Use full replete additive subcategories closed under summands.
Take T closed under deflation targets, with n indecomposable
types, n finite. Let B be its biclosed hull. Assume B has enough
projectives. As usual, write Q and Sub for closure under deflation
targets and inflation sources.

Start with **all conflations**

    x → t₀ ─f→ t₁,             t₀,t₁ in T.                         (1)

Call their collection Δ₀. At round j use the following rule.

* Let Xⱼ consist of the possible first terms in Δⱼ.
* Mark every t in T for which every member of Δⱼ with first
  term t splits. Let Nⱼ₊₁ be this family of marked objects.
* Retain in Δⱼ₊₁ precisely the members of Δⱼ for which all
  maps from marked objects to t₁ lift along f.

Set N₀=0. Marks are permanent. Thus Δⱼ consists of the members
of (1) lifting maps from Nⱼ. All tests so far are on the original
conflations. The marked objects can be found using just
conflations with all three terms in T.

**Theorem.** These are descending deflation-closed families of C,

    B = X₀ ⊇ X₁ ⊇ ⋯ ⊇ Xₙ = T.

The following two uses of them require no choice of quotients.

1. They give the partial order of [the common
   parameters](2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md#5-a-universal-property-and-the-canonical-ideal)
   by inclusion at the first differing Xⱼ. The dual lists on
   the inflation side give the same order. More precisely,
   agreement with T through Xⱼ is the interval condition

       Q Nⱼ₊₁ ⊆ T′ ⊆ Xⱼ.                                        (2)

   Here T′ ranges over finite deflation-closed families with the
   same standing hypotheses. The lower endpoint is finite and
   the upper endpoint can be infinite.
2. They give an individual membership test for the inflation
   partner of T, described next. In particular, one can go
   forward without finding a canonical ideal first.

## 2. One test object

Let y be indecomposable. Reject y if y is outside B. Otherwise
put z=y and start at j=0. Throughout, z belongs to Xⱼ.

* If Xⱼ=T, accept.
* Look for a nonsplit conflation **in C**, with all terms in Xⱼ,

      w → e → z,

  in which the second map is minimal right almost split in the
  full additive subcategory Xⱼ. Thus every non-retraction in Xⱼ
  to z factors through it, and its endomorphisms over z are
  invertible.
* If there is no such conflation, accept. If there is one and
  w is outside Xⱼ₊₁, reject. Otherwise replace z by w and
  continue at j+1.

Any such w is indecomposable and unique up to isomorphism. An
object is accepted exactly when it belongs to the partner.
In particular the search in the second step uses the ordinary
additive category Xⱼ and ordinary conflations, without a test on
a new extension group. At most n steps through almost split
conflations can be needed. There is no assertion of a finite
enumeration of an infinite hull.

## 3. What the marks record

Here is the proof, using relative deletion. Use the construction
on the quotient side of
[the forward theorem](2026-12-30-150058-from-hom-to-dual-extensions-inside-the-original-category.md#4-the-complete-procedure)
with initial bounds T and the unrestricted B on the other side.
These are the bounds of the basic sum of T. Since the other
bound remains unrestricted in the common category, the procedure
never discards an object from T. Continue the construction
formally even if both bounds fill their current categories.

More explicitly, in the successive hulls Wⱼ write Tⱼ for the
successive images of T. Thus W₀=B, T₀=T. Take the costable
projection Lⱼ of Wⱼ with its relative structure, and let

    Tⱼ₊₁ = Lⱼ(Tⱼ),           Wⱼ₊₁ = H(Tⱼ₊₁)

in that reduction. Write Rⱼ for stable projection followed by
AR translation to the same reduction. These operations are
defined at every step by [the hull
theorem](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)
and [restriction of the
defects](2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md).
When the two boundaries are zero, keep the stationary list.

There is a full dense projection Fⱼ:Xⱼ→Wⱼ with kernel [Nⱼ],
the ideal through Nⱼ. Equip Xⱼ with the original conflations
having all terms in Xⱼ and lifting maps from Nⱼ along their
deflations. For this structure

    Fⱼ identifies extensions with those in Wⱼ,
    Nⱼ consists of projective-injectives,
    Nⱼ₊₁ is the entire injective subcategory,
    Xⱼ₊₁ = (Lⱼ Fⱼ)⁻¹ Wⱼ₊₁,     Fⱼ₊₁ = Lⱼ Fⱼ on Xⱼ₊₁.             (3)

In the second assertion every member of Nⱼ is projective-injective,
and there can be additional projective-injectives.

Indeed X₀=Sub T=B and F₀ is the identity. Suppose the projection
and the structure at step j are established. Every member of Xⱼ
inflates into T for this structure by (1). Thus its injectives
are in T and exactly those marked in the rule. For the latter
assertion, if t in T admits a nonsplit inflation t→x, compose
with an inflation x→t₀ into T. It stays nonsplit, and the third
term belongs to T by deflation closure. Conversely a nonsplit
member of Δⱼ beginning in t disproves injectivity.

Adding the tests from Nⱼ₊₁ now imposes precisely the relative
structure for deletion of the injectives of Wⱼ. Its projection
is Lⱼ Fⱼ with kernel [Nⱼ₊₁]. Taking inflation sources into T
is taking the complete preimage of Sub Tⱼ₊₁=Wⱼ₊₁ by the
lifting argument of the forward theorem. This gives exactly
Xⱼ₊₁. Indeed every member of Δⱼ₊₁ is already in Δⱼ, so its
first term lies in Xⱼ. Restricting to the preimage gives the
claimed retained conflations for the next stage. This proves
(3) by induction.

Equivalently Xⱼ is obtained by taking full inverse images of Wⱼ
back through the preceding L projections. All these preserve
deflations, and each intervening hull is biclosed. Hence Xⱼ is
deflation-closed even for the original C. The inverse image of
Tⱼ is T. At each stage with nonzero boundaries at least one
new indecomposable is marked. At zero boundaries every object
of Wⱼ is forced from zero, so Wⱼ=Tⱼ. This proves Xₙ=T.

## 4. The intervals

At step zero a deflation-closed T′ has hull B precisely when

    N₁ ⊆ T′ ⊆ B.

One direction follows by splitting an inflation from any injective
into T′. The converse uses enough injectives. In this interval
projection by L₀ preserves and reflects inclusion. Nⱼ₊₁ projects
to the j-th marked family for T₁ when j≥1, by (3), or by
applying the same induction after the first step. The image of
Xⱼ is the (j−1)-st list for T₁. Thus the same assertion at
the next step proves (2) by induction, since inclusion of Nⱼ₊₁
in a deflation-closed family means inclusion of Q Nⱼ₊₁.

At the first differing hull the earlier inverse images in (3)
are taken along the very same projections. They preserve and
reflect inclusion by density, proving the assertion about the
partial order. Taking the opposite calculation with R in place
of L gives the identical comparison. In particular this order
can be tested by the two lists of subcategories of C without
identifying objects in any quotient.

## 5. Why the object test works

At the start of step j the current z is outside Nⱼ. This holds
initially since N₀=0. Track its indecomposable image Fⱼz in Wⱼ.
If Xⱼ=T then Wⱼ=Tⱼ and the partner is all of Wⱼ.

We claim that the conflation requested in §2 exists precisely
when Fⱼz is nonprojective, and in this case

    Lⱼ Fⱼ w ≅ Rⱼ Fⱼ z.                                            (4)

First, any such conflation automatically lifts maps from Nⱼ.
Indeed no map from Nⱼ to z is a retraction. Thus it belongs
to the retained structure, and the corresponding nonsplit
extension shows that Fⱼz is nonprojective.

Conversely take the almost split extension ending in Fⱼz,
which exists by AR–Serre duality. For clarity, the duality
pairs extensions by the translate with stable endomorphisms
of Fⱼz. A nonzero functional annihilating the radical gives
an extension killed by pullback along each non-retraction, since
every composite to an endomorphism through such a map lies in
the radical. Its first term is the noninjective indecomposable
representing the translate. Lift the extension to the retained
structure with indecomposable first term w outside Nⱼ and last
term z. This gives (4), and w is even outside Nⱼ₊₁.

Any non-retraction to z remains one under Fⱼ. A putative right
inverse lifts to one modulo [Nⱼ], hence to an actual one since
`[Nⱼ](z,z)` is in the radical. Therefore all non-retractions
factor through the lifted deflation. It is right minimal. Otherwise
one can split off a nonzero summand of the middle term on which
the deflation vanishes, by the finite-length endomorphism ring.
The remaining map is a deflation by cancellation. By direct sums
and uniqueness of first terms, the removed summand splits off
w, forcing the remaining deflation to split. This is impossible.
Finally minimal right almost split maps are isomorphic over their
target by mutual factorization, and the first term of a fixed
deflation is unique up to isomorphism by the morphism axiom.
This proves the claim and the independence of choices.

The partner in Wⱼ contains all projectives. For the nonprojectives
membership is exactly membership of Rⱼ Fⱼ z in the next partner,
which is contained in Wⱼ₊₁. Equations (3) and (4) give precisely
the rejection test and the next object. In particular the new
object is still outside the previously marked family at the next
step. This completes the induction.

## 6. A calculation of all marks in the finite family

There is a short way of carrying out the splitting tests. Use
the [relative translation on
T](2026-12-29-113619-relative-ar-translation-on-a-finite-subcategory-and-its-kernel.md).
For t in T let σt be the representative without injective
summands determined by

    (T/[N₁])(−,σt) ≅ D𝔼_B(t,−)|T.

Then

    Nⱼ₊₁ = add(N₁, σNⱼ).                                         (5)

Indeed for (1) with x in T the lifting condition from Nⱼ is
equivalent to injectivity of 𝔼_B(Nⱼ,x)→𝔼_B(Nⱼ,t₀). By the
displayed representation this is equivalent to extension of
all maps from x to σNⱼ along x→t₀, at first modulo [N₁].
The error factors through an injective and also extends.
Consequently all objects on the right of (5) are marked. For
x in T outside that additive subcategory, take a left
approximation into it, appending an inflation into an injective.
It is a nonsplit inflation with third term in T. The same test
puts its conflation in Δⱼ, so x is unmarked. This proves (5)
and gives the cumulative version of the [finite-type translation
lists](2026-12-16-201439-following-inverse-translation-inside-one-closed-family.md)
without a restriction on the number of indecomposables of B.

For any x in B take one inflation x→t₀ into T which is a left
T-approximation. Such an inflation exists by finite type of T
and Sub T=B. Then

    x ∈ Xⱼ    ⇔    𝔼_B(Nⱼ,x) → 𝔼_B(Nⱼ,t₀) is injective.           (6)

If some inflation in (1) gives injectivity, this one does too
by factorization. The other implication is the Hom–extension
sequence. Equivalently Xⱼ consists of the x for which the only
extensions from Nⱼ by x killed by all pushforwards to T are
zero. This tests each x without enumerating the first terms
of all deflations.

## 7. The smallest example with a choice after deletion

In representations of 1→2→3 let T=add{1,12,13,2}, writing
ij for the interval [i,j]. The first marks are 1,12,13.
A deflation between terms of T lifting from these three splits,
since after their cancellation only maps onto 2 are needed,
and among T only sums with a summand 2 can map nontrivially
to 2. Hence X₁=T.

The projectives 3,23,13 are immediately accepted. The three
other objects have the following nonsplit conflations.

    w        middle      z          w in X₁
    2          12        1             yes
    23       13 ⊕ 2      12            no
    3          23        2             no

These are the almost split conflations, directly by the interval
formula. A nonzero map [i,j]→[r,s] exists just when
r≤i≤s≤j, and the space is then one-dimensional. Thus the
partner is add{3,23,13,1}. The maps in the table are computed
only once since the new first-term list has reached T.

## Canonical implications

Each finite input determines its entire descending list in C
using just the lifting and splitting tests on its own deflations.
Its successive prefixes give the intervals (2). The partner can
be tested one indecomposable at a time by ordinary almost split
maps in these full subcategories. All statements dualize.

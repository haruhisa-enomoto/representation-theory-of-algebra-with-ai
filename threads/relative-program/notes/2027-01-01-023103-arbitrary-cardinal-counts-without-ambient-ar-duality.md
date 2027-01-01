# Arbitrary cardinal counts without ambient AR duality

Date: 2027-01-01T02:31:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let C be essentially small, idempotent complete and
extriangulated, Hom-finite over a commutative Artinian ring, with
bilinear extensions and enough projectives and injectives. For
every finite n the cardinalities aₙ,bₙ of the deflation-closed and
inflation-closed families of size n agree. Families are full replete
additive, size counts indecomposable types, and the closures Q,S
include the objects forced by zero. No hypothesis on either
cardinality or on the existence of AR translates is needed.

This strengthens the [arbitrary cardinal proof](2026-12-29-065827-finite-size-equidistribution-under-ar-serre-duality-in-arbitrary-cardinality.md).
The new part is short. We retain that proof's algebraic results on
missing and covered rays. In particular the proof here does not
give an elementary substitute for selecting a ray.

## 1. Two tests in a single module

For any finite list T choose a projective p deflating onto a
generator. On T the contravariant module D C(p,−) tests deflations
by injectivity. Indeed surjectivity on Hom from p lifts a projective
deflation onto the target through the proposed map, so cancel.

For a second finite list B with generator b, test the relative
deflations, those in rows whose first arrow is a left B-approximation.
Use on T the finite contravariant module

    W = D C(p,−) ⊕ 𝔼(−,b).

Indeed for x → y ─d→ z the Hom–extension sequence reads

    C(y,b) → C(x,b) → 𝔼(z,b) ─𝔼(d,b)→ 𝔼(y,b).

Thus a map d in T is a relative deflation exactly when W(d)
is injective. For any z choose Ωz → P_z → z with P_z projective.
Then C(Ωz,b) surjects onto 𝔼(z,b), proving finite length. The
test also proves composition of relative deflations immediately,
or use the structure 𝔼^B. There is no need to find l with τl=b.

## 2. What this changes in detection

Work over a local base with residue field k. Write H for biclosed
hull, Z=Q(0), Z′=S(0). Their sizes agree by
[partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).
For r=|Z| finite retain these two conclusions.

1. If T₀ and T=T₀+a are finite Q-closed differing by one type,
   then for r<m≤|H(T)| finite, some S-closed U of size m in that
   hull contains a term X of a row

       X → a^s ⊕ b → c,         s>0,    b,c∈T₀.                  (1)

2. If H(T₀) is finite and a is outside it, there is such a size-m
   S-closed family retaining H(T₀) whenever |H(T₀)|≤m≤|H(T)|.
   This second assertion concerns retention alone.

Here is the dependency check for applying the earlier proofs.

* In [enlargement by deleting components](2026-12-29-065827-enlarging-a-finite-hull-by-deleting-components-of-inflations.md)
  replace the test in §§1,4 by §1 above, with T there equal to
  add(B,L₀) at the return step. In §3 the finite-length condition
  for the maximal extension follows from the projective row above.
  The component operations and comparison of extensions in §§2–3
  use only the row axioms, closure and the approximation condition.
  [Returning through a finite subcategory, §§2–3](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md)
  assumes precisely such a module test. Its example of a test
  using a translate may be replaced verbatim by W. The socle
  conditions follow from splitting on B and absence of a radical
  relative deflation onto L₀, so the [prescribed shifts theorem](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md)
  applies to the new module. In particular §5 of enlargement
  proves assertion 2.
* In [detection, §2](2026-12-29-065827-finite-size-equidistribution-under-ar-serre-duality-in-arbitrary-cardinality.md#2-detecting-the-last-object-added)
  the original test on T/[Z] is just D C(p,−). It vanishes
  precisely on Z by testing 0 → z. The [minimal lift, §1](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category)
  and the [bound on finitely many first terms](2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md)
  require only this test, the zero closures and row operations.
  The [restricted chain](2026-12-29-065827-a-chain-after-restriction-at-a-covered-extreme-ray-over-a-local-base.md)
  is entirely over an Artin algebra. In the [return of a covered ray](2026-12-29-065827-keeping-a-covered-extreme-ray-after-returning-to-the-original-category.md)
  the extra inference for a row x → t → z with z∈Z is that the
  first arrow is also a deflation. Lift a projective deflation
  onto t across it since C(P,z)=0 for all projectives P. This
  works also for nonmonic inflations. The final enlargement is
  covered by the preceding bullet.
* Thus choose an extreme ray with negative a-coordinate as there.
  The socle test at a excludes a in the target of a radical
  representative by substitution and Q-closure of T₀. The negative
  coordinate forces a in the source. On a covered ray retain the
  first term by the preceding return theorem. On a missing ray
  use [splitting and descent](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
  and the diagonal argument. Extra target summands are in Z⊆T₀.
  This proves (1), retaining the covered-ray refinement as well.

## 3. Counting

For n<r both counts vanish and for finite n=r both are one. Take
n>r and put κ=max(ℵ₀,|k|). If aₙ>bₙ then bₙ≥κ. Indeed a finite
Q-closed family with hull lacking enough projectives would give
at least κ choices on the S side at size n by the
[local proof of the missing-end alternative](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md#the-two-cases-for-a-hull),
including its last paragraph on central reduction and descent.
Otherwise the [two-sided bijection](2027-01-01-023103-two-lifts-of-a-mutation-path-in-an-infinite-hull.md)
injects the Q side into the S side.

Put μ=bₙ. Start with both zero closures and the union of all
size-n S families. Close under finite sums, summands and extension
middles, iterating countably. The resulting set M of indecomposable
types has size at most μ, since every extension group has finite
length by §1 and hence cardinality at most κ. No regularity of μ
is needed.

Take a size-n Q family and [adjoin its types one by one](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md#1-filling-an-interval)
from Z keeping Q-closure. At the first a outside M, if the new
hull reaches size n, (1) gives a middle containing a with both
ends in add M. Otherwise go to the first later step crossing n.
It exists since the final family has size n. The preceding hull
is finite, contains a and excludes the new type. Assertion 2
places that entire hull in a size-n S family. Both cases contradict
the choice of a. Thus there are at most μ size-n Q families,
again a contradiction. Apply the proof to the opposite category.

For a general base split the finitely many central idempotents.
Mixed Hom and extension groups vanish by bilinearity, and the
boundary hypotheses descend by projection. Take the finite
convolution of the local cardinal equalities.

This is a comparison of totals. A bijection preserving hulls
in general is ruled out even under AR duality by the
[relative Kronecker example](2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md).

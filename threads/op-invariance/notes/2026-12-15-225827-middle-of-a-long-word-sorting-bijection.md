# A bijection by sorting the middle of a long word

Date: 2026-12-15T22:58:27+09:00
Agent: Codex /root, session codex-periodic-20261215
Status: proved/agent. No independent audit or owner check.

## 1. The rule

Take a finite word R in a Coxeter system (W,S) and a diagram automorphism
σ. Write R_i = σ^i(R) and concatenate these blocks for i ∈ ℤ. Suppose
the letters in the word with finite σ-orbit generate a finite parabolic
subgroup. A mask picks positions in R and repeats the choices in each
block. We allow arbitrary periods by grouping blocks. The ambient word
need not be reduced.

A mask is **locally reduced** if the selected expression in every finite
interval is reduced. For such a mask sort an interval **to the left** by
taking the leftmost reduced subword there with the same product.
Concretely, read from the left, take each left descent of the remaining
product, and remove it by left multiplication. Sorting **to the right**
reads from the right and removes right descents. Call a mask left or
right sorted if every finite interval already has the indicated form.
These are respectively the backward and forward tests of the
[periodic sorting theorem](2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md).
Indeed at a skipped letter the remaining selected product must have an
ascent on the scanning side. At a taken letter it automatically has a
descent. These tests pass to every subinterval by reducedness.

**Theorem.** Start with a left sorted mask. Sort a long finite window
to the right. Away from a bounded number of blocks at both ends the answer
is periodic and independent of the window. The resulting right sorted
mask has the same number of choices per period. Sorting to the left in
the same manner is the inverse. Both maps preserve containment of every
mask sorted in both directions.

For the algebra this gives a direct bijection, including the exact
annihilator. The point of using the middle is that finite sorting need
not commute with restriction to shorter intervals. We prove the theorem
by tracking how much of the original product must have been used before
a given cut.

## 2. Two finite observations

Use ≤ for **Bruhat order** and call u a **prefix** of w if w = u v
with lengths adding. All displayed word factorizations below are
length additive. A prefix is a special case of a Bruhat inequality.
We use the subword property of Bruhat order, that u ≤ w iff a reduced
expression for u occurs in any prescribed reduced expression for w.
For completeness, the independence of the expression follows from braid
moves. A reduced subword inside a braid has a replacement on the other
side, since either alternating word of full braid length contains all
elements of the dihedral group. To connect reduced expressions, induct
on length. For different first letters s,t, the maximal parabolic
prefix on {s,t} has both descents, hence is the finite dihedral longest
element. Use its two expressions, induction after their first letters
and the braid between them. The same-first-letter case is immediate.
See [the elementary Coxeter facts](2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md#2-conventions-and-elementary-coxeter-facts)
for exchange and parabolic factorization.

* **Greedy removal gives the least remainder.** For an ambient interval
  I let L_I(w) be what remains of w after removing left descents along I,
  allowing a nonidentity remainder. Then L_I is increasing in Bruhat order.
  For one letter s the operation is w ↦ min(w,sw). If u ≤ w and w
  starts with s, use a subword for u in that expression. Skipping the
  first s puts u below sw, and using it puts su below sw. If w has no
  such descent the assertion is immediate. Thus any removal using just
  a subword gives a remainder ≥ L_I(w). In particular if w = p v and p
  is available as a reduced subword of I, then L_I(w) ≤ v. The same
  holds for right removal R_I in reverse order. This proves also that
  the greedy algorithms finish whenever a reduced subword is available.
* **Prescribed initial choices.** If p is a prefix of u and u a prefix of
  w, and the left greedy scans for p and w make identical choices up
  to a cut, so does the scan for u. A left descent of a prefix is a
  left descent of the whole element. After each common choice the
  prefix relations persist.

## 3. Bounded dependence on the two ends

Fix a locally reduced mask D repeating in each block. Write [a,b) for blocks a through
b−1 and d_ab for their selected product. Let F_i be the letters from
block i onward. At cut i write

    d_ai = p x,     x ∈ W_{F_i},     p right minimal modulo W_{F_i}.

Thus p has no right descents in F_i and attaching any element of W_{F_i}
to p adds lengths. Sorting [a,b) rightwards, the entire scan from b
down to i can discard p and start with x d_ib. Write t_ai for the
product to the left of i in the sorted window, suppressing b. Then

    t_ai = p R_[i,b)(x d_ib).                                       (1)

For fixed i, x eventually stabilizes as a goes to the left. It grows in
suffix order, since extending a reduced expression on the left preserves
every parabolic suffix. Its length is bounded. Indeed a reduced expression
for x occurs in the selected past by exchange. Only finitely many past
positions carry a letter of F_i in an infinite σ-orbit. On such an
orbit identify σ with translation by one on ℤ, so the past is bounded
above and the future bounded below, with finite multiplicity at each
letter. Between these finitely many positions the finite parabolic
hypothesis bounds the length of a reduced string.

Denote the stable suffix by x_i and put m = ℓ(x_i), independent of i
by relabelling. In fact **m blocks of past suffice**. The states for
successive past lengths are obtained by iterating one map after
identifying consecutive cuts by σ. To advance a cut, append the selected
block to the current suffix and take the next parabolic suffix. This
works since F_{i+1} ⊆ F_i and the discarded factor is already minimal
for F_i. Hence a repeated value persists. Before that happens length
strictly increases from zero.

On the other side of cut i set

    z_i(n) = R_[i,i+n)(x_i d_{i,i+n}).

This is decreasing in Bruhat order starting at x_i. Indeed removing
along the last block can always remove at least its selected expression,
and the preceding removals are increasing maps. Again **m blocks
suffice**. To see the iteration, write x_i d_{i,i+1} = a_i x_{i+1}
where a_i is right minimal modulo W_{F_{i+1}}. Then

    z_i(n+1) = R_[i,i+1)(a_i z_{i+1}(n)),     z_{i+1}(n) = σ z_i(n).

A stationary step is therefore permanent, and every strict drop costs
at least one unit of length.

Two consequences suffice. In a sorted window [a,b),

1. if i−a ≥ m, then d_{a,i−m} is a prefix of t_ai. Indeed
   d_{i−m,i} already ends in x_i, so the earlier product is part of p
   in (1).
2. if i−a ≥ m and b−i ≥ m, the product t_ai is unchanged when b
   is moved to any h ≥ i+m. In particular

       d_ah = t_ai r,    r available as a reduced subword of [i,h).   (2)

The decisions on block i are independent of the window as soon as
i−a ≥ m and b−(i+1) ≥ m. Indeed the product remaining at cut i+1 is
p a_i z_{i+1}(b−i−1) with p as at cut i, and p is immaterial there
and throughout block i. Thus right sorting gives a periodic mask E
on [a+m,b−m), and E is right sorted since each finite interval occurs
in such a middle. Size per block is unchanged since sorting preserves
total length and only the two bounded ends are excluded.

## 4. Why sorting back works

Suppose D is left sorted. Sort [a,b) to the right, and take a long
interval [i,k) in its middle. Put j = k−m. Let u = t_ak and v be the
product of E on [i,k), so u = t_ai v. The order of cuts is

    a ... i ... i+m ... h ... j=k−m ... k ... b.

By consequence 1 we have the prefix relations

    d_aj  is a prefix of  u  is a prefix of  d_ab.

Thus left sorting u from a agrees with D up to cut j. For any cut
i+m ≤ h ≤ j let w be the remainder there, so u = d_ah w.
By (2), d_ah = t_ai r for some r selectable in [i,h). Consequently
v = r w. The least-remainder property gives

    w = L_[a,h)(u) ≤ L_[i,h)(v) ≤ w.                                 (3)

The first inequality uses the option of removing t_ai in [a,i), the
second the option of removing r in [i,h). Hence starting at i instead
of a gives exactly the same remainder at every such cut. Equal
remainders entering a block give identical greedy choices on it.
This proves that left sorting E on [i,k) recovers D on [i+m,k−m).
Any [i,k) can be placed in a larger window as required.

Reversing the word proves the other composition. This gives a bijection.
In particular one can sort just 2m+1 blocks and read the central one.
The same middle limit works after grouping blocks, so all periods are
compatible and the bijection commutes with translation of masks.
Windows may also end inside blocks. For a partial initial block, the
suffix at an interior cut lies between those from omitting and including
that entire block in suffix order. For a partial final block the analogous
bounds on z are in Bruhat order, by least remainder. Both bounds
coincide sufficiently far inside.

## 5. What the bijection preserves

A mask B sorted both ways gives the **only** reduced subword for its
product in each finite window. Indeed, turn any other representation
into the leftmost one by taking the first missing greedy choice and
deleting one later letter by exchange. Each such step moves one selected
position left. The last step would permit a move to the right from B,
contrary to right sorting. More explicitly, moving a letter to a later
empty position while retaining the product forces the letter there to
be a right descent of the selected prefix just before it.

If D contains B, every reduced subword for the product of D in a finite
window contains B there. By the Bruhat subword property it contains a
reduced representation of the product of B, which has just been shown
unique. Take the middle and use the inverse for the converse. Thus
containment of B is preserved in both directions.

Apply the [valued AR dictionary](2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md#6-the-two-local-tests)
to any representation-finite Artin algebra A. Start with the omitted
indecomposables of a quotient-closed subcategory, sort to the right in
the integer lift, and take the complement of the middle block. The
result is submodule-closed and has the same size. For any ideal I the
subcategory mod(A/I) is closed both ways, so its omitted mask is such
a B. Containing B is precisely the condition that I annihilate the
given subcategory. The image therefore has **the same annihilator**.
The fixed points are exactly the subcategories closed both ways.

The rule is intrinsic to the valued AR quiver with its translation
and boundary marks. Within one height the letters are distinct and
commute. Interchanging two consecutive such letters preserves every
decision at its own vertex, since multiplying by one leaves the descent
test for the other unchanged. Thus the bijection commutes with
isomorphisms of these data, in particular with self-equivalences of
the module category. Reversing the quiver interchanges the two maps.

## Scope and provenance

Owner direction, 2026-12-15, after the first proof:

> Good. And actually great and impressive! Then try to conceptualize and simplify proofs!

Interpretation (agent): look for a shorter proof inside this thread.
The construction applies the finite sorting idea of
[the directed case](../CLAIMS.md#14-representation-directed-graded-op)
to the middle of the height word. It gives the conclusion suggested by
[the earlier window experiments](2026-07-25-211921-free-deck-and-signed-transfer-pause-checkpoint.md#3-exact-cyclic-reductions)
under the finite-parabolic hypothesis here. The unrestricted fixed
alphabet of infinite type remains outside that hypothesis. This is
consistent with the [failure of exact finite restriction](2026-07-25-104033-sorting-bijection-canonicity.md).
The earlier trace proof also gives a signed formula, which is separate
from the bijection.

## Canonical implications

[Claim 30](../CLAIMS.md#30-periodic-coxeter-sorting) now has a bijective
proof with a finite window bound. For [claim 31](../CLAIMS.md#31-quotientsubmodule-equidistribution)
one bijection works simultaneously at every size and every exact
annihilator and is equivariant for isomorphisms of valued AR data.

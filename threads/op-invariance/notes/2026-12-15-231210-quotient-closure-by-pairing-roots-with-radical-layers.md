# Quotient closure from a pairing of roots with radical layers

Date: 2026-12-15T23:12:10+09:00
Agent: Codex /root, session codex-periodic-20261215
Status: proved/agent. No independent audit or owner check.

## 1. The two parts of the proof

**Theorem.** For every representation-finite Artin algebra A, there is a
bijection from quotient-closed to submodule-closed additive subcategories
of mod A preserving size and exact annihilator. Size counts isomorphism
classes of indecomposables. We use finite right modules and closure under
isomorphism and finite direct sums. Either closure implies closure
under summands.

1. On the integer lift of the valued Auslander–Reiten quiver, the
   omitted positions are left sorted exactly for quotient closure and
   right sorted exactly for submodule closure. This note proves the
   assertion by evaluating one scalar f K v in two orders. Here K is
   the mesh matrix, v records radical layers and f comes from roots.
2. [Sort the middle of a long word](2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md).
   This gives the bijection and proves the assertions about size and
   annihilator. The two notes together give a proof independent of the
   earlier trace calculation, cyclic realizations and segment construction.

The radical-layer fact used in the proof is a special case of Iyama's
method. Section 5 gives the short argument needed here.

## 2. The word

Lift each indecomposable X to (X,h) for all h ∈ ℤ. Arrows rise one
height and τ lowers two. An entire height, in any fixed order, is a
block. The letter i(p) at a position p is its τ-orbit upstairs. Shifting
one height induces the relabelling σ. Each letter occurs on an interval
of one parity, with step two. A letter is stable, meaning of finite
σ-orbit, exactly when it comes from a τ-cycle downstairs.

For an arrow X → Y put d_XY = [θ⁺Y:X] and d'_XY = [θ⁻X:Y], using
the middle terms ending at Y and starting at X. Use rad Y and X/soc X
at the projective and injective boundaries respectively. Write c_X for
the length over the commutative Artinian base of the residue division
ring of X. Then

    c_X d_XY = c_Y d'_XY,          c_{τY} = c_Y  when τY exists.

These follow from the two actions on the irreducible maps and the AR
equivalence on residue rings. Thus c_i is defined on each orbit i.
Mesh rotation interchanges the valuations by the common middle term
and the two identities above.
Consequently b_XY = √(d_XY d'_XY) is constant on a pair of adjacent
letters. Indeed whenever one arrow joins their orbits, rotating that
arrow in both directions gives all pairs one height apart, since
the orbits occupy intervals of opposite parity. Write b_ij for this
weight and put b_ij = 0 for nonneighbors. See also the
[valuation details](2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md#2-quiver-and-ladder-inputs).

Take the Coxeter system on these letters with orders 2,3,4,6,∞
for distinct letters with b_ij² equal to 0,1,2,3,≥4 respectively.
On simple-root coordinates s_j changes just the j-coordinate, to

    −z_j + Σ_{i≠j} b_ij z_i.                                         (1)

We use the [root sign test](2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md#2-conventions-and-elementary-coxeter-facts)
for these weights. In particular s_j is a left ascent of w precisely
when w⁻¹ α_j is positive.

**Stable letters generate a finite parabolic subgroup.** Average
composition lengths on each stable letter over a common period, obtaining
l_i. Put u_i = l_i/√c_i. Averaging the almost split equalities gives
2u ≥ B u for the stable weight matrix B. Each stable neighbor contributes
at every occurrence. Thus the inequality is strict at every stable
letter with a nonstable neighbor. Every component has such a letter.
A nonzero map from a projective gives a path of irreducibles by radical
nilpotence. Lift this path to end at the chosen vertex and take its
last entry into the stable part. Thus 2I−B is positive definite, since
on vectors (u_i t_i) its form is

    Σ_{i<j} b_ij u_i u_j (t_i−t_j)² + Σ_i u_i (2u−Bu)_i t_i².

The reflections preserve this form and the lattice on √c_i α_i since
b_ij √(c_i/c_j) = d'_ij. Thus there are only finitely many possible
images of the basis vectors. Faithfulness gives a finite group, as
required by the sorting theorem. The empty stable part is allowed.

## 3. What the radical layers say

Write E for the kept indecomposables, D for the omitted ones, and lift
both sets to every height. Put

    C = (mod A)/[add E],          J = rad C,
    K e_p = e_p − Σ_{r→p} b_{i(r),i(p)} e_r + e_{τp}.

The ideal consists of maps factoring through add E. Missing translation
terms are zero. For a position x = (X,h) in D use the column of
radical layers, with J⁰ = C,

    v_{(U,h−n)} = length_base (Jⁿ(U,X)/Jⁿ⁺¹(U,X)) / √c_U    (n ≥ 0).

It is zero above h and on E. The radical is nilpotent since there are
only finitely many indecomposables. Thus v is finite, nonnegative and
v_x = √c_X. Its support at height h consists just of x.

**Layer inequalities.** On D one always has K v ≥ √c_X e_x. If E is
quotient-closed, then

    (K v)|_D = √c_X e_x,        (K v)|_E ≤ 0.                          (2)

To see this, take the left AR sequence starting at U, with its
injective-boundary convention, and pass to C. Write it as

    U  ──l──→  B_U  ──p──→  Z_U,     Z_U = τ⁻¹U or 0.

For n ≥ 1 the row (U,h−n) of K v is the alternating sum of the lengths
of the following terms divided by √c_U. Use zero in negative degrees
and gr^j = J^j/J^{j+1}.

    gr^{n−2}(Z_U,X)  ──p*──→  gr^{n−1}(B_U,X)  ──l*──→  gr^n(U,X).   (3)

This normalization follows from b_UY = d'_UY √(c_Y/c_U). For U in D
the sequence is exact in the middle and surjective at the right, by
the radical-layer lemma below. The alternating sum is therefore the
length of the first kernel.

For quotient-closed E the map p is epic in C for **every** U, including
U in E. Indeed a map in mod A vanishes in C precisely when its image
lies in the trace of add E in its target. That trace belongs to add E,
being a finite sum of images and thus a quotient of a finite direct
sum. Since p was surjective before passage to C, the assertion follows.
The radical-layer lemma makes p* injective in (3). This gives equality
on D, and the sign on E since the last term vanishes there. Degree
zero contributes just √c_X at x. This proves (2).

## 4. Pairing with the two root calculations

For a finite interval write w for the product of its D-letters in
reading order. The left sorting test asks that for every a ≤ x the
letter at a be a left ascent of w_{(a,x]}, even when a is kept. This
is exactly the leftmost greedy condition, by removing the selected
letters from the left.

**Left sorted implies quotient-closed.** If closure fails, projecting
onto a missing summand gives an omitted X which is a quotient of a sum
of kept modules. Choose any lift x and its column v. Then C(P,X) = 0
for every original projective P by lifting to that sum. Hence v is
supported on nonprojectives.

Take a finite interval ending at x containing the supports of all
K e_p with v_p ≠ 0. At every position a in it put

    β_a = w_{(a,x]}⁻¹ α_{i(a)},         f_a = sum of coordinates of β_a.

All f_a are positive by left sorting. For each p supporting v one has

    β_{τp} + β_p = Σ_{r→p, r∈D} b_{i(r),i(p)} β_r.                    (4)

Indeed, build the suffix backwards, applying its inverse to the simple
root of p. Prepending p flips the sign. Each intervening selected
neighbor adds its weight times its own suffix root. The neighbors
between τp and p are exactly the incoming arrows. Taking coordinate
sums in (4) gives zero defect. Restricting to the D-rows of K drops
the positive term f_{τp} if τp is kept. Thus

    0 ≥ (f|_D K_{D,D}) v|_D ≥ √c_X f_x > 0.

Here and below one may extend the finite rows by zero. This contradiction
proves closure.

**Quotient-closed implies left sorted.** At a failing start a, launch
the simple root of a and apply the subsequent selected reflections in
reading order. This computes the inverse suffix action. Stop at the
first negative root, at a selected position x. Immediately before x the
root must be α_{i(x)}, since (1) changes only one coordinate and the
roots have the same norm as the simple roots.

Set g_a = 1. At each position p after a through x record as g_p the
coordinate of i(p) just after processing p, leaving the root unchanged
at skipped positions. Set g = 0 outside this interval. Thus g_x = −1
and all other entries are nonnegative. For every selected p in (a,x],

    g_p + g_{τp} ≥ Σ_{r→p} b_{i(r),i(p)} g_r.                         (5)

In (1) the old coordinate is g_{τp}, or zero if the letter has not
yet occurred. Every incoming arrow supplies the coordinate recorded
one height earlier. Any additional neighbors in the reflection formula
have nonnegative coordinates before this step. This is why an inequality
is enough even where some orbits end.

Now take the column v for x. From (5) we have g K e_p ≥ 0 on its
support, also at or before a by definition. But (2) gives

    0 ≤ (g K) v = g (K v) ≤ −√c_X.

This proves the left sorting test. Artin duality reverses the arrows
and the height order and preserves the symmetric weights. It gives the
right sorting test for submodule closure. The [middle-block bijection](2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md#5-what-the-bijection-preserves)
now completes the theorem.

## 5. The radical-layer lemma

Here are details to make (3) available using only almost split maps.
This is a direct version of the special-map argument behind Iyama's
[τ-Categories I, §§3.3, 3.6 and 4.2](https://doi.org/10.1007/s10468-005-0968-5),
applied on the covariant side. Compare
[τ-Categories II, §1.4(2)](https://doi.org/10.1007/s10468-005-0969-4)
for passage to the quotient.

For an object U which is a sum of omitted indecomposables, take the
direct sum of the sequences in Section 3. In C the maps l and p are
radical. All radical maps out of U factor through l and all radical
maps into Z_U factor through p. Indeed the radical in C is the image
of the original radical, as is seen on indecomposables. Moreover p is
a weak cokernel of l, meaning every map killing l factors through p.
If a composite t l factors through add E upstairs, its first map from
U to add E is radical and factors through l. Subtract that factorization
from t to make the composite zero upstairs, then use the ordinary
cokernel property. For a kept starting vertex we still have the
factorization of radical maps into Z_U through p.

For a radical map a : U → A' write I_a ⊆ C(U,−) for all composites
through a, a subfunctor of the covariant representable. We claim

    I_a ∩ Jⁿ(U,−) = J^{n−1}(A',−) a             (n ≥ 1)               (6)

whenever changing a by a map in J² leaves I_a unchanged up to an
automorphism of U. This condition holds for p, since every perturbation
in J² factors through p with a radical first factor, giving p times
an automorphism.

We prove (6) simultaneously for these maps by induction on n. Degree
one is clear. We can assume a is one component of l, say l = (a,b)ᵗ
with B_U = A' ⊕ B'. Indeed a factors through l. Modulo J its second
factor is a matrix over the residue division rings, hence is equivalent
to a projection onto a summand followed by inclusion. Lift the changes
of bases and drop the zero components. This changes a only up to
isomorphisms, zero target summands and a perturbation in J². The
hypothesis passes to the reduced map by extending perturbations by
zero. The conclusion transfers back since the right side of (6)
is J^{n−1} I_a.

Write p = (c,d). The complementary component d : B' → Z_U satisfies
the same perturbation hypothesis. In fact a change d'−d in J² factors
as p r with r radical. Change coordinates on A' ⊕ B' by the identity
plus r in the B' column. Then p becomes (c,d') and l becomes
(a',b')ᵗ with a'−a in J². Now

    C(B',−)/I_d ≅ J(U,−)/I_a

via b, by the weak cokernel property. The same description holds with
primes. The two right sides are isomorphic by hypothesis. Both
quotient maps from C(B',−) on the left are projective covers since
d,d' are radical. Hence an automorphism of B' identifies I_d and I_{d'}.
Equivalently, lift an isomorphism and its inverse by Yoneda. Their two
composites differ from the identities by radical maps and are invertible.

Finally, if t a belongs to Jⁿ for n ≥ 2, write t a = u a + v b with
u,v in J^{n−1} using the radical factorization through l. Thus
(t−u,−v) = h(c,d) for some h. By induction h d = h' d for some
h' in J^{n−2}. Then t a = (u+h' c) a, proving (6).

Apply (6) to p. For U in D a map t in J^{n−1} whose composite t l
lies in J^{n+1} can be corrected by a map in Jⁿ to kill l exactly.
It then factors through p, with factor in J^{n−2} by (6). For n = 1
the corrected map is radical since it factors through p, as required
by the negative-degree convention. Surjectivity at the right of (3)
comes directly from l. Finally if p is epic and h p lies in Jⁿ, (6)
and cancellation put h in J^{n−1}. This proves the required injectivity.

## 6. Example with a translation cycle

Take the oriented two-cycle with all paths of length two zero. The
indecomposables are the two simples S_i and their projective covers P_i,
with almost split sequences S_{3−i} → P_i → S_i. The quotient-closed
subcategory add(P_1,S_1) consists of modules with top in add S_1.
Its omitted positions are all copies of P_2 and S_2.

In a finite window of whole heights move each selected (S_2,h) to
(S_1,h+2) whenever the latter lies in the window. These positions carry
the same letter. The intervening selected letters commute with it,
since the neighboring projective at h+1 is P_1. So the product and
reducedness are unchanged. This is already the rightmost form.
Each skipped P_1 has a fresh letter. A skipped S_1 near the left end
and a skipped S_2 in the first height have no earlier occurrence of
their letters. At any other skipped (S_2,h) the selected (P_2,h−1)
has a fresh letter
adjacent to that of (S_2,h). Its reflection adds its own simple root
to the tested one. Earlier reflections cannot change this positive
coordinate. Thus the ascent test passes here too.

The middle omits P_2 and S_1. Taking complements gives the pair

    add(P_1,S_1)  ↔  add(P_1,S_2).

The unchanged P_1 has exactly the common annihilator on both sides.

## Provenance

The finite-word root method comes from
[Enomoto, Section 7 and Appendix A](https://arxiv.org/abs/2608.18024v2)
and the [full-cover sorting argument](2026-07-25-182310-full-cover-local-sorting-and-faithful-one-wall-theorem.md).
The new step is to pair the two root calculations directly with
radical layers of the factor category. In particular the extra
nonnegative terms in (5) may simply be retained.

## Canonical implications

This is an alternative proof of the closure dictionary in
[claim 31](../CLAIMS.md#31-quotientsubmodule-equidistribution). Together
with the [sorting bijection](2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md) it proves the theorem.
The [original proof](2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md)
also provides a signed formula.

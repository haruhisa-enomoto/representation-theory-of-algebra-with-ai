# Equidistribution in finite extriangulated categories

Date: 2026-12-15T23:40:06+09:00
Agent: Codex /root, session exact-20261215
Status: proved/agent. No independent audit or owner check.

## Theorem

Let E be an idempotent-complete extriangulated category with finitely
many indecomposables up to isomorphism. Suppose its underlying additive
category is R-linear and Hom-finite over a commutative Artinian ring R.
For full replete additive subcategories there is a size-preserving bijection

    {closed under targets of deflations from their objects}
        ↔ {closed under sources of inflations into their objects}.

Size counts indecomposable isomorphism classes. The bijection fixes all
subcategories closed both ways and preserves containment in each of them.
The valued Auslander–Reiten quiver with its partial translation determines
both closure systems. We need no separate finiteness assumption on the
extension bifunctor and no ambient triangulated category.

We use the [exact-category proof](2026-12-15-233015-equidistribution-in-finite-exact-categories.md),
referred to by section number below. There are two issues. An extriangle
need only give a weak kernel and a weak cokernel, and a nonzero object
may receive a deflation from zero. In particular the projectives may
all be zero. A strictly subadditive function replaces the positive
additive function in §3.

## 1. The AR data

Let G be the direct sum of representatives of the indecomposables.
As in §2 we have a Krull–Schmidt category with nilpotent radical.
There are sink and source morphisms at every indecomposable. Indeed,
choose bases of the irreducible maps over the appropriate residue
division rings and lift them. Nilpotence gives factorization of
radical maps, and linear independence modulo the radical squared
gives minimality.

By [Iyama–Nakaoka–Palu, Lemma 3.2, Theorem 2.9 and Proposition 3.15](https://arxiv.org/abs/1805.03776v3),
there are almost split extriangles

    A ──l──→ B ──p──→ Y ⇢ δ,          A = τY,

pairing the nonprojective and noninjective indecomposables. Here δ
denotes the extension. The first map is a source and the second a sink.
The middle multiplicities give d_XY = d′_{A,X} for every X, with d
and d′ as in §2. These statements precede or do not require the
field and Ext-finiteness hypotheses of the AR–Serre duality theorem.
See the versioned source,
lines 767–787, 811–822, 1073–1097 and 1311–1389.

Write c_X for the R-length of the residue division ring at X.
The equality c_X d_XY = c_Y d′_XY follows as before. For a mesh with
B ≠ 0 we have c_A = c_Y even if R-linearity is assumed only on Hom.
Indeed the isomorphism of residue rings in Proposition 2.6(3) of the
same source matches c at Y with a at A when aδ = δc. For r in R
complete the square on B → Y with vertical maps r 1_B and r 1_Y to
a morphism of extriangles by (ET3)ᵒᵖ. Its first map a satisfies
l(a − r 1_A) = 0. Since l is left minimal and B ≠ 0, l ≠ 0. Hence
a − r 1_A is a nonunit in a local ring. Thus the isomorphism respects
R. This proves the required length equality. Every arrow rotation
uses a nonzero middle, so it interchanges both valuations.

For clarity, a mesh with B = 0 has no arrows into Y or out of A.
It still supplies the translation pair. We will never need to compare
the two residue lengths across such a pair.

## 2. Cancellation and projectives

Recall that for an extriangle the first map is a weak kernel of the
second and the second is a weak cokernel of the first. We use the
Hom exact sequences, closure of deflations under composition and
the rule that adjoining any component to a deflation gives a deflation.
See [Nakaoka–Palu](https://arxiv.org/abs/1605.05607v4),
versioned source,
lines 533, 730–746 and 1683–1686.

Here is the cancellation argument for this setting. If g f is a
deflation, so is (g,g f), hence also (g,0) by change of coordinates.
Complete the latter to an extriangle

    K ──u──→ B ⊕ W ──(g,0)──→ Y ⇢ ε.

The inclusion of W lifts along u by weak kernel exactness, so
pr_W u is split epic. Idempotent completeness gives K = K′ ⊕ W
in coordinates in which u = u′ ⊕ 1_W. The W component of ε is
zero since (pr_W u) ε = 0. Realize its K′ component and add the
split extriangle W → W → 0. By additivity this realizes ε, so there
is an isomorphism on the middles commuting with both maps and fixing
the indicated W summand. Passing to the complements of W gives an
isomorphism identifying g with the deflation in the realization of the
K′ component. This proves cancellation. The dual holds as well.

Thus the iteration in §2 gives enough projectives. Replace each
nonprojective summand by the middle term of its almost split extriangle
and compose deflations. At the radical nilpotence index all surviving
nonprojective summands map by zero, so cancel them. If P is the sum
of representatives of the indecomposable projectives, T a kept set,
D its complement and C = E/[add T], the lifting and cancellation
argument now gives precisely

    add T deflation-closed  ⇔  C(P,X) ≠ 0 for every X in D.

This also works for P = 0, when only the whole category passes.

## 3. The finite parabolic condition

Form the word of §3 using all the translation pairs. Arrows rise
one height, translation lowers two and letters are translation
orbits upstairs. The weights b_ij = √(d_XY d′_XY) are well defined
by rotation. The letters with finite orbit under height shift come
from translation cycles. We need their Coxeter group to be finite.

Put L(X) = length_R E(G,X). This is positive on nonzero objects.
For each almost split extriangle as in §1 of this note,

    L(A) + L(Y) − L(B) ≥ c_Y > 0.

Indeed E(G,A) → E(G,B) → E(G,Y) is exact at the middle. The image
at the right is the radical, of colength c_Y since G contains Y
exactly once. Injectivity at the left is unnecessary.

On the cycle letters omit isolated vertices for the moment. Each
remaining letter has a cycle neighbor and therefore a nonzero middle
at every occurrence. Its residue length is constant by §1 of this
note. Average L over the occurrences of each such i in a common
period and divide by √c_i to obtain u_i. Dropping all terms from
noncycle neighbors and using b_ij = d_XY √(c_X/c_Y) gives

    2u_i > Σ_j b_ij u_j.

As in §3 of the exact proof, the symmetric form 2I − (b_ij) is
positive definite and the reflections preserve the lattice on
√c_i α_i. The group is finite. Isolated cycle letters contribute
only factors of order two. This also treats components with no
projectives at all.

## 4. The closure criterion and reversal

We explain exactly where to use these replacements in §§4–7.

* If T is deflation-closed, an almost split extriangle A → 0 → Y
  forces Y into T. The graded evaluation argument in §4 uses only
  the zero composite, radical factorization and the projective
  test of §2 above. In particular the surjectivity of H(p) follows
  by factoring the last radical factor, without p being epic.
  The row recurrence (3) therefore holds. Normalization in (4)
  compares c_Y with c_{τY} only for a selected Y, whose mesh, if
  present, has nonzero middle. This proves nonnegativity of the
  inverse and hence left sorting.
* Conversely a left-sorted omitted set cannot select such a Y with
  zero middle. From the preceding occurrence τy of its letter to
  the occurrence y of Y, no intervening letter is adjacent to it,
  by the arrow rotation rule of §3. Selecting y would turn the
  initial simple root at τy negative, even if τy itself were skipped.
* If left sorting holds but closure fails at X, every radical layer
  of C(−,X) is supported on omitted nonprojectives by C(P,X) = 0.
  In §5 the only kernel property used upstairs is that t with p t = 0
  factors through l. This is exactly the weak kernel property of
  the extriangle. The same subtraction of a factorization through
  add T gives the weak kernel property in C. The presentation argument
  and inequality (5) follow unchanged. Every translation term used to
  normalize the column in §6 starts at an omitted vertex, so again
  the residue lengths agree. The pairing in §6 contradicts left sorting.

Thus deflation closure is equivalent to left sorting. Passing to the
opposite gives inflation closure exactly for right sorting. The
[periodic sorting bijection](../../op-invariance/notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md)
now applies as in §7 and proves the theorem.

## 5. What can happen at size zero

For a field k, take add(k ⊕ k[1]) in the bounded derived category of
finite-dimensional k-vector spaces. It is extension-closed. Indeed,
the only possibly nonzero block of a connecting map is between sums
of k[1], so row and column reduction give sums of split triangles
and copies of k → 0 → k[1] → k[1]. The latter forces k[1] on the
deflation side and k on the inflation side. The same description
shows that each forced singleton suffices. Both polynomials are
q + q². In a triangulated category every object occurs on both
sides of zero, so both polynomials reduce to q^|ind E|.

## Canonical implications

[Claim 38](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
now covers finite extriangulated categories. The proof uses the
exact-category calculations and [op-invariance:30](../../op-invariance/CLAIMS.md#30-periodic-coxeter-sorting).

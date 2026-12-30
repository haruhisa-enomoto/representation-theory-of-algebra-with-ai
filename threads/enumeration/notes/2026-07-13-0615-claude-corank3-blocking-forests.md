Date: 2026-07-13 06:15 JST
Agent: claude
Type: computation

# Corank-3 of R_I: type decomposition, inheritance law, and the blocking-forest taxonomy

Continues the extreme-coefficient program (T-I1, blocking principle,
T-I2/T-I2″, (⋆) — notes 0320-0545). All data exact (thin engine);
D = deleted triple, C = add(ind∖D).

## 1. Type decomposition (data + proved pieces)

[q^{N−3}]R_I = T3 + T2 + T1 by |D ∩ (P∪I)| ∈ {3, 2, 1} (0 impossible
by the blocking principle). Across A4/A5 linear+alternating and
lin(5,2)/(5,3):

- T3 = C(|P∪I|, 3) EXACTLY in every case (proved: each member fails
  automatically, as in T-I2).
- T2 (two PI-members + X outside): ENTIRELY INHERITED in all six
  algebras — every counted triple contains a corank-2 special pair
  {Z_i, X}; zero new joint configurations. Proved pieces:
  inheritance ⟸ is trace-monotonicity; when some projective
  Z_i | E_X, (⋆) makes the pair {Z_i, X} itself special, so the
  both-in-middle and single-responsible cases ARE inherited. The only
  unexcluded new shape would be a depth-2 chain through an
  injective-nonprojective PI-middle (Z₂ ∈ P covering Z₁ ∈ I∖P
  covering X) — absent 6/6; LEMMA CANDIDATE: no such chains, giving
  T2 = Σ_{X ∉ P∪I} [ C(|P∪I|, 2) − C(|P∪I| − d(X), 2) ],
  d(X) := #corank-2 partners of X (AR-local by T-I2″).
- T1 (one PI-member Z + two outside): the genuinely new stratum,
  small (2, 2, 4, 9 / 2, 5), and completely classified by the data
  into three BLOCKING-FOREST shapes rooted at Z:
    (star)  both X's are corank-2-type neighbours of Z on Z's side
            (Z projective: Z → X₁, Z → X₂; dually injective);
    (chain) Z → X₂ → X₁ (depth 2): X₂ is Z's corank-2 partner and
            X₁'s AR-cover is X₂ ITSELF — deleted and blocked — the
            two-variable trace fixpoint stays proper;
    (mixed) Z projective-injective roots one X on the Gen side and
            the other on the Cogen side (the Nakayama pattern:
            lin(5,2): Z = M[2,3], Z → M[2,2] and M[3,3] → Z).
  Every T1 triple in all six algebras is one of these three shapes
  (17 triples classified; extraction printed in the session record).

## 2. Assembled target

> **T-I3c (corank-3 target).** [q^{N−3}]R_I = C(|P∪I|,3)
>   + Σ_{X ∉ P∪I} [C(|P∪I|,2) − C(|P∪I|−d(X),2)]
>   + #{stars} + #{chains} + #{mixed roots},
> with each T1 class defined by AR-adjacency plus an explicit trace
> condition (star: two independent (⋆)-instances at one root; chain:
> the depth-2 fixpoint condition; mixed: two independent instances on
> dual sides of a projective-injective).

Remaining for proved status: (i) the PI-middle chain-exclusion lemma
(T2); (ii) the depth-2 fixpoint analysis for chains (the
(⋆)-machinery applies — step (2) of the (⋆) proof generalizes to the
two-variable system; expected to characterize chains exactly);
(iii) star/mixed sufficiency (immediate from (⋆) and its dual — both
X's blocked independently; PROVED already). So the star and mixed
strata are theorems now; chains and the T2 lemma are the open pieces.

## 3. Where the "universal 200" stands

D5's corank-3 = 200 = C(10,3) + T2 + T1 = 120 + 80: the 80 decomposes
by the above into d(X)-degree sums and forest counts of the D5 AR
quiver; computing d(X) and the forest census for D5 needs the generic
engine's irr-machinery (rank-based rad² over 2-dim homs) — staged.
The orientation-universality of 200 should follow from the
orientation-stability of the relevant AR-boundary data, as it did at
corank 2.

## Proposed ledger changes

1. New row (corank-3 structure): type decomposition with T3 proved,
   T2 inheritance (proved except PI-middle chains, 6/6), T1
   classified into star/chain/mixed with star+mixed sufficiency
   PROVED via (⋆); target formula recorded; evidence this note.
2. Frontier: the two open lemmas (i)/(ii); D5 forest census via
   generic irr; then the universal-200 explanation.

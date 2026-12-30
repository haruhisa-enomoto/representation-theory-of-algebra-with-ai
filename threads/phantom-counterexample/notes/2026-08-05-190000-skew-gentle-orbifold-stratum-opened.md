# The skew-gentle orbifold stratum: opened, first closures

Date: 2026-08-05T19:00:00+09:00
Agent: claude

Status: stratum opened per P53's final implication.  Two hosts
built, width-3 sweep closed (zero hits), five-term band unfoldings
closed (all decompose), general-length chain engine built and
validated.  The orbifold escape from the gentle exclusion is
confirmed at the level of gradability and class, but the naive
band unfolding fails to glue; the true circle object requires the
Burban--Drozd triple construction (next).

## 1. Why skew-gentle: the orbifold escape

Fetched arXiv:2212.10369 (two geometric models for graded
skew-gentle algebras; now in references/).  Key facts extracted:

- Skew-gentle = gentle + special loops `eps_i^2 = eps_i`
  (Definition sg1); model = punctured marked surface; the winding
  number of any puncture is one (their eq (grad=1)).
- Hence a circle around TWO punctures has winding 2 - 1 - 1 = 0:
  GRADABLE.  The separating-curve obstruction (P51 S5) fails on
  orbifolds exactly as predicted by P53.
- For non-positive (in particular ordinary) skew-gentle algebras,
  graded admissible curves with local systems biject with
  indecomposable objects of per (their eq (care)); the
  zero-object pathology (their Fig non-grable example) occurs only
  in positively-graded cases.
- Class cancellation mechanism: in the cyclic word
  `eps_1 W eps_4 W^{-1}` around two punctures, each vertex of `W`
  appears twice at odd separation (opposite Euler signs) and each
  special vertex appears at adjacent degrees: the K_0 class
  cancels IDENTICALLY.  This is the first construction scheme in
  the campaign whose class vanishes for structural reasons.

## 2. Hosts and closed strata

Host 1: `Q: 1->2->3->4, Sp={1,4}, I={ab}`; split form
`1+,1- ->a 2 ->b 3 ->g 4+,4-` with `a+-b = 0` (string, not
gentle, not hereditary; the two degenerate neighbours collapse:
no relation gives hereditary D~4, relation adjacent to both
specials gives rad^2 = 0 and the star-splitting argument).
Width-3 sweep `B -> A+B -> A` over 12 curated shapes, alpha/delta
nilpotent {0,1}-grids, (beta,gamma) nullspace weight <= 2 with
coefficients {1,-1,2}: **38,371 cases, zero minimal-object hits,
floor (2,1,1)** (manifest
[`skewgentle-split-search.json`](../../../results/phantom-counterexample/skewgentle-split-search.json)).

Host 2: `I={ab,bc}` (both relations; needed for the legal word
`W = abc`); split relations `a+-b = 0, b g+- = 0`.  The five-term
band unfoldings of `eps_1 (abc) eps_4 (abc)^{-1}`:

| variant | class | engine HOMS | verdict |
|---|---|---|---|
| X(+,+) same tags | 0 | {-1:1, 0:2, +1:1}, chi 0 | = C + C[-1], C = P4->P3->P2->P1: strands never interact |
| X(+,-) mixed tags | [P1+]-[P1-]-[P4+]+[P4-] | {0:3, +2:1}, chi 4 | chi = Euler form of the class: engine validated |

The general-length chain-map/homotopy engine
([`verify_skewgentle_fiveterm_bands.py`](../../../experiments/phantom-counterexample/verify_skewgentle_fiveterm_bands.py))
computes hom^rho for arbitrary bounded complexes; validated two
ways (chi = 0 on the class-zero variant, chi = 4 = <v,v> on the
mixed variant).

## 3. The epsilon-turn obstruction (hand analysis)

In the split algebra the band's turn map at a puncture is
`diag(lambda, mu)` on `P1+ + P1-`.  Invertible turn: Gaussian
elimination contracts the pair away (no corrections arise -- the
eliminated slots have no other outgoing/incoming components), so
the "band" homotopy-reduces to a circle around ONE puncture
(winding 1, ungradable: zero-ish).  Degenerate turn (mu = 0): the
band breaks and the complex splits into the two strands, giving
exactly the observed C + C[-1].  Conclusion: **the naive word
unfolding cannot glue the class-zero circle**; the indecomposable
object promised by the model's bijection must be constructed via
the Burban--Drozd triple category (their S clannish2), where the
idempotent eps is not split into scalars.

## Canonical implications

- The orbifold stratum is LIVE: gradability and class-vanishing
  both hold for circles around two punctures -- the first
  structural class-zero mechanism of the campaign.  What remains
  is the correct object construction (triple category), not
  existence of the pattern.
- The epsilon-turn analysis is the waterbed effect in geometric
  form: scalar-split turns either contract or disconnect.  The
  skew-gentle deformation (eps^2 = eps, NOT eps^2 = 0) is
  precisely what distinguishes the orbifold from the double cover
  where our exclusion applies.
- Next: read S clannish2 + the local-system appendix of
  2212.10369, build the circle object as a dg module over the
  unsplit algebra, feed it to the general-length engine.  If
  End = k + k[-1]: minimal object found, P46/P47 machinery fires.

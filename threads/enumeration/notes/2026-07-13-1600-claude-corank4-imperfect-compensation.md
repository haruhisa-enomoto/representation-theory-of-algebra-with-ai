Date: 2026-07-13 16:00 JST
Agent: claude
Type: computation

# Corank-4 opens: imperfect compensation

First structural data for the corank-4 program (the round-4
sensitivity onset), extracted at two D5 orientations:

    D5 all-in : 604 = T4:210 + T3:265 + T2:116 + T1:13 + T0:0
    D5 linear : 600 = T4:210 + T3:280 + T2:103 + T1: 7 + T0:0

- T4 = C(|P∪I|, 4) = 210 exactly at both; T0 = 0 — the blocking
  principle's corank-4 instances hold as proved.
- The strata swing by ±15, ±13, ±6 across the two orientations yet
  nearly cancel: the corank-4 coefficient inherits the COMPENSATION
  structure of corank 3, but imperfectly — the residual 4 = 604 − 600
  is the first genuinely orientation-sensitive quantity in the R_I
  corank tower, and it lives in the failure of the depth-3 forest
  census to balance the way the depth-2 census did (where the degree-
  square identity forced #chains = E exactly).
- Program shape: decompose T3 (inherited corank-3 strata via
  degree/partner data — the collapse lemma at the next binomial
  level), T2 (pair-inheritance + depth-2 forests with two roots), T1
  (depth ≤ 3 forests — stars, chains, and the new three-step shapes);
  the sensitivity should localize in the depth-3 chain census, where
  the τ-orbit propagation runs one mesh further and the orientation
  redistributes the third step. All machinery (blocking principle,
  (⋆), depth-2 lemma, kernel-component tracking) applies; only the
  depth-3 analogue of the tail lemma is new.

## Proposed ledger changes

1. New row (corank-4 opening): the decompositions above; imperfect
   compensation identified; program shape recorded — the depth-3
   chain census as the sensitivity carrier.

## Addendum (16:40 JST): T1-quadruple taxonomy; the third-moment mechanism

Full extraction of the T1 quadruples (both D5 orientations):

- all-in (13): seven projective-rooted forests with one direct partner
  (depth >= 2 continuations through the hub module 21110 and the
  tau-orbit 21111/21121), five rooted at the sincere injective with
  two direct partners (star + chain), and ONE TRIPLE STAR (all three
  outside members partnered to I = 11111): C(delta,3) = C(3,3) = 1.
- linear (7): mixed roots, partner counts 1-2, NO triple star
  (max delta = 2 => C(2,3) = 0).

MECHANISM IDENTIFIED: the corank-4 strata involve THIRD MOMENTS of the
partner-degree multisets (triple stars = sum C(delta,3); T3-inherited
terms = sum [C(m,3) - C(m-d,3)] whose expansion carries sum C(d,3)),
and the third moments DIFFER across orientations ({3,1^5}: sum C(d,3)
= 1; {2,1^6}: 0) — the binomial collapse lemma is a second-moment
identity and cannot absorb them. The D_n degree-square identity
protects exactly through corank 3; the corank-4 residual (604 - 600 =
4) is a linear combination of third-moment differences plus depth-3
chain redistributions. The corank-4 theorem's shape is thereby
predicted: a closed formula in (m, E, second moments) PLUS explicitly
orientation-dependent third-moment and depth-3-census terms — the
sensitivity is not noise but tracked combinatorics.

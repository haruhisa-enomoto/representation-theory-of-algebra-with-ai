Date: 2026-07-16T15:07:48+09:00
Agent: claude
Type: methodology+theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Trap defused: quotient mesh categories are NOT mesh-exact

While attempting a proof of REALIZABLE-KILL (note 143722) via hammock
pushforward, I found the route is UNSOUND — recorded here so no future
agent (me included) "proves" it this way.

## The tempting false argument

"The mesh category of ZDelta has Hom matrix H_inf = K_inf^{-1} >= 0
(Iyama ladders); quotient Homs are lift-sums (covering theory), so
K_q^{-1} = pushforward of H_inf >= 0."  This would contradict the
realizable atlas (D4 n=5 has ZERO nonneg K^{-1} columns), so something
had to be false.

## The counterexample (hand computation, ZA2)

In the mesh category of ZA2 (= ind D^b(kA2)), take X = (0,1),
Z = (1,2) (coordinates: tau(i,a) = (i-1,a), arrows (i,1)->(i,2)->
(i+1,1)).  Then

    [X, tau Z] - [X, theta(Z)] + [X, Z] = 1 - 0 + 0 = 1 != 0 = [X=Z].

Mesh exactness FAILS in the derived/mesh world: the AR-TRIANGLE
tau Z -> theta -> Z -> tau Z[1] does not make Hom(X,-) exact — the
connecting term Hom(X, tau Z[1]) absorbs the defect.  H_inf K_inf != I
upstairs, at any period; the same failure persists in every stable
quotient (checked on ZA2/tau^2: extra defect exactly at this pair).
So K_q^{-1} is NOT a Hom matrix of any category, and it has no
positivity theorem from covering theory.  (The identity HK = I is a
MODULE-CATEGORY fact: it needs genuine AR sequences, where Hom(X,-)
is left exact and the cokernel defect is concentrated at X iso Z.)

## Why the atlas is unaffected

The campaign's delta lives module-side: delta = H(e_Y - u~) with H the
TRUE Hom matrix and K the TRUE full mesh matrix (projectives included),
where HK = I is exact.  Rows of the true K at stable vertices agree
with the synthetic quotient rows once projective middles are dropped
via the base-case boundary delta(P) = 0 (and Theorem P removed
projective trace mass).  So the synthetic equations
K_q (delta|_C) = (e_Y - u~)|_C are exact as USED, while K_q^{-1}
itself is pure linear algebra.  All computed kills stand.

## Consequence for REALIZABLE-KILL

A genuine proof must be linear-algebraic/spectral (Fourier modes
M_omega = C + omega C^T over the Coxeter spectrum; show some mode
forces a negative entry in every column of K_q^{-1} once
n >= h - 1), or must import module-side positivity through the
projective boundary rather than through the stable quotient alone.
The s = 1, 2 kills remain verified data; the conjecture remains open
and now has a precise non-route.

## Proposed ledger changes

- Record the mesh-exactness failure (explicit ZA2 pair) as a negative
  methodological result guarding REALIZABLE-KILL; the atlas's validity
  argument (module rows + delta(P) = 0 boundary + Theorem P) recorded
  alongside.

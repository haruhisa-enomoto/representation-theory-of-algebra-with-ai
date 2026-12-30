# The covering criterion; correction of the P54 class claim

Date: 2026-08-05T21:00:00+09:00
Agent: claude

Status: `proved/agent` (skew-group/covering computation).  The
existence of a minimal object over a skew-gentle algebra is
reduced to a curve-existence problem on the branched double
cover.  A claim of P54 is CORRECTED.  The twice-punctured disk is
proved dead; the next host class is pinned (orbifold annulus).

## 1. Setup: skew-gentle = Z/2-skew-group of the branched cover

Skew-gentle Lambda' = B x| Z/2 for a gentle algebra B on the
double cover Sigma~ of the orbifold surface, branched at the
punctures; the deck involution sigma fixes the vertices coming
from arcs through branch points ("fixed vertices", split into +-
downstairs) and swaps the others in free pairs.  Induction:

- Ind P_v~ = P+ + P- for fixed v~;  Ind P_v~ = P_[v~] for free.
- ker(pi_*: K_0(B) -> K_0(Lambda')) is spanned by
  [P_v~] - [P_sigma(v~)] over FREE orbits only.

For a band object X(c, lambda) on a curve c upstairs:

- Hom*_{Lambda'}(Ind X, Ind X)
  = End*_B(X(c,lambda)) + Hom*_B(X(c,lambda), X(sigma c, lambda^{-1})).
- If c and sigma(c) are DISJOINT and (if isotopic) lambda^2 != 1,
  the second summand vanishes and End* = k + k[-1]: the minimal
  pattern holds automatically.  Ind X indecomposable iff
  X != sigma X.

> **Covering criterion.**  A minimal object exists over the
> skew-gentle algebra iff the cover carries an essential curve c
> with: (1) winding number 0 (gradable band); (2) c and sigma(c)
> disjoint, sigma X != X; (3) <c, w~> = 0 for every sigma-invariant
> arc w~ of the dissection (the branch-through arcs); (4)
> anti-balanced crossings on each sigma-swapped arc pair (e.g.
> [sigma c] = -[c] in H_1 restricted to the free part).
> Conditions (3)+(4) say exactly pi_*[X(c)] = 0.

## 2. Correction of P54 S1

P54 claimed the class of the circle around two punctures
"cancels identically" via the word eps_1 W eps_2 W^{-1}.  This is
WRONG: the eps-letter calculus counts the special vertex twice
(at adjacent degrees), but the covering computation shows the
lifted circle crosses each branch-through arc ONCE -- the special
vertex contributes coefficient +-1, not 0.  For the
punctured-triangle host the circle's class is
+-([P1+]+[P1-]+[P2+]+[P2-]-2[P3]) != 0.  The empty engine
profiles (both punctured-triangle sweeps, 124k cases closed or
capped) are thereby EXPLAINED, not anomalous: no class-zero
indecomposable exists in those strata to find.

## 3. What is now proved dead, what is live

- **Twice-punctured disk (any marked points): DEAD.**  The cover
  is an annulus; every essential curve is core-parallel and must
  cross every boundary-to-boundary arc, in particular both
  branch-through arcs: condition (3) fails.  (Kronecker check:
  band class (1,-1) at the two fixed vertices, pi_* != 0,
  matching the rad-square-zero exclusion.)
- **Punctured triangle: effectively dead** for the simple circle
  (S2); no curve avoiding both fixed arcs exists on its cover for
  the same reason.
- **LIVE: orbifold annulus** (annulus with two cone points,
  boundary marked points).  Cover: chi = -2 surface (genus 1 with
  2 boundaries, or genus 0 with 4), where essential curves
  avoiding both branch-through arcs EXIST (loops around a handle
  or around a boundary pair not separated by the fixed arcs).
  Remaining checks for a concrete host: winding 0 for the lifted
  line field and the anti-balance (4) -- both computable on an
  explicit dissection.

## Canonical implications

- The hunt is now a concrete curve-search on ONE class of
  surfaces: sigma-symmetric gentle dissections of the chi = -2
  double covers of the orbifold annulus.  Every other condition
  of the minimal pattern (End = k, hom^{+-1}, indecomposability,
  class zero) is delivered by the covering criterion for free.
- The engine's role: once (B, sigma, c) is fixed, build
  Ind X(c,lambda) explicitly over the split skew-gentle algebra
  and verify End* = k + k[-1] and class 0 -- a single-object
  computation, not a sweep.
- If verified: minimal object exists; P46/P47 adapted-partner
  step follows over the SAME algebra (arcs ending on boundary
  components disjoint from c exist on the orbifold annulus --
  the partner obstruction of P51 S3 used closed-surface
  disjointness forcing, which fails here).  That is the path to
  the same-class exceptional pair.

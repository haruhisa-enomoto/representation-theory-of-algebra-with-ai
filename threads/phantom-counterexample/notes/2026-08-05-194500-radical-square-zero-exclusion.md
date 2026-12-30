# The radical-square-zero exclusion theorem

Date: 2026-08-05T19:45:00+09:00
Agent: claude

Status: `proved/agent` (separated-quiver argument, three steps,
below).  Closes Host 2 of P54 entirely, explains every observed
decomposition, and redirects the orbifold hunt to hosts whose
split algebra has rad^2 != 0.

## 1. Theorem

> **Theorem (rad-square-zero exclusion).**  Let `B` be a
> finite-dimensional algebra with `rad^2 B = 0` whose quiver has
> BIPARTITE underlying graph (in particular no loops).  Then no
> indecomposable object of `K^b(proj B)` has class zero in
> `K_0`.  In particular `B` carries no minimal object, no
> class-zero presilting complex, and no class-zero spherelike
> object.

**The bipartite hypothesis is necessary**: over the dual numbers
(one loop, rad^2 = 0) the complex `[A -x-> A]` is indecomposable
of class zero (End = 2, the P48/P49 floor object).  In general an
odd cycle in the underlying graph lets a projective recur at both
parities in one unrolled component, killing sign coherence --
this is the same parity mechanism as the bipartite obstruction
layer for gentle bands (P51 S2), now appearing on the algebra
side.

*Proof.*  (i) A minimal complex has differentials with entries in
`rad B`; since `rad^2 = 0`, all composites vanish and `d^2 = 0`
is automatic.  (ii) Hence the category of minimal complexes is
the category of representations of the SEPARATED QUIVER unrolled
over Z: vertices `(i, k)` for `i` a vertex of `B` and `k` a
degree, arrows `(i,k) -> (j,k+1)` for each arrow `i -> j` of `B`.
This unrolled quiver is a disjoint union of connected components,
and every indecomposable complex is a representation of a single
component.  (iii) Within one component, each vertex `(i,k)`
carries a fixed degree parity, so in
`[X] = sum_k (-1)^k [X^k]` every projective `P_i` appears with a
coherent sign; the `[P_i]` are a basis of `K_0`, so `[X] = 0`
forces all multiplicities zero.  QED

## 2. Consequences for the orbifold stratum

- Host 2 of P54 (split relations `a+-b = 0`, `b g+- = 0`) has
  `rad^2 = 0`: its unrolled component is the affine quiver
  `D~5` (`4+,4- -> 3 -> 2 -> 1+,1-`), tame -- but by the theorem
  NO indecomposable minimal complex over it is class-zero.  The
  five-term band unfoldings of P54 decomposed NECESSARILY.
- The circle word `eps_1 W eps_4 W^{-1}` needs relation hops at
  every direct-direct junction of `W`; on a linear quiver this
  forces exactly the rad-square-zero collapse.  The class-zero
  cancellation mechanism (P54 S1) survives only on hosts where
  the connecting word mixes direct and inverse letters, i.e.
  where the split algebra keeps `rad^2 != 0` and `d^2 = 0` is a
  genuine gluing equation.
- Host 1 (`I = {ab}` only) survives the theorem (`b then g != 0`)
  but its underlying split graph is a tree and the
  puncture-to-puncture word is blocked; its width-3 stratum is
  closed (38,371 cases, floor (2,1,1)).  Linear cores in general
  fail: every direct-direct junction of the connecting word needs
  a relation, which on a path quiver forces exactly the
  rad-square-zero + bipartite situation.
- **The design that satisfies everything: the punctured triangle.**
  `Q: a: 1->2, b: 2->3, c: 3->1`, `I = {ab, bc, ca}`,
  `Sp = {1,2}` (gentle pair verified).  Odd cycle: the underlying
  graph is a triangle, so the theorem does not apply.  The
  epsilon-twist keeps rad^2 alive in the split algebra: `ca = 0`
  but `c eps_1 a != 0`, giving split relations of SUM form
  `sum_sigma chi^sigma alpha^{sigma,tau} = 0` and
  `sum_tau alpha^{sigma,tau} beta^tau = 0` -- the same
  commutativity-relation structure as the quantum host of
  P49, now arising GEOMETRICALLY from the orbifold.  Split
  algebra: vertices `1+,1-,2+,2-,3`; arrows
  `alpha^{sigma,tau}: 1^sigma -> 2^tau` (4), `beta^tau: 2^tau -> 3`
  (2), `chi^sigma: 3 -> 1^sigma` (2); relations: 2 alpha-beta sums,
  4 products `beta^tau chi^sigma = 0`, 2 chi-alpha sums.
  The circle around both punctures is the MINIMAL word
  `eps_1 a eps_2 a^{-1}` (W = a, a single letter, no junction
  problem at all).  This is the sharpest candidate host of the
  campaign: next step is to build the split algebra in the engine
  and enumerate the small class-zero complexes it now permits.

## 3. Scorecard of exclusions now proved

| host class | status | mechanism |
|---|---|---|
| hereditary | excluded (P49) | tubes have class delta != 0 |
| gentle (loop-free) | excluded (P51) | separating curves ungradable |
| silting-discrete (Case A) | excluded (P50) | presilting = partial silting |
| rad-square-zero | excluded (P55) | separated-quiver sign coherence |
| skew-gentle, split rad^2 != 0 | LIVE | class-zero circle mechanism (P54) |

## Canonical implications

- Fourth proved exclusion theorem of the campaign; the live
  region is now sharply bounded from four sides.
- The next host must be engineered: two special vertices, a
  connecting word legal under the junction calculus, split
  rad^2 != 0 along at least one step.  The candidate
  `1->2->3->4->5, I = {ab, cd}, Sp = {1,5}` satisfies all three
  on paper; its split algebra and circle complex are the next
  computation.

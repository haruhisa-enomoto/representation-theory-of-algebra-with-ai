Date: 2026-07-16T18:20:02+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# THEOREM: fake traces are mesh-additive (the u-mesh recursion)

The AR-mesh structure enters the knitting converse (ChatGPT's boxed
target).  Setting: E passes unimodularity and gate 1; for W notin E
let u(W) = H_EE^{-1} H_{E,W} >= 0 be the fake-trace vector; for
X' in E set u(X') = e_{X'} (basis vector).

## Theorem

For every nonprojective W notin E, with AR sequence
0 -> tau W -> M -> W -> 0:

    u(tau W) + u(W)  =  sum over mesh middles  u(M_i),

and for projective W notin E:  u(W) = u(rad W)-sum.  I.e. the
function W -> u(W) in Z_{>=0}^E satisfies the FULL mesh recursion of
the AR quiver, with E-members entering as their own basis vectors.

## Proof

For X' in E and W notin E, X' is never isomorphic to W, so every map
X' -> W is a non-retraction and factors through the sink map M -> W
(AR property).  The induced Hom(X', M) -> Hom(X', W) is therefore
surjective, and its kernel is Hom(X', tau W) (left exactness of the
AR sequence).  Hence [X', M] = [X', tau W] + [X', W] for ALL X' in E,
i.e. H_{E,M} = H_{E,tau W} + H_{E,W}.  Apply H_EE^{-1} and split
H_{E,M} over M's indecomposable summands (E-summands contribute
basis vectors).  The projective case uses the sink map rad W -> W
identically.  QED

## Consequences (to develop next)

1. u is DETERMINED by mesh-knitting from its values on the E-boundary
   (the mesh recursion propagates u across each component exactly as
   dimension vectors knit) — nonnegativity of every u(W) becomes a
   global rigidity statement of Green's-function type, the same
   arithmetic that powered the tube exclusion theorem, now for
   ARBITRARY E on the FULL AR quiver (projectives included).
2. The budget/cover quantities are mesh-expressible: T, T_K, and the
   [Q,T]-type pairings satisfy mesh recursions in each argument —
   the sliver and non-rigid cases should reduce to mesh positivity.
3. This is likely also the N'-induction's engine (u-additivity along
   the kernel tower) and the bridge to gate B (the recursion is the
   SAME structure the (STAR)/peeling apparatus manipulates).

## Proposed ledger changes

- Record the u-mesh recursion THEOREM at proved/agent; consequences
  1-3 are the active development front.

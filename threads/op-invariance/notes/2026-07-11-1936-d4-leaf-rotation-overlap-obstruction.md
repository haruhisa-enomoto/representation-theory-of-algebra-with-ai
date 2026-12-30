Date: 2026-07-11 19:36 JST
Agent: codex
Type: computation

# D4 overlap kills monotone leaf-rotation braids; crossing is symmetry-sealed

## Outcome

The conditional lollipop rotation in
`2026-07-11-1925-lollipop-leaf-boundary-rotation.md` is a bijective monotone
map from its Q boundary to its S boundary.  This note tests whether overlapping
leaf edges can support rotations of that strength.

The answer is already negative on the outward hereditary `D4` star.  For any
arm ideal `I`, the Q and S boundary rank polynomials agree, but there is **no
rank-preserving monotone bijection in either direction** between the boundary
posets.  Therefore one cannot assign lollipop-type monotone rotations to the
three arm leaves, much less prove that those rotations commute or satisfy a
braid relation.

This is a mechanism obstruction, not a failure of the boundary identity.  The
common `D4` arm-boundary profile remains

```text
[0,0,1,5,12,20,26,27,23,16,9,4,1].                 (0.1)
```

The crossing control behaves for a different, sealed reason.  Its two
minimal-ideal edges are fixed simultaneously by the known anti-involution, so
one global duality preserves both hit predicates.  The two edge operations
there commute trivially because they are restrictions of the same involution;
crossing supplies no nontrivial local braid.

The D4 computation has been added to the paired verifier and certificate

```text
experiments/op-invariance/leaf_boundary_rotation_probe.py
data/op-invariance/leaf_boundary_rotation_probe.json
results/op-invariance/leaf_boundary_rotation_probe.md.
```

It starts from the exact QPA Horn rules, independently enumerates the 192
Q-closed and 192 S-closed classes, cuts to the 144 arm-boundary classes on
each side, and checks the obstruction below.

## 1. D4 conventions

Let

```text
A=k(0 -> 1, 0 -> 2, 0 -> 3)
```

and take `I` to be the arrow on arm `1`.  In the deterministic module order,

```text
0=(1,1,1,1),
1=S_1, 2=S_2, 3=S_3, 4=S_0,
5=(1,1,0,0), 6=(1,0,1,0), 7=(1,0,0,1),
8=(2,1,1,1),
9=(1,0,1,1), 10=(1,1,0,1), 11=(1,1,1,0).
```

The `I`-active indecomposables are exactly

```text
{0,5,8,10,11}.                                       (1.1)
```

The other two arms give the symmetric active sets

```text
{0,6,8,9,11},          {0,7,8,9,10}.                 (1.2)
```

Thus the three leaf hammocks overlap heavily at the projective `0`, the
highest-root module `8`, and the two-arm modules.

## 2. No monotone map in the Q-to-S direction

The inclusion-poset statistics for the arm boundary are

| side | elements | minima | strict comparable pairs | covers |
|---|---:|---:|---:|---:|
| Q | 144 | 1 | 3,339 | 440 |
| S | 144 | 4 | 2,916 | 408 |

If a bijection `f` is monotone, every strict comparison `X<Y` maps to the
distinct strict comparison `f(X)<f(Y)`.  It therefore injects the set of
source comparisons into the set of target comparisons.  Since

```text
3339 > 2916,
```

no monotone bijection from Q to S exists.  This argument does not use module
labels, exact active sets, or preservation of the other two edge hits.

## 3. No monotone map in the S-to-Q direction

The reverse comparison count does not itself obstruct a map, so retain the
rank decomposition.  In the S boundary consider the rank-five class

```text
X={0,1,2,3,10}.                                       (3.1)
```

Its numbers of strict lower elements in ranks `0,...,4` are

```text
(0,0,0,1,2),                                         (3.2)
```

and its strict upper counts in ranks `6,...,12` are

```text
(6,13,16,14,9,4,1).                                  (3.3)
```

A rank-preserving monotone bijection would have to send `X` to a rank-five
Q-boundary state `Y`.  The distinct lower and upper elements of every rank
would inject into the corresponding lower and upper sets of `Y`; hence both
vectors (3.2)--(3.3) would have to be componentwise bounded by the vectors of
`Y`.  Exact enumeration of all twenty rank-five Q states finds no such `Y`.
The paired verifier checks this zero-candidate assertion directly from the
Horn systems.

Therefore no rank-preserving monotone bijection exists in the reverse
direction either.

## 4. Consequence for overlap and braid proposals

On the separated-socle `D4` star, the three arm leaf endpoints are pairwise
nonadjacent, so their root reflections would commute at the hereditary
species level.  The full boundary systems retain much more: the functorial
two-extensions and the embedded `R(X),L(X)` residuals.  Sections 2--3 show
that these data prevent even one monotone boundary rotation.  Hence the
commuting root reflections do not lift to commuting monotone rotations of
the OP boundary classes.

This sharply limits the lollipop prototype.  Its monotonicity is real but not
leaf-formal.  A surviving global mechanism would have to allow nonmonotone
state transforms or signed/linear operators and then prove confluence at
that weaker level.  Merely choosing an arbitrary rank matching is not an
independent mechanism: its existence is the boundary polynomial identity.

For comparison, the crossing algebra has the anti-automorphism

```text
1 <-> 3,       2 <-> 4,       0 fixed,
a <-> c,       b <-> d.
```

It swaps the relations `ad` and `bc` and fixes the minimal paths `ac` and
`bd`.  Twisted vector-space duality therefore maps Q-closed classes to
S-closed classes while preserving both edge-hit events at once.  This is a
global symmetry, not the composition of independently constructed leaf
rotations, so its apparent confluence is tautological.

## Proposed ledger changes

- Record as `verified-computationally` that an outward `D4` arm boundary has
  nonisomorphic Q/S posets with the displayed exact statistics and admits no
  rank-preserving monotone bijection in either direction.
- Mark the monotone leaf-rotation braid route as refuted by this D4 control.
  The lollipop conditional rotation remains a valid local prototype, but a
  general mechanism must be nonmonotone or linear/signed.
- Record crossing only as a sealed anti-involution control, not evidence for
  independent leaf-rotation confluence.

Date: 2026-07-15T14:22:36+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-Morse-cancellation, multi-anchor-overlap, cubical-branching

# Terminal ownership belongs to fixed faces, while varying wall coordinates enter through the cubical boundary

## Outcome

The first apparent multiple-boundary packet does not produce a genuine
primary-owner ambiguity once the terminal current is kept as a normalized
cubical cell.

For a normalized cell

```text
e=[S;x_1,...,x_k],             D={x_1,...,x_k},
```

the whole cell lies in the upper wall face `P=1` exactly when `P` is fixed in
the base `S`.  If `P` is a direction, only the upper codimension-one face is
in `P=1`; it occurs in the cellular boundary with its forced incidence sign.
For two varying wall directions the two routes to the all-upper
codimension-two face have opposite signs.  After applying the branch
operators, the two order maps need not agree strictly, but their augmentations
agree and the cubical contraction from
`2026-07-15-140123-codex-overlapping-branch-orders-commute-up-to-cubical-homotopy.md`
supplies the required homotopy.

Thus a wall coordinate which is present only at some vertices is a
**secondary face owner**, not a second degree-zero owner of the whole cell.
The cellular boundary provides an oriented Koszul/Cech face resolution, not
the naive Boolean inclusion-exclusion of all wall faces visible at one
vertex.

On the first Nakayama-certified apparent overlap, the `loop_two_exits` mask
`927`, vertexwise owner choices have different augmentations `3` and `0`.
They cannot be made homotopic as augmented maps.  But the entire eight-term
source current is the single cube

```text
[911;4,5,6].
```

Only `nu(P_0)=3` is fixed in its base.  The other two wall coordinates
`nu(P_1)=4` and `nu(P_2)=5` are directions.  Hence the cube has the unique
primary owner `P_0`.  Its normalized branch image is exactly the cube

```text
[1008;1,2,10]
```

with coefficient one: the branches `1` and `2` collide with directions and
become degenerate, while branch `6` is already fixed in the base.

There are no reserved anchors in this control.  Both source and target cubes
have `(beta_0,beta_1)=(1,0)`.  In the anchor-bearing lollipop comparison, the
minimal complement after reserving `122/123` is two disjoint filled squares,
with `(beta_0,beta_1)=(2,0)` and augmentation zero on each component.  Thus
the exact relative `H_0/H_1` gates pass in both existing branching controls.

Finally, a screen of both shores of all seven exact terminal-SCC controls
finds no maximal alternating terminal cell whose base fixes two projective
wall coordinates.  Apparent multi-wall vertices already occur in inward
hereditary `A_3`, but mask `27` lies in `[19;3,5]`: wall `4` is fixed and walls
`3,5` vary.  A maximal terminal cell with two wall coordinates fixed in its
base is therefore the first genuine unresolved allocation test; none occurs
in the present exact screen.

This does not prove cyclic terminal reversal, weak OP, or OP.

## 1. Fixed-face ownership lemma

Let `Cub(V)` be the normalized cubical complex used in
`2026-07-15-135657-codex-branching-operator-is-a-cubical-chain-map.md`.
Geometrically, the cell `[S;D]` has coordinates in `S` fixed to one,
coordinates in `D` free, and every other coordinate fixed to zero.  For a
coordinate `P`, write `U_P` for the upper face `P=1`.

### Lemma 1.1

For every normalized cell `e=[S;D]`:

```text
e subset U_P                  iff P in S;
e intersect U_P is empty     iff P notin S union D;
e intersect U_P=[S+P;D-P]    iff P in D.
```

In the last case, if `P=x_j` in the ordered direction list, the upper face has
incidence coefficient `(-1)^(j-1)` in `partial e`.

### Proof

The first three assertions are immediate from which coordinates are fixed or
free on the cell.  The normalized cubical boundary is

```text
partial[S;x_1,...,x_k]
 =sum_j (-1)^(j-1)
   ([S+x_j;x_1,...,hat{x_j},...,x_k]
    -[S;x_1,...,hat{x_j},...,x_k]).
```

The displayed coefficient of the upper `P` face proves the final assertion.
QED.

This elementary distinction is load-bearing.  A vertex in the upper
`P` face does not make every cell containing that vertex a `P`-owned cell.
The domain of the branch operator `K_P` is the whole upper face, so `K_P`
acts on `e` in its current degree only in the first case.  In the third case
it acts canonically on the upper boundary face, one degree lower.

## 2. Secondary owners and codimension-two coherence

For `P=x_j in D`, define the oriented upper-face restriction

```text
delta_P^+(e)=(-1)^(j-1)[S+P;D-P].
```

If `P,Q` are distinct directions, the two upper-face restrictions satisfy

```text
delta_Q^+ delta_P^+ + delta_P^+ delta_Q^+ = 0.            (2.1)
```

Indeed, if `P=x_j,Q=x_l` with `j<l`, the path `P` then `Q` has sign

```text
(-1)^(j-1)(-1)^(l-2)=(-1)^(j+l-3),
```

while `Q` then `P` has sign

```text
(-1)^(l-1)(-1)^(j-1)=(-1)^(j+l-2).
```

They are opposite.  This is the upper-face part of the usual `partial^2=0`
calculation.

Now apply branch replacements.  On the common all-upper face the two maps are

```text
K_Q K_P,                  K_P K_Q.
```

They can differ strictly when one radical branch is the other projective, as
the hereditary `A_4` calculation in the overlapping-order note shows.  Their
augmentations are nevertheless both `r_P r_Q`, where

```text
r_P=sum_y m(y,P).
```

The fixed ambient cube contraction therefore supplies an integral chain
homotopy between them.  Consequently (2.1) survives branch replacement as a
homotopy-coherent codimension-two face identity.  This proves the pairwise
secondary-owner coherence.  No all-dimensional terminal realization or
anchor-relative higher coherence is claimed here.

This also explains why vertexwise Boolean inclusion-exclusion is the wrong
first operation.  If a vertex meets live wall set `H` and one formally uses
all nonempty branch subsets with coefficient `(-1)^(|T|+1)`, then its
augmentation is

```text
sum_(empty != T subset H)(-1)^(|T|+1) product_(P in T)r_P
 =1-product_(P in H)(1-r_P).                              (2.2)
```

This generally differs from any selected primary owner.  Cellular ownership
instead keeps a coordinate in positive face degree until it is actually fixed
on an upper boundary face.

There remains one genuine case which the boundary cannot decide: if two wall
coordinates already lie in `S`, then the whole cell belongs to both upper
faces.  Such **multi-fixed** primary ownership needs a Cech allocation or a
new representation-theoretic owner.  The present theorem does not choose it.

## 3. Exact loop calculation

The permanent verifier is

```text
experiments/op-invariance/terminal_overlap_allocation_topology.py
data/op-invariance/terminal_overlap_allocation_topology.json
results/op-invariance/terminal_overlap_allocation_topology.md
```

run by

```text
uv run python experiments/op-invariance/terminal_overlap_allocation_topology.py
```

It reads only existing exact artifacts and their module-certified Nakayama
labels.

The reverse wall is

```text
nu(P_0)=3,          nu(P_1)=4,          nu(P_2)=5.
```

The first vertex meeting two faces is

```text
927={0,1,2,3,4,7,8,9},        epsilon(927)=+1.
```

After inverse total translation, the individual allocation augmentations are

```text
K_(P_0): 3,         K_(P_1): 0,         K_(P_0,P_1): 0,
```

because

```text
rad P_0=1+2+6,       rad P_1=rad P_2=0.
```

Thus `K_(P_0)` and `K_(P_1)` are not homotopic as augmented vertex maps.  The
Boolean inclusion-exclusion augmentation is `3`, not an automatic normalized
unit.  The first three-face vertex `959` has the same total `3`; all terms
involving `P_1` or `P_2` vanish.

These vertex calculations are only the warning.  The complete signed source
family is the alternating cube

```text
base 911, directions {4,5,6}, top 1023.
```

Therefore

```text
fixed primary owner:        P_0,
varying secondary owners:   P_1 at direction 4,
                            P_2 at direction 5.
```

Their upper-face incidence signs are respectively `+1` and `-1`; their
codimension-two signs are `+1/-1`.  Both secondary branch augmentations are
zero in this example.

Inverse total translation and deletion of `P_0` send the cube directions to
`{1,2,10}` and the base to `1008`.  In

```text
K_(P_0)=u_1 d_(P_0)+u_2 d_(P_0)+u_6 d_(P_0),
```

the `u_1` and `u_2` summands are normalized degeneracies because `1,2` are
directions.  Coordinate `6` is already in the base, so `u_6` fixes the cell.
Hence

```text
K_(P_0)[911;4,5,6]=[1008;1,2,10].                         (3.1)
```

At degree zero the map has augmentation three, while on the maximal cell only
one nondegenerate summand remains.  Equation (3.1) is the cell-level reason the
earlier `24` raw incidences aggregate to a coefficient-one target cube.

## 4. Relative `H_0/H_1`

The loop relay artifact has no reserved source or target masks.  The allowed
source and target complexes in (3.1) are full three-cubes.  Their exact cell
counts and boundary ranks are

```text
(C_0,C_1,C_2,C_3)=(8,12,6,1),
(rank d_1,rank d_2,rank d_3)=(7,5,1),
```

so each has

```text
(beta_0,beta_1)=(1,0).
```

Thus every zero-chain of total augmentation zero has an allowed primitive,
and any two one-chain primitives differ by an allowed two-boundary.

For the reserved lollipop interval, remove anchor masks `{122,123}` and take
the minimal cubical subcomplex generated by the actual complementary support.
It is the disjoint union of the filled squares

```text
[114;0,2]       and       [120;0,2].
```

Its cell counts are `(8,8,2)`, its boundary ranks are `(6,2)`, and therefore

```text
(beta_0,beta_1)=(2,0).
```

The actual current has augmentation zero on each of the two components.  This
checks precisely the componentwise `H_0` condition of the cubical-chain note;
`beta_1=0` checks path-choice confluence inside this minimal allowed complex.

## 5. Search for the first genuinely multi-fixed cell

The verifier decomposes every terminal signed family on both shores of the
seven existing exact terminal-SCC controls into maximal Boolean intervals on
which the sign alternates.  It then separates wall coordinates in the base
from wall directions.

No maximal alternating cell has two wall coordinates in its base.  The first
apparent multi-wall vertex in this wider screen is inward `A_3`, S mask `27`,
meeting walls `3,4`.  It belongs to the maximal square

```text
[19;3,5],
```

whose only fixed wall is `4`; walls `3,5` are directions.  The D4 and loop
families exhibit the same pattern on larger cubes: one fixed projective wall,
with all other visible projectives varying.

This is a bounded mechanism screen, not a universal cubulation theorem.  It
identifies the next actual discriminator sharply:

```text
a maximal terminal alternating cell [S;D]
with |S intersect projective-wall| >= 2.
```

Until such a cell is found or universally excluded, genuine primary-owner
allocation remains open.

## Status

- `proved/agent`: Lemma 1.1, the oriented secondary-face identity (2.1), and
  the distinction between fixed primary owners and varying secondary owners.
- `proved/agent`, conditional only on the already-proved overlapping-order
  theorem: pairwise secondary branch orders are coherent up to integral
  cubical homotopy.
- `verified-computationally`: the exact loop allocations, normalized image
  (3.1), loop/lollipop Betti data, and zero multi-fixed maximal cells across
  both shores of the seven stored exact terminal controls.
- `open`: universal one-fixed-wall cubulation, genuine multi-fixed allocation,
  higher anchor-relative coherence, a terminal augmented realization,
  critical reversal, cyclic terminal charge, weak OP, and OP.

## Proposed ledger changes

1. Extend row 70 by the fixed-face ownership lemma: whole-cell ownership is
   determined by wall coordinates fixed in the base; varying wall coordinates
   enter as oriented upper boundary faces.
2. Record the pairwise secondary-face/Koszul identity and its promotion to
   homotopy coherence using the already-proved equal-augmentation branch-order
   homotopy.
3. Record loop mask `927` as the first vertexwise allocation ambiguity
   (`3` versus `0`) but also record its resolution at cell level by the unique
   primary owner of `[911;4,5,6]` and the normalized image
   `[1008;1,2,10]`.
4. Record the exact relative topology: loop source/target `(1,0)` and reserved
   lollipop complement `(2,0)` with component augmentations `(0,0)`.
5. Replace the immediate O10 allocation test by the first genuinely
   multi-fixed maximal terminal cell.  None occurs in the current seven-control
   exact screen; do not promote this bounded absence to a universal theorem.

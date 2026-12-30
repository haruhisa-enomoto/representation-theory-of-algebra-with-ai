# Newton-positive path-defect skeletons and ternary Catalan boundaries

Date: 2026-08-13T13:38:50+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

Let `a_h(n)` be the number of terrain trees on `[n]` missing exactly `h` of
the `n-1` path edges.  There is an exact all-rank Newton-positive expansion

```text
a_h(n)=sum_(j=h)^(3h)d_(h,j)binom(n-1,j),            (1)
```

where `d_(h,j)` counts standardized active-gap skeletons.  This strengthens
the eventual-polynomial theorem of Claim 28: polynomiality is exact for every
`n`, every Newton coefficient is nonnegative, and every coefficient has a
direct finite object model.

The triangle has two striking boundaries.  Its bottom boundary is the
path-edge-free terrain-tree sequence,

```text
d_(h,h)=a_h(h+1)=1,4,14,53,212,...  for h=3,4,5,6,7,...,
```

with the initial zero values at `h=1,2`.  Its top three diagonals are

```text
d_(h,3h)   =Cat3_h,
d_(h,3h-1) =2h Cat3_h,
d_(h,3h-2) ={2(h-1)(3h+1)/3}Cat3_h,                 (2)
Cat3_h={1/(2h+1)}binom(3h,h).
```

The first formula in (2) has a direct bijection with plane ternary trees.
The second has a direct one-coordinate-contraction refinement of that
bijection.  The third follows by extracting the second support defect from
the algebraic skeleton series.  Equations (1)--(2) are `proved/agent`.

## 1. Active path-gap compression

Use gap coordinates `0,...,n-2`, with gap `i` lying between vertices `i` and
`i+1`.  Let `G` be a terrain tree with path defect `h`.  Write

```text
M(G)={i:{i,i+1} is not an edge of G}.
```

Since `G` has `n-1` edges, it has exactly `h` nonpath edges.  Encode a
nonpath edge `{p,q}`, `q>=p+2`, by the pair of gap coordinates `(p,q-1)`.
Define its active set by

```text
A(G)=M(G) union {both coordinates of every nonpath pair}.  (3)
```

Thus

```text
h<=|A(G)|<=3h.                                       (4)
```

Delete the inactive gap coordinates and standardize `A(G)` increasingly to
`[j]`, where `j=|A(G)|`.  Retain the standardized missing set and nonpath
pairs.  The result is the active-gap skeleton of `G`.

Conversely, let a standardized skeleton on `[j]` be given and choose a
`j`-subset `U` of the `n-1` gaps.  Inflate its coordinates along the unique
increasing bijection `[j]->U`; include every path edge except the inflated
missing gaps, and turn an inflated pair `(p,q)` into the edge `{p,q+1}`.

This inflation is always inverse to compression.  One way to see the tree
assertion is to contract the inactive path edges.  An inactive gap is neither
missing nor an endpoint coordinate of a nonpath edge, so contracting it is
exactly the inverse of the described inflation and preserves the tree
property.

The terrain condition is likewise invariant.  A path edge cannot belong to a
crossing pair.  For nonpath pairs, both the crossing relation and the required
outer pair depend only on the relative order of their two gap coordinates,
which compression preserves.  Hence a standardized skeleton is admissible
for one inflation if and only if it is admissible for every inflation.

Let `D_(h,j)` be the finite set of admissible standardized skeletons with
path defect `h` and active support `j`, and put `d_(h,j)=|D_(h,j)|`.  We have
proved the object-level disjoint union

```text
{terrain trees on [n] of path defect h}
  = disjoint_union_(j=h)^(3h) binom([n-1],j) times D_(h,j).   (5)
```

Taking cardinalities proves (1).

The initial rows, indexed by active support from zero, are

```text
h=0: 1
h=1: 0,0,2,1
h=2: 0,0,0,4,14,12,3
h=3: 0,0,0,1,12,70,160,160,72,12
h=4: 0,0,0,0,4,54,346,1204,2286,2422,1430,440,55.
```

At `j=h`, every active gap is missing, so the standardized graph has no path
edge.  This proves the bottom-boundary interpretation stated in the summary.

## 2. The algebraic skeleton series

Put

```text
K(t,y)=sum_(h>=0)sum_(j=h)^(3h)d_(h,j)t^h y^j.       (6)
```

The binomial transform (1) and the tree polynomial from Claim 28 give

```text
K(t,y)={1/(1+y)}T({yt/(1+y)},t^(-1)).                (7)
```

Substitution in Claim 28's quartic yields the exact algebraic equation

```text
t(1-t)^2y^3(1+y)K^4+2t(1-t)y^2(1+y)K^3
+(1-y+4ty+2t^2y^2)K^2+(y-3-4ty)K+2=0,              (8)
```

with the branch `K(0,y)=1`.  Formula (5), rather than (8), proves positivity;
(8) packages the complete finite triangle and permits exact diagonal
extraction.

## 3. Ternary top skeletons

Suppose `j=3h`.  The `h` missing-gap roles, `h` left-endpoint roles, and `h`
right-endpoint roles in (3) are pairwise disjoint.  Write these roles as a
word on `L,D,R`, and pair each `L` with the `R` belonging to the same nonpath
edge.

The nonpath pairs are noncrossing.  Indeed, two crossing pairs would force an
outer nonpath edge sharing one of their endpoint coordinates, contradicting
the fact that every coordinate has exactly one role.

Cutting at the pair incident with the first gap gives the following standard
noncrossing component-tree lemma:

```text
S=empty  or  L S_1 D S_2 R S_3,                     (9)
```

where the displayed `L,R` are paired and all three `S_i` are independently
top skeletons.  For completeness, the first role must be `L`, since `D`
would isolate the first vertex and `R` has no earlier mate.  Remove its
paired chord from the tree of path components.  Noncrossing makes the
component containing the first vertex an initial interval; its boundary is
the displayed missing gap `D`.  The portions before that boundary, between
it and the paired `R`, and after the `R` inherit connected acyclic terrain
graphs with all roles distinct.  This gives the three skeletons in (9).
The construction reverses by gluing their trees along the two displayed path
edges and the displayed chord.

Therefore top skeletons are plane rooted ternary trees.  If
`S(t)=sum_h d_(h,3h)t^h`, then

```text
S=1+tS^3,
```

and Lagrange inversion gives the first formula in (2).

Equivalently, erase the distinction between `D` and `R` in (9), read `L` as
an up-step of height two, and read `D,R` as down-steps of height one.  This is
the usual ternary-Dyck path model; the recursion uniquely recovers the
`D/R` colours and chord pairs.

## 4. The first two support defects

Contract two adjacent coordinates of a top word.  A local tree/terrain check
shows that the result is a valid support-`3h-1` skeleton exactly for the
adjacent factors

```text
LL, LD, DR, RR.                                      (10)
```

Every word in (9) has exactly `2h` factors of these four types.  Inductively,
the three subwords contribute `2(h-1)` in total, while the first boundary is
`LL` or `LD` and the middle boundary is `RR` or `DR`; the remaining outer
boundary is not one of (10).

Conversely, a support-`3h-1` skeleton has exactly one coordinate carrying two
of its `3h` roles.  The local tree/terrain condition leaves precisely the
four role pairs in (10), and splitting that coordinate in the displayed order
recovers a unique top skeleton.  Thus contraction is a bijection

```text
D_(h,3h-1)
  <--> {(top ternary skeleton, one of its 2h admissible boundaries)},
```

proving `d_(h,3h-1)=2h Cat3_h`.

For the next diagonal, set

```text
K(xu^3,u^(-1))=S(x)+uF(x)+u^2J(x)+O(u^3).           (11)
```

Substitute (11) in (8) and use `S=1+xS^3`.  The first two resulting equations
give

```text
F={2S(S-1)/(3-2S)}=2xS',
J={2(S-1)^2(9-2S^2)/(3-2S)^3}
 ={2/3}(3Theta^2-2Theta-1)S+2/3,                    (12)
```

where `Theta=x d/dx`.  Hence, for `h>=1`,

```text
[x^h]J={2/3}(3h^2-2h-1)Cat3_h
       ={2(h-1)(3h+1)/3}Cat3_h,
```

which is the third formula in (2).

## 5. Computational and literature audit

The exact verifier now performs five independent finite checks:

- complete Prüfer enumeration of terrain trees through `n=8`;
- comparison with the quartic through `n=8` and exact expansion through
  `n=40`;
- verification of every direct compression fiber as a binomial family;
- nonnegative Newton rows and the three formulas (2) through `h=10`;
- ternary-grammar construction through `h=8`, with an independent exhaustive
  comparison against all top skeletons through `h=4`.

The command is

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_tree_path_refinement.py \
  --direct-through 8 --algebraic-through 40 \
  --output-json data/type-a-pretorsion-combinatorics/terrain_tree_path_refinement_v1.json
```

The durable artifacts are the matching experiment, JSON data, and result
summary under `experiments/`, `data/`, and `results/`.

Froese--Renken prove the full terrain/median-Genocchi bijection and note the
free toggling of path edges in *Terrain-like Graphs and the Median Genocchi
Numbers*, arXiv:2210.16281v1, source lines 73--123.  Neither that source, the
local catalog searches, nor targeted web searches for terrain-tree, exact-row,
Newton-positive, and ternary-Catalan terminology produced this tree stratum or
the triangle above.  This is a novelty screen, not a definitive priority claim.

## Canonical implications

- Add the exact Newton-positive active-gap skeleton triangle.
- Upgrade fixed path-defect polynomiality from eventual to exact for all `n`.
- Add the direct ternary-tree top boundary and the first two exact support
  codiagonals.

# Quartic two-vertex decorations of genus-one theta cores

Date: 2026-08-13T15:10:51+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

The second bridge-decoration layer above Claim 32 continues the polynomial
hierarchy.

Let `F_n` count genus-one D-cycle terrain graphs on `n+2` vertices whose
theta `2`-core has `n` vertices.  The two off-core vertices form either two
leaves attached directly to the core or one length-two branch.  Write `Q_n`
and `P_n` for these two contributions.  Then

```text
P_4=136,  P_5=678,
P_n=8n^3+20n^2-164n+44                         (n>=6),       (1)

Q_4=444,  Q_5=2715,  Q_6=6872,
Q_n=4n^4+24n^3-58n^2-289n+325                 (n>=7),       (2)

F_4=580,  F_5=3393,  F_6=8380,
F_n=4n^4+32n^3-38n^2-453n+369                 (n>=7).       (3)
```

The stable formulas are Newton-positive.  Explicitly,

```text
P_n=1508+1112 binom(n-6,1)+376 binom(n-6,2)
          +48 binom(n-6,3),                              (4)

Q_n=13296+9677 binom(n-7,1)+4116 binom(n-7,2)
           +960 binom(n-7,3)+96 binom(n-7,4),            (5)

F_n=15916+11165 binom(n-7,1)+4540 binom(n-7,2)
           +1008 binom(n-7,3)+96 binom(n-7,4).           (6)
```

Equations (1)--(6) are `proved/agent`.  Together with the quadratic core and
cubic one-leaf laws, they give degrees `2,3,4` for the first three fixed
off-core strata.

## 1. The two forest shapes

Let `H` be a one-cycle terrain theta core on `[n]`.  A connected graph with
`2`-core `H` and exactly two other vertices has only two possible bridge
forests:

```text
Q: both vertices are leaves whose parents lie in H;
P: one vertex is joined to H and the other is its child.              (7)
```

Conversely, every valid terrain extension of either form has the same one
cycle and defect one as `H`, by Claim 32's block additivity.  Thus (7)
partitions the required D-cycle stratum.

For either shape, choose the positions of the `n` core vertices among
`[n+2]`; the two complementary positions carry the forest.  The old core is
already terrain-like, so only crossing pairs involving a bridge edge need
testing.  As in Claim 33, a candidate is valid exactly when every such pair
has its forced outer chord among the chosen core and bridge edges.

## 2. A positive lift identity for the length-two branch

For a fixed core `H`, let `l(H)` be the number of all one-leaf extensions
from Claim 33, and let `p(H)` count the length-two branches in (7).  Then

```text
p(H)=2l(H)+6.                                           (8)
```

Indeed, start with a valid one-leaf extension and insert the child
immediately before or immediately after its parent leaf.  The new bridge is
a path edge, so both insertions are valid.  These give `2l(H)` distinct
length-two branches.

There are exactly six remaining branches.  Four place both off-core vertices
outside the translated core and choose either exterior vertex as the branch
root and either endpoint of `H` as its core parent.  The other two place one
off-core vertex outside and one in the adjacent extreme core gap, with the
outside vertex as root joined to the opposite core endpoint.  They are valid
because every one-cycle theta core contains its outer edge.  If a child is
not adjacent to its root and is not one of these six configurations, its
edge crosses the translated outer edge and forces a second child edge.  This
is impossible, proving (8).

Summing (8) over the `u_n` cores of Claim 32 gives the positive identity

```text
P_n=2L_n+6u_n.                                          (9)
```

Claims 32--33 now prove (1), including its exceptional first two values.

## 3. The two-leaf branch table

It remains to count `Q_n`.  Let the branch vertices of `H` be `a<b`, and put

```text
ell=a,        m=b-a-1,        r=n-1-b.                 (10)
```

Applying the local forced-chord test to Claim 32's finite path templates
gives the following aggregate counts for the two-leaf shape.  Define

```text
A=4n^2+32n+61,        B=8n^2+72n+156,
C=4n^2+34n+68,        D=8n^2+62n+112,
E=10n^2+80n+150,      G=4n^2+40n+95.                 (11)
```

Then, for `n>=8`, the count at a fixed branch pair is

```text
ell,r>0:
  m=0: 0,       m=1: A,       m=2: B+2,       m>=3: B;

exactly one of ell,r is zero, with e the nonzero exterior size:
  m=0: C,       m=1: D,
  m>=2,e=1: A,  m>=2,e=2: D+1,
  m>=2,e>=3: E-1_(m>=3 and e>=4);

ell=r=0: G.                                               (12)
```

Here is a direct way to read (12).  For each unordered core path triple,
choose the two new positions.  Once those positions are fixed, the parents
of both leaves range over the same monotone path runs that occur in the
one-leaf proof.  The product of the two run lengths gives the quadratic main
terms in (11).  The constants in (12) are precisely the cases in which the
two new leaf edges cross each other: their forced outer chord is present in
the `m=2` and `e=2` boundary templates, and absent in the indicated deep
boundary template.  Thus (12) is a finite path-run calculation, not an
interpolation from the totals.

## 4. Summing the branch table

For two interior branch vertices, there are `n-4` pairs with `m=1`, `n-5`
pairs with `m=2`, and `(n-5)(n-6)/2` pairs with `m>=3`.  Their contribution
is

```text
I_n=(n-4)A+(n-5)(B+2)+{(n-5)(n-6)/2}B
   =4n^4+4n^3-150n^2-47n+1306.                        (13)
```

On one boundary side, the cases in (12) sum, for `n>=8`, to

```text
S_n=C+D+A+(D+1)+(n-6)E-(n-8)
   =10n^3+44n^2-141n-538.                             (14)
```

The last subtraction counts the deep pairs `m>=3,e>=4`.  There are two
boundary sides, and the double-boundary pair contributes `G`.  Therefore

```text
Q_n=I_n+2S_n+G
   =4n^4+24n^3-58n^2-289n+325.                        (15)
```

Direct evaluation at `n=7` agrees with (15), while `n=4,5,6` give the three
exceptions in (2).  Adding (1) proves (3).  Taking finite differences at the
first stable rank gives (4)--(6).

## 5. Exact certificate

The deterministic verifier generates every one-cycle theta path template,
chooses all core positions in `[n+2]`, and generates both forest shapes in
(7) without duplication.  It checks the forced-chord criterion, every
branch entry in (12) and its length-two analogue through core size `n=14`,
and the exact totals (1)--(3).  The first rows are

```text
n                    4     5     6      7       8       9
Q_n                444  2715  6872  13296   22973   36766
P_n                136   678  1508   2620    4108    6020
F_n                580  3393  8380  15916   27081   42786.
```

The command and exact scope are recorded in
[`terrain_theta_two_vertex_forest_v1.md`](../../../results/type-a-pretorsion-combinatorics/terrain_theta_two_vertex_forest_v1.md).

## Canonical implications

- Add the quartic two-vertex genus-one decoration theorem and the positive
  lift identity (9).
- Record the stable Newton positivity for the first three core-decoration
  strata as evidence for a fixed-decoration skeleton hierarchy.
- Continue with a structural recurrence in the number of off-core vertices,
  rather than another unrestricted genus-one census.

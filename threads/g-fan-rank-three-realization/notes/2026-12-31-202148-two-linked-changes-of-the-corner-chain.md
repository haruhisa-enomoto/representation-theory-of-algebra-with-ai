# Two linked changes of the corner chain

Date: 2026-12-31T20:21:48+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

These constructions give the last eight positive decisions in the
[incidence certificate](../../../results/g-fan-rank-three-realization/path-profiles.md).
Use the basic multiplication (1), **without** any of its three changes,
in the [two-vertex note](2026-12-31-201919-columns-and-rows-of-a-two-vertex-algebra.md).
In particular the vertices are i,j,k. Keep the ray names of the
[short-path note](2026-12-31-200809-opposite-pairings-and-short-path-realizations.md).

## Joining a column back to a row

Use any of three starting algebras.

* For the single case use the basic column and the simple row at i.
* For the both case use the basic column and the reverse basic row.
* For the small case keep only b₁,b₂, t, x₁, z₁,z₂ and the simple
  row at i, with the surviving products from (1). Thus Y and h are
  absent. This is the one-way configuration of the chain-gluing note.

Write n for the primary vector of N_i, so N_i=kn or has basis n,nh.
Write B=A_{ki}. Choose d=1 or 2 and enlarge B by w₁,…,w_d. Add
a new loop r at i. The new products are

    x₁ n=r,      z_s n=w_s,      b_s r=w_s      (s=1,2),

where w₂ is zero for d=1. If d=2 add two more loops q,v at k and

    tq=v,     q b₁=w₁,     v b₁=w₂,     t w₁=w₂.

All remaining products with new radical elements are zero.

To verify associativity, first consider the two-vertex algebra
on i,k. Products through B that were nonzero before are unchanged,
and those involving w_s and the opposite arrow space are zero.
The new actions commute since t b₁ r=t w₁=w₂ and q,v kill the
w_s. The action of tq on b₁ is exactly v b₁. The column and row
are still modules via the quotient by the new elements. Their new
product into the two-vertex algebra is bimodule-linear. In particular
b_s x₁ n=b_s r=w_s and t z₁ n=t w₁=w₂, while y_s z_l n is zero
in either association. On the right all nonidentity products landing
in N_i are multiples of nh, annihilated by the new pairing. The
other products in the row land in N_k and are also annihilated.
Finally, the image of the pairing kills the column and row, as
required since their product in the reverse order is zero. This
proves associativity. All products of sufficiently many radical
elements vanish by the displayed rules.

## The two changed pieces

The new cross elements belong to the ki block. Other new products
either have diagonal output or a ki output. Thus only the orthants
with k positive and i negative can change. In each unaffected orthant
the old cross arrays and the old operations on them remain available
and the old matrices stay indecomposable. This follows also by
reduction to the old algebra. In the small case the four unaffected
pieces are 0s at i positive on k,j, vs at j negative on k,i,
00 at k negative, and 0s at j positive on k,i. For the other two
cases the unaffected pieces are the basic ones of the two-vertex note.

At k positive on j,i the base piece is ul, with the first branch
Z and second B. At i negative on j,k use the opposite. Its first
branch is N_i and second is the reverse of B. The base piece is
sr in the small and single cases or Lr in the both case. Perform
the following subdivisions in the two pieces simultaneously.

| d | k positive, j then i | i negative, j then k |
| --- | --- | --- |
| 1 | PB at F=201 | BK at D=102 |
| 2 | BD at 203 | BF at 302 |

These are the **same boundary subdivision** as seen in the two
orientations. In particular there is no requirement to rotate or
reglue unrelated pieces along that boundary.

## Verification at k positive

The base representatives are

    A=z₁,    B=b₁,    C=[z₁ z₂],    D=[b₁ b₂],    H=[z₂ b₁].

For shift-one Hom from one matrix to another use the row and column
changes in §4 of the short-path note. When d=1 a target with b₁
fills any w₁ entry by using r on the negative side. A target with
z₁ fills it by n. This leaves only the old pair B to P, where w₁
is missing. Its reverse is automatic. The missing space is
one-dimensional. When d=2 a target with z₁,z₂ fills both entries
by n, and one with b₁,b₂ does so by r. H fills both by b₁r and
z₂n. A single positive target row without these entries uses q,v
on b₁ in the source, which also fills both. For a source D and
target B the second column w₂ is missing since q,v kill b₂ and
the target b₁ gives only w₁. This is the only failure. In particular
D to H is covered independently in both columns. No new operation
used for the additional entries changes the old arrays.

Thus exactly the edge specified in the table has a one-dimensional
shift-one Hom in one direction and none in reverse. The relevant
pairs in this argument are just those occurring in the old ul cones.
The tests for targets with no positive term always have zero array.

## Verification at i negative

Write y₁,y₂ here for the reversals of b₁,b₂, and x for the reversal
of n. The primary columns of the second branch in the sr or Lr
matrices are y₁, (y₁,y₂)ᵗ or (y₂,y₁)ᵗ, the last occurring in T,U.
The left action of r sends y_s to w_s. The cross action of the
reversed Z on x produces the same w_s. For d=2 the right actions
of q,v send y₁ to w₁,w₂ independently and kill y₂.

For d=1 the left action supplies every new entry when the source
has a second-branch column with a nonzero y₁ component. The only
remaining source with such a negative term is the stalk K. Its
positive neighbors are B and H. H has x and gives w₁ by the
cross action, but B omits it. Thus the only lost edge is BK.

For d=2 a target with x in its only positive row supplies both
entries by the cross action. This includes A,H and C if present.
U has x in both independent rows and gives the same conclusion.
For T the first row has x and the second has y₁, so use the cross
action and the right actions q,v in succession. Target B has y₁
and also gives both entries. In maps to P, the old neighboring
sources with a second-branch column use F, and its column y₁,y₂
gives independent entries by r. Finally, for target F, sources F
or T have both y₁,y₂ and so r supplies all the new entries by row
changes. For source B one gets w₁ in both rows by r, and q,v at the
target give w₁,w₂ only in the first row. Exactly the second w₂ is
missing. Thus BF is the only lost edge.

## Completing the fans

In each case the removed edge has a one-dimensional extension space
in one direction. Its nonsplit triangle gives a two-term presilting
middle complex compatible with both endpoints and their common
neighbors by the argument in §5 of the short-path note. It is
indecomposable already on the two-vertex corner. Indeed it can use
only the two vertices of the endpoints. Two distinct summands would
give three compatible summands there on adjoining one endpoint,
and neither endpoint can itself occur because the endpoints are
incompatible. A multiple is excluded by the primitive sum vector.
The homotopy arrays on this corner are the same in the full algebra.
The four new cones are therefore silting cones, and coverage follows
from the boundary subdivision. This proves the stated pieces for
both d and all three starting algebras, over every field.

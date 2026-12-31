# Nested chains for all image lattices of the loop traps

Date: 2026-12-31T19:13:39+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

For r≥2 let Λ_r be the loop trap. Its quiver has an arrow u→v and
a loop x at v. The relations kill x^r and the path u→v followed
by x. Over any field, L_I(Λ_r) admits a partition into saturated
chains whose rank intervals are linearly ordered by containment.
Consequently it is strongly Sperner with unimodal profile. Its
coefficients satisfy the strict reverse of BH-I at every inner pair,

    a_i < a_(2r+1−i)                  (1 ≤ i ≤ r).

## Coordinates

By the [rooted circuit table](2026-07-20-173743-extreme-transfer-looptrap-acyclicity.md)
in §3, the simple at u is independent. For a v-chain of length j
let M(j) denote the module on v alone, and N(j) the module with the
extra one-dimensional u-space mapping onto the socle. These are
M_(j−1), N_(j−1) in that table. Either module forces precisely the
shorter M's by singleton implications. Two N's force the N's strictly
between them. There are no further implications needed. Thus

    L_I(Λ_r) = P_r × C_2,

where C_2 is a two-element chain and P_r consists of

    E_h = (h,∅),                            0 ≤ h ≤ r,
    (h,[a,b]),                   1 ≤ a ≤ b ≤ min(h+1,r).

Here h specifies M(1),...,M(h) and the interval specifies the N's.
The order is componentwise, using inclusion for intervals, and rank
is h plus interval size.

## A partition of P_r

First fix a left endpoint a. In coordinates z=h+1 and b the region is

    a ≤ b ≤ z ≤ r+1,       (z,b) ≠ (r+1,r+1),

and rank is z+b−a. Peel this triangle into chains D(a,t) for

    0 ≤ t ≤ floor((r+1−a)/2).

Start with z=b=a+t. Increase z to r+1−t, then increase b to
r+1−t, omitting the excluded corner when t=0. These chains partition
the region since a point lies on layer min(b−a,r+1−z). Their rank
intervals are

    D(a,0)     [a, 2r+1−a],
    D(a,t)     [a+2t, 2r+2−a−2t]   for t≥1.

Write F_a for the first point of D(a,0), namely (a−1,[a,a]).
Use the following chains, concatenating pieces in the indicated order.

| Pieces | Range of indices | Rank interval |
|---|---|---|
| E_0, D(1,0) | | [0,2r] |
| E_1, F_2, D(1,1) | | [1,2r−1] |
| E_a, D(a,0) with F_a removed | 2≤a≤r | [a,2r+1−a] |
| F_a, D(a−1,1) | 3≤a≤r | [a,2r+1−a] |
| D(a,t) | all t≥2 in range | [a+2t,2r+2−a−2t] |

All joins of pieces are covers. In the third row the tail starts
at (a,[a,a]). After F_a in the second and fourth rows the next point
is (a−1,[a−1,a]). Every discarded first point, every D(a,1) and every
empty interval has been used exactly once. This proves the partition,
including the boundary r=2.

## Restoring the independent simple

A chain on ranks [i,j] times C_2 splits into chains on [i,j+1] and
[i+1,j], dropping an empty interval. Take the lower copy followed by
the last point of the upper copy, leaving the rest of the upper copy.

The resulting intervals are nested. Indeed two integral intervals
with centers at distance at most one half are automatically comparable
by inclusion. The three possible centers after splitting are r+1/2 for
rows one and two, r+1 for rows three and four, and r+3/2 for row five.
An interval of the first kind starts at most at 2 and an interval of
the last kind starts at least at 5. Thus the first contains the last
whenever both occur. The same argument before splitting proves
nesting also for P_r.

For a nested chain partition, the sets of ranks covered at least d
times are intervals for every d, giving unimodality. Take m ranks
of maximum sizes, breaking ties arbitrarily. On a chain occupying
s ranks, those s ranks have strictly larger sizes than any rank
outside its interval because all intervals are nested. Therefore
the chosen ranks meet the chain in min(m,s) points. No subset
without an (m+1)-element chain can have more on any chain in the
partition. This proves strong Sperner.

Every chain of L_I has center at least r+1/2 in our partition.
It covers rank 2r+1−i whenever it covers i≤r. For 1≤i<r the long
chain from row three with a=i+1 starts at i+1 and ends at 2r+1−i,
so the inequality is strict. For i=r use the short chain on the
single rank r+1 from row three with a=r.

## Canonical implications

This settles S-I, strong Sperner and unimodality for every Λ_r and
makes the reverse coefficient inequality strict throughout the
nontrivial range. Neither the top-heavy coefficients nor the failure
of distributivity for r≥3 obstructs these Sperner properties.

# Cubic one-leaf decorations of genus-one theta cores

Date: 2026-08-13T14:52:55+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

The first bridge-decoration layer above Claim 32's quadratic theta cores is
again polynomial and positive.

Let `L_n` count connected terrain graphs on `n+1` vertices whose `2`-core is
a one-cycle terrain theta graph on `n` vertices and whose remaining vertex is
a leaf.  Equivalently, `L_n` is the contribution of one-leaf theta
decorations to `[t]J_(n+1)(t)`.  Let `L_n^out` count those for which the theta
core contains both ambient endpoints; equivalently, the new leaf lies in an
internal core gap and the graph is one outer-edge piece.  Then

```text
L_4=56,       L_5=288,
L_n=4n^3+4n^2-64n+28                 (n>=6),          (1)

L_4^out=40,  L_5^out=220,
L_n^out=4n^3-4n^2-40n+36             (n>=6).          (2)
```

Thus the quadratic leafless genus-one skeleton has a cubic first decoration,
with an exact branch-position explanation.  Equations (1)--(2) are
`proved/agent`.

## 1. Leaf-insertion criterion

Let `H` be a one-cycle terrain theta core on `[n]={0,...,N}`.  Choose one of
the `n+1` gaps before, between, or after its vertices, insert a new vertex
`x`, and join `x` to one old vertex `p`.  Call the result `H+(x,p)`.

Since `H` is already terrain-like, only crossing pairs involving the new
edge can violate the terrain implication.  Therefore

```text
H+(x,p) is terrain
iff every core edge crossing {x,p} has its forced outer chord in H+(x,p).
                                                               (3)
```

This is a local test on the three path words in Claim 32.  The new vertex is
a leaf, so no forced chord other than `{x,p}` may be incident with `x`.

By block additivity, adding the bridge `{x,p}` does not change the cycle
defect or the number of Froese--Renken cycles.  Hence every valid extension
in (3) is a genus-one D-cycle terrain graph.  Conversely, deleting the unique
leaf from a graph in the stated stratum recovers its one-cycle theta core and
the insertion data.  Thus the insertion count is exactly `L_n`.

## 2. The branch table

Let `a<b` be the branch vertices of `H`, and use Claim 32's parameters

```text
ell=a,        m=b-a-1,        r=N-b.                 (4)
```

Apply (3) to the explicit path templates (9)--(13) of Claim 32.  Summing
over all cores with the fixed branch pair gives the following table for an
internal new-vertex gap:

```text
branch position                    per-core counts              total
ell,r>0, m=0                       empty                            0
ell,r>0, m=1                       {2n+2,2n+4}                    4n+6
ell,r>0, m>=2                      {2n+2,2n+4,2n+4,2n+6}        8n+16

exactly one of ell,r is zero:
  m=0                               {2n+2,2n+5}                 4n+7
  m=1                               {2n+2,2n+2,2n+3,2n+4}     8n+11
  m>=2, exterior size 1             {2n+2,2n+4}                 4n+6
  m>=2, exterior size 2             {2n+2,2n+2,2n+3,2n+4}     8n+11
  m>=2, exterior size >=3           {2n+2,2n+2,2n+3,
                                      2n+4,2n+4}                10n+15

ell=r=0                             {2n+4,2n+6}                 4n+10.   (5)
```

Here is the direct check behind the linear entries.  Fix one of Claim 32's
path triples and scan the `n-1` internal gaps.  For a gap adjacent to a path
edge, both endpoints of that edge are valid parents.  For any other parent,
the new edge crosses a consecutive segment of one or two of the three path
words; criterion (3) says that the corresponding outer chord must be one of
the two branch edges already in the template.  Each monotone run therefore
contributes its length plus its two boundary parents.  Summing the run
lengths in each explicit path triple gives the per-core multiset in (5).
Degenerate triples are simply omitted.  Reflection gives the other boundary.
This proves (5); it is a finite run count, not polynomial interpolation.

## 3. Summation

For interior branch pairs, Claim 32 gives `n-4` pairs with `m=1` and
`(n-4)(n-5)/2` pairs with `m>=2`.  Their contribution to (2) is

```text
(n-4)(4n+6)+{(n-4)(n-5)/2}(8n+16)
 =4n^3-24n^2-2n+136.                                (6)
```

On one boundary side, the five cases in (5) sum to

```text
(4n+7)+(8n+11)+(4n+6)+(8n+11)+(n-6)(10n+15)
 =10n^2-21n-55.                                     (7)
```

There are two sides, and the double-boundary pair contributes `4n+10`.
Adding (6)--(7) proves (2).

It remains to allow the two exterior gaps.  Claim 32's classification shows
that every one-cycle terrain theta core contains its outer edge `{0,N}`.  If
the new leaf is placed before `0`, criterion (3) permits precisely the two
parents `0,N`: an intermediate parent crosses `{0,N}` and would force a
second edge incident with the leaf.  The same holds after `N`.  Thus every
core has four exterior extensions.  With

```text
u_n=2n^2-6n-2
```

from Claim 32,

```text
L_n=L_n^out+4u_n=4n^3+4n^2-64n+28,
```

which proves (1).  Direct inspection gives the exceptional values at
`n=4,5`.

## 4. Exact certificate

The deterministic verifier applies criterion (3) to every explicit
one-cycle theta template, every gap, and every parent through core size
`n=25`.  It checks each branch entry in (5), the four-exterior-extension
identity, and both cubic totals.  The first rows are

```text
n              4    5    6     7      8      9     10
L_n           56  288  652  1148   1820   2692   3788
L_n^out       40  220  516   932   1508   2268   3236.
```

The command and exact scope are recorded in
[`terrain_theta_one_leaf_v1.md`](../../../results/type-a-pretorsion-combinatorics/terrain_theta_one_leaf_v1.md).

## Canonical implications

- Add the cubic one-leaf genus-one stratum and its outer-piece refinement.
- Continue the genus-one decoration program with rooted terrain-tree
  attachments, using the branch table rather than unrestricted graph census.

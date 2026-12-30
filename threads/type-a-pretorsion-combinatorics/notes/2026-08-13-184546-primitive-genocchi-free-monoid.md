# Primitive Genocchi cycles form a free monoid

Date: 2026-08-13T18:45:46+09:00
Agent: codex
Type: structural bijection and exact positive refinement
Strand: QNEG

## Summary

The terrain model gives every D-cycle a unique factorization into primitive
D-cycles, with genus additive.  Here a D-cycle is **primitive** when its
Froese--Renken terrain preimage contains the edge joining its first and last
vertices.  If

```text
J(x,t)=sum_(n>=1) J_n(t)x^(n-1)
```

is the genus-refined first-kind Genocchi series of Claim 31 and `P(x,t)`
counts primitive D-cycles, then

```text
J(x,t)=1/{1-P(x,t)},        P(x,t)=1-1/J(x,t).       (1)
```

Thus the reciprocal of the first-kind Genocchi series is coefficientwise
positive for an object-level reason.  At `t=1` the primitive numbers begin

```text
1,2,12,120,1728,33552,844560,... .                  (2)
```

This factorization also removes two inessential slots from Claim 37's
genus-one transform: they are exactly the arbitrary genus-zero factors before
and after the unique primitive genus-one factor.  The remaining primitive
formula has three binary-coloured slots and one four-coloured slot.

## 1. Unique outer factorization

Let `G` be a connected terrain graph on the ordered vertex set
`{0,...,n-1}`.  Let `p` be the largest neighbor of `0`.  There is no edge
`{a,b}` with

```text
0<a<p<b.
```

Indeed, such an edge crosses `{0,p}`, so terrain closure forces `{0,b}`,
contrary to maximality of `p`.  Connectedness now shows that `G` is the
one-point gluing at `p` of the two induced connected terrain graphs on
`[0,p]` and `[p,n-1]`.  The first contains its outer edge `{0,p}`.  Iterating
on the suffix gives a unique decomposition

```text
G=G_1 vee G_2 vee ... vee G_r,                       (3)
```

where each standardized `G_i` is connected, terrain, and contains its outer
edge.  Conversely, every ordered one-point gluing of such pieces is terrain,
and (3) is recovered by the same maximum-neighbor scan.

The block-splice calculation in Claim 32 applies to each gluing and gives

```text
cyc(Pi(G))=sum_i cyc(Pi(G_i))-(r-1).                 (4)
```

Every summand on the right is at least one.  Therefore `Pi(G)` is one cycle
if and only if every `Pi(G_i)` is one cycle.  Under the Froese--Renken
bijection, (3) is consequently a unique factorization of a D-cycle into
primitive D-cycles.

Both edge number and `n-1` are additive under (3).  Hence Claim 31's genus

```text
g(G)={|E(G)|-|V(G)|+1}/2
```

is the sum of the genera of the factors.  The ordinary sequence construction
with additive size `|V|-1` and genus now proves (1).

## 2. The hidden reciprocal refinement

Write

```text
p_(n,g)=[x^(n-1)t^g]P(x,t).
```

The first complete primitive genus rows are

```text
n=2: 1
n=3: 2
n=4: 8,4
n=5: 40,65,14,1
n=6: 224,744,552,185,22,1
n=7: 1344,7388,11348,8709,3688,949,126
n=8: 8448,68120,173939,233461,194196,109870,
     43195,11326,1820,177,8.
```

Their row sums are (2).  Equivalently, if `G(x)=J(x,1)` is the ordinary
first-kind Genocchi series, then

```text
[x^k]{1-1/G(x)}=1,2,12,120,1728,33552,844560,... .  (5)
```

Deb--Sokal's proved D-cycle S-fraction specializes to coefficients

```text
alpha_(2k-1)=k^2,        alpha_(2k)=k(k+1).
```

Consequently (5) is algebraically the shifted S-fraction

```text
P(x,1)=x/{1-2x/{1-4x/{1-6x/{1-9x/{1-...}}}}}.      (6)
```

Thus positivity of (5) is also a formal consequence of the classical
continued fraction.  What (3) adds is a canonical interpretation of the
shifted moments as primitive D-cycles revealed by the terrain model.

## 3. Primitive genus zero and genus one

Put `B=x/(1-2B)` and `a=1-B`.  Claim 29 gives

```text
J(x,0)=1/(1-B).
```

Taking the constant term in `t` in (1) therefore gives

```text
P_0(x)=B(x),
[x^(n-1)]P_0=2^(n-2) Cat_(n-2)       (n>=2).        (7)
```

So primitive planar Genocchi cycles are exactly outer-edge terrain trees.

Let `A_1=[t]J` and `P_1=[t]P`.  Expanding (1) to first order in `t` gives

```text
A_1=P_1/(1-P_0)^2,        P_1=a^2 A_1.              (8)
```

Use the positive reduced scheme series from Claim 37,

```text
S(B)=4+B+6B^2+8B^3+8B^4+7B^5
     +6B^6/(1-B)+B^8/(1-B)^3+B^8/(1-B)^4.
```

Then Claim 37 and (8) give the positive primitive factorization

```text
P_1(x)=B^3 S(B)/{(1-2B)^3(1-4B)}.                  (9)
```

The factor

```text
E(B)=1/{(1-2B)^3(1-4B)}=sum_(j>=0)e_jB^j          (10)
```

counts placements of `j` tokens in three binary-coloured word slots and one
four-coloured word slot.  Equivalently,

```text
e_j=8*4^j-(j^2+7j+14)2^(j-1)
   =1,10,64,336,1584,7008,29824,123904,... .        (11)
```

If `s_i=[B^i]S(B)` and

```text
K(m,k)={k/m}2^(m-k)binom(2m-k-1,m-k),
```

then (9) yields the exact positive formula

```text
p_(n,1)=sum_(i+j<=n-4)s_i e_j K(n-1,i+j+3).         (12)
```

The first values, now counting only primitive genus-one D-cycles, are

```text
4,65,744,7388,68120,601111,5157340,43415338,
360621756                                             (n=4,...,12).
```

Comparing (9) with the full formula shows precisely what changed:
Claim 37's two ordinary word slots are the two factors
`J(x,0)^2=(1-B)^(-2)` in (8).  The four coloured slots in (10) are the
intrinsic primitive theta-decoration data.

## 4. Evidence and literature boundary

Direct complete terrain enumeration through `n=6` selects graphs containing
their outer edge and independently gives the first five primitive rows above.
Reciprocal extraction from the complete D-cycle genus census through `n=8`
gives all displayed rows.  The maintained exact implementation of (11)--(12)
is in `lib/python/subcat/terrain_theta.py` and is tested by

```text
bash tools/uv-run pytest -q lib/python/subcat/test_terrain_theta.py
```

The classical D-cycle S-fraction is Deb--Sokal,
arXiv:2212.07232v1, `genocchi_v2c.tex`, lines `4822--4905`.  A targeted local
catalog and exact-sequence search found no prior primitive outer-edge
factorization or genus-refined reciprocal interpretation.  This is a novelty
screen, not a definitive priority claim.

## Canonical implications

- Record the genus-additive free-monoid factorization (1).
- Record reciprocal Genocchi positivity with its primitive terrain meaning.
- Replace the six-slot genus-one endpoint by the intrinsic four-slot
  primitive formula (9), retaining the two exterior slots as the canonical
  sequence envelope.

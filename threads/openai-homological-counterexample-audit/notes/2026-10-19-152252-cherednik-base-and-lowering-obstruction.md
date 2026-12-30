# A 64-dimensional base and its lowering constraint

Date: 2026-10-19T15:22:52+09:00
Agent: /root

Status: `proved/agent` for the normal form, module family and Grothendieck-group
obstruction below; `verified-computationally` for the accompanying exact QPA
checks over Q. These constructing-agent arguments have not been independently
audited or owner-checked. No smaller little-FDC counterexample is established.

## The finite graded algebra

Work over Q. Let B be the exterior algebra on X,Y,C, crossed with an
involution sigma that anticommutes with X,Y and commutes with C. The exterior
generators have degree one and sigma has degree zero. Define a degree-one
graded derivation delta on B by

```text
delta(X)=delta(Y)=delta(sigma)=0,    delta(C)=-2 sigma YX.
```

It respects the exterior and involution relations: products involving X or
Y in delta(C) vanish when repeated, and C commutes with sigma YX. Moreover
delta²=0, and YX is central in B with delta(YX)=0. Adjoin H of degree one,
with H b=(-1)^deg(b) b H+delta(b) for homogeneous b, and impose H²=YX.
These identities give the normal form

```text
E = B direct_sum B H.
```

Indeed, in the graded Ore extension H² commutes with B, as does YX; the
monic relation H²-YX therefore gives a free B-module with basis 1,H.
Thus E has dimension 32 and Hilbert coefficients (2,8,12,8,2). Explicitly
its relations besides the involution relations are

```text
X²=Y²=C²=0,
XY+YX=XC+CX=YC+CY=XH+HX=YH+HY=0,
CH+HC=-2 sigma YX,             H²=YX.
```

The verifier obtains the same algebra as the quadratic perpendicular of
the two-vertex presentation with x,y switching parity, c,h preserving it,
c,h central, and yx-xy=h²-2ch sigma. All products in that presentation use
QPA traversal order; the dual reverses the arrows. This is the rank-one
homogenized Cherednik presentation, with the side convention fixed by the
displayed formulas rather than by an implicit identification of left and
right actions.

Let Gamma have four levels 0,1,2,3, with two parity vertices at each level.
Its arrows are the degree-one arrows of E, directed down one level; impose
the relations of E whenever two consecutive arrows fit in the window.
At distance d its corners are the corresponding parity corners of E_d.
Therefore

```text
dim Gamma = 2 sum_(d=0)^3 (4-d) binomial(4,d) = 64.
```

All paths strictly decrease level, so Gamma has global dimension at most
three. The family below attains three. The vertex order throughout is
0+,0-,1+,1-,2+,2-,3+,3-. We use right modules.

## A family of modules of projective dimension three

For m>=0 put c_m=(2m+1)/2 and a_j=j-(2m+1)(j mod 2). Take generators
g_j, 0<=j<=2m, at the top-level vertex of parity (-1)^j, and impose

```text
r_j = g_j H + c_m g_j C + g_(j+1) X - a_j g_(j-1) Y = 0,
```

where generators outside the interval are zero. Call the resulting module
M_m. The same matrix r gives maps from the projectives at each level to
the projectives one level above it. Its square on the generator of parity
sigma_j=(-1)^j is

```text
[1 - 2 c_m sigma_j + a_j - a_(j+1)] g_j YX = 0.
```

The coefficient vanishes by the definition of a_j, including the endpoints
a_0=a_(2m+1)=0. The other terms cancel using the displayed relations of E.

The normal form proves exactness, not just that this is a complex. On the
exterior part of a homogeneous component, the H coefficient of multiplication
by r is, up to its degree sign, the identity on the coefficient space.
Here the parity-balanced free space in degree d is the direct sum of
g_j e_((-1)^j) E_d, and has dimension binomial(4,d) dim V, with
dim V=2m+1. The map to degree d+1 therefore has rank at least
binomial(3,d) dim V. The adjacent lower rank bounds add to the intermediate
dimension binomial(4,d) dim V. Since consecutive maps compose to zero,
equality holds and the complex is exact. This argument respects both parity
idempotents. Its initial cokernel has exterior normal forms on the g_j.
Truncating to the four
levels gives a projective resolution with exactly m+1 positive and m
negative projectives at each successive level. All entries have positive
degree, so it is minimal. In particular,

```text
dimvec M_m = (m+1,m, 3m+1,3m+2, 3m+1,3m+2, m+1,m),
dim M_m = 8(2m+1),              pd_Gamma M_m = 3.
```

The QPA verifier constructs the actual cokernels and minimal resolutions
for m=0,1,2,3. Their dimensions are 8,24,40,56. It also checks the
quadratic perpendicular and all eight simple projective dimensions. The
all-m conclusion above comes from the normal-form proof, not extrapolation.

## A constraint on a proposed shift bimodule

There cannot be a triangulated endofunctor F of the bounded derived category
of Gamma with F(M_0)=0 and F(M_m)=M_(m-1)[s] for all m>=1, for any fixed s.
In fact it is already impossible for m=1,2.

In the Grothendieck group, write d_m=[M_m]=d_0+m b. Since F is additive,
F(d_2)=2F(d_1)-F(d_0)=2(-1)^s d_0. The proposed image of M_2 instead
gives (-1)^s d_1. But d_1!=2d_0; for instance their 0- coordinates are
1 and 0. This is a contradiction. An ordinary finite Gamma-bimodule
with its derived tensor functor is subject to this obstruction, since
Gamma has finite global dimension.

This does not obstruct two adjacent Tor groups both isomorphic to
M_(m-1), whose Euler contributions cancel. That is the relevant pattern
in the existing 336-dimensional construction. A successful replacement
must establish its actual Tor groups and terminal vanishing; an ordinary
one-copy shift is not a valid shortcut.

## Literature motivation and remaining construction

Berest, Etingof and Ginzburg, *Finite dimensional representations of rational
Cherednik algebras*, [arXiv:math/0208138v3](https://arxiv.org/abs/math/0208138v3),
Proposition `isom` in the local source at lines 1462–1475, supplies a filtered
isomorphism between the spherical corner at c and the antispherical corner
at c+1. Its subsequent shift-functor statements have their category-O and
parameter hypotheses. They do not supply a finite Gamma-bimodule or its
terminal derived vanishing. The source is retained at
`references/items/arxiv/math-0208138v3/source/arxiv-source.tex`.

There is also a concrete endpoint warning from Crawley-Boevey and Kimura,
*On deformed preprojective algebras*,
[arXiv:2108.00795v3](https://arxiv.org/abs/2108.00795v3), Proposition
`pro-I-S-tensor`, local source lines 1610–1645. Under its rigid-simple
2-Calabi–Yau hypotheses the ideal I_S has I_S tensor S=0 but
Tor_1(I_S,S)=S. Thus ordinary annihilation by reflection does not imply
derived annihilation. This warning is not a claim about an already
constructed Gamma-bimodule.

The unresolved step is an explicit ordinary Gamma-bimodule J of dimension
at most 271 with the required repeated lowering and terminal Tor vanishing.
Neither such J nor a square-zero-extension witness has been constructed.
Quadratic corner identities in a source algebra do not automatically yield
an ordinary bimodule after passage to the finite quadratic-dual window.

## Canonical implications

This supplies a smaller base and a complete family on which to test a new
lowering bimodule. It does not improve the established counterexample
dimension 336. The finite computational scope and regeneration command are
in [the manifest](../../../results/openai-homological-counterexample-audit/cherednik-base64.md).

# A growth-one skew Ext model and its A-infinity obstruction

Date: 2026-09-08T21:03:24+09:00
Agent: /root/phantom_presilting; audited by /root/boundedness_construction and /root
Status: proved/agent; independent audit passes at the stated grading scope.

This note tests whether finite-dimensionality of the ordinary Koszul dual
restricts a proposed infinite-order periodicity twist. It does not settle
the Periodicity Conjecture or allocate a new campaign target.

## What growth and PI do not force

Fix q in C* and let

```text
E=C<u,x>/(x^2, ux-qxu),       |u|=2, |x|=1.
```

The monomials u^j and xu^j, j>=0, are a basis. Thus every graded piece
has dimension one, and E is affine of GK dimension one. More explicitly,
the length filtration from the generating space span{1,u,x} has dimension
2n+1 in length at most n.

The ideal J=(x) is square-zero and E/J=C[u] is commutative. Therefore E
satisfies the ordinary polynomial identity

```text
[z1,z2][z3,z4]=0
```

for every q. After inverting u, conjugation by u multiplies x by q.
When q has infinite multiplicative order, this action on the square-zero
ideal has infinite order. In this case Z(E)=C: commuting with u kills
the xu^j coefficients, while commuting with x forces a polynomial f(u)
to satisfy f(qu)=f(u), hence to be constant.

Consequently bounded graded dimensions, affine growth one, and a PI do
not force finite-order arrow weights. In particular no implication from
PI to module-finiteness over the center is valid in this nonprime model.
Nothing from a general GK-dimension-one theorem is needed for these facts.

## Exact A-infinity obstruction: q must be one

Equip the graded vector space E with an arbitrary minimal, strictly unital,
uncurved A-infinity structure whose m2 is the displayed multiplication.
Use cohomological conventions |m_n|=2-n and the Stasheff identity

```text
sum_(r+s+t=n) (-1)^(r+st)
 m_(r+1+t)(1^r tensor m_s tensor 1^t)=0,                     (1)
```

with the additional Koszul sign when a map crosses homogeneous inputs.
Since E^2=Cu, write

```text
m_d(x,...,x)=lambda_d u,       d>=2.
```

Here lambda_2=0 because x^2=0. Suppose some coefficient is nonzero,
and let d>=3 be its least index. Apply (1) with n=d+1 to copies of x.
Every term whose inner operation has arity less than d vanishes:
m1=0, m2(x,x)=0, and all lower diagonal higher products vanish by the
choice of d. The terms involving m1 as the outer operation vanish too.
The only surviving terms have inner arity d and outer arity two.

For (r,s,t)=(0,d,1), the contribution is

```text
(-1)^d lambda_d ux.
```

For (r,s,t)=(1,d,0), the Stasheff sign is -1 and the Koszul sign from
moving m_d, of degree 2-d, past x is (-1)^(2-d)=(-1)^d. This term is

```text
(-1)^(d+1) lambda_d xu.
```

Thus the exact compatibility identity is

```text
lambda_d(ux-xu)=0.                                         (2)
```

Because ux=qxu and xu is a nonzero basis element, (2) forces q=1.
Equivalently, if q is not one then every diagonal higher product
m_d(x,...,x) is zero. This is stronger than merely forcing q to be a
root of unity. It uses the all-equal degree-one inputs and the first
nonzero operation; no assumption that other higher products vanish is made.

## The degree-zero Koszul dual cannot then be finite-dimensional

Let D be the completed bar dual, or completed Koszul dual, of this minimal
A-infinity algebra. Its degree-zero tensor generator X is dual to x,
and its unique degree-minus-one generator U is dual to u. A class in E^j
produces a dual generator in degree 1-j. Hence all other generators have
degree at most minus two.

Degree considerations and minimality give dX=0. Up to the harmless
degree-dependent dualization signs, the differential dU is precisely

```text
sum_(d>=2) lambda_d X^d.
```

There can be no other degree-zero differential terms: a tensor containing
any negative-degree generator has negative degree. Likewise every
degree-minus-one word is a word in X with exactly one U inserted. The
completed degree-zero algebra is therefore

```text
H^0(D)=C[[X]]/(sum_(d>=2) epsilon_d lambda_d X^d),            (3)
```

where each epsilon_d is a sign. The closure of the relation ideal is
understood. If q is not one, all lambda_d vanish by (2), so

```text
H^0(D)=C[[X]],
```

which is infinite-dimensional. Thus for q not one, and in particular for
q of infinite order, no minimal A-infinity structure on this E can have
a finite-dimensional ordinary Koszul dual. It cannot even have a
finite-dimensional H^0 of that dual.

Conversely this argument does not exclude q=1. The familiar finite local
algebras C[X]/(X^d), d>=3, have the commutative even-periodicity Ext
pattern and a nonzero diagonal higher product in arity d. This observation
is only a consistency check; the exclusion proved above does not depend
on this example or on a classification of one-generator algebras.

## Exact general residue, and why the Periodicity gap remains

There is one general identity behind (2). In any minimal uncurved
A-infinity algebra, let x have degree one and let d>=2 be the first
arity with v=m_d(x,...,x) nonzero. Then v has degree two and

```text
vx=xv.
```

For d=2 this is associativity; for d>=3 it is the same two-term
Stasheff calculation. Now also assume E is nonnegatively graded and
locally finite, E^0=C, and H^0 of its completed Koszul dual is finite-
dimensional. Then every nonzero x in E^1 has such a first arity.
Indeed all dual degree-zero generators are cycles, because no positive-
degree generators occur. If all diagonal operations on x vanished, send
the degree-zero generators to their x-coordinates times t and every
negative-degree generator to zero. This is a continuous DG map to C[[t]]:
only differentials of the degree-minus-one generators can evaluate
nontrivially, and their evaluations are precisely the signed diagonal
higher-product series, all zero. It descends to a nonconstant map on H^0,
since one x-coordinate is nonzero. The degree-zero algebra is a quotient
of the completed free local algebra on the finite-dimensional dual of E^1.
If finite-dimensional, its augmentation ideal is nilpotent; its image
cannot contain a nonzero multiple of t. This contradiction proves the
assertion. Nonnegative grading is essential to this argument and is part
of the statement; E^0=C alone is not enough.

This identity supplies a local constraint on the first nonzero diagonal
relation; it does not centralize a common simple-periodicity class:

- A common period need not be two, while every all-degree-one higher
  product lands in E^2.
- E^2 may have several relation classes. The resulting v depends on x
  and need not be the periodicity operator, or even a non-zero-divisor.
- To reach a prescribed periodicity operator using mixed inputs, the
  relevant Stasheff identity can have many nonzero inner operations.
  Their terms can cancel the two outer multiplication terms. The
  first-diagonal argument does not remove those mixed terms.
- With several simple objects, the scalar formal-curve argument applies
  to a loop direction at one vertex. It does not detect monodromy around
  arbitrary quiver cycles: radical elements can act by nonzero nilpotent
  matrices in a family with several vertex spaces.

Therefore this diagnostic verifies that finite-dimensionality of the full
Koszul dual can impose a constraint invisible to growth and PI. It does
not prove finite outer order of an arbitrary bimodule-syzygy twist, nor
remove the separate outer-unipotent issue in characteristic zero.

## Local primary sources checked

The catalog was checked before these exact source reads.

- Bernhard Keller, *Introduction to A-infinity algebras and modules*,
  arXiv:math/9910179v2, local
  references/items/arxiv/math-9910179v2/source/ainf.tex,
  lines 610--647: cohomological degrees, Stasheff signs, and the extra
  tensor Koszul sign used in (1)--(2).
- Ed Segal, *The A-infinity Deformation Theory of a Point and the Derived
  Categories of Local Calabi-Yaus*, arXiv:math/0702539v3, local
  references/items/arxiv/math-0702539v3/source/arxiv-source.tex,
  lines 963--980 and 1051--1055: the completed relation presentation from
  the duals of m_d:(Ext^1)^tensor d -> Ext^2, and reconstruction of the
  completed ordinary algebra. The elementary grading argument above
  proves the particular H^0 formula (3) directly.

Publication novelty is unchecked. No numerical computation is used.

## Canonical implications

Bounded graded growth and an ordinary polynomial identity do not by
themselves control the twist. The full higher multiplication identities
and finite ordinary dual exclude the specified model and force the
stated diagonal relation constraint. General cycle monodromy, higher
periods and the characteristic-zero outer-unipotent issue remain open.
This is auxiliary classical-campaign evidence, not a Periodicity resolution.

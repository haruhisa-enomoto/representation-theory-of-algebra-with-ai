# Pure-power covers have a uniform rigidity bound

Date: 2026-09-25T17:17:08+09:00
Agent: /root
Status: proved/agent

This gives the full graded calculation missing from the July 21 cover-family
note. It also closes the pure-power route for arbitrary truncation exponents
and cyclic gradings, rather than only the previously computed cells.

## Statement

Let k be any field, q in k nonzero, s,t>=2, and r>=1. Give

```
R=k<x,y>/(x^s,y^t,yx-qxy)
```

the Z/r grading deg(x)=d, deg(y)=e. Let B be its grading cover: right
B-modules are Z/r-graded right R-modules with degree-preserving maps. For
1<=a<s let M be the lift of R/x^a R whose generator has degree zero.
Set h=min(a,s-a). Then, for j>=1,

```
dim Ext_B^(2j)(M,M)
  = #{(i,b): 0<=i<h, 0<=b<t, i*d+b*e = j*s*d in Z/r}.
```

For j>=0,

```
dim Ext_B^(2j+1)(M,M)
  = #{(c,b): 1<=c<=h, 0<=b<t, b*e = (j*s+c)*d in Z/r}.
```

In particular the first positive nonzero self-Ext degree phi(M) satisfies
phi(M)<=2r-1. This bound is independent of s,t,q and both grading degrees.
For s=r+1, a=1 or r, d=1, e=0, the nonzero positive degrees are exactly
0 and -1 modulo 2r, each of dimension t. The bound is attained there.

## Resolution and degree convention

All modules are right modules. The normal basis of R is x^i y^b with
0<=i<s and 0<=b<t. Multiplication by x^u shifts the x exponent by u,
up to a nonzero power of q. Consequently the right annihilator of x^u
is x^(s-u)R. The minimal graded resolution of M alternates left
multiplication by x^a and x^(s-a):

```
... -> P_2 -> P_1 -> P_0 -> M -> 0,
       x^(s-a)  x^a
```

The generators of P_(2j) and P_(2j+1) have respective degrees
j*s*d and (j*s+a)*d. This states generator degrees directly and avoids
any convention for the sign of an internal shift.

Identify Hom_R(R,M) with M by the image of 1. Precomposing with left
multiplication by x^u acts on this image by right multiplication by x^u.
On M, right multiplication by x^a is zero. Therefore the positive even
cohomology has basis

```
x^i y^b,     0<=i<min(a,s-a), 0<=b<t,
```

and the odd cohomology has basis

```
x^(a-c) y^b, 1<=c<=min(a,s-a), 0<=b<t.
```

The first assertion is the quotient M/(M x^(s-a)); the second is the
kernel of multiplication by x^(s-a). Images and kernels are spanned by
these normal monomials because all nonzero multiplication coefficients
are units. Taking degree-preserving maps selects monomials whose degree
equals the corresponding projective generator degree. In the odd case,

```
(a-c)*d+b*e = (j*s+a)*d
```

is precisely b*e=(j*s+c)*d. This proves both formulas, including all
characteristics and all choices of q.

## Uniform bound

Let T be the additive order of d in Z/r, so T divides r. If T=1, the
odd formula with j=0,c=1,b=0 already gives Ext_B^1(M,M) nonzero.

Suppose T>=2 and write g=gcd(s,T). If g=1, choose 0<=j<T with
j*s+1=0 modulo T. The odd formula with c=1,b=0 gives a nonzero group
in degree 2j+1<=2T-1. If g>=2, the even formula with j=T/g and
i=b=0 gives a nonzero group in degree 2T/g<=T<=2T-1. Thus
phi(M)<=2T-1<=2r-1 in every case.

When s=r+1, a=1 or r, d=1 and e=0, one has h=1. The even condition
is j=0 modulo r, and the odd condition is j+1=0 modulo r. Each
allows all t choices of b, proving the asserted support and dimensions.

## Dominant dimension and the correction

The cover B is self-injective: its indecomposable projectives have simple
socles, and their socle vertices are permuted by translation by the
homogeneous socle degree of R. The module M has simple top, is
indecomposable, and is nonprojective. If d,e generate Z/r, the cover is
connected. Mueller's formula then gives a connected non-self-injective
algebra End_B(B+M) with r+1 simple modules and dominant dimension
phi(M)+1<=2r. Thus growing the truncation exponents at fixed cover size
cannot refute Yamagata by these modules.

The [July 21 argument](2026-07-21-152013-cover-family-theorem.md) displayed
an odd-degree condition j=0 modulo r, then used computations to replace
it by j=-1. Its statement that the discrepancy did not affect the initial
window was incorrect: the former condition would give nonzero Ext^1.
The explicit generator degrees above supply the missing argument. The
previously stated family and numerical profiles remain valid; their proof
no longer depends on the uncorrected sign calculation.

A [finite QPA check](../../../results/yamdom-counterexample/pure-power-cover-formula.md)
compares all 80 self-Ext groups through degree ten in eight varied examples
against the formulas. In particular it tests nontrivial y gradings,
non-generating x degrees, and h>1. It supports the conventions; the
all-field conclusion follows from the proof above.

## Canonical implications

- The cover-family theorem now has a complete all-field proof.
- Every cyclic grading and pure x-power quotient in the stated two-generator
  quantum complete intersection family satisfies phi<=2r-1.
- This closes the entire pure-power construction at fixed r. It asserts no
  bound for arbitrary modules over these covers or for arbitrary
  self-injective algebras with r simple modules.

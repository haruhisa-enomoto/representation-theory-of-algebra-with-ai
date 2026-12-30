# A characteristic-two family with two initial vanishing self-Ext groups

Date: 2026-09-25T17:40:04+09:00
Agent: /root
Status: proved/agent

The construction below gives local symmetric algebras of unbounded dimension
with explicitly controlled rigid modules. Their resolutions remain
four-periodic. Consequently this is progress on the construction method,
not a refutation of Yamagata's conjecture and not a new dominant-dimension
record. No publication-priority assertion is made.

## The algebra from a cyclic functional

Let k be any field of characteristic two and a>=2 an even integer. Set
D=2a+1 and epsilon=(a/2) modulo two. On the degree-D words in k<x,y>,
define a linear functional F by

```
F(x^D) = epsilon,
F(w) = 1 if w is a cyclic rotation of x^(2a)y
         or of x^a y x^(a-1)y,
F(w) = 0 otherwise.
```

The three displayed classes are disjoint. Extend F by zero outside degree D.
For 0<=d<=D define

```
I_d = {u in k<x,y>_d : F(uv)=0 for every v in k<x,y>_(D-d)},
```

and put I_d=k<x,y>_d for d>D. Let A=A_a=k<x,y>/I.
This is an explicit finite presentation by linear subspaces of words;
degrees at most D+1 suffice to generate I.

For any cyclic functional, these kernels form a two-sided homogeneous ideal:
right multiplication is immediate from the definition, and
F(cuv)=F(uvc) proves closure under left multiplication. The induced pairing
F(uv) on A is perfect and symmetric. Thus A is a graded local symmetric
algebra. The functional is nonzero, so A_0=k and A_D=k. A nonzero element
of smaller degree pairs with a positive-degree element, and therefore cannot
belong to the socle. In particular soc(A)=A_D.

## Hilbert function and the rank of x

For 0<=d<=a, a basis of A_d consists of x^d and the d words

```
x^i y x^(d-1-i),     0<=i<d.                         (1)
```

Every word of this length with two or more y's pairs to zero: the two y's
have an intervening gap smaller than a-1, whereas F requires the two gaps
to have lengths a-1 and a.

To check independence, pair the one-y words in (1) with
x^j y x^(2a-d-j), taking a-d<=j<=a. Row i has nonzero entries precisely
at j=a-d+i and j=a-d+i+1. This d by d+1 matrix has rank d. The word x^d
also pairs nontrivially with y x^(a-1)y x^(a-d), against which all the
one-y words vanish. This proves the basis assertion. Perfect pairing gives
the remaining dimensions:

```
H_A = (1,2,...,a+1,a+1,...,2,1),
dim A = (a+1)(a+2).                                  (2)
```

Reversal of words preserves F, hence induces an anti-automorphism of A.
The substitution sigma(x)=x+y, sigma(y)=y also preserves F. For a word
with two y's, only the unchanged term contributes; for a word with one y,
exactly two substitutions of an additional y contribute and cancel. For
x^D there are D contributing one-y words and D contributing two-y words,
which again cancel. Words with at least three y's contribute zero.
Thus sigma is an involutory algebra automorphism.

Write L_x for left multiplication by x. In degree d, 1<=d<=a, its image
has dimension d by (1). Its central map A_a -> A_(a+1) has rank a:
the pairing on its one-y rows and columns is upper bidiagonal with diagonal
entries one, while the nonzero kernel element f in (3) below proves that
the rank is not a+1. By symmetric pairing and word reversal, the ranks in
degrees d=a+2,...,2a+1 are 2a+2-d. Therefore

```
dim xA = a(a+2),       dim ann_r(x)=a+2.
```

The automorphism sigma gives the same ranks for x+y. The calculation of
xf=0 below is independent of this rank argument.

## Four exact annihilators

Define

```
f = x^a + sum_(j=0)^(a/2-1) x^(2j) y x^(a-1-2j),
g = x^a + sum_(j=0)^(a/2-1) x^(a-1-2j) y x^(2j).    (3)
```

Then

```
x f = 0,       f(x+y)=0,       (x+y)g=0,       g x=0. (4)
```

Here is an explicit check of the first two identities. Test their degree
a+1 representatives against words v of length a. For v=x^a, the trace of
xfv is epsilon+a/2=0. For v=x^k y x^(a-1-k), exactly one summand of f
containing y contributes, cancelling the contribution from x^a. For v
with at least two y's every term vanishes by the gap condition above.

For f(x+y)v with v=x^a, the fx part again contributes epsilon+a/2=0,
and the fy part has two contributions equal to one. For v containing
one y at position k, the traces of fxv and fyv are both one exactly when
k=a-1, and both zero otherwise. Words v containing more y's contribute
zero. This proves the first two identities. Reversal proves the other two.

One also has

```
F(f x^a y)=1,          f x^(a+1)=0.                  (5)
```

The first equality follows because only the x^a term of f contributes.
The second is a degree-D identity with trace epsilon+a/2=0. The elements
f,fx,...,fx^a and fx^a y are nonzero in distinct degrees, by the first
equality in (5). Hence dim fA>=a+2. On the other hand, (4) implies that
ann_r(f) contains (x+y)A, whose dimension is a(a+2). Thus dim fA=a+2.
Reversal and the symmetric pairing give dim gA=a+2 as well. All the
inclusions from (4) are consequently equalities:

```
ann_r(x)     = fA,          ann_r(f) = (x+y)A,
ann_r(x+y)   = gA,          ann_r(g) = xA.            (6)
```

## The module and all its self-extensions

Put N=N_a=fA. The basis

```
u_i = f x^i (0<=i<=a),      u_(a+1)=f x^a y
```

has right actions

```
u_i x = u_(i+1) for 0<=i<a,      u_a x=u_(a+1)x=0,
u_0 y = u_1,     u_a y=u_(a+1),  u_i y=0 otherwise.   (7)
```

For completeness, the coefficient of u_(i+1) in u_i y, for i<a, is
detected by multiplication by x^(a-1-i)y and then F. This coefficient
is one when i=0 and zero for 1<=i<a, using the gap condition defining F.
The other actions follow from (4) and (5).

The module N has simple top and is indecomposable. It is nonprojective
because dim N=a+2 is smaller than dim A. Equations (6) give the minimal
resolution, with each label denoting left multiplication:

```
... -> A -f-> A -x-> A -g-> A -(x+y)-> A -f-> N -> 0.
```

In particular Omega^4 N is isomorphic to N. Applying Hom_A(-,N) gives
right multiplication by x+y,g,x,f, in that order. In the basis (7),
their ranks are respectively

```
a, 2, a, 0.
```

Indeed g sends u_0 to u_a and u_1 to u_(a+1), annihilating the other
basis elements; f annihilates N; and the ranks of x and x+y are immediate
from (7). Consequently, for every n>=1,

```
Ext_A^n(N,N) = 0                  if n=1 or 2 modulo 4,
dim_k Ext_A^n(N,N) = 2            if n=0 or 3 modulo 4. (8)
```

Since N=A/(x+y)A, its endomorphisms are determined by the image of u_0
in ker(-.(x+y))=span(u_0,u_(a+1)). Its endomorphism algebra is therefore
k[eta]/(eta^2).

## Why the two rigid parameters are isolated

The preceding family has a useful distinction from a module family with a
continuous isomorphism parameter. For every lambda in k,

```
dim (x+lambda*y)A = a(a+2)       if lambda=0 or 1,
dim (x+lambda*y)A = a(a+2)+1     otherwise.           (10)
```

Indeed, all noncentral multiplication maps have the same ranks as for x.
For the central map A_a -> A_(a+1), order the basis as x^a followed by
the a one-y words in (1). Its trace-pairing matrix has upper bidiagonal
one-y block B with diagonal and superdiagonal entries one. Its upper-left
entry is epsilon+lambda; its top row outside that entry is
1+lambda*e_0, and its left column is 1+lambda*e_(a-1). Here 1 denotes
the all-ones vector of length a. Since B inverse is upper triangular with
all its entries on and above the diagonal equal to one, the Schur
complement is

```
epsilon+lambda+(1+lambda*e_0) B^(-1) (1+lambda*e_(a-1))
    = lambda^2+lambda.
```

This proves (10). The automorphism x -> x+y exchanges the two exceptional
parameters. Thus the rigid modules occur at isolated drops in the rank
of the presenting multiplication map. The generic parameter family has
a different dimension. This explains how the construction avoids the
usual first-self-extension obstruction from a continuous family of
nonisomorphic modules, and identifies what a longer-orbit construction
would have to change.

## Endomorphism algebras and campaign consequence

Let C_a=End_A(A+N). Mueller's formula and (8) show that C_a is a connected
basic non-self-injective algebra with exactly two simple modules and

```
domdim C_a = 4,
dim C_a = (a+2)(a+3)+2.                             (9)
```

For the dimension, both off-diagonal Hom spaces have dimension a+2
because A is symmetric, while End(N) has dimension two. The simple count
follows from the two nonisomorphic indecomposable summands, whose
endomorphism division quotients are k. The nonzero Hom spaces connecting
them imply connectedness. The finite dominant dimension proves
non-self-injectivity. The increasing dimensions distinguish these basic
algebras up to Morita equivalence.

At a=2 this recovers the characteristic-two form of the twelve-dimensional
rigid-module example, after a linear change of loop generators and a
syzygy. The cases a=4,6,8 give core dimensions 30,56,90, module dimensions
6,8,10, and endomorphism-algebra dimensions 44,74,112. They do not improve
the dominant-dimension-four record.

A [QPA verification](../../../results/yamdom-counterexample/characteristic-two-rigid-family.md)
checks a=2,4,6,8. The all-field, all-parameter, and all-degree assertions
follow from the argument above. The exact obstruction to using this
family against Yamagata is the four-term annihilator cycle (6), not
the size of the algebra or module.

## Canonical implications

- Add this explicit infinite family of local symmetric algebras and rigid
  modules, with complete self-Ext support, at proved/agent level.
- The two-simple dominant-dimension record remains four and the Yamagata
  counterexample campaign remains unresolved.
- Further use of the cyclic-functional method must change the annihilator
  dynamics rather than only lengthen the polynomials f and g.

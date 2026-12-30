# Rigid co-point modules and an obstruction to amplifying them by graded twists

Date: 2026-09-25T19:27:12+09:00
Agent: /root
Status: verified-computationally (the listed finite-field modules);
proved/agent (the graded-twist obstruction)

## A different local symmetric input

Goetz, Kirkman, Moore, and Vashaw, *Some Artin-Schelter Regular Algebras
From Dual Reflection Groups and their Geometry*,
[arXiv:2410.08959v1](https://arxiv.org/abs/2410.08959v1), construct an
AS-regular algebra S whose quadratic dual has the presentation below.
The exact source is
`references/items/arxiv/2410.08959v1/source/geometryPaper.tex`:
lines 732--743 give the presentation; lines 745--800 give its
16-dimensional Frobenius pairing; lines 1380--1400 describe the point
scheme and its permutation. Their standing field hypothesis is
algebraically closed of characteristic zero (lines 178 and 222).

We use the presentation as an input and check the finite-field algebras
directly. The source's characteristic-zero assertions are not being
silently extended to finite characteristic, and no new AS-regular algebra
is claimed here.

Let k be GF(5) or GF(17), and choose i=2 or i=4 respectively, so i^2=-1.
On four loops a,b,c,d at a single vertex set

```
A = k<a,b,c,d> /
    (a^2, b^2, cd, dc, ac+bd, cb+da, ca+bc, ad+db, ab+c^2, ba+d^2).
```

The verifier checks a complete Groebner basis, dimension sixteen, Hilbert
function [1,4,6,4,1], and a symmetric nondegenerate trace normalized on
d^4. Thus these two algebras are local symmetric. Koszulity over these
finite fields is not needed or asserted by the computation.

For b_0 in {i,-i} and c_0 in {1,i,-1,-i}, put

```
f = a + b_0*b + c_0*c + (b_0*c_0)^(-1)*d,
N_f = A/fA.
```

There are eight listed modules over each field. Every one is
eight-dimensional, indecomposable and nonprojective, with an
endomorphism algebra of dimension five. Its minimal resolution has one
copy of A at each step, with linear differentials in a cycle of four
distinct forms. The image of every differential has dimension eight,
and every adjacent product is zero. These finite rank checks certify
the full periodic resolution, not just a vanishing window.

For example, over GF(5), the coefficient vectors of the successive
differentials for N_(1,2,1,3) are

```
(1,2,1,3), (1,3,3,4), (1,3,1,2), (1,2,2,4), repeat.
```

The distinct linear forms also distinguish their cyclic quotients:
an isomorphism between such modules, each with one-dimensional top,
would identify the defining lines in rad(A)/rad(A)^2. Thus the period
is exactly four. The positive self-Ext dimensions are [0,0,2,2] repeated.
Mueller's formula consequently gives two simples, dimension 37, and
dominant dimension four for End_A(A+N_f).

This is an additional input construction at the existing two-simple
record; it does not improve the record or refute Yamagata.

## Why the prospective graded amplifier fails

Give all loops degree one and N_f its generator in degree zero. The
verifier additionally checks the full internal grading in the first
four positive Ext degrees:

| Cohomological degree | Nonzero internal degrees and dimensions |
| --- | --- |
| 1 | none |
| 2 | none |
| 3 | -2: 1, 0: 1 |
| 4 | -4: 1, -2: 1 |

Here an internal-degree-j map from A(-n) takes its generator to degree
n+j in N_f. All ranks are computed in QPA. In particular,

```
Ext^3_(graded A)(N_f,N_f) != 0,
```

where morphisms preserve degree. This class cannot be removed by a
graded Zhang twist: the twisting equivalence of graded module categories
preserves the degree-preserving Ext group. Forgetting grading includes it
as the internal-degree-zero summand of ordinary Ext.

The same obstruction applies to every ordinary tensor product
X=N_1 tensor ... tensor N_r over A^(tensor r), with the factors chosen
from these eight modules over either one fixed field. By the graded
Kunneth formula, tensoring the degree-zero class in Ext^3 of one factor
with identity maps of the others gives a nonzero element of
Ext^3_(graded A^(tensor r))(X,X). Therefore every graded Zhang twist of
this tensor algebra and module still has nonzero third self-Ext.

This rules out an amplifier built only from these modules, ordinary tensor
products, and graded Zhang twists. It does not rule out other modules,
deformations of the algebra, or other operations.

## Evidence and canonical implications

The [verification manifest](../../results/yamdom-counterexample/quadratic-copoint-rigidity.md)
specifies the sixteen checked modules and regeneration command. The
source-faithful QPA verifier checks symmetry, complete annihilator cycles,
fourth syzygies, ordinary self-Ext through degree eight, and the internal
grading through degree four. Its scope is exactly GF(5) and GF(17).

Discrete co-point modules provide another local rigid construction. For
these particular inputs, their degree-preserving third extension is a
durable obstruction to amplification by graded twisting. No new lower
bound for d_k(n) follows.

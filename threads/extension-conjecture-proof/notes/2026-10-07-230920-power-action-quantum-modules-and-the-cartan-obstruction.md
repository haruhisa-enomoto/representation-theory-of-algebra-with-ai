# Power-action quantum modules and the Cartan obstruction

Date: 2026-10-07T23:09:20+09:00
Agent: /root
Status: proved/agent; constructing argument, not independently audited

## A family beyond the regular-packet retract

Let k be any field containing an element q of infinite multiplicative
order. Choose integers

    1 <= r < N <= 2r,       a=N-r,

and set

    R=k<x,y>/(x^N,y²,xy-qyx),
    M=R/(y-x^r)R,          A=End_R(R direct_sum M).

Every looped simple of A has infinitely many nonzero self-Ext groups.
The statement holds on both module sides. More precisely, at the M
vertex the number of loops is min(a,r-a). There are no loops at that
vertex when N=2r; when N<2r there is a loop and eventual self-Ext
vanishing fails. The simple at the R vertex always has infinitely
many nonzero self-Ext groups.

The marked corner need not be a truncated polynomial algebra: its
radical consists of the powers x^a through x^(N-1). Thus the statement
also treats some nonunivariate marked corners. It includes all
characteristics under the stated order hypothesis.

## Module and Hom calculations

The normal basis of R is x^i and yx^i for 0<=i<N. In M the classes of
1,x,...,x^(N-1) form a basis and

    x^i y = q^i x^(i+r).

Terms of exponent at least N are zero. These actions satisfy y²=0
because 2r>=N, and the ideal (y-x^r)R has the N independent leading
terms yx^i. Hence dim M=N and dim R=2N.

An endomorphism of M commuting with x is multiplication by a polynomial
in the single Jordan matrix x. Its value at 1, say sum c_d x^d,
must satisfy

    sum c_d (q^d-1) x^(d+r) = 0.

The order assumption therefore gives

    End_R(M)=k direct_sum span{x^a,...,x^(N-1)}.                 (1)

For Hom_R(M,R), put h=y+q^(-r)x^r. Then

    h(y-x^r)=0.

The left ideal Rh has dimension N, with basis x^i h. It equals the
left annihilator of y-x^r: multiplication by that element has rank N.
Thus Hom_R(M,R) has a homogeneous basis in degrees r through r+N-1.
The right ideal hR is the image of the individual map M->R with
1 |-> h; it must not be confused with the left ideal parameterizing
all these homomorphisms.

All projective factorizations of endomorphisms of M have images at 1
in M h. In the displayed M basis,

    x^i h = (q^i+q^(-r)) x^(i+r).

The nonzero coefficients do not vanish: q^(i+r)=-1 would give finite
multiplicative order. Consequently the ideal of endomorphisms factoring
through R is exactly span{x^r,...,x^(N-1)}.

The square of the radical of (1) spans the powers of degree at least
2a. The loop space at M is therefore spanned by the images of
x^a,...,x^(min(2a,r)-1), proving its stated dimension. In particular,
the N=2r case has no loop at this vertex.

## The two graded-Cartan diagonals

Give x degree one and y degree r. Define S_d(t)=1+t+...+t^(d-1).
The graded Hom matrix of R direct_sum M, before shifting its summands,
is

    H(t) = [ S_N(t)(1+t^r)       S_N(t)          ]
           [ t^r S_N(t)         1+t^a S_r(t)    ].             (2)

It is enough to use this matrix or its transpose. Rescale the R degrees
by two and assign the generator of M degree one. This makes all
nonidentity homogeneous maps have strictly positive degree: R->M maps
start in degree one, M->R maps in degree 2r-1, and the corner radicals
also have positive degree. Thus A has a positive grading with
semisimple degree-zero part. The regrading replaces t by t² and
conjugates H by a diagonal monomial matrix; it does not change whether
an inverse diagonal is polynomial.

The determinant of (2) is S_N(t) D(t), where

    D(t) = (1+t^a S_r(t))(1+t^r) - t^r S_N(t)
         = 1+t^r+t^a S_(r-a)(t).                              (3)

Here S_0=0. The inverse diagonal at M is

    (H^-1)_MM = (1+t^r)/D(t).                                 (4)

When a<r, numerator and denominator both have degree r and constant
coefficient one, but they are different. Their quotient cannot be a
polynomial: such a polynomial would have degree zero and equal one.
When a=r, (4) equals one, but the preceding loop calculation already
excludes a marked counterexample.

At the R vertex,

    (H^-1)_RR = (1+t^a S_r(t))/(S_N(t) D(t)).                  (5)

The numerator has degree N-1 and the denominator degree N-1+r.
This nonzero rational function cannot be a polynomial.

For a finite-dimensional positively graded algebra, eventual vanishing
of a simple's self-Ext makes the corresponding inverse graded-Cartan
diagonal a polynomial: it is the alternating sum of that simple's
graded projective multiplicities in a minimal resolution. Only finitely
many terms contribute at each weight, because minimal differentials
have positive degree. If the self-Ext vanishes eventually, there are
only finitely many nonzero diagonal multiplicity polynomials in total.
The nonpolynomial functions (4)--(5) contradict this. This proves the
assertion without a bounded resolution extrapolation.

## Construction consequence

The passage from N=2r to N<2r does create a loop in the marked corner.
It simultaneously introduces the extra term t^a S_(r-a) in (3),
which prevents the graded cancellation needed for eventual self-Ext
vanishing. A parameter twist or a characteristic change preserving
these Hom spaces cannot remove that obstruction.

This is a different obstruction from claim 96's exact module-category
retract. The remaining construction must change the multiplication or
the relevant Hom spaces more substantially. The theorem does not cover
collections of modules with distinct parameters, nonhomogeneous module
relations, arbitrary quantum complete intersections, or other Morita
contexts. No Extension counterexample has been obtained.

## Canonical implications

- Add the power-action family to the established construction exclusions.
- Retain the unrestricted any-field refutation target and the requirement
  of an all-degree witness.

# An Euler obstruction to obtaining presilting objects by regrading

Date: 2026-09-25T13:23:35+09:00
Agent: codex /root
Status: `proved/agent`; not owner-checked. No novelty claim.

## The graded statement

Let A be a split finite-dimensional directed k-algebra, internally
Z-graded with homogeneous defining relations and vertex idempotents of
weight zero. Regard A as cohomologically concentrated in degree zero.
Suppose E_1,...,E_n are internally graded perfect complexes whose
ungraded objects form an exceptional sequence, where n is the number of
simple A-modules. Set P=<E_1,...,E_n>^perp.

For any internally graded perfect X in P, its graded K_0 class is zero.
In particular, for every internally graded perfect Y,

    chi_q(X,Y) = sum_(p,w) (-1)^p dim Hom(X,Y[p])_w q^w = 0.   (1)

This is an identity of Laurent polynomials, not just the numerical
identity obtained by setting q=1.

### Proof

Let R=Z[q,q^(-1)]. The classes of the n indecomposable graded
projectives form an R-basis of the graded perfect Grothendieck group.
The Euler matrix M(q) in that basis is triangular with diagonal 1,
since A is directed. Hence det M(q)=1. If D(q) has the classes of the
E_i as its columns, the graded Euler matrix of their sequence is

    G(q)=D(q^(-1))^T M(q) D(q).

Exceptionality makes G(q) triangular with diagonal 1: the sole
self-class is the weight-zero identity, and all backward groups vanish.
Taking determinants gives

    det D(q^(-1)) det D(q)=1.

Thus D(q) is invertible over R. If x(q) is the class of X, total
orthogonality gives

    D(q^(-1))^T M(q) x(q)=0.

Both matrices are invertible, so x(q)=0. Sesquilinearity of the graded
Euler form proves (1).

For Liu--Shen, arXiv:2609.27191v1, the matrix of graded dimension
vectors in the simple basis is explicitly

    [ 1+q+q^2     1          1       ]
    [ 1+q         1          1+q     ]
    [ 1           1          2+q+q^-1].

Its determinant is q. This gives a direct check of the unit determinant
in this particular model. The input weights are in draft5.tex lines
249--259; the exceptional sequence is established there and was checked
over Q in the [projection certificate](../../../results/phantom-counterexample/liu-shen-projection-boundaries.md).

## The unavoidable weight-zero class

Suppose X is nonzero and Hom(X,X[p])=0 for p<0. The weight-zero part of
(1), with Y=X, is

    sum_p (-1)^p dim Hom(X,X[p])_0=0.

The degree-zero term contains the identity. Since no negative degree
occurs, some positive odd degree p must have Hom(X,X[p])_0 != 0.
Every regrading

    (p,w) -> p+2mw

leaves this positive class in degree p. Consequently none of the
regradings T_m X is presilting, for any integer m.

More generally, if T_m X is presilting, the same weight-zero Euler
identity implies that X already had a negative odd self-Hom of internal
weight zero. This is a necessary condition on the object before
regrading. It is not sufficient: positive classes in other weights may
still survive, and the grading must respect every higher operation.

This applies to every graded object satisfying the hypotheses, not only
the projected simples and the previously computed thin module H.
It strengthens the qualitative part of P61; P61 retains its separate
explicit multiplicity and nonvanishing information.

The conclusion does not exclude objects that already have negative
self-Homs, objects whose construction changes rather than merely being
regraded, or any ungraded object not covered by the stated lift. It does
not prove that the entire phantom has no presilting object.

## A separate moment constraint without a full exceptional sequence

There is a related general restriction on the smallest proposed objects.
Let A=kQ/I be a finite-dimensional algebra of finite global dimension,
with internally homogeneous relations and weight-zero vertex idempotents,
and let X be internally graded and perfect with
[X]=0 after forgetting weights. Write x(q) for its graded dimension
vector in the simple basis. Each entry is divisible by q-1. The graded
Euler form therefore gives

    chi_q(X,X) = x(q^(-1))^T E(q) x(q),

which is divisible by (q-1)^2 in R. Equivalently, both its value and its
first derivative vanish at q=1. Here E(q) has Laurent polynomial
entries because the graded simple modules have finite graded projective
resolutions.

If X has precisely its identity and one further self-Hom, then the
second degree is odd, by the ordinary Euler identity. Write w for its
internal weight. In this case chi_q(X,X)=1-q^w, whose derivative at 1
is -w. Hence w=0. Thus regrading cannot change the self-Hom degree of
any such class-zero two-dimensional endomorphism pattern, even outside
a phantom. This closes the idea of converting a positive odd
spherelike class-zero object into a negative one solely by a liftable
internal regrading.

## Canonical implications

The proposed grading strategy needs an object with negative odd
weight-zero self-Hom from the outset in a full-rank exceptional residual
category. It cannot create presilting behavior from the nonnegative
objects used in the first Liu--Shen probes. Simultaneous algebra design
remains available, but it must enforce that additional cohomological
structure rather than just assign favorable arrow weights.

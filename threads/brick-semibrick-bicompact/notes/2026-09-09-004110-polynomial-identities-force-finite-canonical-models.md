# Polynomial identities force finite canonical models

Date: 2026-09-09T00:41:10+09:00
Agent: codex
Status: proved/agent

## The algebraic reduction

Let Gamma be a unital k-algebra, J its Jacobson radical, and assume

    Gamma = inverse-limit_n Gamma/J^n,
    dim_k Gamma/J^n < infinity for every n>=1.

The displayed isomorphism is the natural one. Ideals called closed below
are closed for this radical topology. A PI algebra means an algebra
satisfying a nonzero polynomial identity over k.

**Theorem.** If Gamma is infinite-dimensional and PI, it has an infinite-
dimensional continuous prime quotient Lambda which is finite free over
a central copy of k[[t]]. No Noetherian hypothesis on Gamma is needed.

The construction has a useful more general form. Every infinite Gamma
as above has an infinite continuous prime quotient Lambda such that
every nonzero closed two-sided ideal of Lambda has finite codimension.
If Z(Lambda) meets J(Lambda) nontrivially, this quotient is finite free
over a central k[[t]], whether or not Gamma was assumed PI.

The only ring-theoretic literature input is Rowen's theorem that a
nonzero ideal of a semiprime PI algebra meets its center nontrivially.
The topological quotient construction and its application are proved
below. The algebraic reduction works over any field; algebraic closure
enters the canonical-category consequence and the center-k conclusion.

## Topological facts used in the proof

A complete separated inverse limit of finite-dimensional k-vector spaces
is linearly compact. Closed subspaces and Hausdorff quotients remain
linearly compact, and a continuous linear image in a Hausdorff linearly
topologized space is closed. These facts can be seen directly from linear
equations: any family of closed affine linear conditions with the finite
intersection property has a solution. In each finite-dimensional quotient,
the descending affine solution spaces stabilize; their compatible solutions
give a solution in the inverse limit.

In particular, a quotient by a closed ideal is complete for the quotient
topology. A principal ideal c Gamma is closed: it is the image of the
continuous linear map Gamma -> Gamma, x |-> cx. This last fact does not
assert that arbitrary algebraically generated ideals are closed.

A finite-codimensional closed ideal I is open. Indeed, the images of
J^n in the finite-dimensional space Gamma/I form a descending sequence
with intersection zero, by closedness. They eventually vanish, so
J^n is contained in I for some n.

We shall also use the following elementary topological Nakayama argument:

    J^n subset I+J^(n+1), with I closed,
       implies J^n subset I.                              (1)

Multiplication by J shows J^(n+1) subset I+J^(n+2). Repeated substitution
gives J^n subset I+J^(n+r) for all r, and closedness gives (1).

## An infinite quotient with no smaller infinite closed quotient

Consider the closed two-sided ideals I for which Gamma/I is infinite-
dimensional. This set is nonempty. For an inclusion chain of such ideals,
let I be the closure of their union. It is a two-sided ideal.

If Gamma/I were finite-dimensional, I would contain some J^n. The
finite-dimensional quotient Gamma/J^(n+1) sees closure as ordinary linear
span. The images of the chain form an increasing chain of subspaces,
so one member I_alpha already contains the image of J^n. Thus

    J^n subset I_alpha+J^(n+1).

By (1), J^n subset I_alpha, contradicting the choice of I_alpha.
Consequently the closure of every chain union is still in the set.
Zorn's lemma gives a maximal member P. Put Lambda=Gamma/P.

Write K=(J+P)/P. The image of a Jacobson radical under a surjection
lies in the Jacobson radical, and Lambda/K is a quotient of the
finite-dimensional semisimple algebra Gamma/J. Hence

    K=J(Lambda),     K^n=(J^n+P)/P.

Thus Lambda has the same completeness and finite-quotient properties.
The defining maximality of P says that every nonzero closed two-sided
ideal of Lambda has finite codimension, and therefore contains some
power of K.

Lambda is prime as an ordinary ring, not only with respect to closed
ideals. Suppose nonzero two-sided ideals U,V have UV=0. Continuity of
multiplication, first in one argument and then in the other, gives

    closure(U) closure(V)=0.

Both closed ideals are nonzero, so they contain K^a and K^b for suitable
a,b. It follows that K^(a+b)=0. But Lambda/K^(a+b) is finite-dimensional,
contradicting the infinitude of Lambda. This proves primeness.

## A central parameter

Suppose 0 is not equal to c in Z(Lambda) intersect K. The principal
two-sided ideal c Lambda is nonzero and closed. Therefore, for some h,

    K^h subset c Lambda subset K.                         (2)

It follows that Lambda/c Lambda is finite-dimensional, and that the
c-adic and K-adic topologies agree: K^(hm) is contained in c^m Lambda,
which is contained in K^m. In particular Lambda is c-adically complete.

Since Lambda is prime, every nonzero central element is regular on
both sides. The continuous homomorphism

    k[[t]] -> Z(Lambda),     t |-> c

is injective. A nonzero power series is t^r times a series with nonzero
constant term; the latter maps to a unit, while c^r is nonzero.

Choose b_1,...,b_s lifting a k-basis of Lambda/c Lambda. Successive
expansion modulo c gives, for every x in Lambda,

    x = sum_i f_i(c)b_i,     f_i(t) in k[[t]].

Completeness justifies the sums. Hence Lambda is finite over the central
copy of k[[t]]. It is torsion-free over this discrete valuation ring,
by regularity of nonzero central elements, and is therefore finite free
of positive rank.

If Gamma is PI, so is Lambda. Its radical K is nonzero, since otherwise
Lambda=Lambda/K would be finite-dimensional. Rowen's theorem applied
to the nonzero ideal K in the prime PI algebra Lambda supplies the
required c. This completes the algebraic reduction.

## Canonical-category consequences

Now let k be algebraically closed and A finite-dimensional. Let Gamma
be an actual complete basic algebra model, with the finite radical
quotients above, for either of the following categories:

1. Filt_A(S), where S is a subset of a canonical semibrick of a
   bicompact torsion pair;
2. the finite-length part L of the HRS heart of a bicompact torsion pair.

Here an actual model means a k-linear exact equivalence with finite-
dimensional radical-nilpotent Gamma-modules. A versal deformation hull
without this equivalence does not suffice.

**Corollary.** Every continuous PI quotient of Gamma is finite-dimensional.
In particular, if Gamma is PI, it is finite-dimensional. In case 1 the
wide category is then functorially finite. In case 2 the entire HRS
heart is length and the bicompact torsion class is functorially finite.

Indeed, an infinite PI quotient would have a further infinite continuous
quotient Lambda finite free over k[[t]], by the theorem. Inflation of
finite-length Lambda-modules gives a fully faithful exact functor to
finite-dimensional radical-nilpotent Gamma-modules, sending simples to
simples. The
[ordinary-module central theorem](2026-09-08-234848-central-finiteness-forces-finite-canonical-wide-categories.md)
or the
[whole-heart central theorem](2026-09-09-000718-central-finiteness-controls-the-whole-bicompact-heart.md)
excludes this Lambda. For the ordinary-module application, every subset
of canonical labels has open extension-category membership, by Claim 100.
The finite-model consequences are those proved in the same two notes.

There is also a necessary condition on any infinite model Gamma in
either setting. The construction gives an infinite continuous prime
quotient Lambda with every nonzero closed ideal of finite codimension.
Its center meets its radical only in zero, since otherwise (2) would
again contradict the central theorem. Thus Z(Lambda) injects into the
finite-dimensional algebra Lambda/J(Lambda). The center of a prime ring
is a domain, so Z(Lambda) is a finite-dimensional field extension of k.
Algebraic closure gives

    Z(Lambda)=k.

Such a quotient cannot be PI, by Rowen's theorem applied to its nonzero
radical. Thus an infinite canonical model must admit an infinite prime
quotient with center k and with no polynomial identity. This is a
restriction on a possible counterexample, not a proof that no such
model exists.

## Checked literature

Louis Halle Rowen, *On Rings with Central Polynomials*, Journal of
Algebra **31** (1974), 393--426, Theorem 2.10, printed page 400
(PDF page 8). It states that every nonzero ideal of a semiprime PI
algebra intersects the center nontrivially, without a characteristic
restriction. The statement was checked against the source image, not
only OCR. The source begins over an arbitrary commutative coefficient
ring; a nonzero identity over the present field is a proper identity.

The Benson original is
`[local literature archive: r/rowen/on-rings-with-central-polynomials.pdf]`.
The reusable text derivative is
`references/derived/text/rowen-on-rings-with-central-polynomials.ocr.txt`,
and the checked theorem image is
`references/derived/pages/on-rings-with-central-polynomials_p8.png`.
The same author theorem is stated as Theorem A on printed page 369 of
Joe W. Fisher and Louis Halle Rowen, *An embedding of semiprime P.I.-rings*,
Pacific Journal of Mathematics **52** (1974), 369--375,
[publisher PDF](https://msp.org/pjm/1974/52-2/pjm-v52-n2-p06-p.pdf).
The source theorem is literature input; the reduction and categorical
consequences above have evidence status proved/agent.

## Canonical implications

Claim 119 now excludes every infinite continuous PI quotient of an
actual complete canonical model, with no Noetherian assumption. Its
whole-heart conclusion includes mixed extensions. No PI assertion for
an arbitrary canonical model is established, and being finite-dimensional
as the ambient algebra A does not supply that assertion. All four full
campaign targets remain open.

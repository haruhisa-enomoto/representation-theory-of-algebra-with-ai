# Idempotent corners preserve the approximation obstructions

Date: 2026-09-22T22:39:01+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over an arbitrary field, e an
idempotent, and B=eAe. All modules are finite-dimensional left modules.
Write

    E(X)=eX,    L(Y)=Ae tensor_B Y,    R(Y)=Hom_B(eA,Y),
    Q=A/AeA.

The exact functor E has adjoints L and R. Both adjoints are fully
faithful, and EL and ER are naturally the identity. These statements
follow directly from the tensor and Hom adjunctions. No exactness of L
or R is assumed.

## Approximation transport

For any full replete additive subcategory C of mod B, put

    C~={X in mod A : eX belongs to C}.

Then C is covariantly finite if and only if C~ is covariantly finite.
The corresponding assertion for contravariant finiteness also holds.
Consequently

    C is functorially finite  iff  C~ is functorially finite.       (1)

Here are explicit constructions, including the direction needed to
transport an obstruction out of a corner.

Suppose first that f:eX -> C_0 is a left C-approximation. Form the
pushout of the counit L(eX) -> X along L(f):L(eX) -> L(C_0):

    L(eX) -----> L(C_0)
      |             |
      v             v
      X ----------> P.

Applying the exact functor E identifies this square with the pushout
of the identity of eX along f. Thus eP=C_0, so P belongs to C~.
For a map h:X -> Y with Y in C~, factor eh as a f, where
a:C_0 -> eY. The adjoint map L(C_0) -> Y and h agree on L(eX),
so the pushout gives a factorization of h through X -> P. This is
a left C~-approximation.

Dually, given a right C-approximation g:C_1 -> eX, form

    P' = X fiber-product_(R(eX)) R(C_1),

using the unit X -> R(eX) and R(g). Exactness of E gives eP'=C_1.
For a map Y -> X with Y in C~, its restriction factors through g;
adjunction supplies the compatible map Y -> R(C_1). Hence P' -> X
is a right C~-approximation. All objects in these constructions are
finite-dimensional.

For the converse, take a left C~-approximation L(Y) -> Z and apply E.
Every map Y -> C with C in C lifts to L(Y) -> L(C); the latter
factors through Z. Applying E proves that Y -> eZ is a left
C-approximation. A right C~-approximation Z' -> R(Y), tested against
R(C), similarly gives a right C-approximation eZ' -> Y. This proves
each one-sided equivalence, and hence (1).

If W is wide in mod B, E^{-1}(W) is wide in mod A: exactness of E
preserves the kernels, cokernels and short exact sequences in question.
Thus (1) proves, over arbitrary fields,

    every A-wide category is functorially finite
        implies every B-wide category is functorially finite.    (2)

More precisely, any particular non-functorially-finite W in a corner
gives the explicit non-functorially-finite wide category E^{-1}(W)
in the ambient algebra. Conversely a functorially finite W has a
functorially finite inverse image.

## The simple objects of the inverse image

For completeness, this transport has an exact semibrick description.
Assume A is basic and e is the sum of some primitive idempotents.
Let K be the Serre subcategory of modules killed by e and let S_K
be its ordinary simple modules. Define the intermediate extension

    c(Y)=image(L(Y) -> R(Y)),

where the map corresponds to the identity of Y. It is fully faithful,
Ec(Y)=Y, and c(Y) has neither a nonzero submodule nor a nonzero quotient
in K. Conversely any module with both these properties is c(eX):
the counit onto X and unit out of X are respectively epic and monic.
Full faithfulness follows by restricting maps to e; a map with zero
restriction has image in K and is therefore zero, and every B-map
lifts functorially. These are the intermediate-extension facts proved
in [the corner note for the finite-size question](../../brick-conjectures/notes/2026-09-10-215114-corners-and-top-socle-supports.md).

If S is the simple semibrick of W, the simple objects of E^{-1}(W)
are exactly

    c(S) union S_K.                                               (3)

Indeed, a subobject of c(S) belonging to E^{-1}(W) restricts to either
zero or S. The first possibility is excluded by the absence of
K-submodules, and the second by the absence of K-quotients unless
the subobject is all of c(S). Thus c(S) is simple in E^{-1}(W).
Each member of S_K is simple there as well.

Conversely let X be a simple object of E^{-1}(W) with eX nonzero.
Simplicity removes its K-submodules and K-quotients, so X=c(eX).
If eX had a nonzero proper W-subobject Y, the image of
L(Y) -> L(eX) -> X would be an E^{-1}(W)-subobject restricting
to Y, a contradiction. Hence eX is simple in W. The remaining
simple objects are precisely S_K.

Wide subcategories of mod A are length categories, since each strict
internal subobject inclusion increases ordinary module length. It
follows from (3) that, also for an infinite semibrick S,

    E^{-1}(Filt_B S) = Filt_A(c(S) union S_K).                      (4)

In particular the number of simple objects increases by exactly the
number of deleted primitive types. The argument does not assert that
c is exact.

## Bicompact torsion pairs

Let (T,F) be any torsion pair in mod B. Its inverse-image torsion class

    T~ = E^{-1}(T)

has perpendicular torsion-free class

    F~ = {Y : eY in F and Hom_A(Q,Y)=0}.                           (5)

To prove this, a map X -> Y with X in T~ and Y in the right side
restricts to zero. Its image is a K-submodule of Y, and the Hom
condition on Q excludes every nonzero such submodule. In the other
direction, Q and all L(Z), Z in T, belong to T~. Orthogonality to
these modules implies both conditions in (5), by adjunction.

Every Y in F~ embeds by its unit into R(eY): the unit kernel is in K.
Also R(F) is contained in F~, by adjunction. Therefore

    F~ = Sub_A(R(F)),    E(T~)=T,    E(F~)=F,                       (6)

where Sub allows submodules of finite direct sums. The last two
equalities use L(Z) for Z in T and R(Z) for Z in F.

The inverse-image operation preserves and reflects compactness and
cocompactness of torsion classes. In particular it preserves and
reflects bicompactness. Explicitly, if

    T=T_B(M),    F=F_B(N),

then

    T~ = T_A(L(M) direct-sum Q),    F~ = F_A(R(N)).                 (7)

For the first equality, the right perpendicular of L(M) direct-sum Q
is exactly (5). For the second, R is left exact. Applied to a short
exact sequence it expresses R of the middle term as an extension of
R of the subobject by a submodule of R of the quotient. It also
preserves submodules and finite direct sums. Induction on an
F_B(N)=Filt_B(Sub_B N) filtration therefore gives
R(F_B(N)) subset F_A(R(N)). Now use (6); the reverse inclusion follows
from R(N) in F~.

For reflection, E is exact and preserves finite sums, quotients and
submodules. Consequently

    E(T_A(M')) subset T_B(eM'),
    E(F_A(N')) subset F_B(eN').

If T~ or F~ has the indicated finite generator, (6) and the opposite
inclusions give finite generation of T or F respectively. This
proves the separate compactness and cocompactness equivalences.

By (1), T~ is functorially finite if and only if T is. Therefore a
bicompact counterexample to Asai over eAe lifts, by the explicit
modules in (7), to a bicompact counterexample over A. Equivalently,
Asai's assertion for an algebra implies its assertion for every
idempotent corner. No numerical-disjointness theorem or assumption on
representation type is used in this transport.

One can also check the two finite controllers directly. Their cross
Hom vanishes by adjunction. If a finite Y has no map from L(M) direct-sum
Q and no map to R(N), then

    Hom_B(M,eY)=0=Hom_B(eY,N).

The original torsion pair forces eY=0. Thus Y is a Q-module, and
Hom_A(Q,Y)=0 forces Y=0. This verifies the finite common-orthogonal
test without substituting a nonexact intermediate extension for E.

## The strengthened minimal AHS counterexample

Suppose the AHS assertion fails over algebraically closed fields. Choose
a basic counterexample of minimum number n of simple types and then
minimum algebra dimension. The existing
[rank-descent argument](2026-09-08-133640-rank-descent-for-all-wide-ff.md)
gives brick-finiteness of every proper quotient and every finite
algebra model of a proper wide subcategory. Equation (2) now adds
brick-finiteness of every proper nonzero vertex corner: its rank is
strictly smaller than n and it retains the all-wide hypothesis.

Only finitely many bricks of this A have top and socle jointly supported
on a proper subset of its simple types. For each such subset, their
bricks are exactly the intermediate extensions of bricks of the
corresponding corner, by the description of c above. That corner is
brick-finite, and there are only finitely many subsets.

For a nonsimple brick, the top and socle supports are disjoint. A
simple type in both would give a nonzero noninvertible composite
B -> S -> B. Thus all but finitely many bricks have top and socle
supports forming a partition of the entire vertex set into two
nonempty subsets. Some fixed partition consequently occurs for
infinitely many bricks. Their dimensions are unbounded: otherwise
one dimension would contain infinitely many bricks, hence an infinite
semibrick by Claim 6, contrary to the all-wide hypothesis.

This strengthens the structural restriction on a minimal counterexample.
It does not bound the number of bricks with one fixed full-support
partition. In particular it does not prove brick-finiteness or settle
any of the eight campaign targets.

## Canonical implications

Record the approximation and torsion-pair transport as Claim 129 and
strengthen Claim 91 with corners and the top-socle restriction. The
proofs of the transport statements work over arbitrary fields and
are independent of Claims 95, 96 and 128. The simultaneous wide
minimality still uses the previously recorded rank argument, including
its dependence on Claim 96.

The local faithfulness shortcut remains closed: the
[eight-dimensional construction](../../brick-conjectures/notes/2026-09-06-185750-faithful-obstructed-brick-and-quotient-family.md)
has a faithful nonrigid brick with functorially finite homogeneous wide
category. Its infinite family of brick quotients violates the global
all-wide hypothesis, so it is not an AHS counterexample. The new corner
reduction does not turn that failed pointwise implication into a proof.

No computation, data output, manuscript change or full resolution is
claimed. The free-choice campaign remains active.

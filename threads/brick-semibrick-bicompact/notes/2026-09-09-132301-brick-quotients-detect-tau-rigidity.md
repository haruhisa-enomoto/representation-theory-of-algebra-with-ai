# Brick quotients detect tau-rigidity

Date: 2026-09-09T13:23:01+09:00
Agent: codex
Status: proved/agent, using the standard Ext/Fac criterion

## The quotient test

Let A be a finite-dimensional algebra over an algebraically closed field
and M a finite-dimensional module. Then M is tau-rigid if and only if

    Ext^1_A(M,I)=0 for every brick quotient I of M.        (1)

In particular, if M is not tau-rigid, there is an epimorphism from a
single copy of M onto a brick I with Ext^1(M,I)!=0. One may choose I
with the smallest dimension among all quotient modules Q of M having
Ext^1(M,Q)!=0. Such a smallest quotient is automatically a brick.

No functorial-finiteness hypothesis on wide subcategories is needed.
The brick in (1) has endomorphism ring k.

## Reduction from finite sums to one copy

The standard criterion states that M is tau-rigid if and only if
Ext^1(M,N)=0 for all N in Fac(M). The exact source and its assumptions
were audited in
[the quotient-extension note](2026-09-09-131608-quotient-extensions-and-the-all-wide-hypothesis.md):
Mousavand–Paquette, arXiv:2606.27063v2, source lines 445–449, citing
Auslander–Smalø, Proposition 5.8, for the Ext/Fac criterion.

Suppose Ext^1(M,Q)=0 for all quotients Q of a single copy of M.
For an epimorphism M^r -> N, let N_j be the image of the first j
summands. Each N_j/N_(j-1) is a quotient of M. The short exact
sequences of this filtration and the long exact Ext sequences imply
Ext^1(M,N)=0 inductively. Thus testing single-copy quotients is sufficient.
The converse is immediate since they belong to Fac(M).

## A smallest witness is a brick

Assume a quotient of M has nonzero first Ext from M, and choose such a
quotient I of minimum dimension. If I were not a brick, it would admit
a nonzero noninvertible endomorphism a. Both im a and coker a would
be nonzero quotients of I of strictly smaller dimension, hence also
quotients of M. By minimality,

    Ext^1(M,im a)=0=Ext^1(M,coker a).

The exact sequence 0 -> im a -> I -> coker a -> 0 then forces
Ext^1(M,I)=0, a contradiction. Thus every nonzero endomorphism of I
is invertible, as required. This proves (1).

Equivalently, any quotient Q of M admits a filtration whose factors are
brick quotients of M. This follows by applying the same image/cokernel
decomposition recursively to a non-brick Q. The statement concerns
isomorphism classes of quotient modules; it does not assert that every
submodule arising during the filtration is itself a quotient of M.

## Rigid bricks and the reverse extension obstruction

Suppose now k is algebraically closed, B is a rigid brick which is not
tau-rigid, and I is a smallest witness above. Then

    I is a proper brick quotient of B,
    Hom(I,B)=0,
    Ext^1(B,I)!=0.                                      (2)

Properness follows from Ext^1(B,B)=0. If a nonzero map I -> B existed,
its composite with B ->> I would be a nonzero endomorphism of B and
therefore invertible. This would make the proper epimorphism B -> I
injective, a contradiction. This proves (2).

If mod A has no infinite semibrick and dim Hom(B,I)>=2, then also

    Ext^1(I,B)!=0.                                      (3)

Indeed, a chosen epimorphism B -> I and Hom(I,B)=0 satisfy Claim 34's
morphism-pencil hypotheses. If Ext^1(I,B) were zero, its pullback would
be injective and the pencil would produce an infinite semibrick.
More precisely, absence of an infinite semibrick forces every
epimorphism f:B -> I to have noninjective pullback on Ext^1(I,B);
here its target Ext^1(B,B) is already zero. Statement (3) follows.

The finite example in Claim 89 realizes (2)--(3), with both cross
extension spaces one-dimensional and dim Hom(B,I)=2. Hence this
two-way extension obstruction is compatible with all-wide functorial
finiteness. Its presence is not itself a semibrick construction.

## Consequences and limits for the global route

The cofinite tau-rigidity theorem can now be phrased as follows:
an algebra over an algebraically closed field is brick-finite if and
only if only finitely many bricks B admit a brick quotient I with
Ext^1(B,I)!=0. This is an exact reformulation using (1), not a resolution
of AHS. The witness always has dimension at most dim B.

If B is rigid, the witness has strictly smaller dimension. Repeating
the construction whenever the witness is again rigid and not tau-rigid
must terminate, at a tau-rigid brick or at a nonrigid brick. The path
length is bounded by the starting dimension. This supplies no uniform
bound over all starting B and therefore no brick-finiteness argument.

The proof does not identify a smallest Ext witness with a minimum-rank
endomorphism image of the indecomposable tau-rigid module attached to B.
Claims 32–33 provide such image quotients, but an additional argument
would be needed to make one of them detect Ext^1(B,-).

The global task is now a finiteness bound on the source bricks in
these quotient-extension pairs under the all-wide approximation
hypothesis. No such bound is established here. No new computation is
needed, and all four campaign targets remain unresolved at full scope.

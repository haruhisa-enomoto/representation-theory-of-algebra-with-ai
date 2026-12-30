# Torsion pairs with locally finite opposite labels

Date: 2026-12-20T08:51:13+09:00
Agent: Codex, geometry discovery agent in team 20261219.
Status: proved/agent, pending owner check.
Dependencies: thread notes 2026-11-18-113801 (minimum images),
2026-11-18-185351 (reduction at a covered weight), 2026-12-16-032436
(finite perpendicular theorem, finite hearts and idempotent corners).

Let A be a finite-dimensional algebra over an algebraically closed
field. Consider a torsion pair (U,V) of its finite modules. Call
the nonzero members of U whose proper submodules belong to V
the positive labels. Negative labels are the nonzero members of V
whose proper quotients belong to U. Each side is filtered by its
labels, by taking a shortest nonzero submodule in U or a shortest
nonzero quotient in V. All labels are bricks by the image criterion.

Assume the following.

1. Whenever X∈U and [X]=[Y]≠0 one has Hom(X,Y)≠0.
2. In each bounded length there are only finitely many isomorphism
   types of negative labels.

Then the following hold.

* If either side has bounded label lengths the pair is functorially
  finite. A functorially finite pair has both sides bounded.
* Every torsion subclass of U inherits 1 and 2. In particular T(X)
  is functorially finite for each X∈U.
* After restricting to an arbitrary idempotent corner, take as new
  torsion class those modules whose image by the left adjoint to
  restriction belongs to U. This preserves 1 and 2.
* For a functorially finite D⊆U, the torsion class
  (U∩D^⊥)[1] of the heart D^⊥[1]*D satisfies 1 and 2.
* In minimum rank among non-functorially finite pairs satisfying
  1 and 2, U∩{}^⊥Y is functorially finite for every brick Y∈U.
  In particular every proper torsion subclass of U is contained
  in a proper functorially finite torsion subclass. For every
  positive label Y, all sufficiently long labels on both sides
  admit an epimorphism to Y.

## Bounded labels and an integral weak separator

There are only finitely many isomorphism types of U-bricks at
each length. Indeed a brick X there has open orbit in the module
variety of its vector. In a neighborhood of X the dimension of
Hom(X,Y) is one by 1 and semicontinuity. Solving the linear system
by a nonvanishing minor gives a local generator invertible at X,
hence on an open neighborhood. Finiteness follows by noetherianity
(or finiteness of the number of irreducible components).

A nonzero integral weak separator has a covered silting cone.
Here a weak separator is nonnegative on U and nonpositive on V.
Indeed if a separator g were missing, the minimum-image argument
of 2026-11-18-113801 would give infinitely many distinct bricks of
one class with all nonzero proper submodules strictly g-negative
and all nonzero proper quotients strictly g-positive. The argument
uses these signs before shifting g to obtain stability. Each such
brick is a label, by its torsion decomposition and these strict
signs. This contradicts 2 and the preceding finiteness.

Suppose for instance that the positive labels have bounded lengths.
There is a nonzero real weak separator b in positive rank. For
each finite nonempty selection from the two sides, strict separation
of the nonzero vectors is possible. Otherwise an integral sum on one
side equals a nonzero integral sum on the other, by rationality
of finite linear systems, contradicting 1. Use compactness on
the unit sphere. Every negative label has vector of the form

    [S] + Σ m_i [P_i]

where S is a simple submodule and the P_i are the fixed finite
list of positive labels. This follows by filtering the quotient by S.
The m_i at b[P_i]>0 are bounded since b is nonpositive on negative
labels. Impose zero on the remaining [P_i], keep the positive signs,
and impose the nonpositive inequalities on the displayed vectors
that occur, dropping the terms at zero. There are only finitely
many resulting inequalities, so the nonzero solution b gives a
nonzero rational solution and then an integral weak separator.
The case of bounded negative labels follows by the dual vector
argument. This step uses finiteness on that side from 2.

At a nonzero covered weak separator g the torsion pair lies in
the interval between the strict and the weak positive-quotient
torsion classes. Intersect with W_g, its wide semistable category.
This is a finite algebra reduction of smaller rank, preserving and
reflecting functorial finiteness, as in 2026-11-18-185351.
The new torsion-free class is V∩W_g, by decomposing objects of
W_g under (U,V). The pieces both have weight zero and are in W_g.
Condition 1 passes by full exact inclusion. Every new label is an
old label. Indeed any nonzero ordinary U-submodule of a member of
W_g has weight zero and belongs to W_g. Similarly every ordinary
V-quotient of such a member belongs to W_g. Thus 2 passes, as
does boundedness of the indicated side. There are only finitely
many old labels on the bounded side, and old length is bounded on
any bounded new length by the finitely many W_g-simples. Induction
from rank zero proves functorial finiteness. Conversely any positive
label of a functorially finite pair is a quotient of a fixed finite
generator, and dually for the other side, proving the converse.

## Three operations

Shrinking U to a torsion subclass U' preserves 1. A negative label
for U' is either in U or in V. A mixed torsion decomposition would
give a nonzero proper quotient in V, impossible since that quotient
would belong to U'. In the V case it is already a negative label
for U. In the U case use the finiteness for U-bricks. Thus 2 passes.
Every positive label for T(X) is a quotient of X, since it receives
a nonzero map from X and such a map must be epic. The bounded-label
theorem now gives the assertion for T(X), X∈U.

Write e for restriction to a basic idempotent corner, with fully
faithful left and right adjoints L and R. The class U' defined by
LX∈U is torsion by right exactness. For X∈U', write
(LX)^⊥=Sub J by the preceding paragraph. Then X^⊥=Sub eJ by the
second passage in 2026-12-16-032436. Thus T(X) is functorially
finite in the corner, yielding 1 by strict interior chamber weights.
Given a negative corner label Y, take the image M of the map
LY→RY inducing the identity on Y. This has no nonzero subobject
or quotient killed by e, by adjunction. It is a brick by the same
property and eM=Y. Any ordinary V-module Z restricts to an object
of (U')^⊥ by adjunction. Consequently M lies in U or V. Otherwise
its V-quotient restricts to a nonzero proper quotient of Y in
(U')^⊥. If M∈V, any proper nonzero V-quotient is impossible by the
same argument, so M is a negative label. If M∈U use finiteness for
U-bricks. The length of M is bounded at bounded length of Y by LY.
This proves 2 in the corner.

For the finite tilted heart H of D let U'=(U∩D^⊥)[1]. In the
canonical sequence 0→M[1]→Z→P→0 with M∈D^⊥ and P∈D, the torsion
part for U' is the shift of the U-radical of M. Thus Z belongs
to (U')^⊥ exactly when M∈V. For X[1]∈U' of the same nonzero class
as Z, one has [X]+[P]=[M]. By 1 and Hom(P,M)=0 this gives a
nonzero X→M and hence X[1]→Z in H. A negative H-label Z cannot
have both M and P nonzero by the canonical quotient onto P.
If Z=M[1], then M is an ordinary negative label since a proper
nonzero quotient in V would give a proper quotient after shifting.
If Z=P, use finiteness of U-bricks in each bounded ordinary length.
For both cases ordinary lengths are bounded at bounded H-length by
the ordinary cohomologies of the finitely many H-simples. This
proves 2.

## At minimum rank

Suppose U is not functorially finite and the rank is minimum for
1 and 2. Take any brick Y∈U. In H for D=T(Y) the object Y is simple
by 2026-12-16-032436, last section. Delete Y by taking the corner
of the heart algebra at the complementary idempotent. The corner
torsion class of U' is functorially finite by the two passages and
minimal rank. Write it as Fac P, with LP=G[1]∈U'.

Every X∈U with Hom(Y,X)=Hom(X,Y)=0 gives X[1]∈U' with Hom and
first Ext to Y zero in H. The projective presentation criterion
cited in the same last section puts X[1] in the image of L. Thus
X[1] is a quotient of a power of LP. The resulting ordinary map
G^m→X has cokernel in D. In particular X lies in K=T(G⊕Y), a
functorially finite torsion class inside U. Now for any X∈U with
Hom(X,Y)=0, take the quotient by its ordinary D-radical. This is
orthogonal to Y in both directions and hence belongs to K. Thus

    U∩{}^⊥Y = K∩{}^⊥Y,

which is functorially finite by 2026-12-16-032436, since K itself
is a finite perpendicular satisfying 1. For a proper torsion subclass
of U, decompose an omitted U-object by that subclass. A shortest
nonzero U-submodule of the surviving quotient is a positive label
Y right orthogonal to the subclass. This gives the containment.
Finally, a positive label X with no maps to the fixed positive
label Y remains positive for U∩{}^⊥Y. A negative label X with no
maps to Y remains negative since all proper quotients still have
no maps to Y. Both lengths are bounded by functorial finiteness.
A nonzero map from a longer negative label to Y has image in U by
the proper quotient property, hence is epic as claimed.

## Both oriented tests

Added 2026-12-20T08:59:02+09:00, same provenance and status.
Suppose in addition to 1 that [Z]=[Y]≠0 with Y∈V implies
Hom(Z,Y)≠0. This gives 2 by duality.

Every label in fact satisfies the equal-class tests in both
directions. For a negative label N and [Z]=[N], take a nonzero
Z→N. If this is not an isomorphism, its cokernel Q belongs to
U, and its kernel K has class [Q]. By 1 there is a nonzero
Q→K, giving a nonzero N→Z. Dualize for a positive label P.

It follows that for every negative label N and every X receiving
only monomorphisms or zero from N, evaluation
N⊗Hom(N,X)→X is monic. Dually coevaluation to copies of a
positive label is epic whenever all nonzero component maps
are epic. Indeed apply full-evaluation.md. Its two-copy input uses
the reverse test just proved on N and 1 on proper quotients of N.
For the nilpotence assertion use
the nilpotence test directly in the dual direction on the polynomial
family at N^d, obtaining a filtration by constant quotients N, with
the same triangularity conclusion. In the minimal-kernel step one
may use the torsion-free class V instead of the larger class of
targets, exactly as in the minimum model argument there. The
resulting kernel is a negative label K. Its trace injection follows
since the torsion-free class generated by K is functorially finite
by the dual of the main result here, so K is a wall brick by the
simple-in-the-tilt criterion of 2026-12-16-032436.

The two oriented tests pass simultaneously through a corner deleting
only U-simples. Indeed then U'=eU by the counit argument of
2026-12-16-032436, so Y belongs to the new torsion-free class
exactly when RY∈V. The second corner passage used above applies
to both orientations. The dual corner deleting only V-simples
uses the right-adjoint prescription for the torsion-free class.

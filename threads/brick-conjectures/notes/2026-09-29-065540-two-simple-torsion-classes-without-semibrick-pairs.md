# Two-simple torsion classes without semibrick pairs

Date: 2026-09-29T06:55:40+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Let B be a finite-dimensional algebra over an algebraically closed
field of arbitrary characteristic, and use finite left modules.
Suppose B has two ordinary simple classes and K is a functorially
finite torsion class containing no two-element semibrick. Then:

- Every brick in K is stable for an integral weight and is left
  finite in mod B.
- All torsion classes contained in K are linearly ordered by
  inclusion. Every compact one is functorially finite in mod B.
- Distinct nonsimple bricks in K have nonproportional dimension
  vectors. In particular, at most one brick has any given
  dimension vector.

These conclusions apply to the two-simple models in Claim 61 when
the starting semibrick is both left and right finite and contains a
nonsimple member. They do not prove that K has finitely many bricks.

## Stability stays inside the torsion class

The case K=0 is immediate. Otherwise K contains an ordinary simple,
by taking a simple quotient of any nonzero object. It cannot contain
both ordinary simples, since they form a semibrick pair. Denote its
one ordinary simple by S_1 and the other by S_2. Every object of K
therefore has top supported only at S_1.

A nonsimple brick cannot have an ordinary simple in both its top
and socle: a simple quotient followed by a simple embedding gives
a nonzero noninvertible endomorphism. Consequently a nonsimple
brick X in K has top at S_1, socle at S_2, and dimension vector
(p,q) with p,q>0. Set

    theta=(q,-p),       ell=(1,1).                       (1)

We claim that X is theta-stable, with negative weight on every
nonzero proper submodule.

Functorial finiteness gives an integral silting-chamber weight u
such that

    K=T_u=bar T_u.                                      (2)

Here T_u requires positive weight on every nonzero quotient,
whereas bar T_u allows nonnegative weight. Since S_1 belongs to
K and S_2 does not, (2) gives u_1>0>u_2. Also u(X)>0.
Thus

    u=alpha theta+beta ell,
    alpha=(u_1-u_2)/(p+q)>0,
    beta=u(X)/(p+q)>0.                                 (3)

Every nonzero quotient of an object of bar T_theta consequently
has positive u-weight. In particular,

    bar T_theta subset K.                              (4)

If X is not theta-stable, the
[proper-pair extraction](2026-09-29-053153-rank-two-uniqueness-forces-stability-and-wide-approximation.md)
would give a proper slope-stable submodule C and a proper
slope-stable quotient Q with

    mu(C)>=0>=mu(Q),       mu=theta/ell,
    Hom(C,Q)=0=Hom(Q,C).                                (5)

For clarity, that extraction chooses a submodule of largest slope
and then least length, and a quotient of smallest slope and then
least length. They are slope-stable bricks. A map Q -> C would
give a noninvertible endomorphism of X; slope stability excludes
a map C -> Q.

Every nonzero quotient Y of C has mu(Y)>=mu(C)>=0, by slope
stability, so C belongs to bar T_theta and hence to K by (4).
The module Q belongs to K because it is a quotient of X.
Thus (5) would be a forbidden semibrick pair in K. This proves
the stability claim. Ordinary S_1 is stable for (0,-1).

## Relative maximality identifies a numerical endpoint

We next prove that for the nonsimple X above,

    bar T_theta=T_B(X),
    T_theta=K intersect ^perp X,
    W_theta=Filt_B(X).                                 (6)

Only Hom vanishing is used in these perpendiculars. First,

    K intersect X^perp intersect ^perp X=0.             (7)

Indeed a nonzero object in that intersection has a brick image
of an endomorphism of least nonzero image dimension. The image
retains both vanishings, and stays in K as a quotient. This
would give a brick orthogonal to X, contradicting the hypothesis.

Put L=K intersect ^perp X. For Y in L, take its torsionfree
quotient Z for the torsion pair (T_B(X),X^perp). As a quotient
of Y, Z remains in K and in ^perp X. Equation (7) makes Z zero.
Therefore L is contained in T_B(X). Stability of X gives

    T_theta subset L subset T_B(X) subset bar T_theta.  (8)

Every theta-stable object belongs to K by (4). Distinct stable
objects for the same weight are Hom-orthogonal, so X is the only
theta-stable object up to isomorphism. The semistable category is
a length category with these stable objects as simples. Hence
W_theta=Filt_B(X).

Now take Y in bar T_theta and its quotient Z for
(T_B(X),X^perp). It lies in bar T_theta intersect X^perp.
Its T_theta-torsion submodule belongs to L by (8), and also
to X^perp as a submodule of Z. It is zero by (7). Thus Z is
in bar F_theta, and consequently in W_theta=Filt_B(X).
But a nonzero X-filtered object has a subobject isomorphic to X,
contradicting Z in X^perp. Therefore Z=0, and
bar T_theta=T_B(X).

Finally, for Y in L, its quotient for (T_theta,bar F_theta)
belongs both to L and to W_theta, using (8). It must be zero:
a nonzero X-filtered object has a quotient isomorphic to X,
whereas every object of L has zero Hom to X. This proves all
identities in (6).

The torsion class T_B(X) is compact, being generated by one
finite module. The weight theta is integral. Asai's integral
numerical compactness theorem therefore makes theta rigid and
both numerical torsion classes in (6) functorially finite.
In particular X is left finite. For S_1, the generated torsion
class is the Serre subcategory supported at vertex 1; it is
functorially finite by its finite quotient-algebra model.

We have not identified the torsionfree class generated by X with
bar F_theta: the relative perpendicular in (6) is restricted to
K. No right-finiteness assertion for X is made here.

## Absence of a pair and a chain of torsion classes

The following observation works in any rank and does not require
functorial finiteness. A torsion class K contains no two-element
semibrick if and only if its lower interval [0,K] in the torsion
lattice is a chain.

Every compact torsion class inside K is generated by a finite
semibrick in K. One can use Ringel's theorem, or the constructive
quotient procedure in
[Lemmas 1--2 of the bounded-generation note](2026-09-29-011953-bounded-generation-and-growth-in-brick-chains.md).
The latter retains quotient provenance, so all resulting bricks
remain in K. Under absence of a pair, every nonzero compact
class in this interval is therefore T_B(Y) for one brick Y.

For completeness, T_B(Y) is completely join-irreducible. Every
nonzero map M -> Y with M in T_B(Y)=Filt Fac Y is epic. To see
this, use a filtration of M with factors in Fac Y and take its
first term on which the map is nonzero. The resulting nonzero
map from a quotient of a finite sum of Y to Y is epic, since
some component endomorphism of Y is nonzero and thus invertible.
Consequently every proper torsion class below T_B(Y) is contained
in T_B(Y) intersect ^perp Y, its greatest proper lower class.

The join of two compact classes inside K is again compact,
and hence is T_B(Y) for a brick Y. It cannot be the join of
two proper lower classes, by the preceding paragraph. Thus
one of the two classes equals their join, and compact classes
inside K are comparable. Any two arbitrary torsion classes
inside K are then comparable: otherwise choose a finite module
in each class but outside the other and compare the two compact
classes they generate. This proves the forward implication.

Conversely, if Y,Z form a semibrick in K, then T_B(Y) and
T_B(Z) are incomparable. For example, if Y belonged to T_B(Z),
it could not also belong to Z^perp, the complementary torsionfree
class. Their Hom orthogonality excludes that containment and
its reverse. This proves the characterization.

In the two-simple functorially finite setting, the first part of
this note shows that each singleton generating a compact class
is left finite. Hence every compact member of [0,K] is
functorially finite in the ambient module category.

Finally, nonsimple bricks with proportional dimension vectors
would be stable for the same weight (1), and would therefore
form a semibrick pair if nonisomorphic. This proves the claimed
dimension-vector restriction.

## Sources and remaining scope

For (2) use Asai, *Bicompact torsion classes and conjectures on
brick infinite algebras*, arXiv:2604.04505v1, local
`source/bicompact_tors1_arXiv1.tex`, lines 665--713: silting-cone
weights realize every functorially finite torsion class with
equal strict and weak numerical endpoints. Choosing integral
positive coefficients gives integral u. The integral compactness
theorem used after (6) is at lines 852--914. Algebraic closedness
and arbitrary characteristic are retained. Apply the source's
module-side convention through the opposite algebra as needed.
Lines 1265--1269 also state the finite-semibrick generation
theorem; the proof above instead uses the linked agent construction.

The finite-generator result in
[the preceding note](2026-09-29-064428-finite-generators-for-semibrick-perpendicular-models.md)
makes these conclusions applicable to the reduced two-simple
class in Claim 61. They do not transfer U(A) to the whole
smaller algebra. They also do not make the chain [0,K] finite:
the argument does not exclude noncompact limit classes and
unbounded brick dimension vectors. That remains the precise
obstruction to finishing this reduced case.

## Canonical implications

Strengthen Claim 61's two-simple consequence with stability and
left finiteness of every brick in its reduced torsion class,
and record the chain condition as the remaining finite-versus-
infinite alternative. This is not a proof of brick-finiteness.
The full campaign target remains open.

This constructing-agent proof has not been independently audited
or owner-checked. No computation or data file was produced.

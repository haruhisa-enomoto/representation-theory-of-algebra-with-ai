# Brick geometry in radical square zero and under socle reductions

Date: 2026-09-10T23:32:09+09:00
Agent: /root

Status: proved/agent. This proves a class of cases of the AIMP geometry
questions, not either unrestricted question.

## Statements and source inputs

Write R(A) for the common semistability-region assertion and C(A) for
uniqueness of a brick component in every dimension vector, as defined in
the [quotient note](2026-09-10-232240-quotients-and-corners-in-brick-geometry.md).
The latter assertion concerns reduced varieties over an algebraically
closed field. Modules are right modules. Morita equivalence allows
passage to a basic algebra; when k is not algebraically closed, the
quiver argument below assumes that A is elementary, meaning that all
its simple modules have endomorphism ring k.

**Theorem.**

1. If A=kQ/J^2 is brick-directed, R(A) holds over every field k.
   Over an algebraically closed field, C(A) holds as well. There are
   only finitely many bricks involving at least three simple types,
   and each such brick is uniquely determined by its dimension vector.
2. Over an algebraically closed field, two equal-class bricks X,Y over
   any brick-directed algebra A have a common enlarging region if
   X(rad A)^2=Y(rad A)^2=0. If every brick is annihilated by
   (rad A)^2, then both R(A) and C(A) hold. The region conclusions
   also hold over arbitrary fields for elementary A.
3. Let A be brick-directed over any field, and let K be the sum of the
   socles of all indecomposable projective-injective summands of the
   right regular module. Then K is a two-sided ideal and
   R(A) iff R(A/K). Over an algebraically closed field,
   C(A) iff C(A/K).

The load-bearing literature inputs are from Asai, Iyama, Mousavand
and Paquette, *Brick-splitting torsion pairs and left modularity*,
[arXiv:2506.13602v2](https://arxiv.org/abs/2506.13602v2), local source
`references/items/arxiv/2506.13602v2/source/Second_version,_uploaded_on_arXiv__August_27,_2025_.tex`:

- Lines 437–440 give the arbitrary-field conventions.
- Lines 1025–1037 classify brick-directed connected path algebras as
  Dynkin or the two-arrow Kronecker algebra.
- Lines 1361–1368 prove uniqueness of the dimension vector of a brick
  in a brick-finite brick-directed algebra.

These results concern the same hypotheses used here; the proof below
does not apply the finite-brick uniqueness theorem to an infinite
brick collection. Dynkin path algebras are representation-finite over
every field, as used in the cited hereditary classification.

## Sign quivers and the finite quotient

Let A=kQ/J^2 be brick-directed. A nonsimple brick cannot have a simple
type in both its top and its socle: a simple quotient followed by a
simple-submodule inclusion would be a nonzero noninvertible
endomorphism. Since rad M is contained in soc M, each nonzero vertex
space of a nonsimple brick M is therefore entirely top or entirely
radical. Every nonzero arrow map goes from a top vertex to a radical
vertex. In particular all loops act by zero on every brick.

For a sign assignment sigma:Q_0→{+,-}, keep exactly the arrows from
positive to negative vertices. Call the resulting quiver Q_sigma.
Its path algebra is a quotient of A: unselected arrows are zero,
and there is no composable pair of selected arrows. Inflation is
fully faithful, so kQ_sigma is brick-directed. Every connected
component of Q_sigma is consequently Dynkin or Kronecker.

It follows that there are at most two arrows between any two distinct
vertices in a fixed direction. Form A_0 by killing all loops and
killing one of the two arrows in each parallel pair. Each sign quiver
of A_0 is obtained from the corresponding sign quiver of A by
replacing its isolated Kronecker components by single edges. Thus
every sign component of A_0 is Dynkin.

Every nonsimple A_0-brick comes from a sign quiver, by the top–socle
argument. There are finitely many sign choices and each sign quiver
has finitely many indecomposables. Hence A_0 is brick-finite. It is
also brick-directed, being a quotient of A.

Now let M be an A-brick involving at least three vertex simples.
It annihilates every arrow belonging to a parallel pair. Indeed,
suppose an arrow i→j in such a pair acts nontrivially. In a sign
assignment describing M, i is positive and j negative, so both
parallel arrows belong to Q_sigma. The graph of nonzero arrow maps
of M is connected, since otherwise M decomposes. It has at least
three vertices and meets that parallel pair. Thus its containing
component of Q_sigma has a double edge and at least three vertices,
contradicting the Dynkin-or-Kronecker conclusion.

Consequently all bricks with support size at least three are modules
over the one fixed quotient A_0. There are only finitely many of them.
If two have the same dimension vector, the cited uniqueness theorem
for the brick-finite brick-directed algebra A_0 makes them isomorphic.

This quotient is not being used to transport R or C in general.
What makes the argument valid is that every brick in the support
range under consideration is proved to survive in A_0.

## Regions and components

For equal-class bricks with support size at least three, the preceding
argument gives isomorphism, so their regions agree. For support size
at most two, the
[two-simple-support theorem](2026-09-10-231355-brick-limits-and-two-simple-supports.md)
gives a witness among the two input bricks themselves, over every
field. This proves R(A).

Assume now that k is algebraically closed. First consider a dimension
vector with support size at least three that admits a brick. There
is exactly one brick orbit O of that vector. The brick locus is open.
Every irreducible component containing a brick is invariant under
the connected change-of-basis group, and therefore contains all of O.
Thus O is a dense open subset of each such component, and each is
the closure of O. There is exactly one brick component.

For supports of size at most two, first kill the loops. This ideal
annihilates every brick, so the
[brick-component preservation argument](2026-09-10-232240-quotients-and-corners-in-brick-geometry.md)
applies. There cannot be arrows in both directions between two
distinct vertices: the two length-two modules on opposite arrows
would have nonzero maps in both directions, forming a brick cycle.
There are at most two arrows in the remaining direction. The quotient
on the support is therefore a path algebra on at most two vertices,
with no relations and at most two parallel arrows. Its representation
variety at each dimension vector is an affine space. The identification
with the ambient variety at the zero-extended dimension vector
proves uniqueness of the brick component. This proves C(A).

For part 2, pass to A/(rad A)^2. It is brick-directed and has radical
square zero. If both input bricks are annihilated by (rad A)^2, their
regions and dimension classes are unchanged under inflation, and a
witness supplied by R(A/(rad A)^2) is also an A-witness. If every
brick is annihilated by this ideal, the component-preservation theorem
also transports C in both directions. Over an arbitrary field the
same argument proves the region assertions for elementary A.

## Removing projective-injective socles

We prove part 3 separately; radical square zero is not assumed here.
An indecomposable projective-injective P has a simple essential socle.
If f:P→P' is a map to an indecomposable projective and f is nonzero
on soc P, then f is injective. Since P is injective, this embedding
splits, and indecomposability of P' gives P' isomorphic to P.

Left multiplication on the right regular module is a right-module
map. Applying the preceding observation to its components shows that
it sends each socle occurring in K either to zero or to a socle of
an isomorphic projective-injective summand. Hence K is stable under
left multiplication, and is a two-sided ideal.

If an indecomposable M is not annihilated by K, some element of M
defines a map e_iA→M nonzero on the socle of a projective-injective
P=e_iA. That map is injective and splits, so M is isomorphic to P.
Conversely P is not annihilated by K, since e_i(soc P)=soc P.
Thus the only bricks not inflated from A/K are the finitely many
projective-injective bricks.

Each such brick P is uniquely determined by its composition factors
among all bricks of A. Indeed, if [X]=[P], exactness of Hom_A(P,-)
and Hom_A(-,P) gives

    dim_k Hom_A(P,X) = dim_k End_A(P) > 0,
    dim_k Hom_A(X,P) = dim_k End_A(P) > 0.

If X were a nonisomorphic brick, these maps would form a brick cycle.
Therefore X is isomorphic to P. This argument uses projectivity and
injectivity, not an unproved assertion about arbitrary rigid bricks.

For R, if an input brick is one of these P, the other input is
isomorphic to it, and P itself is a witness. All other equal-class
pairs are inflated from A/K, so a quotient witness works in A.
Conversely an A-witness for a pair of quotient bricks cannot be
projective-injective of the exceptional kind, by the preceding
uniqueness of its dimension class. It is therefore a quotient brick.
This proves R(A) iff R(A/K).

If K removes a simple projective-injective block, dimension vectors
are extended by zero at that deleted type. Its weight coordinate is
unrestricted for every quotient module. Thus the argument also covers
this case; it does not assume K is contained in rad A.

For C, over an algebraically closed field, a dimension class of an
exceptional P has precisely its single brick orbit and hence precisely
one brick component, by the connected-group argument above. In any
other dimension vector, all A-bricks are annihilated by K. The proof
of component preservation in the quotient note applies in that vector:
the open brick locus lies in Rep_(A/K), so the brick components of A
and A/K coincide. A quotient has no brick of an exceptional P's
class. This proves C(A) iff C(A/K).

In particular, any brick-directed algebra that reaches an algebra
with radical square zero by finitely many such socle reductions
satisfies both questions over an algebraically closed field. Ideals
annihilating every brick can be removed between these steps as well.
Over arbitrary fields the same statement for regions applies when
the terminal radical-square-zero algebra is elementary.

## Canonical implications

The radical-square-zero class over algebraically closed fields is
closed positively for both AIMP geometry questions. Over such a field,
a remaining counterexample to the region question must have at least
one input brick of Loewy length at least three;
the earlier result also requires support size at least three. The
socle reduction is a further valid quotient reduction inside the
brick-directed class, beyond ideals annihilating every brick.

The source questions retain their unrestricted algebra scope, and
the region question retains its arbitrary-field scope. No full
resolution, new numbered target allocation, computation, data output
or manuscript edit is claimed by this checkpoint.

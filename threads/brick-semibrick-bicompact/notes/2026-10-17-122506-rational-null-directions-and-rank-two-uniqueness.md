# Rational null directions and rank-two uniqueness

Date: 2026-10-17T12:25:06+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

The [strict-positive corner multiplicity criterion](2026-10-17-120803-corner-multiplicity-forms-and-brick-finiteness.md)
can be extended, under U in rank two, to rational null directions. This
uses actual presilting rays and mutation, not numerical subdivisions of a
fan. It proves a further structural class of the finite-size implication.

## 1. Statement

Let B and R be basic representation-finite local algebras over an
algebraically closed field of arbitrary characteristic, let _R M_B be a
finite bimodule, and put Lambda=[[B,0],[M,R]]. Use the corner multiplicity
form Q from Claim 142. Let

    D(alpha,beta)=(dim V(alpha),dim N(beta))

be the linear dimension map. Suppose there are finitely many nonzero
rational vectors delta_1,...,delta_s in the nonnegative quadrant such that

    D({z>=0 : z!=0 and Q(z)=0})
        subset union_j (R_(>0) delta_j).                    (1)

An empty union is allowed. Then

    U(Lambda) implies brick-finiteness.

In particular this holds whenever Q is positive semidefinite of corank
at most one. If its kernel has a nonzero nonnegative vector, that kernel
is a rational line; if not, the nonnegative zero set is empty.

The general criterion (1) does not require positive semidefiniteness. It
requires the indicated rationality and finiteness of the dimension-image
directions, not just rational coefficients of Q.

## 2. Under U, every brick stratum has Q=1

Fix corner isomorphism types V,N. The framing space
F=Hom_R(M tensor_B V,N) is affine, and G=Aut_B(V) x Aut_R(N) acts with
module isomorphism classes as orbits. For a brick, the orbit has dimension

    dim F+Q-1.

Hence Q<=1. If Q<=0 and a brick exists, the locus of bricks is a nonempty
open subset of F: it is the locus where the kernel of the linear
endomorphism-equation matrix has its minimal dimension one. Each brick
orbit has dimension strictly smaller than F. Finitely many such orbits
cannot cover that open subset. This gives infinitely many bricks of the
same corner types and hence the same dimension vector, contradicting the
brick-discreteness consequence of U in Claim 58.

Thus Q=1 for every brick under U. Its orbit is open in F, so there is at
most one brick for each corner multiplicity vector. This argument does
not assert positivity of Q on strata that contain no bricks.

## 3. Covered rational rays have locally finite fan geometry

We use the rank-two consequences of Claim 65 and the standard
completion/mutation properties of the two-term silting fan.

First, every mixed brick of Lambda under U is stable. Its singleton is a
maximal semibrick, since a nonordinary two-element semibrick is forbidden.
Claim 65 makes its stability cone the relative interior of an actual
one-dimensional presilting cone. If its dimension vector is (u,v), the
stable weight ray is

    R_(>0)(v,-u).                                          (2)

The sign follows from its old simple submodule: the old coefficient of a
stable weight is strictly negative. Two distinct mixed bricks cannot have
the same stable ray, since stable bricks of the same weight are mutually
Hom-orthogonal unless isomorphic.

Second, U implies E-finiteness: otherwise brick-conjectures:5 supplies an
infinite stable semibrick. Thus every nonzero rational weight direction is
covered by the actual fan, after scaling to an integral vector.

At any covered nonzero point theta in rank two, only finitely many fan
rays can meet a sufficiently small neighborhood. If theta is interior to
a two-dimensional cone, this is immediate from the fan intersection
property. Otherwise it lies on a one-dimensional presilting ray. Completing
that summand gives a two-term silting object; its mutation across the ray
gives the other completion. The two adjacent cones are on opposite sides
and their union contains a neighborhood of theta. The fan intersection
property excludes any additional rays in that neighborhood apart from
the common ray itself. These statements concern actual presilting cones,
not arbitrary unimodular subdivisions.

It follows that an infinite sequence of distinct mixed-brick stable rays
under U cannot accumulate at a nonzero rational direction. Integral fan
coverage suffices here; real completeness has not been assumed.

## 4. Compactness of normalized multiplicities

Suppose U holds but there are infinitely many bricks. Ignore the two
ordinary simples. By Section 2, their multiplicity vectors z_n are distinct
nonnegative integer vectors with Q(z_n)=1, so their norms are unbounded.
Choose an unbounded subsequence and then a normalized convergent subsequence:

    z_n/||z_n|| -> z>=0,       ||z||=1.

Homogeneity and continuity give Q(z)=0. All indecomposable corner modules
have positive dimensions, so D(z)!=0. A nonzero null vector cannot have
one entire corner multiplicity block zero, because the remaining form is
an endomorphism-dimension form, strictly positive on nonnegative nonzero
vectors. Thus both coordinates of D(z) are positive.

By (1), D(z) has a rational direction. The stable rays (2), normalized for
example by u+v, therefore accumulate at the nonzero rational direction
perpendicular to D(z). This contradicts Section 3. Hence Lambda is
brick-finite, proving the theorem.

## 5. A semidefinite discriminator beyond strict positivity

Take B=k[y]/(y^3), R=k[t]/(t^3), and

    M=k[t,y]/(t^3,y^3,ty).

Here the rectangle quotient dimensions are F_ij=i+j-1 for 1<=i,j<=3.
For source multiplicities alpha and old multiplicities beta, put

    x_i=sum_(a>=i) alpha_a,       z_j=sum_(b>=j) beta_b.

The corner multiplicity form becomes

    Q=sum_i x_i^2+sum_j z_j^2
      -x_1(z_1+z_2+z_3)-z_1(x_2+x_3)

and has the identity

    Q=(x_2-z_1/2)^2+(x_3-z_1/2)^2
      +(z_2-x_1/2)^2+(z_3-x_1/2)^2
      +(1/2)(x_1-z_1)^2.

It is positive semidefinite of corank one. Its primitive nonnegative null
vector has layer coordinates x=z=(2,1,1), hence corner multiplicities
alpha=beta=(1,0,1) and module dimension vector (4,4). The theorem proves
the finite-size implication for this algebra without claiming that strict
positivity is necessary. It does not by itself decide which side of the
implication holds for this individual algebra.

The null stratum illustrates the scalar-stabilizer issue concretely.
It has V=C_3 direct-sum C_1 and N=C_3 direct-sum C_1, with arrow equation
T F Y=0. There are invertible F satisfying it: match image Y, of dimension
two, with kernel T, also of dimension two. Thus invertible F form a
nonempty open subset of the framing space. After identifying V and N by
such an F, endomorphisms centralize two nilpotent operators Y,T with
T Y=0, Y^3=T^3=0. Their generated algebra is local: every nonconstant
word is of the form Y^a T^b, and all sufficiently long words vanish.
A four-dimensional module over a local algebra has endomorphism dimension
at least two. Upper semicontinuity of endomorphism dimension then shows
that the entire null stratum has no bricks. Its zero value alone is not
an infinite-brick certificate.

## Canonical implications

Strengthen Claim 142 with the rational-null-direction criterion under U
for two local representation-finite corners. This resolves positive
semidefinite forms of corank at most one for the finite-size implication,
without asserting strict positivity or a generic scalar stabilizer.
Remaining gaps include irrational null directions, several independent
null dimension directions, and representation-infinite brick-finite
corners. No computation or data output is involved. The unrestricted goal
remains open.

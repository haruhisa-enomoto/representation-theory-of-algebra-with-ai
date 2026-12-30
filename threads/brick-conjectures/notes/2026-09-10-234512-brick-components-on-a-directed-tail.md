# Brick components on a directed tail

Date: 2026-09-10T23:45:12+09:00
Agent: /root

Status: proved/agent. This closes another class of cases of the
brick-component and common-region questions, not the unrestricted
questions. The example below is brick-directed and lies outside the
reductions of Claim 22.

Work over an algebraically closed field k, in arbitrary characteristic,
with right modules and paths written in traversal order. The exact
AIMP source questions and their different field scopes are recorded in
the [generic-component note](2026-09-10-224353-brick-components-and-maximal-semistability-regions.md).
In particular the common-region question over arbitrary fields is
not claimed to be settled by this argument.

## Parallel arrows followed by an arbitrary directed tail

Let Q have vertices 1,...,l, with m arrows from 1 to 2 and one arrow
from i to i+1 for each 2<=i<l. Let I be any admissible ideal of kQ.

**Theorem.** Every dimension vector for A=kQ/I has at most one brick
component. Two equal-dimension bricks consequently have a common
enlarging semistability region. No brick-directedness hypothesis is
needed for this class. The same conclusions hold for the opposite
algebras.

Write a dimension vector as (d_1,...,d_l). If d_1=0, restriction to
the directed line gives all modules. Its indecomposables are interval
modules, with one-dimensional spaces on an interval and identity
maps there; the relations merely remove intervals that do not satisfy
them. Thus there is at most one brick isomorphism class of a given
vector. The open brick locus, if nonempty, is one orbit and has one
irreducible component, as in the proof of Claim 22.

Suppose d_1>0. Restrict a brick M to vertices 2,...,l and decompose
that directed-line representation into intervals. Any interval summand
not containing vertex 2 has zero space at vertex 2. Extending this
summand by zero at vertex 1 gives a direct summand of M: all arrows
from vertex 1 enter the complementary summand at vertex 2. Such a
summand is impossible since M is indecomposable and d_1>0.
Consequently every interval in the restricted representation starts
at vertex 2, so every arrow map along the tail is surjective. This
includes maps onto zero spaces. If the tail is entirely zero, the
only possible brick is S_1.

Let V be the open subset of Rep_A(d) on which all tail maps are
surjective. We have proved that V contains every brick of this vector.
If V is nonempty, then d_2>=d_3>=...>=d_l.

The tail maps vary in the irreducible smooth variety

    T = product_(i=2)^(l-1) Surj(k^(d_i),k^(d_(i+1))).

A relation starting at a vertex i>=2 is a scalar multiple of the
unique path from i to its ending vertex j. On T its composite is
surjective. If such a relation has d_j>0, then V is empty. If d_j=0,
the relation is automatic.

It remains to consider relations starting at vertex 1. Identify the
m-dimensional space of paths from 1 to j with the initial arrow
space k^m, and let R_j be the subspace of relations in that path
space. Since I is an ideal, these subspaces form an increasing flag
R_2=0 contained in R_3 contained in ... contained in R_l. Choose an
initial arrow basis adapted to this flag. For an initial arrow a_h,
let j_h be the first j with a_h in R_j, if there is one. The entire
set of its path relations is equivalent to

    image(a_h) contained in ker(C_(2→j_h)),

where C_(2→j) is the composite of the tail maps. If no j_h exists,
the initial arrow map is unrestricted.

On T, the kernels of these surjective composites are vector bundles
of constant rank d_2-d_(j_h). The allowed initial arrow maps therefore
form the vector bundle

    direct sum_h Hom(k^(d_1), ker(C_(2→j_h)))

over T, with an unrestricted copy of Hom(k^(d_1),k^(d_2)) for an
arrow with no relation. Thus V, when nonempty, is the total space
of a vector bundle over T. In particular it is irreducible. This
description is valid scheme-theoretically as well: after imposing
surjectivity, the remaining equations are these independent linear
conditions on the initial arrow maps.

The brick locus is an open subset of V. If nonempty it is therefore
irreducible, and, since V is open in the whole representation variety,
only one irreducible component of that variety can contain a brick.
This proves the component assertion. The generic-component lemma
then gives a brick whose region contains the regions of any two
input bricks of this vector. Vector-space duality identifies the
representation varieties of the opposite algebra, proving the
opposite-algebra assertion too.

The interval decomposition used here is elementary linear algebra for
a chain of linear maps: choosing bases adapted to the images and
kernels of its composites decomposes it into strings of consecutive
basis vectors. Applying a relation to a direct summand preserves
zero, so the same decomposition works for representations satisfying
the specified path relations.

## A brick-directed example beyond the previous reductions

Take l=3, m=2 and

    A = k(1 --a,b→ 2 --c→ 3)/(ac).

The basis consists of the three vertex idempotents, a,b,c and bc,
so dim_k A=7. The theorem proves both geometric assertions for A.
We now classify its bricks and prove that A is brick-directed.

For n>=0 let P_n be the Kronecker preprojective of dimension
(n,n+1), with matrices a=[I_n 0] and b=[0 I_n]. Put E_n equal to
its extension to A with one-dimensional space at vertex 3 and
c the last coordinate column. Thus

    dim E_n=(n,n+1,1),       ac=0.

For n=0 this is the interval module on 2→3. For n>=1,
End_A(E_n)=k: restriction to the Kronecker quiver is P_n, whose
endomorphisms are scalar, and the nonzero c forces the same scalar
at vertex 3. Put B=(1,1,1) with a=0 and b=c=1. Then B is the
injective envelope I_3 of S_3 and is also a brick.

**Brick list.** The bricks of A are exactly:

- all Kronecker bricks, supported at vertices 1 and 2;
- S_3;
- E_n for n>=0;
- B.

To prove completeness, the case d_1=0 is the directed-line case.
The case d_3=0 is the Kronecker case. Suppose d_1=p>0 and d_3=r>0,
and put d_2=q. Every brick has c surjective by the theorem. The
open representation scheme with c surjective is smooth of dimension

    D = qr + p(q-r) + pq.

A brick orbit has dimension p^2+q^2+r^2-1. Therefore, with s=q-p,
existence of a brick requires

    0 <= D-(p^2+q^2+r^2-1) = 1-s^2+rs-r^2.

For integers r>=1 this forces r=1 and s in {0,1}. If q=p>=2,
the generic endomorphism dimension in this irreducible open set is
p, so there is no brick. To check this directly, work on the open
set where b is invertible, identify the first two spaces by b, and
diagonalize a. Generically a has distinct eigenvalues 0,lambda_2,...,
lambda_p, with each lambda_i nonzero, while c spans its zero
eigenspace. All p diagonal endomorphisms commute with a, and their
action on c determines the scalar at vertex 3. This describes a
dense open subset: the distinct-eigenvalue condition is nonempty
and open. It cannot coexist with a nonempty open brick locus when
p>=2. When p=q=1 the sole brick orbit is B.

For q=p+1 the module E_p exists. Here D equals the brick orbit
dimension. Every brick orbit in this vector is consequently open
in the irreducible open set V. Two disjoint nonempty open orbits
cannot exist there, so every brick of this vector is E_p. This
finishes the list.

## Directedness and the infinite rigid family

We use the standard Kronecker brick description: preprojectives,
preinjectives and the quasi-simples of the homogeneous tubes. Its
brick-directedness and the absence of maps from regular or
preinjective modules to preprojectives, and from preinjectives to
regulars, are recorded in AIMP, arXiv:2506.13602v2, the hereditary
classification at local TeX lines 1025–1037.

For a source E_i, B, or a Kronecker-supported module, restriction
of a map with target E_n to the first two vertices is injective on
Hom. If these components vanish, the source's surjective c forces
the third component to vanish in the first two cases; in the
Kronecker-supported case that component has zero domain. The source
S_3 is excluded from this statement and is handled separately below.

For the displayed Kronecker matrices, the commutation equations give

    dim Hom(P_i,P_j) = max(j-i+1,0).

This follows by successively equating entries in the two overlapping
identity blocks. Hence E_i→E_j can be nonzero only if i<=j;
E_i→P_j can be nonzero only if i<=j; and P_i→E_j can be nonzero
only if i<j. For the last assertion, i=j would make the restricted
map scalar, and compatibility with the nonzero c forces that scalar
to vanish. Thus among these bricks all noninvertible maps respect
the order

    E_0, P_0, E_1, P_1, E_2, P_2, ... .

No regular or preinjective Kronecker brick maps nontrivially to an
E_i, by restriction. No such brick maps to B either: compatibility
with c=1 in B forces its vertex-2 component to vanish, and then
compatibility with b=1 in B forces its vertex-1 component to vanish.
The same calculation gives Hom(P_i,B)=0. On the other hand
Hom(B,E_i)=Hom(B,P_i)=0, since restriction maps B to the regular
Kronecker brick (a,b)=(0,1). There are no maps from an E_i or B to
S_3, because their c is surjective; maps between S_3 and a
Kronecker-supported module vanish.

These restrictions put S_3 before the displayed chain, then B, then
the regular bricks, and finally the preinjectives, using their
Kronecker order. Every nonzero noninvertible map respects this
acyclic ordering. Thus A is brick-directed.

For n>=1 the E_n are faithful. On their matrices the three vertex
idempotents, the two independent initial arrows, c and the nonzero
path bc give seven linearly independent action operators. They
have Loewy length three, since bc acts nontrivially and rad^3 A=0.
They are rigid as well. The open representation scheme V above is
smooth, and at E_n its dimension equals the orbit dimension.
First-order module deformations modulo infinitesimal changes of
basis are Ext^1_A(E_n,E_n); equivalently the tangent-space sequence is

    0→End_A(E_n)→direct sum_i End_k((E_n)_i)
      →T_(E_n) Rep_A(dim E_n)→Ext^1_A(E_n,E_n)→0.

The two dimensions therefore give Ext^1_A(E_n,E_n)=0.

This does not refute ordinary rigid-brick finiteness. The Kronecker
quotient has its infinite family of nonrigid bricks of dimension
(1,1,0), which remain nonrigid after inflation by the injection on
Ext^1. In particular, the faithful rigid family is not cofinite among
all bricks of A.

Finally A has no indecomposable projective-injective module. The
projectives have dimensions (1,2,1), (0,1,1), (0,0,1), whereas the
injectives have dimensions (1,0,0), (2,1,0), (1,1,1). Also E_1 is
faithful, so no nonzero ideal annihilates every brick. Thus neither
the brick-annihilator reduction nor the projective-injective socle
reduction changes this algebra, and its radical square is nonzero.
The geometric theorem here covers it directly.

## Canonical implications

Arbitrary admissible relations on a parallel-arrow head followed by
a directed tail cannot furnish a counterexample to component
uniqueness over an algebraically closed field. The same class has
the common-region property over that field. The seven-dimensional
example proves that the reductions of Claim 22 do not exhaust the
positive brick-directed cases: infinitely many faithful rigid bricks
of Loewy length three may remain after those reductions.

No unrestricted source question is resolved, and the campaign goal
and allocation counts are unchanged. No computation, data output or
manuscript edit is part of this proof checkpoint.

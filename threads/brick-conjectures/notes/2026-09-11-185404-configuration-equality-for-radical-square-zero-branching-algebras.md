# Configuration equality for radical-square-zero branching algebras

Date: 2026-09-11T18:54:04.482545+09:00
Agent: /root
Status: proved/agent

## The family

Let A=CQ/J², where each vertex of the finite quiver Q has at most one
incoming arrow and at most two outgoing arrows, counting loops in both
degrees. Then the u-ideal and Fhat-ideal in the configuration-space
conjecture coincide, including the original boundary scheme structure.
The same conclusion holds for opposite algebras, finite products, and
Morita equivalents of these algebras.

The degree conditions force the separated quiver to be a disjoint union
of A1, A2 and outward A3 forks, so A is representation-finite. Loops and
oriented cycles in Q are permitted. In particular the theorem includes
both algebras with no projective-injective modules tested in the
[preceding socle-reduction note](2026-09-11-184701-projective-injective-socle-reduction-for-configuration-equations.md).
The theorem is a further family result inside allocation 53, not a full
resolution of its arbitrary representation-finite scope.

## Modules and local almost split sequences

All indecomposables are the simples S_i, the length-two edge modules E_ij
for arrows i→j, and the length-three projectives P_i at vertices with two
outgoing arrows. At such a fork i→j, i→k, the targets j,k are distinct:
two arrows to one target would violate the incoming-degree condition.
One target may equal i, giving a loop. The module P_i has simple top S_i
and radical S_j ⊕ S_k. If i has exactly one outgoing arrow, P_i=E_ij is
projective-injective. Every E_ij is injective, since i→j is the only arrow
entering j. A sink simple is projective.

Completeness follows directly by splitting the radical and a complement
at each vertex of a J²-zero representation. Its separated components are
stars with at most two edges. The classification of two maps with common
source gives only simples, edges and full forks. Gluing the two vertex
copies back gives the stated list, including the loop cases. Every
indecomposable has simple top, length at most three, and Loewy length at
most two.

At a two-arrow fork, the three almost split sequences ending at S_i,
E_ij and E_ik are

    0 → P_i → E_ij ⊕ E_ik → S_i → 0,
    0 → S_k → P_i → E_ij → 0,
    0 → S_j → P_i → E_ik → 0.

These descriptions remain valid with a loop. Here is a direct minimal
right-almost-split check. A nonzero map to S_i has a source whose simple
top is S_i. Apart from S_i itself, the only indecomposable choices are
E_ij,E_ik,P_i, and their maps factor through the two edge quotients.
Neither edge quotient factors through the other: a map between the
distinct edge modules has image in the recipient socle, which its top
quotient kills. Thus this right-almost-split map is minimal. Its joint
kernel is the fork P_i. For a map to E_ij which is not an
isomorphism, either its image lies in the simple socle S_j, or it is an
epimorphism. In the first case the image factors through the socle of
P_i. In the second, the complete list leaves only the quotient P_i→E_ij,
apart from invertible endomorphisms of E_ij. Thus P_i→E_ij is right
almost split, with kernel S_k; it is right minimal because P_i is
indecomposable. The argument for E_ik is identical. In the loop case,
radical endomorphisms of E_ii have simple image and fall under the first
case. This also proves the asserted sequences without a string-theoretic
convention about loop words.

## A fork identity in the Laurent mesh ring

Use the universal Laurent mesh coordinates of
[Claim 35](../CLAIMS.md#35-configuration-u-equations-are-invertible-mesh-relations).
At a fork write

    a=t_(S_i), b=t_(S_j), c=t_(S_k),
    e=t_(E_ij), g=t_(E_ik), p=t_(P_i),
    u=y_i, v=y_j, w=y_k.

If a target equals i, the corresponding variables are identified; the
calculation below does not require them to be distinct.
The three almost split sequences, the projective relation for P_i,
and the two injective edge relations give

    ap=eg+u,       ce=p+uv,       bg=p+uw,
    p=bc+uvw,      e=1+va,        g=1+wa.

All displayed t-variables and u,v,w are units. Multiplying the projective
relation by eg and using the other three mesh relations gives

    (a−1)p=u(1+v+w+vwa).

For clarity, the intermediate identity is

    p(ap−u)=(p+uv)(p+uw)+uvw(ap−u).

Cancel the unit p and collect terms to obtain the preceding equation.
Multiply it by a and substitute ap=eg+u. Using e=1+va and g=1+wa gives

    (a−1−u)eg=0.

Since e and g are units, a=1+u. The remaining equations now force

    p=(1+v)(1+w)+uvw,
    b=1+v,        c=1+w,
    e=1+v+uv,     g=1+w+uw.

For example eg+u=(1+u)((1+v)(1+w)+uvw), so the formula for p follows
by cancelling the unit a=1+u. Then p+uw=(1+v)g and
p+uv=(1+w)e give b and c.

These are exactly the F-polynomials. Proper submodules of P_i lie in its
semisimple radical, giving the term (1+v)(1+w); the full module gives
uvw. This is still the correct formula if i=j or i=k.
The identity holds in arbitrary commutative quotient rings of the Laurent
coordinate ring, so it rules out both extra torus components and nilpotent
errors. No generic-parameter argument is used.

At a vertex with one outgoing arrow, the length-two projective-injective
identity of Claim 43, with t_H=1, similarly forces the two simple
coordinates and the edge coordinate to their F-polynomials. At a sink,
the projective equation gives t_(S_i)=1+y_i. Hence all indecomposable
coordinates equal their F-polynomials. This proves torus ideal equality
for the entire class.

## Wide subcategories preserve the class

Let mod B be equivalent to a wide subcategory W of mod A, with B basic.
Every indecomposable B-module corresponds to an indecomposable A-module:
W is full and closed under direct summands. Its intrinsic length is at
most its ambient length, hence at most three.

Every such indecomposable has simple intrinsic top. Indeed its ambient
module has simple top, so every proper ambient submodule lies in its unique
maximal submodule. The sum of all proper W-subobjects is still proper;
finite ambient length means a finite sum already equals that sum. As W
is wide, this sum is an object of W and is its unique intrinsic maximal
subobject. The intrinsic top is therefore simple.

No indecomposable B-module has Loewy length three. If one did, its
intrinsic and ambient composition lengths would both be exactly three.
Its three intrinsic simple factors would all be ambient simples. Every
ambient submodule of this module has only these ambient composition
factors, so it belongs to W by extension closure. Its intrinsic and
ambient submodule lattices would coincide, contradicting ambient Loewy
length at most two. Thus rad(B)²=0.

An indecomposable injective B-module has simple essential socle. Its
radical is semisimple, so if the module is nonsimple, that radical is its
simple socle. Together with its simple top, this gives length two.
Therefore at most one arrow enters each vertex of B. Each indecomposable
projective has length at most three and simple top, so at most two arrows
leave each vertex. This proves that B has the same degree restrictions
and radical-square-zero presentation.

In particular the class is closed under Jasso reduction. Induction on
the number of simples, using the torus equality just proved and the
source's matching zero-coordinate strata, now gives equality of the
original u- and Fhat-ideals. Primality of the Fhat ideal and the local
Nakayama-lemma argument are exactly the boundary step of Claim 35.
This preserves the full scheme structure.

## Opposite algebras

The Laurent mesh systems for A and A^op are isomorphic by

    y_i' = y_i^(-1),    t_(DM)' = y^(-dim M) t_M.

Dualizing an almost split sequence reverses its end terms. The equality
of dimension vectors dim E=dim X+dim τX then changes the mesh monomial
to the monomial for the opposite sequence. Projective and injective
boundary equations exchange: dividing t_P=t_(rad P)+y^(dim P) by
y^(dim P) gives the opposite injective equation, and conversely.
The annihilator correspondence on submodules gives

    F_(DM)(y^(-1))=y^(-dim M) F_M(y).

Thus torus ideal equality transfers to the opposite algebra. The opposite
class is also closed under wide subcategories by duality, so the same
rank induction proves full boundary equality there. Products split the
configuration equations into disjoint variable sets, and Morita
normalization is already part of Claim 35.

## Source and audit

The target, coordinate theorem, and boundary inputs are those of
Arkani-Hamed–Frost–Plamondon–Salvatori–Thomas,
*Configuration Spaces of Finite Representation Type Algebras*,
[arXiv:2512.24870v2](https://arxiv.org/abs/2512.24870v2), at the exact
locators recorded in Claim 35's proof. The complete star classification,
local almost split check, fork identity, and closure argument above are
agent proofs. The loop identifications and arbitrary quotient-ring scope
were checked explicitly. Owner checking and publication novelty are not
claimed.

The preceding exact probes for the four- and eight-dimensional examples
agree with this theorem. They are subsumed and are not its proof.
No new computation or durable data file is used as proof of this theorem.
A subsequent exploratory probe tested the algebra on two vertices with
one loop at each and one arrow 0→1, modulo J². It has eight indecomposables,
no projective-injective module, and lies outside both degree classes here.
The exact rational Laurent ideal contained all eight t_M−F_M(y); the run
finished without a timeout. Its separated quiver is A4. The saved script
and output are `two_loop_core.py` and `two-loop-core.log` under the same
scratch directory as the preceding probes. This is not a promoted
all-field certificate or a new family theorem.

## Canonical implications

Add Claim 44. The no-projective-injective obstruction from Claim 43 still
leaves algebras outside both branching degree classes. Allocation 53 and
the free-choice goal remain active and unresolved; this family theorem
adds no new pool target and no full resolution.

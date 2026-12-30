# Arbitrary extension cuts and moving submodules

Date: 2026-09-29T07:19:27+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional algebra over an algebraically closed
field of arbitrary characteristic, and use finite left modules.
The earlier [extension-fibre result](2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
uses a radical or socle cut that every module map preserves.
Here an arbitrary proper nonzero submodule is allowed. The extra
parameter is its freedom to move inside a fixed middle term.

## The numerical test

Let B be a brick, let 0<N<B, and put Q=B/N. Define

    h=dim Ext^1_A(Q,N),
    r=dim End_A(N)+dim End_A(Q),
    t=dim Hom_A(N,Q),       delta=h-r+1.                 (1)

Then delta>=0. If delta>t, B belongs to an infinite semibrick
of extensions of Q by N, all of dimension vector dimvec B.
Any given finite semibrick containing B can be enlarged by
infinitely many of these modules while retaining its members.
Consequently finite-size uniqueness U(A) forces

    0 <= delta <= dim Hom_A(N,B/N)                      (2)

at every proper nonzero cut. More precisely, let

    G_(N,Q)(B)={L subset B : L isomorphic to N,
                            B/L isomorphic to Q}.     (3)

This is a constructible submodule locus. If B has an open orbit,
then

    dim G_(N,Q)(B)=delta.                              (4)

Thus (4) holds under U(A), by its existing open-orbit consequence.
The canonical cuts from the earlier note give singleton loci and
delta=0. At an arbitrary cut, positive delta can instead measure
moving submodules of one brick; positivity alone is insufficient
to produce nonisomorphic middle terms.

## Parameters with a fixed middle term

First Hom_A(Q,N)=0: a nonzero map Q -> N would compose with
B -> Q and N -> B to give a nonzero noninvertible endomorphism
of B.

Let V=Ext^1_A(Q,N). Choose linear cocycle representatives for
its classes, giving an algebraic family E_x, x in V, on
N direct-sum Q. Explicitly, in upper block triangular action
matrices the multiplication equations are linear in the
off-diagonal cocycle. A linear section of the quotient by
coboundaries gives the stated family. Its brick locus V_br
is nonempty and open.

The group G=Aut_A(N) times Aut_A(Q) has dimension r. At a
brick extension its stabilizer is the diagonal scalar group.
A stabilizing endpoint pair lifts uniquely to an automorphism
of the middle term, using Hom_A(Q,N)=0, and that automorphism
is scalar. Its orbit has dimension r-1, proving h>=r-1.

For any brick middle term B' in this family, let Iso_(B') be
the locus of x in V for which E_x is isomorphic to B'. Then

    dim Iso_(B')=r-1+dim G_(N,Q)(B') <= r-1+t.          (5)

To prove the equality, consider the variety F_(B') of pairs
of A-linear maps i:N -> B' and p:B' -> Q forming a short
exact sequence. Projection to im i has image G_(N,Q)(B'),
and every fibre is a product of endpoint isomorphism spaces
of dimension r. Sending the sequence to its extension class
has image Iso_(B'). The latter fibres are Aut_A(B')-orbits
with trivial stabilizer: an automorphism fixing both endpoint
maps differs from the identity by a map through Q -> N.
Each such fibre therefore has dimension one. These two
dimension calculations prove the equality in (5).

The spaces just used are algebraic: exactness and the indicated
map ranks are rank conditions. The extension-class map is regular
on the standard charts where a vector-space splitting is chosen
using an invertible minor, and its value is independent of that
choice. Their images can be treated as constructible sets with
the usual dimension. No quotient by a non-smooth stabilizer is
needed.

At a submodule L of B', the tangent space of the A-submodule
scheme is Hom_A(L,B'/L). Indeed a first-order submodule is the
graph of a map L -> B'/L, and invariance under A is precisely
A-linearity. This tangent space has dimension t at every point
of G_(N,Q)(B'). Local dimension is bounded by tangent-space
dimension, so the locus has dimension at most t. This proves
the inequality in (5), including when the scheme is nonreduced.

## Orthogonal bricks from excess parameters

Suppose h>r-1+t and fix x in V_br. The open set

    O_x={y in V_br : Hom_A(E_x,E_y)=0}                  (6)

is nonempty. Otherwise the Hom spaces are nonzero everywhere
and have dimension one at y=x. On a neighborhood of x they
form a kernel line bundle for the matrices of module-map
equations. Choose a local section equal to the identity at x.
Its determinant remains nonzero on a smaller neighborhood, so
all those middle terms are isomorphic to E_x. This contradicts
(5), since that isomorphism locus has dimension less than h.

The same argument gives a nonempty open set

    O'_x={y in V_br : Hom_A(E_y,E_x)=0}.                (7)

The irreducibility of V_br permits intersecting (6)--(7) for
finitely many previously selected bricks. Recursion produces
an infinite semibrick starting with B. Only finitely many open
conditions are imposed at each stage, so an uncountable field
is not required.

For another member C of a prescribed finite semibrick containing
B, the conditions Hom(C,E_y)=0=Hom(E_y,C) are open and hold
at the point representing B. Retaining those conditions at each
stage proves the enlargement assertion and (2).

## Open bricks and the dimension identity

If B has an open orbit, its inverse image under x |-> E_x is
nonempty and open in V. Thus dim Iso_B=h, and (5) gives (4).
Here openness in its irreducible component suffices. Any other
component meeting the orbit would, by invariance under the
connected base-change group, contain its closure and hence
equal the first component. Since there are finitely many
components, the orbit is open near its points in the whole
representation variety.

For N=soc^j B, any isomorphic submodule is killed by J^j and
is therefore contained in soc^j B; equality of dimensions
identifies it with that submodule. For N=J^j B, the isomorphism
type of the quotient forces its kernel to contain J^j B, and
equality of dimensions again identifies it. The same argument
works for a full isotypic socle component or the kernel of a
full isotypic top quotient. These loci (3) are singletons, so
(4) recovers all the earlier canonical-cut equalities.

## Classes without a semibrick pair

Let K be any torsion class containing no two-element semibrick.
If N,Q belong to K and V_br is nonempty, all brick extensions
in V have one middle-term isomorphism class. In that setting
(4) holds without assuming an open orbit in the entire module
variety.

Fix x in V_br. If both opens (6)--(7) were nonempty, their
intersection would give a semibrick pair in K, since K is
extension-closed. One of the opens must therefore be empty.
The kernel-line argument makes Iso_(E_x) contain an open
neighborhood of x. Applying this at every point shows that
every brick isomorphism locus is open in V_br. Two distinct
ones would be disjoint nonempty opens in the irreducible
V_br, which is impossible. Its single brick isomorphism locus
has dimension h, so (5) proves (4).

This applies to Claim 61's reduced torsion class when it has
no semibrick pair. It excludes infinitely many brick extensions
with the endpoints fixed. It does not bound those endpoints or
the lengths of successive extensions, and so does not exclude
an infinite chain of torsion classes inside the reduced class.

## Canonical implications

Strengthen Claim 17's extension test to arbitrary proper nonzero
submodules, with the Hom(N,Q) correction and the exact dimension
of the fixed-endpoint submodule locus for open bricks. The
canonical-layer equalities retain their stronger form at their
specified cuts. The full finite-size criterion remains open.

This constructing-agent proof is not independently audited or
owner-checked. No computation or data file was produced.

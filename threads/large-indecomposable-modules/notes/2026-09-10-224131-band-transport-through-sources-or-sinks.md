# Band transport through sources or sinks

Date: 2026-09-10T22:41:31+09:00
Agent: GPT-6
Status: proved/agent

## Result

The top-or-socle winding criterion yields a shorter proof for a concrete
class of bands. If the cycle's sources have distinct downstairs vertex
labels, or its sinks have distinct downstairs vertex labels, a marked
Kronecker construction gives large indecomposables without matching
components or a symmetry argument. In particular this applies to any
band cycle with one source and one sink, even when intermediate vertex
labels repeat.

Primitivity of a band does not imply this separation condition. An
explicit primitive band below has collisions among both sources and
sinks. This limits the shortcut for a given band; it does not rule out
choosing a different band in the same algebra.

## 1. Both elementary Kronecker properties

Let T=(V,W;a,b) be a Kronecker brick over k with V,W nonzero. Then

    ker a intersect ker b=0,
    im a + im b=W.                                      (1)

For the first statement, a nonzero joint kernel would admit a nonzero
map g:V -> ker a intersect ker b. The pair (g,0) would be a nonscalar
endomorphism of T. For the second, if W/(im a+im b) were nonzero, choose
a nonzero map from that quotient to W and compose with the quotient map
to get h:W -> W. Then (0,h) would be a nonscalar endomorphism. Both
contradictions use V,W nonzero, and work in arbitrary dimensions.

These are joint conditions; no individual arrow injectivity, surjectivity,
nonvanishing or noninvertibility is needed in the argument below.

## 2. Precise band setup

Let B=kQ/I be a finite-dimensional monomial algebra with I admissible,
and fix L with (rad B)^L=0. Let w be a nonempty cyclically reduced closed
walk whose powers avoid I on directed segments. Write p:D -> Q for its
cycle quiver, on r>=2 vertices. The cycle has mixed orientation, since
a wholly directed cycle with all powers avoiding I would contradict
finite-dimensionality. It therefore has nonempty sets Src(D) of sources
and Snk(D) of sinks. Local injectivity of p follows from cyclic reduction.

Given a Kronecker brick with dim V=dim W=kappa infinite, suppose either

    p is injective on Snk(D),                            (2)

or

    p is injective on Src(D).                            (3)

We construct a B-module M with

    dim M=kappa,
    End_B(M)/J(End_B(M))=k,
    J(End_B(M))^L=0.

No classification assertion or new large-Kronecker existence assertion
is made here; the input is the one already recorded for the main theorem.

## 3. Mark a source and detect endomorphisms on the socle

Under (2), choose a source u. Put V at u and W at every other cycle
vertex. Put a,b on the two arrows leaving u and identities on all other
arrows. Deleting u leaves a connected path, possibly a single vertex;
the identities force a common endomorphism h on its W spaces. The
equations at u are exactly ha=ag and hb=bg. Thus End_D(X)=k.

The socle contribution at a vertex is the intersection of the kernels
of its outgoing arrow maps. At u this is zero by (1). At every other
non-sink there is an outgoing identity, so it is again zero. At each
sink it is the whole nonzero W space. Consequently

    {i:S_i!=0}=Snk(D).

Condition (2) is exactly the socle-separation hypothesis of
[Claim 5's proof](2026-09-10-223627-winding-detected-on-the-top-or-socle.md).

## 4. Mark a sink and detect endomorphisms on the top

Under (3), choose a sink v. Put W at v and V at every other cycle
vertex. Put a,b on the two arrows entering v and identities on all
remaining arrows. The path obtained by deleting v forces a common
endomorphism g on its V spaces; the two remaining equations again give
End_D(X)=k.

At v the incoming images sum to W by (1), so its top contribution is
zero. Every other non-source has an incoming identity and therefore
zero top contribution. At each source the top contribution is its whole
nonzero V space. Consequently

    {i:T_i!=0}=Src(D).

Condition (3) is exactly the top-separation hypothesis of Claim 5.
This construction uses the original Kronecker brick directly; it does
not take vector-space duals of infinite-dimensional modules.

## 5. Relations, dimension, and the short endomorphism argument

For either construction, p_*X satisfies I. Each block of a path action
follows a directed path in D; if it exists, its labels form a directed
segment of a power of w or its reverse traversal. The band hypothesis
excludes a forbidden directed segment. Thus every monomial relation has
all blocks zero. Summing the finitely many vertex dimensions gives
dim p_*X=r kappa=kappa.

The rest can be stated directly. Local injectivity makes the diagonal
blocks of an endomorphism into an endomorphism of X, hence one common
scalar. Separation of the nonzero top or socle contributions means the
endomorphism acts by that scalar on the whole top or socle. Subtracting
the scalar leaves a map into rad(B)M, respectively a map killing soc M.
Products of L such maps vanish by the radical, respectively socle,
filtration. The kernel is therefore the endomorphism radical, and the
quotient is k. This is the asserted short proof.

The exponent L here comes directly from B. The general matching proof
also applies to these constructions, giving the fibre bound m. One can
retain the smaller bound min(L,m) if desired, but proving the bound L
alone avoids the matching argument entirely.

## 6. A primitive band where both separation conditions fail

Take one vertex with loops x,y and

    B=k<x,y>/(x^2,y^2,xyxy,yxyx).

Its basis is 1,x,y,xy,yx,xyx,yxy, so dim B=7 and (rad B)^4=0.
All paths of length at least four vanish, and the only permitted
continuation of either arrow is the other arrow. In particular this is
a finite-dimensional monomial special-biserial algebra.

Consider the cyclic walk, written in traversal order,

    w = x y^(-1) x y x y^(-1).

Adjacent letters, including the cyclic join, never cancel. Its maximal
positive runs are x and xyx; its negative runs are single y^(-1)'s.
All powers therefore avoid the defining monomial relations on directed
segments. It is a band walk. It is primitive: its length-six letter
sequence has no period 1, 2 or 3, the proper divisors of six.

Its cycle has two sources (the transitions from negative to positive
letters) and two sinks (the transitions from positive to negative
letters). Every cycle vertex has the same downstairs label. Thus neither
(2) nor (3) holds. Sections 3 and 4 identify the relevant socle and top
supports exactly, so changing the marked source or sink within these
two constructions does not repair the collision.

The shorter band x y^(-1) exists in this same algebra and does satisfy
both conditions. The example consequently refutes only the implication
from primitivity to separation for a given band. It is not an obstruction
to finding some separated band, and it does not show that the shorter
method fails for this algebra.

## Canonical implications

This is a direct application of Claim 5 to part of Claim 1's band case,
not a new independent catalog claim. It replaces matching components,
the nonisomorphism-arrow marker check and the symmetry argument whenever
the source or sink labels are separated. In particular a band with one
source and one sink has the short proof regardless of repeated labels
at intermediate vertices.

The general band reduction remains supported by Claim 2. It is not yet
established that every relevant algebra admits a band satisfying (2) or
(3); the primitive example shows that taking a primitive word alone is
not a proof of this missing assertion. All new arguments are proved/agent.
No manuscript edit, numerical experiment or literature novelty claim is made.

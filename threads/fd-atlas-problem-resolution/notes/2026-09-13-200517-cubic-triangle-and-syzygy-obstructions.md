# Cubic monomial quotients of the doubled triangle

Date: 2026-09-13T20:05:17+09:00
Agent: /root

## Scope and result

Fix the quiver with arrows a,b:0→1, c,d:1→2 and e,f:2→0.
For each of the eight words xyz with x in {a,b}, y in {c,d} and
z in {e,f}, choose exactly one of xyz,yzx,zxy as a zero relation.
There are no other defining relations. This gives 3^8=6561 labelled
presentations. This is a restricted cubic stratum: it does not include
quadratic relations, two zero rotations of a triangle, or additional
relations of greater length.

Exactly 3063 presentations are finite dimensional, falling into 140
classes under permutations of parallel arrows and cyclic relabelling of
vertices. Over Q, exactly 1515 presentations, or 74 classes, have finite
global dimension. Their maximum algebra dimension is 149, their maximum
Loewy length is 14, and their maximum global dimension is 7. The
[computation record](../../../results/fd-atlas-problem-resolution/2026-09-13-cubic-triangle.md)
gives the complete distribution and a reproducible QPA command.

The positive homological calculations are verified-computationally over Q.
The two negative criteria below are agent proofs. This finite stratum
does not settle FDA23-042.

## Completeness of the presentation enumeration

Form the directed graph whose vertices are the twelve composable words
of length two and whose edges are xy→yz for the allowed cubic words xyz.
Arbitrarily long normal paths exist precisely when this graph has a
directed cycle. Thus a presentation is finite dimensional exactly when
the graph is acyclic. The enumeration checks all 6561 choices and then
takes orbits under the 24 quiver symmetries described above. These are
presentation symmetries, not a claim to classify all algebra isomorphisms.

QPA constructs each of the 140 quotient algebras, computes its path basis,
and, for the positive cases, terminates the projective resolutions of all
simple right modules. The initial resolution bound six is an optimization:
the three cases that exceed it terminate with global dimension seven on
the next call. An exceeded bound is never used as an infinity certificate.

## The graded Euler obstruction

Let C(z) have (i,j)-entry the generating polynomial of paths from i to j,
counted by length. If a positively graded algebra with A_0=k^3 has finite
global dimension, the finite graded projective resolutions of its simples
give a polynomial matrix inverse to C(z), up to the harmless transpose
convention. Consequently det C(z) is a unit of Z[z]. Since C(0)=I, it
equals one.

For 64 of the 140 classes, QPA's basis gives det C(z)≠1. This proves
infinite global dimension. This necessary condition uses the grading and
does not assume the ungraded Cartan-determinant conjecture.

## The two cases with determinant one and infinite global dimension

The remaining two negative cases both have dimension 161 and Loewy
length 14. Their cubic relations and cycles are:

1. ace, acf, ade, bcf, deb, dfb, ebc, fad:

       bcA → fA → adA → eA → bcA.

2. ace, acf, bce, bde, cfb, dea, fad, fbd:

       cfA → bA → deA → aA → cfA.

Each target is a direct summand of the syzygy of its source. For example,
in the first cycle, bcf=0, fad=0, ade=0 and ebc=0, whereas fa and eb
are nonzero. Thus every target path is a prefix-minimal right annihilator
of the source path. All eight principal path ideals are nonzero. The
direct-summand criterion is proved in the
[two-vertex note](2026-09-13-193543-two-vertex-monomial-fixed-quiver-bounds.md#principal-path-ideals-and-syzygies).
It applies to monomial algebras with any number of vertices. A directed
cycle contradicts strict decrease of finite projective dimensions.

The verifier checks all zero products, nonzero paths and proper prefixes
in QPA. The cycle argument proves infinity independently of a bounded
resolution computation. These two examples also show why determinant
one is insufficient to select the finite-global-dimension candidates.

## A larger finite example on the fixed quiver

The algebra with relations

    ace, acf, ade, bce, cfb, deb, fad, fbd

has dimension 149, global dimension 5 and Loewy length 14 over Q.
One nonzero path of length thirteen is

    c e b d e a d f b c f a c.

In particular the two-vertex inequality “Loewy length ≤ arrow count + 1”
does not extend to three vertices. This is a boundary example for that
specific bound, not a counterexample to the fixed-quiver conjecture.

Within this restricted stratum, none of the eight cubic relations can
simply be replaced by a longer relation while retaining finite global
dimension: doing so makes every rotation of the associated length-three
cycle nonzero, violating the monomial cyclic-rotation obstruction. A
different cubic relation must be introduced, or a different presentation
must be used. If the resulting cubic quotient is already finite
dimensional, imposing longer relations can only reduce its dimension.
Thus growth beyond all these finite cubic quotients requires an infinite
dimensional cubic quotient completed by additional longer relations, or
departure from this stratum.

## A length-six relation gives a larger example

The algebra with relations

    ace, acf, ade, adfbce, bde, ceb, cfb, fad, fbd

has dimension 209, global dimension 6 and Loewy length 17 over Q.
This is verified-computationally by the focused command in the
[computation record](../../../results/fd-atlas-problem-resolution/2026-09-13-cubic-triangle.md).
Thus the first departure from the cubic stratum does increase the
attainable dimension on the same quiver.

Before imposing adfbce, the graph of allowed cubic words has exactly
one directed cycle, represented by the periodic word adfbce. Imposing
that length-six relation makes the quotient finite dimensional. It cannot
be replaced by (adfbce)^n for n>1 in a finite-global-dimension example:
every rotation of adfbce then survives, contradicting the monomial
cyclic-rotation obstruction. More generally, every such replacement must
kill some rotation of this primitive cycle using a relation of length at
most six. The single-cycle completion therefore supplies a finite example,
but no unbounded-length construction.

The remaining problem is a family with unbounded minimal relation lengths
and finite global dimension, or a theorem uniformly bounding those lengths.
Presentations with several interacting cycles and nonmonomial quotients
remain outside the present argument. Merely extending the finite cubic
census or taking powers of its surviving cycles cannot close that gap.

## Canonical implications

The full FDA23-042 campaign remains unresolved. The two-vertex monomial
classification is still its strongest uniform theorem. The restricted
three-vertex census supplies explicit comparison examples and two
reusable infinite-syzygy obstructions. The 209-dimensional extension
confirms that longer relations enlarge this search region, with the
specific power-extension obstruction stated above. This adds no Atlas
resolution and does not justify a uniform bound for three-vertex algebras.

# Fractional Calabi--Yau acyclicity and the cut obstruction

Date: 2026-09-10T23:25:55+09:00
Agent: /root, from source discovery and arguments by /root/fresh_pool_selection
Status: open target; proved/literature construction criterion; proved/agent cut exclusions.

Correction (2026-09-10): the conjecture was already refuted by Tomonaga,
arXiv:2510.26206v2. See the [exact source correction](2026-09-10-234143-existing-refutation-of-fractional-calabi-yau-acyclicity.md).
The open-status and eligibility statements below describe the incomplete
search at this historical checkpoint; the cut exclusions remain valid.

## Exact target and eligibility

Chan--Iyama--Marczinzik, *Fractionally Calabi--Yau algebras and cluster
tilting*, arXiv:2604.19582v1, `source/Mainnew.tex`, lines 987--1003,
formally conjecture that a finite-global-dimension twisted fractionally
Calabi--Yau algebra has an acyclic Ext-quiver. The same displayed
conjecture asserts that a d-representation-finite algebra has an acyclic
Ext-quiver; the following proposition proves the two universal statements
equivalent. Standing scope is finite-dimensional algebras over a field,
with finite right modules, lines 418--420.

Twisted fractional Calabi--Yau periodicity means a natural power of the
Serre functor equals a shift composed with an algebra-automorphism twist.
Periodic action on the Grothendieck group does not establish this property.
For the cut construction below use k=C, within the owner's field permission
and the algebraically closed field hypothesis of the primary theorem.

This is a source-branch target in the homological-implications pool through
Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4, used in the periodicity
branch. The all-thread resolution check finds it open, released after the
[earlier bounded mutation investigation](../../paper-conjecture-resolutions/notes/2026-08-20-141322-chan-iyama-marczinzik-acyclic-ext-quiver-obstruction.md).
It is not owner-parked. That investigation's larger mutation shells and
periodic-Coxeter tests are not repeated here.

The current arXiv page still identifies v1 on 10 September 2026.
Focused searches found no resolution. The forward-citation helper returned
zero OpenAlex citing records and HTTP 429 from Semantic Scholar, so the
check has incomplete coverage. This supports further investigation, not
a certification that every possible later source was found.

## A selfinjective quiver with potential could give a counterexample

Herschend--Iyama, *Selfinjective quivers with potential and
2-representation-finite algebras*, Compositio Mathematica 147 (2011),
1885--1920, arXiv:1006.1917v2, works over an algebraically closed field
(`source/arxiv-source.tex`, lines 169--175). A cut gives each arrow degree
zero or one and makes every nonzero potential cycle homogeneous of
degree one. Removing its degree-one arrows gives the truncated quiver.

The proposition at lines 535--580 proves that every cut of a selfinjective
quiver with potential is algebraic. Taking degree zero of an exact
simple-module resolution gives global dimension at most two for its
truncated Jacobian algebra, and the resulting relations are minimal.
The theorem at lines 585--599 then identifies these truncated Jacobian
algebras as precisely the basic 2-representation-finite algebras.

Thus an explicit finite-dimensional selfinjective Jacobian algebra with a
cut whose remaining quiver has a directed cycle would refute the target.
The theorem requires selfinjectivity of the actual Jacobian algebra;
a formal potential or a numerical periodicity check alone is insufficient.
There is no additional algebraic-cut assumption hidden in this use of
the theorem.

## The first two tubular presentations do not work

The source's tubular presentation at lines 874--899 has four two-arrow
paths from a vertex T to a vertex B, and two arrows e,f returning from
B to T. With the source's branch labels its potential is

    aa'e + bb'e + cc'e + aa'f + lambda bb'f + dd'f,

where lambda is neither zero nor one. For a cut, comparison of the
aa'e and aa'f equations gives deg(e)=deg(f)=epsilon. Each forward
branch has total degree 1-epsilon. Every directed cycle therefore has
positive degree. There are 17 cuts: 16 when epsilon=0, with one chosen
arrow on each branch, and one when epsilon=1. None leaves a cycle.

The displayed mutation at lines 898--907 has three two-arrow forward
branches and two return paths, one the arrow e and one the two-arrow
path a'a. Its potential is

    bb'e + cc'e + dd'e + lambda' bb'a'a + dd'a'a,
    lambda'=lambda/(lambda-1).

The equations force all forward branches to have degree 1-deg(e), and
the alternate return a'a to have degree deg(e). Every directed cycle
again has positive degree. There are ten cuts: eight with deg(e)=0
and two with deg(e)=1. These are complete symbolic exclusions, using
the actual nonzero potential coefficients. No module calculation is
needed, and degenerating a coefficient has not been treated as retaining
the source's selfinjectivity hypothesis.

## Compatible cuts cannot change acyclicity

For a quiver with potential, attach a two-cell along each potential cycle
to its underlying graph. This is the source's associated cell complex.
The difference of two cut degree assignments sums to zero along the
boundary of every such two-cell. If H^1 of this cell complex with rational
coefficients is zero, that difference is a coboundary. It therefore sums
to zero along every closed walk in the quiver.

Suppose one cut C_0 leaves an acyclic quiver. Every directed cycle then
has strictly positive C_0-degree. Any other cut with the same degrees
on closed walks gives the same positive value on each directed cycle,
so its remaining quiver is also acyclic. Hence, when H^1 vanishes,
one acyclic cut forces every cut to be acyclic. In particular, replacing
simple connectedness by a finite fundamental group gives no new cut
degrees. The source's simply connected result is at lines 2727--2747;
the rational-cohomology argument above is the precise weakening used here.

More generally, acyclicity is constant in a compatibility class, where
compatibility means equality of degrees on all closed walks. The source's
proposition at lines 1549--1563 also equates it with having enough
compatible cuts. Merely restating that condition does not resolve the
acyclicity conjecture.

A useful further construction therefore needs a different cut class from
any already known acyclic cut, or a quiver with potential whose entire
available cut class lacks an acyclic member. A nonzero cohomology group
alone does not produce the required cut, selfinjective algebra or cycle.

## Current consequence and audit

/root checked the exact target, the earlier release, the primary theorem's
field and selfinjectivity hypotheses, both potential presentations and their
cut equations, and the cohomology argument. /root/fresh_pool_selection
performed the current-source and citation checks and proposed this cut
attack. The supplementary tetrahedron graph probe remains scratch and
supplies no canonical mathematical claim. No data/ files were produced.

This is a different construction attempt from the earlier tilting-mutation
search. The first hosts are excluded; there is no full proof or
counterexample. The renewed goal remains active, with free pivots.

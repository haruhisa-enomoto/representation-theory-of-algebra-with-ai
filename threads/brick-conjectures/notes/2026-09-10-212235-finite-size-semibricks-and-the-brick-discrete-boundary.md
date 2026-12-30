# Finite-size semibricks and the brick-discrete boundary

Date: 2026-09-10T21:22:35+09:00
Agent: /root
Status: proved/agent reductions; the source question remains open

## Exact question and source check

Let A be a nonzero finite-dimensional algebra over an algebraically closed
field k, and let n be its number of simple-module isomorphism classes.
Write U(A) for the statement that the simple modules are the unique
semibrick of cardinality n. A semibrick is a set of pairwise Hom-orthogonal
bricks, taken up to isomorphism; modules here are finite-dimensional left
modules. The question asks whether U(A) implies brick-finiteness.
The converse is already known.

The source is Mousavand–Paquette, *Hom-orthogonal modules and
brick-Brauer-Thrall conjectures*, arXiv:2407.20877v2, local
`arxiv-source.tex`, lines 227–241. Their introduction states the proposed
equivalence explicitly after Theorem A. Lines 630–638 give the known
brick-finite direction. This is the finite-size question in the campaign
mandate, not the separately allocated full infinite-semibrick conjecture.

The local catalog and the thread's records were searched first. The
official arXiv record still lists v2. A forward-citation query completed
OpenAlex's matched preprint record with zero citing items; Semantic
Scholar returned HTTP 429. Coverage is incomplete, and zero returned
citations is not evidence that no follow-up exists. The withdrawn proof
of the stronger Enomoto conjecture is already corrected in STATUS.md;
it supplies no resolution here.

## Quotient reduction

**Proposition 1.** If U(A) holds and B=A/I is a nonzero quotient, then
U(B) holds. Hence a counterexample to the question has a minimal
brick-infinite quotient which is still a counterexample.

**Proof.** Suppose B has m simple classes. Inflate an m-element semibrick
of B to A and add the n−m simple A-modules which do not occur as B-simples.
The added simples are Hom-orthogonal to every B-module because they do
not occur among its composition factors. The union is an n-element
A-semibrick. By U(A) it must be the full simple A-semibrick. Thus the
original B-semibrick was exactly the B-simples. This proves U(B).

If A is brick-infinite, choose a brick-infinite quotient C of least
algebra dimension. Every proper quotient of C is brick-finite, and U(C)
holds by the first assertion. No passage to an arbitrary wide subcategory
or corner is used. QED.

## Finite-size uniqueness excludes every non-open brick

**Proposition 2.** If U(A) holds, every semibrick has cardinality at most
n, every nonsimple brick lies in a maximal semibrick of cardinality at most
n−1, and every brick has an open orbit. In particular A is brick-discrete:
there are only finitely many bricks of each fixed dimension.

**Proof.** A semibrick with at least n+1 members has two distinct n-element
subsets, contradicting uniqueness. Starting with any brick, extend its
semibrick while possible. The bound n makes this process stop in finitely
many steps at a maximal finite semibrick. If the original brick was
nonsimple, the maximal semibrick cannot have n members because it would
then have to consist of the simple modules.

Asai's maximal-finite-semibrick theorem says that every member of such a
maximal semibrick is an open brick. It applies to every singleton through
the preceding extension argument. For a fixed dimension, distinct open
brick orbits cannot be dense in the same irreducible component, and the
representation variety has finitely many components. Thus only finitely
many brick orbits occur in that dimension. QED.

The exact input is Sota Asai, *Maximal finite semibricks consist only of
open bricks*, arXiv:2501.13476v3, local `max_semibrick4_arXiv3.tex`,
lines 247–259. Lines 264–291 state the stronger extension theorem and
its infinite-semibrick corollary. The official arXiv record still lists
v3; these statements were reread. An open brick here has orbit dense
open in an irreducible component; this does not assert self-Ext vanishing.

## The remaining class and the generic-brick obstruction

Let C be a minimal brick-infinite counterexample obtained in Proposition 1.
It is brick-discrete by Proposition 2. Moreover, all but finitely many
bricks of C are faithful. Indeed, Mousavand–Paquette's corollary at
arXiv:2407.20877v2, source lines 616–623, proves that infinitely many
unfaithful bricks over a minimal brick-infinite algebra give an infinite
fixed-dimensional semibrick. That contradicts Proposition 2.
The source uses basic connected algebras. Minimal brick infinitude makes
C connected, and a Morita reduction to its basic algebra preserves ideals,
faithfulness and brick continuity, so the corollary applies in the stated
scope. Consequently C has faithful open bricks of unbounded dimensions.

[Claim 16](../CLAIMS.md#16-brick-continuity-and-commutative-generic-bricks)
also implies that C has no generic brick with commutative endomorphism
ring, and none whose endomorphism ring is finite-dimensional over its
centre. This conclusion applies to A itself whenever U(A) holds, without
assuming minimality or brick infinitude.

Thus this finite-size route does not bypass the brick-discrete class left
by second brick Brauer–Thrall. A proof could still use the stronger
cardinality hypothesis U(C), while a counterexample would also refute
second brick Brauer–Thrall. This is a logical relation between targets,
not an equivalence or a resolution of either target.

The ordinary rigidity question also leads into the brick-discrete class,
as recorded in the earlier
[rigidity reduction](2026-09-06-182809-rigid-brick-finiteness-and-extension-configurations.md).
The hypotheses remain different: an open brick can have obstructed
self-extensions, so openness is not replaced by rigidity here.

## Canonical implications

Add the previously omitted finite-size question to STATUS.md with its
exact source. Record the quotient and open-orbit reductions as Claim 17,
link this boundary from the campaign, and retain the freedom to pivot.
No new full resolution or numbered union allocation is added. The
parallel-pool and separately allocated-work exclusions are unchanged.
This is a proof and source-comparison checkpoint; no computation,
data/ artifact, or manuscript edit is part of it.

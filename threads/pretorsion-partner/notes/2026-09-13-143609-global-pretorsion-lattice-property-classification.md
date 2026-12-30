# Global pretorsion lattice properties in finite representation type

Date: 2026-09-13T14:36:09+09:00
Agent: codex
Status: proved/agent; the CFY simple-top criterion is proved/literature at the scope below

Let A be a representation-finite finite-dimensional algebra over an
algebraically closed field k. Order PT(A) by inclusion of the first component
and reverse inclusion of the second. All statements are Morita invariant.

## Statements

1. PT(A) is meet-semidistributive iff every indecomposable has simple top,
   equivalently iff L_Q(A) is distributive. Dually, PT(A) is
   join-semidistributive iff every indecomposable has simple socle,
   equivalently iff L_S(A) is distributive.
2. PT(A) is semidistributive iff A is Nakayama.
3. The following are equivalent: PT(A) is distributive; PT(A) is graded;
   PT(A) is isomorphic to the closed-set lattice of a finite convex geometry;
   A is Morita equivalent to a finite product of algebras k[t]/(t^r), r>=1.
   In the last case, PT(A) is the product of chains with 2r+1 elements.

These statements concern the global lattice. Fixed-middle lattices are
completely semidistributive without the Nakayama assumption, and natural
fixed-half lattices are convex geometries without the local-product
assumption. The classification above is not a new publication-priority claim.

## Semidistributivity and the checked literature scope

The self-contained finite-type implications and sufficiency proof are in
`2026-07-13-0010-claude-sd-theorem-complete.md`, using its two preceding
boundary notes. They prove, over any field,

```text
all indecomposable tops simple => PT(A) meet-SD => L_Q(A) distributive,
```

and the dual implications. The source completes these chains over an
algebraically closed field:

Federico Campanini, Francesca Fedele, Emine Yıldırım, *Lattices of pretorsion
classes*, arXiv:2511.19223v1. In
`references/items/arxiv/2511.19223v1/source/CampaniniFedeleYildirim.tex`,
lines 117--119 impose the algebraically closed field hypothesis. The
proposition labeled `prop_iff_unique_max`, lines 1249--1256, says that L_t(A)
is distributive iff every indecomposable has a unique maximal submodule.
For nonzero finite-length modules the latter condition is equivalent to
simple top. Here L_t is the quotient-closed lattice L_Q. This checks the
previously outstanding source leg of claim 52 at this precise field scope;
it does not assert the converse over arbitrary fields.

To obtain statement 2, suppose every indecomposable has simple top and simple
socle. Any nonzero quotient of an indecomposable M has simple top, since
every proper submodule of M lies in its unique maximal submodule. Such a
quotient is indecomposable and consequently has simple socle. Induction on
length shows that M is uniserial: soc M is simple and belongs to every
nonzero submodule, and M/soc M is uniserial by induction. Thus every
indecomposable is uniserial and A is Nakayama. The converse follows from
the standard uniserial-module characterization of Nakayama algebras.

## Maximal chains and missing indecomposables

Put N=|ind A|. Claim 50 supplies the cover theorem: every global cover
changes precisely one component and changes the middle by adding or deleting
one indecomposable. Along an increasing chain, membership in T can change
only from absent to present, and membership in F only from present to
absent. Thus each indecomposable can enter the middle at most once and leave
it at most once.

There is a maximal chain of length 2N: concatenate maximal chains in the
boundary intervals

```text
[(0,mod A),(mod A,mod A)] ~= L_Q(A),
[(mod A,mod A),(mod A,0)] ~= L_S(A)^op.
```

Each boundary is graded by N, and these are genuine ambient intervals.

If some pretorsion theory (T,F) omits an indecomposable X from both
components, then X never occurs in the middle of any chain through this
pair: below the pair it is absent from T, and above the pair it is absent
from F. Extend such a chain to a maximal chain. By the cover theorem its
length is at most 2(N-1). Consequently PT(A) is not graded.

## Gradedness forces local blocks

Assume A is basic. If its Gabriel quiver has an arrow i->j with i!=j,
there is a nonsplit length-two module E in an exact sequence

```text
0 -> S_j -> E -> S_i -> 0.
```

Take the Serre torsion class T of modules all of whose composition factors
are S_j, and F=T^perp. The associated torsion pair is a pretorsion theory.
The module E belongs neither to T, because it has factor S_i, nor to F,
because it contains S_j. The preceding argument excludes gradedness.
Therefore a graded PT(A) forces the Gabriel quiver to have no arrows between
distinct vertices, so A is a product of local basic algebras.

A representation-finite local basic algebra over k has at most one loop.
Indeed, two loops would give the quotient
`k<x,y>/(x,y)^2`. For every lambda in k this quotient has the
indecomposable two-dimensional module on which x acts as a fixed nonzero
square-zero Jordan matrix J and y acts as lambda J. An intertwining
isomorphism commutes with J and forces equality of the parameters. Since k
is infinite, these are infinitely many nonisomorphic indecomposables.
With no loop the local algebra is k; with one loop its admissible bound
quiver presentation is k[t]/(t^r). Hence gradedness implies the product
classification in statement 3.

## The local calculation and the remaining equivalences

For B=k[t]/(t^r), let C_a be the additive subcategory generated by the
indecomposable modules of length at most a, for 0<=a<=r. Both quotient-closed and submodule-closed categories
are exactly the C_a. We claim that (C_a,C_b) is pretorsion precisely when
a=r or b=r.

For the necessity, test the trace/reject criterion on L_r=B. Its trace from
C_a is the length-a submodule, whereas its reject into C_b has length r-b.
The reject into C_b of that trace has length max(a-b,0). If a<r and b<r,
these lengths differ, contradicting r(X)=r(t(X)). The sufficiency follows
because every pair with T=mod B or F=mod B is pretorsion.

The resulting global order is the chain

```text
(C_0,C_r) < ... < (C_r,C_r) < ... < (C_r,C_0),
```

with 2r+1 elements. Product algebras give product pretorsion lattices, since
traces, rejects, and their compatibility are componentwise. Thus the
classified product algebras give products of these chains.

Every finite distributive lattice is the downset lattice of a finite poset.
Downset closure is a convex geometry, and every finite convex-geometry
closed-set lattice is graded. Together with the preceding arguments this
proves all equivalences in statement 3.

## Canonical implications

- Replace claim 52's stale unchecked-CFY caveat by the exact algebraically
  closed finite-type equivalences, preserving the arbitrary-field one-way
  implications.
- Add the Nakayama and distributive/graded/convex-geometry classifications
  to that global lattice-property package and the present-facing theory map.
- No manuscript, computation, or owner-priority change is involved.

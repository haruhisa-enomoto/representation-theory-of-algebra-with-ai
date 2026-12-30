# Finite wide categories have open membership loci

Date: 2026-09-08T13:48:38+09:00
Agent: codex
Status: proved/agent

## Results

Let A be a finite-dimensional algebra over an algebraically closed
field, and use finite-dimensional left modules. If W is a
functorially finite wide subcategory, then for every dimension
vector d the locus

    {X in rep_A(d) : X belongs to W}

is open in the reduced representation variety. Every simple object
of W has an open A-orbit. There are at most countably many
functorially finite wide subcategories of mod A. In particular, for any brick B,

    Filt_A(B) functorially finite  implies  B has an open orbit.

Thus a non-open brick supplies a non-functorially-finite wide
subcategory directly. The converse is false by Claim 101. Combined
with Claim 102, the converse does hold for bricks with self-Ext^1
dimension at most one.

## The finite epimorphism and Tor vanishing

Choose a finite-dimensional algebra Gamma and a ring epimorphism
f:A -> Gamma whose restriction image is W and for which
Tor_1^A(Gamma,Gamma)=0. This is the finite-wide-category correspondence
in Marks–Šťovíček, *Torsion classes, wide subcategories and
localisations*, arXiv:1503.04639v2,
`source/arxiv-source.tex`, lines 347–355. No identification with a
universal localization is assumed.

Write

    eta_X:X -> Gamma tensor_A X

for the adjunction unit. A module X belongs to W exactly when eta_X
is an isomorphism. Indeed, restriction is fully faithful, so its
counit is an isomorphism on every Gamma-module; conversely an
isomorphic unit exhibits X as the restriction of a Gamma-module.

For every X in W one also has Tor_1^A(Gamma,X)=0. To see this,
take an exact sequence of finite Gamma-modules

    0 -> K -> Gamma^m -> X -> 0.

Tensoring with the right A-module Gamma gives an injection of
Tor_1^A(Gamma,X) into Gamma tensor_A K. Under the counit
identifications, the following map is precisely the injection
K -> Gamma^m. Therefore Tor_1^A(Gamma,X)=0. This argument uses
Tor_1^A(Gamma,Gamma^m)=0 and applies to every finite X in W.

## A rank calculation near an extendible module

Take the beginning of a projective resolution of the right A-module
Gamma:

    P_2 --d_2--> P_1 --d_1--> P_0 -> Gamma -> 0.

Lift the right A-linear map f:A -> Gamma to s:A -> P_0. Fix X in
W of dimension vector d. Tensoring with a varying representation Y
of dimension vector d gives matrices

    d_2(Y):P_2 tensor_A Y -> P_1 tensor_A Y,
    d_1(Y):P_1 tensor_A Y -> P_0 tensor_A Y,
    s(Y):Y -> P_0 tensor_A Y.

Their entries are regular functions of Y after choosing projective
decompositions and bases. The dimensions of the displayed vector
spaces depend only on d. Write r_i=rank d_i(X) and
N=dim(P_1 tensor_A X). The Tor vanishing just proved says

    r_1+r_2=N.

On an open neighborhood of X both ranks are at least their values
r_i. Since d_1(Y)d_2(Y)=0 always, their sum is at most N. Hence
both ranks remain exactly r_i throughout this neighborhood.

The map eta_X is surjective, so the block matrix [d_1(X),s(X)]
maps onto P_0 tensor_A X. Surjectivity of this block matrix is an
open condition. Shrink the neighborhood to preserve it. Then eta_Y
is surjective, and

    dim(Gamma tensor_A Y)
       =dim(P_0 tensor_A Y)-r_1
       =dim(Gamma tensor_A X)
       =dim X=dim Y.

Thus eta_Y is an isomorphism and Y belongs to W. Every point of W
has such an open neighborhood, proving openness of the membership
locus. The use of P_2 is essential: the rank of d_1 alone can rise
near X, and the unit's surjectivity alone would not prove injectivity.

## Open orbits of the simple objects

Let S_1,...,S_r be the simple objects of W, and fix B=S_i. There
are finitely many of them because W is a finite module category.
In rep_A(dimvec B), intersect its open W-locus with the conditions

    Hom_A(S_j,Y)=0 for j!=i,
    dim Hom_A(B,Y)<=1.

They define an open neighborhood of B by upper semicontinuity.
Every nonzero Y in W has a simple W-subobject. Thus on this
neighborhood Hom_A(B,Y) is nonzero and has dimension exactly one.

The geometric lemma in
[Claim 100's original proof](2026-09-08-110730-bicompact-labels-have-open-orbits.md)
now applies. The kernels defining Hom_A(B,Y) form a line bundle
locally; choose its section to equal 1_B at B. Invertibility of
the section's vertex maps holds on a smaller open neighborhood,
so every module there is isomorphic to B. Translating by the
base-change group proves that the entire orbit of B is open.

This proves the claim for all simple objects of a functorially
finite wide category, without assuming they are canonical labels
of a bicompact torsion pair.

There are finitely many open brick orbits in each dimension vector,
since distinct open orbits cannot meet the same irreducible component.
Across the countably many dimension vectors this gives a countable
set of possible W-simple objects. Every functorially finite W is
the extension closure of a finite subset of that set. Hence there
are at most countably many such W, even when k is uncountable.

## Scope and checks

For localization of the A_2 arrow, membership is invertibility of
that arrow, consistent with the open-locus statement. For an
idempotent quotient, membership on a fixed dimension vector is
either automatic or empty, again consistent with the statement.

Open orbit does not mean rigidity. For k[t]/(t^2), the simple
object of the whole module category has an open orbit but nonzero
self-Ext^1. The 14-dimensional example in Claim 101 further shows
that an open brick can have non-functorially-finite extension
closure. Thus openness is necessary but not sufficient in general.

The argument concerns open subsets of reduced representation
varieties. It does not claim that a restriction map on chosen
framed representation schemes is itself an open immersion, and
it does not discard the obstructed infinitesimal deformations in
the representation scheme.

## Canonical implications

The geometric restriction in Claim 100 now has two independently
applicable sources: bicompact canonical boundaries, and simple
objects of arbitrary functorially finite wide categories. The
second source also gives openness for their whole membership
loci and countability of all functorially finite wide categories.
Under all-wide-ff every brick is therefore open, even by
using its homogeneous category alone.

The remaining all-wide-ff candidate must still be brick-discrete;
the proof does not turn this into brick finiteness. No full
conjecture is resolved. No computation or data files were used.

# A flat algebra family with a non-open common-orthogonal witness locus

Date: 2026-11-11T00:26:04+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

## Why this example matters

The [finite-field Asai theorem](2026-11-11-001234-finite-field-asai-by-matrix-evaluation.md)
makes specialization of a bicompact pair together with its algebra a
possible route to the general conjecture. Claim 90 supplies finite
detection and specialization when the algebra is fixed. Its proof uses
openness of product projections from representation varieties. That
openness fails when the algebra varies, even for a free family of
five-dimensional algebras and flat controller modules with Hom(M,N)=0.

This example refutes arbitrary-specialization preservation and the direct
extension of that open-projection argument. It does not refute existence
of a suitably chosen good specialization, and is not an Asai counterexample.

## The family

Let k be any field, R=k[t], and let Q have two vertices and arrows

    a:1 -> 2,       b:2 -> 1.

Write path products in traversal order. Define the R-algebra

    A_R = RQ/(ab-t e_1).

The paths e_1,e_2,a,b,ba form an R-basis. Indeed the reduction
ab -> t e_1 has no overlapping occurrences except disjoint ones, whose
reductions commute. Its irreducible paths are exactly those five paths.
Thus A_R is free of rank five, and the displayed basis survives in
every fibre A_c for c in k. Equivalently the reductions give an explicit
associative multiplication on this free R-module.

Use finite-dimensional left modules. Set M_R=0 and N_R=A_R with its
left regular action. Both are R-flat and Hom(M_c,N_c)=0 in every fibre.
Let O be the locus where there is a nonzero finite A_c-module X with

    Hom(M_c,X)=0=Hom(X,N_c).

We show that O is exactly t=0, including at geometric points of the base.

## Nonzero fibres

For c != 0 there is an isomorphism A_c -> M_2(k) x k given by

    e_1 -> (E_11,0),       e_2 -> (E_22,1),
    a   -> (E_12,0),       b   -> (c E_21,0).

It respects ab=c e_1, and the five basis images are linearly independent
and span M_2(k) x k. Thus A_c is semisimple. Every nonzero module maps
nontrivially to its regular module, and O has no point with t != 0.
Moreover F(N_c)=mod A_c, so (T(M_c),F(N_c))=(0,mod A_c) is a bicompact,
functorially finite torsion pair.

## The zero fibre

At c=0 let S_1 be the left simple with e_1 acting as 1, e_2 acting as 0,
and a,b acting as 0. A map S_1 -> A_0 is determined by a vector v with
e_1 v=v and b v=0. The first condition puts v in the span of e_1,a.
Left multiplication by b sends these two basis vectors to b,ba, which
are independent. Therefore v=0 and

    Hom(S_1,A_0)=0.

So X=S_1 is a one-dimensional common-orthogonal witness at t=0.
It also proves F(N_0) != mod A_0: the class of Y with Hom(S_1,Y)=0 is closed under
submodules and extensions, contains N_0, and excludes S_1. Consequently
(T(M_0),F(N_0)) is not a torsion pair.

It follows that O={0} is not open in Spec k[t]. In fact the witness
already has fixed vertex dimension vector (1,0). Such a module exists
only at t=0, since ab=t e_1 forces t=0 on that dimension vector. Thus
even a single fixed-dimension open Hom-vanishing locus has non-open image
under the relative representation-space projection.

## Consequence for the current proof route

The finite-detection proof for a fixed algebra cannot be repeated merely
by replacing its parameter space by one that also parametrizes algebra
structures. Neither flatness of the algebra and controllers nor the
condition Hom(M,N)=0 supplies the missing openness. A successful
specialization argument needs additional control of the witness loci or
a different way to preserve bicompactness. Here the generic pair itself
is functorially finite; no conclusion about specialization of an actual
Asai counterexample is drawn.

The proof is symbolic and works over every field. It uses no finite
enumeration or computational certificate. No new catalog entry is needed:
the example records a precise limitation of the active specialization route.

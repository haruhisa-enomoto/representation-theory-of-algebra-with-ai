# Canonical bricks of bicompact torsion classes have open orbits

Date: 2026-09-08T11:07:30+09:00
Agent: codex
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field,
and let (T,F) be a bicompact torsion pair. Every brick in its lower
canonical semibrick D(T) and in its upper canonical semibrick U(T) has
an open orbit in the corresponding representation variety of A.

Here open orbit refers to the ordinary reduced representation variety.
It does not assert Ext^1_A(B,B)=0 or reducedness of the representation
scheme. In particular this is not a proof that the canonical HRS heart
is a length category, and it does not resolve Asai's conjecture.

For a fixed dimension vector, only finitely many bricks can occur as
canonical labels of bicompact torsion pairs. Across all dimension vectors
there are at most countably many such bricks, regardless of the cardinality
of the algebraically closed field. There are consequently at most countably
many bicompact torsion classes.

## A geometric lemma

Let B be a brick and let V be an open neighborhood of B in the reduced
variety rep_A(dimvec B). Suppose

    dim_k Hom_A(B,X)=1 for every X in V.                       (1)

Then the orbit of B is open in rep_A(dimvec B).

To prove this, write Hom_A(B,X) as the kernel of the usual matrix of
module-map equations, with its coefficients regular in X. On V its
kernel has constant rank one. After shrinking about B it is therefore
a line bundle with a regular generator f_X chosen so that f_B is the
identity. One may obtain this generator directly by solving the matrix
equations on a nonvanishing-minor chart. Invertibility of all vertex
maps of f_X is an open condition and holds at B. Thus there is an open
neighborhood V' of B on which every f_X is an isomorphism B -> X.
Consequently V' lies in the orbit of B. Translating V' by the base-change
group covers that orbit by open sets, proving the assertion.

The reduced-variety convention is relevant to the constant-rank argument:
vanishing of the larger minors on all closed points is then vanishing
as regular functions. The dual assertion using Hom_A(X,B) is identical.

## Lower labels

Write the finite canonical semibricks as

    D(T)={D_1,...,D_r},       U(T)={U_1,...,U_s}.

The canonical generation theorem gives T=T(D_1+...+D_r), and
cocompactness supplies a finite module N with T=^perp N. These are the
finite-semibrick and torsion-pair inputs already audited in Claims 2 and 4.

Every nonzero X in T receives a nonzero map from some D_j. Indeed,
X has a finite filtration by quotients of finite sums of the D_j. Its
first nonzero filtered subobject is such a quotient; composing a
nonzero component of its quotient map with its inclusion into X gives
the required map.

Fix i and put B=D_i. In rep_A(dimvec B), impose the conditions

    Hom_A(X,N)=0,
    Hom_A(D_j,X)=0 for every j!=i,
    dim_k Hom_A(B,X)<=1.                                    (2)

They define an open neighborhood V of B, by upper semicontinuity of
Hom dimensions and the semibrick property. The first condition puts
X in T. The preceding detection property and the second condition force
Hom_A(B,X)!=0. The last condition then forces its dimension to be
exactly one. The geometric lemma applies and proves that B has an
open orbit.

This proof uses both finite generation of T and the open Hom-vanishing
description provided by cocompactness. Merely being a lower label of
an arbitrary torsion class does not supply these two inputs.

## Upper labels

Dually, every nonzero X in F=F(U_1+...+U_s) has a nonzero map to some
U_j: use the last nonzero factor of a filtration by submodules of finite
sums of the U_j. Compactness gives F=M^perp for a finite module M.
For B=U_i, use the open neighborhood defined by

    Hom_A(M,X)=0,
    Hom_A(X,U_j)=0 for every j!=i,
    dim_k Hom_A(X,B)<=1.

The dual geometric lemma gives an open orbit for B.

## Finiteness and the precise limit of the conclusion

A representation variety has finitely many irreducible components. An
open orbit meets only one of them and is dense in it; two distinct open
orbits cannot meet the same component. Hence there are only finitely
many open brick orbits in each dimension vector. The canonical-label
assertion follows. There are countably many dimension vectors and each
bicompact torsion class is determined by its finite lower canonical
semibrick, yielding the countability assertions.

No self-extension vanishing follows. For example, for A=k[e]/(e^2),
the unique simple S is a canonical label of the functorially finite
torsion class mod A. Its one-dimensional reduced representation variety
is a point, so its orbit is open, but Ext^1_A(S,S)=k. The nontrivial
first-order deformation is obstructed: the unreduced representation
scheme is cut out by e^2=0. Thus replacing open-orbit information by
rigidity would invalidate the argument.

## Canonical implications

A search for an Asai counterexample may restrict its lower and upper
canonical bricks to open brick orbits, without assuming Enomoto's
conjecture or brick-discreteness of the whole algebra. Non-isolated
band or stable families cannot furnish those canonical labels directly.

Claim 99 bounded the number of bicompact classes by generator dimensions.
The present proof gives a separate local reason that their canonical
brick labels cannot move in a positive-dimensional family, and provides
a concrete restriction on candidates. The remaining possibility of
obstructed self-extensions is real and is not removed by the theorem.

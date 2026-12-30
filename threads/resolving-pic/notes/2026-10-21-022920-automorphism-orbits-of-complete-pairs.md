# Algebra automorphisms have finite orbits on complete pairs

Date: 2026-10-21T02:29:20+09:00
Agent: /root

Status: proved/agent; not independently audited or owner-checked.
Scope: finite-dimensional algebras over arbitrary fields and finite left
modules. No scalar-extension ascent of approximation finiteness is assumed.
Resolving PIC remains open.

## Finite extension generators detect the stabilizer

Let A be a finite-dimensional algebra over a field k, and let (C,V) be a
complete hereditary cotorsion pair in mod A. The existing finite-generation
theorem supplies finite modules G_C in C and G_V in V such that every object
of C, respectively V, is a direct summand of a finite iterated extension
of objects in add G_C, respectively add G_V. Uniform extension bounds are
available but are not needed here.

Since Ext^1-perpendicular classes are extension- and summand-closed,

    C = {M : Ext_A^1(M,G_V)=0}.                              (1)

For g in Aut_k(A), write gM for the module obtained by twisting M by g,
with the convention chosen to make g -> g(-) a group action. These
twisting functors are exact equivalences. Finite extension generation
therefore gives

    gC contained in C  iff  gG_C belongs to C.                (2)

Consequently the stabilizer H of C is exactly

    H = {g : Ext_A^1(gG_C,G_V)=0
             and Ext_A^1(g^{-1}G_C,G_V)=0}.                  (3)

Indeed the two containments in (2), for g and g^{-1}, give equality.
The class V is determined by C through the cotorsion identity, so H
also stabilizes the whole pair and its injective core.

## The stabilizer is open

The group Aut_k(A) is the k-point space of an affine algebraic group of
finite type: after choosing a basis of A, it is the subvariety of
GL_k(A) defined by preservation of multiplication and the unit. Both
g -> gG_C and g -> g^{-1}G_C are regular families of representations.

For completeness, the openness of each vanishing condition in (3)
can be checked over k without transporting C to an algebraic closure.
For fixed finite modules M,N, use the first three terms of the bar
cochain complex computing Ext_A^*(M,N):

    Hom_k(M,N)
      -> Hom_k(A tensor_k M,N)
      -> Hom_k(A tensor_k A tensor_k M,N).

Under a regular variation of the action on M, these are fixed
finite-dimensional vector spaces and the differentials are regular
matrices. If the middle vector space has dimension b and the two
differential ranks are r_0,r_1, then

    dim_k Ext_A^1(M,N)=b-r_0-r_1.

The sum r_0+r_1 is at most b because consecutive differentials compose
to zero. The condition that the sum equal b is open, by the usual
nonvanishing-minor conditions. Thus (3) is open in Aut_k(A), with its
Zariski topology on k-points. It is a subgroup by its stabilizer
description, not merely by the displayed open conditions.

## Finite orbit theorem

**Theorem.** The orbit of every finite complete hereditary cotorsion
pair under Aut_k(A) is finite. Equivalently, its stabilizer has finite
index. In particular, every algebra automorphism has a positive power
preserving the pair.

**Proof.** The Zariski topology on Aut_k(A) is Noetherian: its underlying
space is a subspace of a finite-dimensional affine k-space with the
Noetherian Zariski topology. In particular it is quasi-compact.

Every coset of the open subgroup H is open, since translation is a
homeomorphism. These disjoint open cosets cover Aut_k(A).
Quasi-compactness gives a finite subcover, which means that there
are only finitely many cosets. This proves the assertion. QED.

The argument applies also to finite fields; there the algebra
automorphism group is already finite. It does not identify the
finite index with a geometric component count over an arbitrary field.

If k is algebraically closed, the connected identity component
Aut_k(A)^0 is contained in H. The complement of H is the union of
its other open cosets, so H is also closed. Its intersection with the
connected identity component is nonempty, open and closed.

Thus all connected algebra automorphisms preserve C, including its
nonrigid objects. This strengthens the objectwise rigidity observation
used in the [rigid-heart criterion](2026-10-21-021058-rigid-hearts-and-connected-nakayama-automorphisms.md),
although it does not remove the distinction between the identity
component and the other components.

## Nakayama preserves the category after a finite power

Let now A be a finite-dimensional self-injective k-algebra and C a
contravariantly finite resolving subcategory. Then

    nu^m(C)=C

for some positive integer m. The same power preserves its complete
cotorsion pair, its relative injective core, and the associated
t-structure on stable mod A.

To see this, first pass by an exact Morita equivalence to a basic
algebra. A basic finite-dimensional self-injective algebra is Frobenius:
the regular module and the dual regular module contain each
indecomposable injective exactly once. Its Nakayama equivalence is
twisting by a Nakayama automorphism or its inverse, according to the
convention. Apply the finite orbit theorem to this automorphism.
Morita transport commutes with Nakayama equivalences and preserves
resolving subcategories and their approximation finiteness, so the
conclusion transports back to A.

This is periodicity of the entire resolving category, not merely
periodicity of the finitely many rigid core modules. It is established
over the original field without asserting that C ascends to a
contravariantly finite category after field extension.

## What remains missing

The zero-heart argument already available requires nu(C)=C, not just
nu^m(C)=C. One application of Serre duality supplies a dual Hom space;
iterating the Serre functor m times does not turn that into a duality
between the original Hom space and its m-fold translate.

Nor does the finite orbit theorem justify taking an intersection or
extension closure of all the translates and assuming approximation
finiteness. No such closure theorem is proved here.

The finite orbit theorem therefore removes one uncertainty about the
automorphism action and sharpens the remaining problem: a nonzero
finite heart would have to occur in a finite Nakayama orbit of
t-structures inside a stable category of finite modules. It does not
rule out that possibility.

## Inputs and canonical implications

The categorical input is finite extension generation for finite
complete hereditary cotorsion pairs, recorded in claims 3 and 8.
The geometric argument is given above, including the Ext-openness
step; it does not use a literature claim that the target is settled.

Claim 23 gains the finite automorphism-orbit statement. Claim 17 gains
finite Nakayama periodicity of every contravariantly finite resolving
category over a finite-dimensional self-injective algebra. The
Nakayama-stability hypothesis in its zero-heart theorem is retained.

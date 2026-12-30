# Openness with specified modules and a specialization test for core membership

Date: 2026-12-26T15:40:08+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let X be a Noetherian scheme with a finite locally free algebra A and a
surjection onto a product of copies of the structure sheaf, with nilpotent
kernel. Fix two finite locally free families of modules M,N, referring
to local freeness over the base. Test points over algebraic closures of
their residue fields.

**Proposition.** The locus where there exists a finite complete hereditary
pair (C,V) with M in C and N in V is open. In particular the locus where
a prescribed module is in the core of some such pair is open. No
equal-characteristic restriction is needed.

The hypothesis here fixes all simple labels. The assertion keeps the two
memberships and does not prescribe the other members of the pair.

## A finite open lifting problem

Locally on the base write S for the sum of the specified simple families.
By the [one-sided test](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md#one-orientation-suffices-for-existence)
we need exactly

    0 → G → F → S → 0,
    Ext¹(F,G)=Ext²(F,G)=Ext¹(M,G)=Ext¹(F,N)=0.                     (1)

Indeed the epimorphism is a right add F-approximation of S. As in the
[one-epimorphism argument](2026-12-26-111259-a-parity-test-with-one-epimorphism.md),
it has the minimal approximations of the individual simples as direct
summands. Their domains generate C by extensions and summands, and
their kernels test C by first Ext vanishing.

Fix the rank of G. Use the free module of this rank for G and its
direct sum with S for F. In local bases the unknowns are the entries
in the top block row of the action matrices on F. The bottom row
is fixed by the quotient. Unitality and multiplicativity are closed
conditions. The four Ext vanishings are open on that closed scheme,
by finite terms of the ordinary bar cochain complexes and the matrix
rank conditions for exactness. This is a finite presentation over
the base.

This open part is smooth over the base. Here is the lifting calculation
in arbitrary characteristic. Work at a local Artin test ring with a
small extension, with kernel I killed by its maximal ideal. Choose
unital lifts of the matrices, retaining the specified bottom row, using
the actual lifted algebra and the given action on S. The error

    r(a,b) = ρ(a)ρ(b) − ρ(ab)

has values in Hom(F₀,G₀)⊗I, with 0 denoting the residue fiber. It is
bilinear over the residue field and normalized. The identity

    ρ(a)r(b,c) − r(ab,c) + r(a,bc) − r(a,b)ρ(c) = 0

follows by expanding and using associativity. It says exactly that r
is a degree-two cocycle in the normalized bar complex for the first
two modules in (1). By the degree-two vanishing it is a coboundary.
Subtracting a lifting one-cochain in the top row removes the error,
since I²=0. All open conditions persist.

For an explicit local smoothness argument, take a basis of A starting
with the unit and use just the normalized input matrices. At a solution
over a field the derivative of the equations r with respect to their
variables is the degree-one bar differential. The following bar
differential has kernel equal to its image by Ext²(F,G)=0. Choose a
subset of the scalar equations giving coordinates on that image by
projection. Their Jacobian has full row rank. The remaining equations
follow locally from these by the displayed identity, since the matrix
of that identity on the remaining coordinates has full column rank
at the point and hence on an open neighborhood. Thus the relative
Jacobian criterion applies even with a nonreduced base. Smooth maps
are open. Taking the union over ranks proves the proposition.

## Canonical implications

For example, for a fixed split integral family on a nonempty open
of Spec ℤ, if M is a core summand over ℂ then it belongs to a core
over the algebraic closure of every sufficiently large prime field.
Existence over ℂ passes to the geometric generic point since one
finite-type witness scheme has a point there after scalar extension.
The claim also applies to direct summands, by using the summand itself
as the prescribed module.

In particular **all** positive self-extensions must vanish simultaneously
at all those fibers. The degree at which a violation occurs may increase
with the characteristic. Testing each degree on a separate open
neighborhood would not suffice. More generally in a split family,
positive extensions between the two prescribed modules on a dense set
rule out the two memberships at every point in its closure whenever
that set is dense there.

The deformation calculation expands the [earlier lifting argument](2026-11-18-103931-lifting-complete-pairs-in-algebra-deformations.md)
using the new finite test. We do not assert that an arbitrary
self-orthogonal module enjoys the same openness.

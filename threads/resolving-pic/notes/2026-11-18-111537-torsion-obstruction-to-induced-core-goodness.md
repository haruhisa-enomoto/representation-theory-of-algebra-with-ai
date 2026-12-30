# The induced module on a matrix degeneration can have no complete realization

Date: 2026-11-18T11:15:37+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Let A be basic over k=ℂ, with primitive vertex idempotents e_a, and let
T=⊕T_j be the basic core of a finite complete hereditary pair. As in
[the induction construction](2026-11-18-110101-induced-cores-on-matrix-degenerations.md),
put H=End_k(T), N=H/A, E=A⋉N, and L=E tensor_A −. If LT generates the
core of any complete hereditary pair in finite E-modules, then

    gcd_a dim e_a T = gcd_j dim Hom_A(T_j,T).

The two integers can differ, even for T=DA and four-dimensional A. Thus
the proposed universal complete realization of LT is false.

## The two simple columns

Write R=k[[t]], K=k((t)), and take Λ=A[[t]]+tH[[t]] with special fiber
E. The geometric generic algebra is a matrix algebra with defining
simple T extended to the generic field. Its decomposition map from
generic to special G₀ has a single column v=(dim e_a T)_a. Indeed the
constant idempotents lift the vertex representatives of E, and their
ranks on the simple compute the special composition multiplicities.

Use the regular embedding of A as constants in Λ. For every X∈add T the
module Λ tensor_A X is an R-lattice. To see this, tensor the exact sequence
of right A-modules Λ → H[[t]] → N (last map takes the constant term
modulo A) with X. The first map stays injective because Tor_1^A(N,X)=0
by the induction construction. The target is R-free and finite, so its
submodule is finite free. Reduction of the tensor product gives LX and
localization gives H_K tensor_A X. In particular the direct sum of these
lattices for X=T_j is a lift of LT. Its generic summand indexed by j is a
sum of dim Hom_A(T_j,T) copies of the matrix simple, since H=T tensor_k DT.

Suppose LT generates a complete core. Rigidity identifies this lattice
with the core lift of [claim 52](2026-11-18-105144-deformation-invariance-of-the-counting-defect.md).
The generic endomorphism algebra of the lift is again a full matrix
algebra, since the lifted module is isotypic generically. On its unique
simple the projections onto the lifted summands have ranks
w_j=dim Hom_A(T_j,T): under matrix Morita equivalence these are the
projections onto the corresponding multiplicity spaces (duality to
account for the opposite algebra preserves their ranks). The special
summands LT_j are indecomposable and pairwise distinct, so these
projections lift precisely the special primitive representatives. The
second decomposition map has single column w. Claim 52 gives

    ℤ^{s(A)} / ℤv ≅ ℤ^{|T|} / ℤw.

For a nonzero integral column its cokernel has cyclic torsion of order
the gcd of its entries, with order one denoting trivial torsion. This
proves the test, beyond the free-rank obstruction.

## Four-dimensional example

Take the algebra with two orthogonal vertices e_1,e_2, a radical basis
u=e_1 u e_2 and z=e_2 z e_2, and all products of two radical elements
zero. Its corner dimensions, with entry dim e_a A e_b in row a and
column b, are

    1  1
    0  2.

Take C=mod A, with its ordinary injective cogenerator T=DA. This module
is basic with summands I_j=D(e_j A). Then dim e_a T=dim A e_a gives
the column sums (1,3). For the other decomposition column use
Hom_A(I_j,DA) ≅ D I_j as vector spaces. Its entries are dim e_j A,
the row sums (2,2). The two cokernels are ℤ and ℤ ⊕ ℤ/2. They cannot
be isomorphic.

Here the original pair is complete, and E satisfies PIC. The induced
LT is Wakamatsu tilting with two summand types, the correct numerical
count, yet no complete hereditary pair over E has core add LT.
Different choices of a resolving subcategory over this same E cannot
repair the induction. By vector-space duality the analogous coinduction
recipe can also fail, applied to the opposite algebra and dual core:
E on that side is the opposite square-zero algebra, and the coinduced
dual of T identifies with D(LT). Dualizing a putative complete pair
would realize LT.

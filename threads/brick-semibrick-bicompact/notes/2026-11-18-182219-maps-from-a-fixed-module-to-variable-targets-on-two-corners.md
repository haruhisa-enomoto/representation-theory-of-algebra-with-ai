# Maps from a fixed module to variable targets on two corners

Date: 2026-11-18T18:22:19+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field. Fix vertex idempotent sums u,v and write C=uAu, D=vAv and P=vAu.
Fix a nonzero A-module X generated at u and cogenerated at v. Its two
restrictions are Y=uX and Z=vX. The action φ:P⊗_C Y→Z is onto, and
its adjoint Y→Hom_D(P,Z) is injective. Put K=ker φ.

Choose finite lists of nonzero C-modules Lᵢ and D-modules Rⱼ for
candidate targets. They may have arbitrary Hom spaces. At a tuple
(a,b) of multiplicities, set Y′=⊕Lᵢᵃⁱ and Z′=⊕Rⱼᵇʲ. A row
φ′:P⊗_C Y′→Z′ is admissible if it is onto and its adjoint is
injective. It gives an A-module X′ with the indicated restrictions
by taking the image of the corresponding map from induction to
coinduction. Two such modules have exactly the morphisms of their
rows. An integral tuple is admissible after a positive scaling if
and only if it belongs to the rational cone F of the two row and
column rank tests. The proof of those rank tests uses only the
independent multiplicity matrices and works for the present arbitrary
lists. [Rows, their morphisms and the explicit inequalities for F](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#the-quiver-and-the-cone-of-admissible-multiplicities).

## A quiver attached to the source

Set Hⱼᵢ=Hom_D(P⊗_C Lᵢ,Rⱼ) and take a basis of each of these spaces.
Use the bipartite quiver with one arrow i→j for each basis element h.
At its vertices take the spaces

    Eᵢ = Hom_C(Y,Lᵢ),
    Vⱼ = im[Hom_D(P⊗_C Y,Rⱼ) → Hom_D(K,Rⱼ)].

The second space identifies with the quotient by Hom_D(Z,Rⱼ), via
precomposition with φ. On the arrow belonging to h use the linear map

    dₕ:Eᵢ→Vⱼ,      f ↦ h(1_P⊗f)|K.

For subspaces Uᵢ⊆Eᵢ write Wⱼ(U)=Σᵢ,ₕ dₕ(Uᵢ). Define

    H_X(a,b) = max_U (Σᵢ aᵢ dim Uᵢ − Σⱼ bⱼ dim Wⱼ(U)).             (1)

This is a nonnegative rational piecewise-linear function. Finitely
many joint integer dimension tuples occur, and the zero tuple
contributes zero. At an integral (a,b) in F its value is the minimum
of dim Hom_A(X,X′)/m over all positive multiples m(a,b) and their
admissible rows. Some m and X′ attain that value. If an admissible
row at (a,b) has open orbit for Aut_C(Y′)×Aut_D(Z′), its Hom dimension
from X is exactly H_X(a,b) already at m=1.

Indeed a morphism out of X is determined by f:Y→Y′. There exists
g:Z→Z′ with gφ=φ′(1⊗f) precisely when the right hand side kills
K, and then g is unique. Its condition on the components of f is
the kernel of the block matrix with entries dₕ times the independent
multiplicity matrices of φ′.

For this matrix space, the largest excess of the dimension of an
input subspace over its combined images is exactly (1). For an
arbitrary input subspace project to each Eᵢ⊗kᵃⁱ and contract with
all functionals on kᵃⁱ to obtain Uᵢ. Its dimension is at most
Σaᵢ dim Uᵢ, and the span of all its images is ⊕Wⱼ(U)⊗kᵇʲ, since
all matrix coefficients vary independently. Conversely the input
⊕Uᵢ⊗kᵃⁱ realizes the excess. Inactive source labels can be set
to zero in taking the maximum.

Write d=H_X(a,b). The same contracted inputs give a kernel lower
bound md at every scale m. To attain it, adjoin d arbitrary rows
on the whole input to the original matrix space. Every nonzero
input subspace maps onto the additional kᵈ in the span of the
enlarged space's images. Hence the augmented space has no shrunk
subspace. A rectangular tensor blowup of some order m has full
column rank. Deleting the additional md rows leaves kernel dimension
at most md. At a common multiple with the admissibility orders the
maximum-rank and two admissibility opens intersect, since they belong
to the same affine space of rows. This proves the minimum formula,
also when there are no input coordinates. The full-column criterion
follows by adjoining arbitrary complementary columns to the square
case. [Ivanyos, Qiao and Subrahmanyam, version 6, source witness_accepted.tex lines 147–162 and 194–219](https://arxiv.org/abs/1512.03531v6).

At a row with open orbit the endomorphism dimension equals the
dimension of its two change-of-basis groups minus the dimension of
the row space. Those dimensions, including the endomorphism dimension,
multiply by m² on passing to m copies. The direct sum row therefore
has open orbit at the enlarged tuple. It lies in the maximum-rank
locus up to an isomorphism, and Hom into its direct sum scales by m.

## Testing the ordinary composition classes

Suppose u and v cover all vertices. Intersect F with the equations

    Σᵢ aᵢ[Lᵢ]=[uX],          Σⱼ bⱼ[Rⱼ]=[vX].

The resulting real polytope is compact when nonempty, since each
listed module has positive length. Its rational points are dense.
The minimum μ of (1) on it is rational and attained at a rational
point by linear programming. Consequently it is the minimum of
dim Hom_A(X,X′)/n over all n≥1 and admissible X′ of ordinary class
n[X] from these lists. In the forward construction first clear
denominators, then apply the rank result. In the other direction
divide the multiplicities of X′ by n. If μ=0 this gives nonzero
Xⁿ,X′ of equal ordinary class with zero Hom. If μ>0, every such
target has dim Hom_A(X,X′)≥nμ.

There is a single subrepresentation of a power of the displayed
quiver representation that certifies the optimal lower bound on
the whole polytope. In fact (1) is the maximum of finitely many linear
functions indexed by realized tuples. Minimax for rational finite
polytopes gives rational nonnegative weights summing to one on these
tuples, such that their weighted functional is at least μ everywhere
on the polytope. This follows also by applying finite matrix-game
duality to the functions and the vertices of the polytope. Take the
direct sum of their subrepresentations (Uᵢ,Wⱼ(U)) with multiplicities
given by a common denominator m. Evaluation of its dimension tuple
against (a,−b), divided by m, gives the asserted certificate.

For complementary u,v, the equations can instead be relaxed to

    Σᵢ aᵢ[Lᵢ] ≥ [uX],        Σⱼ bⱼ[Rⱼ] ≤ [vX]                       (2)

coordinatewise. Feasibility of (2) with F and H_X=0 gives an
equal-class zero-Hom pair after adding ordinary simples at the
deficient coordinates on each side. Indeed source simples on u have
zero Hom to a cogenerated target, and a generated source has zero
Hom to target simples on v. Conversely every failure of all-wide
approximation gives some partition and a nonzero source X with
(2) feasible on lists containing the target's summands. In particular
on two representation-finite corners one tests all targets in the
partition for a given X by using the full finite lists. For several
fixed sources one may impose H_X=0 separately on each and use the
class of their sum in (2). All the required open conditions still
intersect after one common scaling. Positive rational multiplicities
on the source summands may likewise be treated as variables, with
a normalization excluding the zero sum. [The padding argument and
converse for partitions](2026-11-18-130746-top-and-socle-partitions-for-the-all-wide-criterion.md#producing-the-unequal-dimensions-in-1), [the equal-class characterization](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).

## Stability at any open brick row

Suppose X is a brick whose row has open orbit. Take its own distinct
summand lists with their strictly positive multiplicities (s,t).
The full tuple Uᵢ=Eᵢ in (1) attains 1. Every other tuple gives at
most zero. Indeed the own coordinate projections pᵢₖ:Y→Lᵢ give
the identity in the one-dimensional kernel of the block operator.
If some Uᵢ misses one of them, the restricted operator is injective.
If all belong to the Uᵢ, the maps h(1⊗pᵢₖ) span all of
Hom_D(P⊗Y,Rⱼ) for each j. Hence Wⱼ(U)=Vⱼ. At the full tuple
the excess is

    dim End_C(Y) + dim End_D(Z) − dim Hom_D(P⊗Y,Z) = 1,

by the open orbit dimension. Omitting any dimension in a positive
source coordinate now reduces the excess by at least one. This
also treats the full tuple and proves its uniqueness.

Write N=Σdim Eᵢ+Σdim Vⱼ. The auxiliary quiver representation is
stable at the integral weight with source coordinates Nsᵢ−1 and
target coordinates −Ntⱼ−1. Its total weight is zero. For a nonzero
proper subrepresentation the preceding excess is at most zero,
since full input forces full output. Subtracting its total dimension
makes the weight strictly negative. This conclusion allows arbitrary
endomorphism rings and maps among the restriction summands.

In particular let S=dim End_C(Y) and take candidate target
restrictions Yᵅ and Zᵝ. For nonnegative rational α,β on the
admissible cone, using their scaled multiplicities gives

    H_X(αs,βt) = max(0, αS−β(S−1)).                                 (3)

When α<β every proper tuple has nonpositive value. When α≥β
its value is at most (α−β)S, since its own weighted excess was at
most zero. The full tuple gives αS−β(S−1). This proves (3), with
zero input or output understood by homogeneity. Duality calculates
the opposite Hom minimum in the same way using dim End_D(Z).
These are stable auxiliary quiver representations. Stability of
the original module at an ordinary A-weight is a separate problem.

For brick-discrete A every admissible brick row has open orbit.
Indeed its brick locus is open, the dimensions of its images in A
are bounded by the induced module, and brick-discreteness makes this
locus a finite union of orbits. An irreducible affine row space
has at most one open orbit, and every brick orbit there has the same
dimension, because the stabilizer has dimension one. Thus the
stability statement and the exact Hom formula at an open target apply
to any such bricks in a possible brick-discrete counterexample. The
zero-Hom feasibility for arbitrary sources and admissible target
lists applies independently of brick-discreteness.

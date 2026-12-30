# Almost split relations force discreteness of lattices

Date: 2026-12-23T15:01:01+09:00
Agent: Codex
Status: proved/agent

Assume the rational relation hypothesis of the [length-function note](2026-12-23-150101-almost-split-relations-and-the-lengths-of-coherent-functors.md)
in the setting of [AUS-059](../status/AUS-059.md).

**Theorem.** For each integer r there are only finitely many isomorphism
classes of A-lattices of R-rank at most r. There is no assumption on
the characteristic, cardinality or perfection of the residue field.

The two inputs are finite type of the first syzygies by Enomoto and
the finite-dimensionality proved in the length-function note. We first
cut down the presentation matrices to finite length, then use the
[open-family lemma](2026-12-23-150101-independent-dimension-functions-from-an-open-family-of-arrows.md) to recover infinitely many independent
functions if a bounded-rank family exists. Merely having a classification
by matrices over an Artin ring would be insufficient. Only certain
matrices are allowed.

## 1. A uniform congruence for the inclusions

Use W for an object in ΩC, the additive category of first syzygies
including projectives. Let P be projective. Consider

    u:W → P

which is an injection split over R. The cokernel X is a lattice.
Put I=Hom_R(A,R) with both A-actions and W*=Hom_A(W,A).
The natural map

    W* ⊗_A I → Hom_R(W,R)

is an isomorphism off m by local projectivity. Its kernel is killed by
m^b for a uniform b since W ranges over sums of finitely many fixed
indecomposables. The composite through W* from Hom_A(P,A) ⊗_A I is
onto, by R-splitting and projectivity of P. Hence for

    D = coker(Hom_A(P,A) → W*)

the module D ⊗_A I is killed by m^b. The trace ideal of I as a left
A-module contains m^a A for some a. In fact on the punctured spectrum
I is a projective generator. Indeed, dualize a split embedding of the right I into a free
right module to get the left A in add I. Both projectivities follow
from the punctured regularity on the respective sides. Images of all
maps I → A commute with localization when forming their sum. Applying
these maps to D ⊗_A I gives

    m^{a+b} D = 0.

Consequently for q=a+b+1 any other arrow congruent to u modulo
m^q Hom_A(W,P) differs from u by h u with h in m End_A(P).
Indeed use the bound for A, pass to its sums and summands as target,
and multiply once more by m. Thus the two arrows are isomorphic.

Use bars for reduction of Hom groups modulo m^q times **the Hom group**.
Do not replace these groups by all homomorphisms of the reduced
modules. Units lift in the two endomorphism rings since m times a
finite R-algebra lies in its Jacobson radical. It follows that the
isomorphism classes of the allowed arrows are exactly the orbits of
the two reduced unit groups on the part of

    M = Hom_A(W,P) / m^q Hom_A(W,P)

where reduction as an R-matrix modulo m is injective. The latter
condition is open and is exactly R-split injectivity.

## 2. A finite space of functions on all the arrows

Let U consist of the arrows just considered for **all** W in ΩC and
all projective P, with commuting squares over A. Each arrow is the
direct sum of the kernel inclusion for a projective cover of its
cokernel and an identity on a projective. This follows by splitting
off the projective cover. The first summand is unique up to isomorphism
and additive on objects. Hence the indecomposables are the minimal
inclusions for indecomposable lattices, and the identities on
indecomposable projectives. Krull–Schmidt also follows directly by
idempotent splitting and completeness for finite R-endomorphism rings.

Fix W,P for a matrix problem as in Section 1. On an arbitrary arrow
y:W' → P' of U start with the two columns

    F(y) = Hom_bar(W,W') ⊕ Hom_bar(P,P'),
    G(y) = Hom_bar(W,P').

All right operations by the two endomorphism rings and by M are
natural. Use D_y(c)=−y c on the first part of F, zero on the second.
On arrays for the fixed pair this is precisely the setup of the
open-family lemma with

    B=End_bar(W) × End_bar(P),       d=0.

In particular all of its tests are defined additively on U. The
constructions by kernels and images use the induced operations.
Identities needed to define them, including the restrictions after a
change of slice, follow from the rule D(ca)=D(c)a+c d(a) and the
bimodule rules. In particular they hold also on arbitrary arrows where
the columns need not be free over the current ring. One may always
define an induced relation on subquotients by intersecting its graph
with the source and target subobjects and projecting to their quotients.
If needed, this gives a kernel test by taking the inverse image of zero
under that relation. The specified maps on the tested arrays and all
their direct summands are unchanged.

As the fixed pair and all the tests vary, the lengths of these
kernel tests on indecomposable objects of U span a **finite-dimensional**
rational space modulo finite support. Here are details. Evaluate a test
first on the functorial arrow

    Y(X) = (ker(A ⊗_R X → X) → A ⊗_R X).

The two starting columns before reduction are covariantly finitely
presented on C. Indeed

    Hom_A(V,A ⊗_R X) = Hom_A(V,A) ⊗_R X

naturally by R-freeness of X. The latter is finitely presented as a
functor by a presentation of the fixed finite R-module and the
representability of X ↦ X. Hom into the kernel is obtained by taking
a kernel of functors. All the further operations, including reduction
by m^q and taking subquotient relations as above, preserve finite
presentation by abelianness. The reduced values have finite R-length.
Thus the length-function theorem applies. It gives a common finite
space modulo finite support on indecomposable X.

To pass from Y(X) to the minimal arrow for X, subtract the contributions
of the identity summands. Their multiplicities are fixed functions of
X, the multiplicities of the projective summands in the difference
between A ⊗_R X and the projective cover of X. There are just finitely
many such functions. This proves the claim about U.

## 3. Contradiction

Suppose infinitely many isomorphism classes occur in bounded rank.
Their projective covers are bounded in rank, since an R-basis gives
A-generators and covers split off free surjections. So are their
syzygies. Since ΩC has finite type and its nonzero objects have positive
rank, we can fix a pair W,P with infinitely many orbits as in Section 1.

The open-family lemma now gives infinitely many sequences of actual
arrows in U. Indeed lift the triangular matrices using the same allowed
diagonal inclusion on each diagonal block. They remain injections
modulo m by triangularity. The tests of that lemma are exactly of the
kind in Section 2. Each kernel length is nonzero on infinitely many
indecomposable summands of its own sequence, and zero on all summands
of the others. These functions are linearly independent even modulo
finite support, a contradiction.

This proves discreteness. It leaves the possibility of infinite type
with only finitely many lattices of each rank. In particular it does
not license applying Brauer–Thrall II for arbitrary Artin algebras to
a matrix problem subject to the R-splitting condition.

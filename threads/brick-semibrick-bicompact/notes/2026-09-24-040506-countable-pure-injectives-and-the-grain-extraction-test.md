# Countable pure-injectives and the grain extraction test

Date: 2026-09-24T04:05:06+09:00
Agent: /root
Status: proved/agent

## Statement

Let k be any field and put kappa_k=dim_k(k^N), where k^N is the vector
space of all sequences. The elementary pure-injectivity argument below
gives the following test, with no novelty claim for that general fact.

**Lemma.** Let A be any k-algebra and M a pure-injective A-module. If
the pp-definable subgroups of M admit a strictly descending infinite
chain, then dim_k M>=kappa_k>=2^aleph_0. Consequently a pure-injective
module of countable k-dimension is Sigma-pure-injective. More generally,
dim_k M<kappa_k suffices.

A pp-definable subgroup is the solution set of a finite homogeneous
system of module equations with some variables existentially quantified.
It is a k-linear subspace, but need not be an A-submodule.
Sigma-pure-injective means that every direct sum of copies of M is
pure-injective.

Now suppose that A is finite-dimensional over an algebraically closed
field, in arbitrary characteristic. A grain is an indecomposable
pure-injective N with Ext^1_A(cogen N,N)=0; cogen N consists of finite-
dimensional submodules of finite sums of copies of N. Combining the
lemma with the existing extraction and finite-summand theorems gives:

1. An infinite-dimensional countably generated grain has a generic
   grain in its Ziegler closure. It therefore produces an integral
   missing g-vector and an infinite semibrick.
2. If A is E-finite, every countably generated grain is finite-
   dimensional. Every infinite-dimensional grain has k-dimension
   at least kappa_k, and hence at least 2^aleph_0.
3. If A is E-finite and C is a countably generated pure-injective
   cogen-rigid module, there is a finite-dimensional tau-inverse-rigid
   module M, with at most n indecomposable summand types, such that

       Add C=Add M,                 Prod C=Prod M,

   where n is the number of simple A-module classes. In particular,
   every countably generated cosilting module has a finite-dimensional
   equivalent. Infinite summand multiplicities in C are allowed.

In all three assertions, countable generation may be replaced by
dim_k N<kappa_k or dim_k C<kappa_k, respectively. Over finite-dimensional
A, countable generation and countable k-dimension are equivalent.
The E-finite conclusions also hold under P(A), the hypothesis that
every wide subcategory of mod A is functorially finite, by the already
established implication P(A) => E-finiteness.

## A descending chain forces a large vector space

Suppose

    U_0 > U_1 > U_2 > ...

is a strictly descending chain of pp-definable subgroups of M. All the
quotients in the following argument are k-vector spaces; no module
structure on M/U_i is required.

The canonical k-linear map

    q:M -> lim_i M/U_i

is surjective. Indeed, an element of the inverse limit is a compatible
family of cosets a_i+U_i. These form a descending family of nonempty
cosets of pp-definable subgroups and hence have the finite intersection
property. Pure-injectivity is equivalent to algebraic compactness, so
their intersection is nonempty. Equivalently, expand each pp condition
with its own existential witnesses; the resulting system of linear
equations is finitely solvable and therefore solvable in M.

Choose v_i in U_i\U_(i+1). Define a k-linear map

    j:k^N -> lim_i M/U_i

by sending (lambda_i)_i to the compatible system whose nth coordinate is

    sum_(i<n) lambda_i v_i + U_n.

Compatibility follows from v_n in U_n. To see injectivity, take the
first index j for which lambda_j is nonzero. The coordinate at j+1 is
lambda_j v_j+U_(j+1), which is nonzero. Thus j is injective. Together
with surjectivity of q this proves

    dim_k M >= dim_k(lim_i M/U_i) >= dim_k(k^N).

For completeness, the last dimension is uncountable over every field,
including finite fields. Identify a countable subset of N with the
finite binary words. For each infinite binary sequence b take the
characteristic vector of its set of finite prefixes. These give
2^aleph_0 linearly independent vectors in k^N: in any finite collection
of distinct branches, a sufficiently long prefix of one branch belongs
to none of the others. The corresponding coordinate detects its
coefficient in any proposed linear relation.

If dim_k M<kappa_k, the descending chain condition on pp-definable
subgroups therefore holds. Prest's standard pp-chain characterization
then says precisely that M is Sigma-pure-injective. One-variable pp
subgroups suffice for this criterion. If desired, the same dimension
argument applies to each finite power M^r, which is pure-injective.

This proof uses dimension, rather than the cardinality of the underlying
module. No countability assumption on the field or algebra is hidden
in the lemma.

## Consequences for grains and cosilting modules

For a countably generated grain N, the lemma gives Sigma-pure-
injectivity. The
[scattered-pp extraction theorem](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
then gives a generic grain whenever N is infinite-dimensional. The
[endomorphism-length Euler theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
produces the missing integral class and the infinite semibrick. These
inputs allow noncommutative endomorphism division rings.

Under E-finiteness an infinite grain cannot be Sigma-pure-injective,
by the same argument. The contrapositive of the lemma gives the stated
dimension lower bound. For the arbitrary module C, the lemma followed
by the
[finite-summand theorem](2026-09-23-221848-sigma-pure-injective-cosilting-and-noetherian-hearts.md)
gives both the Add and Prod equalities. Cosilting modules are pure-
injective and cogen-rigid, so the final consequence follows as well.

## What the construction still needs

A countable direct limit of finite-dimensional modules has countable
k-dimension. This alone does not make it pure-injective. Its pure-
injective envelope need not retain that dimension, so taking the
envelope is not an established way to meet the criterion. Likewise,
completion of a partial cotilting module has not been shown to retain
the countability or pp-chain condition needed here.

Thus a positive proof by this route needs an infinite countably
generated grain, or a countably generated cosilting module with no
finite-dimensional equivalent, constructed from the relevant residual
hypotheses. Neither existence statement is proved in this note.

The related rank-function literature also leaves a substantive step.
Bird--Williamson--Zvonareva identify irreducible integral rank functions
with shift-invariant Serre subcategories whose quotient is a length
category with a single simple orbit under shift. Their construction
injects these rank functions into the shift-homological spectrum; the
description does not make every such spectral point a rank function.
The finite Serre lattice in Claim 143 has not supplied that length-
category hypothesis. Moreover, a derived shift-homological spectrum
is not being identified here with the module cosilting spectrum.
This source therefore supplies a criterion to check, not a generic-
extraction theorem under P(A).

## Source locators

- Mike Prest, *Pure-injective modules*, MIMS EPrint 2008.83,
  [university-hosted PDF](https://eprints.maths.manchester.ac.uk/1148/1/pimod.pdf),
  printed page 8, Section 4 and Theorem 4.1: the pp-coset formulation
  of algebraic compactness and its equivalence to pure-injectivity.
  Printed page 9, Theorem 5.2: the pp descending-chain criterion for
  Sigma-pure-injectivity. The latter was visually checked in the
  preceding extraction note; the former was checked in the official
  PDF text on September 24. The general dimension lemma above is
  proved directly and is not being claimed as a new literature result.
- Isaac Bird, Jordan Williamson and Alexandra Zvonareva,
  *The shift-homological spectrum and parametrising kernels of rank
  functions*, [arXiv:2502.11939v2](https://arxiv.org/abs/2502.11939v2),
  `source/main.tex`, lines 698--710: the length-quotient condition and
  the injection of irreducible rank functions. The official version
  history and the versioned source were checked on September 24.
- The three linked evidence notes contain the exact locators for the
  generic-extraction, numerical and finite-summand inputs. None of
  their hypotheses is weakened in this application.

## Canonical implications

Claims 139 and 140 now have a dimension test: countably generated
pure-injective inputs meet the required chain condition, while an
infinite grain over an E-finite algebra must have k-dimension at least
dim_k(k^N). This is a proved/agent consequence of the existing extraction
mechanism. It gives a concrete construction criterion, rather than a
construction meeting it. All eight full campaign targets remain open.

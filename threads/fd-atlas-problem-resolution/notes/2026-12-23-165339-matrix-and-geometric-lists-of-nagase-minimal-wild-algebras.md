# A matrix list for Nagase minimality and a geometric list over algebraically closed fields

Date: 2026-12-23T16:53:39+09:00
Agent: Codex
Evidence: proved/agent
Targets: [FDA23-024](../status/FDA23-024.md) and [Ringel Problem 3](../../ringel-combinatorial-survey/QUESTIONS.md#problem-3--nagase-minimal-wild-algebras).

These are structural classifications with unbounded indices. In particular
they do not give a uniform bound for deciding tameness. The first gives
parameters over **every field** with the k-wildness convention of Atlas
§2.2 and with either convention for full exact embeddings in §10.2.3.
The second gives an irredundant list by countable Boolean combinations
of finite polynomial tests over an algebraically closed field. Neither
requires knowing a list of wild algebras or classifying their
indecomposable modules.

## I. Matrices over an arbitrary field

Use positive integers r and 1≤d≤r².

1. Take row-reduced d-planes in the r by r matrices containing the
   identity and closed under multiplication. Use their ordered
   reduced rows as the multiplication table. Require that the
   commutant have no idempotents other than 0,1. Use three linear
   arrays on the rows satisfying the derivation rule and independent
   modulo commutators with fixed matrices. Keep the table for these
   parameters if the two matrix-unit maxima in
   [test (1)](2026-12-23-165339-faithful-self-extensions-and-the-minimum-size-of-a-wild-source.md) agree in every size. Denote this initial
   collection by L. Its matrices encode the action on one faithful
   indecomposable. The array indices and the entries to use for
   test (1) depend on no further algebra.
2. Remove a table R if there is a multiplicative unital linear
   map of full target rank to a table of L of strictly smaller
   dimension. Call the resulting collection M.
3. For each R in M take B in M with fewer simple classes. Use any
   full idempotent e in a matrix ring over B and put C=e Mat_h(B)e
   (full means its two-sided ideal is the whole matrix ring).
   For the k-linear convention use the given scalars of C. For
   unrestricted embeddings use each central field map k→Z(C) making
   C finite-dimensional, with these as its scalars for this step.
   Remove R if there is a unital multiplicative linear map
   i:R→C for which the following span inside C⊗ₖC has dimension
   (dim C)²−dim C:

       span { x i(a) ⊗ y − x ⊗ i(a) y  |  x,y in a basis of C, a in a basis of R }.

The remaining tables, with no further exclusions, are the
Nagase-minimal wild algebras. Distinct presentations have the
same output exactly under an invertible basis change of the
multiplication table over the **original** k. This is a single
finite polynomial-system test over k, with no marking retained.
The number of simple classes used in step 3 is the number of
matrix factors of the semisimple quotient. It can alternatively
be read off from a complete decomposition of 1 into primitive
idempotents by grouping equivalent ones via matrix units.
Indices r,h and the sizes in (1) are unbounded. Over unrestricted
fields the scalar copies in step 3 are genuine field data and
solvability of polynomial systems is understood over k. No computability
of an arbitrary ground field is assumed.

For k-linear embeddings step 3 has an entirely internal replacement.
Remove R if **some** occurrence of its isomorphism class in step 1
has a flag of invariant subspaces on kʳ with factors drawn from fewer
than s(R) pairwise Hom-orthogonal bricks. This is a finite flag test
per occurrence, by the [minimum formula](2026-12-23-165339-faithful-self-extensions-and-the-minimum-size-of-a-wild-source.md). Over algebraically
closed fields it is valid for both conventions.

### Proof of completeness

By the [self-extension theorem](2026-12-23-165339-faithful-self-extensions-and-the-minimum-size-of-a-wild-source.md), every member of L is wild
and L contains every minimal wild algebra. Any proper wild quotient
has a quotient minimal wild by dimension descent, so M is precisely
the quotient-minimal wild list. This also shows that in considering
a smaller wild source we can take it in M by inflation. Conversely
a smaller source in M suffices to exclude a target.

For an additive full faithful exact embedding mod B→mod R let P be
the image of the regular module. It is an (R,B)-bimodule, using
the action of the endomorphisms of the regular module. The right
B-module is finitely generated: R-scalars give a central field copy
in End_R(P)=Bᵒᵖ, so a vector-space generating set suffices. Exactness
and presentations show that the functor is P⊗_B− and P is projective
as a right module. It is a generator because its tensor with each
simple is nonzero. Hence C=End_{Bᵒᵖ}(P) is a full corner as above.
The action gives a unital ring map i:R→C. We allow a kernel.
The scalar map lands in the center of C by the observation about
End_R(P), and C is finite for this action as a subspace of Endₖ(P).

The functor is Morita equivalence to mod C followed by restriction.
Restriction along i is fully faithful iff C⊗_R C→C is bijective.
Indeed this is its adjunction counit at the regular module and
presentations suffice. Surjectivity is automatic and the displayed
span is the space of balancing relations. Conversely each such
full restriction gives the required full exact embedding. The
category of finite-length C-modules is independent of the choice
of central field over which C is finite-dimensional.

### Scalar qualification for unrestricted embeddings

Over a nonclosed field the non-wildness of a k-algebra need not a
priori persist under changing its central copy of k. This is
why the span test for unrestricted embeddings admits maps with kernel. In
the k-linear case a kernel is impossible by minimality. In the
algebraically closed case, a wild B remains wild for the new scalars.
Indeed it fails generic tameness, a ring property, and tame is
equivalent to generically tame by Crawley-Boevey ([CB91](../SOURCES.md)).
This also proves the assertion about using the internal flag test
for both conventions in that case.

## II. An irredundant list over an algebraically closed field

Here the integers indexing the tests are just dimensions and flag
sizes. We give a geometric formula for **the minimum rank itself**.
For a table A and d≥1 use the [projective variety Z_d](../../ringel-combinatorial-survey/notes/2026-12-23-164733-counting-families-by-nilpotent-endomorphisms.md)
of quotients X of Aᵈ of dimension d with a compactified nilpotent
endomorphism. All dimensions below are dimensions of constructible
sets in Z_d, and a test involving auxiliary data uses the dimension
**after forgetting** the choices of flags and their identifications.

* W_d holds if dim Z_d>d².
* D_d holds if for some fixed nonzero a∈A the locus where aX=0
  has dimension >d².
* L_{d,r} holds if for some **fixed** semibrick S of r members,
  each of dimension at most d, the locus where X has a filtration
  by S has dimension >d².

The quantifier over a or S is **outside** the dimension test. Allowing
these data to contribute their parameter dimensions would give a
different answer. The minimum r occurring in L_{d,r} for some d is
the minimum rank of a full exact wild source, with infinity for no
source. Thus the complete list in dimension b is as follows.

* Take the associative unital b-dimensional tables, grouped by
  the number s of simple classes.
* Keep those in the union of the W_d. Delete the union of the D_d
  and of the L_{d,r} for 1≤r<s. Take one parameter per isomorphism
  class by the rule below.

The W_d assertion is the component theorem. For the D_d test the
quotients killed by a and their endomorphisms are exactly the same
variety constructed for A/(AaA). This proves the quotient deletion.

To check the minimum formula, the image of a full exact embedding
from a wild B is filtered by the images of its simples, a fixed
semibrick. After changing scalars as above the embedding is k-linear
and B is still wild. The wild families in the component theorem
therefore give the dimension excess in this filtered locus. If
some simples are unused at the chosen dimension we can omit them.
Conversely all the filtered X of dimension d lie in the finite
Loewy truncation W_d(S) of Filt(S) (here the subscript means Loewy
length at most d). This is the category of a finite-dimensional
algebra of rank r by the [truncation construction](2026-12-23-165339-faithful-self-extensions-and-the-minimum-size-of-a-wild-source.md).
If it were tame, finitely many one-parameter families and points
in each bounded size would suffice for its indecomposables.
Only bounded sizes in that category can occur in our X, since
length there is at most d. Its inclusion is tensor by a finite
bimodule, so takes these to algebraic families on finitely many charts.
Full faithfulness preserves indecomposable summands. The dimension
estimate of the component theorem now gives at most d² on this
locus, a contradiction. This proves the formula without enumerating
any smaller algebra.

### Polynomial parameters

Each fixed-index test uses finite Boolean combinations of polynomial
equations in the table entries, constructible before specializing them.
For S take module matrices of the indicated sizes and use ranks of
the intertwining equations for brick and orthogonality. Use all words
of length at most d on these letters with the desired total dimension.
On any Grassmann chart use matrices for a flag basis, imposing block
triangular action and the chosen diagonal matrices. Project to the
table, the fixed S and the coordinates of Z_d. The D_d construction
instead keeps a as a parameter. To test whether a constructible
fiber has dimension at least j on an affine chart, test whether its
projection to some j coordinates contains a nonempty open of affine
j-space. Indeed a transcendence basis can be chosen among coordinate
functions of an irreducible component. A dense constructible image
contains an open, and after elimination in disjunctive normal form
density of a clause says its equalities specialize identically to
zero and its inequations to nonzero polynomials. Project the fixed
data **last**. All projections can use the finite rank operation of
[Atlas Claim 94, Part II §1](2026-12-23-141504-irredundant-parameters-for-the-one-symbol-list.md).
Associativity, existence of a unit and the primitive-idempotent
calculation of s use the same operations.

To give parameters without any equivalence relation on the output,
apply [the finite polynomial coding rule, §3](2026-12-23-141504-irredundant-parameters-for-the-one-symbol-list.md)
to the **whole** constructible set of b-dimensional unital associative
tables, with change of basis as equivalence. This gives finite nonempty
sets of representatives of bounded size, encoded by the coefficients
of the product of their normalized linear factors. Only then impose
the countable tests one at a time, on any factor (equivalently project
the existence of a factor passing that individual finite test).
All factors are isomorphic, so the result commutes with every Boolean
combination used here. This order matters since the parameter rule
uses constructibility of its initial set. The resulting sets in
coefficient space are a countable union minus a countable union of
explicit constructible sets in each rank. Any normalized factor
reconstructs the requested algebra.

## Interpretation

These lists solve the membership and parametrization questions by
structural conditions. They are not finite identification algorithms.
In particular one cannot infer a ten-simple bound for arbitrary
Nagase-minimal wild algebras. The [split radical-square-zero case](2026-12-23-164016-nagase-minimality-from-matchings-and-quadratic-forms.md)
admits a much smaller finite classification. The sources of the question
are Ringel §2 pp. 6–7 and Atlas p. 205. Forward title searches on both
sources were inconclusive at both providers. The calculation makes no
priority claim.

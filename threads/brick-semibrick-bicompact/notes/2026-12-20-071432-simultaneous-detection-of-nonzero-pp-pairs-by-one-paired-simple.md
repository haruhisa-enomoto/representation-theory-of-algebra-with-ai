# Simultaneous detection of all nonzero pp-pairs by one paired simple

Date: 2026-12-20T07:14:32+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument at the December 19 Démonet campaign.
Continuation of “Paired flat simples preserving a prescribed element”, using Claims 95 and 97 and
the compression of 2026-12-12-161135. No independent audit.

## Result

For the simple target F choose any sequence of negative labels
of unbounded lengths. There are flat simple modules G on the left
and H on the right such that H⊗_F G≅k, G is the union of a nested
subsequence of those labels, and for **every** finitely presented
left F-module M and every nonzero m∈M the image of

    H → H⊗_F M,             h ↦ h⊗m

has infinite k-dimension. Thus the inclusions H→D G given by
the pairing are pure only if every finitely presented left
F-module has zero radical. Indeed if 0≠m∈rad M, the image
displayed above dies in D G⊗_F M ≅ D Hom_F(M,G) by simplicity
of G. The isomorphism follows from a finite presentation.

In particular H and the right regular module F have exactly
the same closed pp-pairs, and each nonzero pp-pair on either
has infinite k-dimension. Here a pp condition is a finite system
of homogeneous module equations with some variables existentially
quantified. A pp-pair takes a quotient of one such solution
space by a smaller one in the same free variables.

To see this consequence, a pair closed on F stays closed on
direct sums and summands and filtered colimits, hence on H.
Otherwise take a row a satisfying the larger condition on F
and failing the smaller one. Write the smaller condition as

    ∃ y,    a D = y E.

Use m=[a D] in the left module presented by the row map E.
For h∈H the row h a satisfies the larger condition and satisfies
the smaller one exactly when h⊗m=0. The asserted infinite
dimension follows. For F itself use that a nonzero cyclic left
F-module is infinite-dimensional.

## Maintaining subspaces under compression

Use the same three operations as in “Paired flat simples preserving a prescribed element”,
starting at the idempotent e=1. Fix an increasing sequence
of finite stages exhausting F. At each operation let C be a
finite stage containing the present e. In a finite presentation
M=coker D over F use left modules, with D acting on rows by
right multiplication. In the uncountable-field case take all D
of bounded sizes over C. In the countable-field case take any
finite list of D over C. We require the next nonzero idempotent
p≤e to act injectively on each of the finite-dimensional spaces

    V_D = { [e a] : a a row over C of the target size } ⊂ eM.

Choose N larger than the number of scalar parameters in the
largest pair (D,a) being considered in the uncountable case, or
in the row a for each fixed D in the countable case.

Here is the uniform incidence argument we will use. Let a linear
parameter u vary in a finite vector space L over k. Suppose the
failure condition at (D,a) is an affine system in u of codimension
at least N whenever consistent, on each sufficiently late finite
stage. More precisely, interpret the classes in coker D over
that finite stage. Conditions of equality or inequality to zero
of such classes are constructible by matrix ranks. If failures
in F are witnessed by failures at a finite stage, the parameters
to avoid belong to a countable union of proper closed sets,
using the dimension bound for each finite-stage projection and
taking its closure. Over uncountable k the complement meets
every dense open. This familiar fact follows by induction on
dimension, first choosing all but one coordinate so none of
the countably many nonzero polynomials specializes to zero as
a polynomial in the last coordinate. Over countable k we work
with fixed D directly in M, without a union over stages. All
maps and tests then use finite-dimensional subspaces of these
fixed modules, since C and L have finite dimension. The same
incidence bound over a and the finite list of D suffices.

### Scalar compression and the left label

For either step take the proposed nonzero q≤e of
“Paired flat simples preserving a prescribed element” and modify it to p=q+q t(e−q).
As there, the scalar or left label condition is preserved for
arbitrary t. Take a finite stage A containing C and q, so late
that q has rank at least N on every simple A-module. Thus

    dim q A w ≥ N

for any nonzero vector w in any left A-module, by passing to
a simple quotient of the cyclic module it generates. Vary t∈A.
For v=[e a] with (e−q)v≠0 the equation p v=0 costs at least
N dimensions in t. When (e−q)v=0 one has p v=v. These statements
hold in M and in the cokernels over every finite stage containing
A. If p v=0 for v≠0 in M it is witnessed at such a finite stage
with (e−q)v still nonzero. The incidence argument therefore gives
the required t.

### Simplicity on the right

For a finite-dimensional space E⊂eF the additional requirement is
p z F=p F for every 0≠z∈E. Take a finite stage A containing C and
E such that e and every such z have rank at least N+dim E on all
simple A-modules, using the uniform fullness argument in
2026-12-12-161135. Choose an idempotent f≤e having rank exactly N
on each simple. One can use a decomposition of e into primitive
idempotents in the finite-dimensional algebra A.

For u a unit of eAe take p=u⁻¹ f u. The conditions p v=0 are
equivalent to f u v=0. Varying u over eAe costs at least N
dimensions at each nonzero v=[e a], since f A v has dimension
at least N by the same cyclic quotient argument. Again a failure
in M is witnessed at a finite stage. Thus we can meet any further
dense open on u.

In particular we can require p z A=p A simultaneously for
0≠z∈E. In each matrix block modulo the radical this means that
the N rows selected by f, after multiplication by u and z, are
independent. As u varies over the units the corresponding ordered
frame ranges over all independent N-tuples of rows in the support
of e. For each nonzero z a dependence among these N rows costs
at least rank(z)−N+1 dimensions, by projectivizing the coefficients
of the dependence. This exceeds dim E−1, so the requirement
holds on a dense open, simultaneously in all blocks. Lift from
the semisimple quotient and use the simple top test for generation
of the finite module pA. This proves the desired step.

## Induction

Enlarge C and the chosen sizes or lists monotonically through
the operations to exhaust the stages and all finite presentations.
Make C at the ith operation large enough that the current e has
rank at least i on every simple C-module. Continue the scalar,
left label and right generation steps of “Paired flat simples preserving a prescribed element”
with the stated extra requirements. For fixed D and m≠0 all
sufficiently late operations include D and a representative
of m in their coefficient range. Thus V_D contains e C m of
dimension at least i. Its projection to pM is injective and
lands in the next such V_D because p≤e and C only increases.
Consequently this space injects into the direct limit H⊗_F M
and is in the image of h↦h⊗m. Let i grow to obtain the result.

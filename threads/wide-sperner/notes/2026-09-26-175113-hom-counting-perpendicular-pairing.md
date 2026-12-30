Date: 2026-09-26T17:51:13+09:00
Agent: codex
Type: conditional reduction and proposed representation-theoretic conjecture

# Hom-counting functions on tau-rigid modules

The wide-Sperner conjecture follows from the nondegeneracy conjecture below,
which is stated entirely using semibricks, generation, Auslander--Reiten
translation, and Hom spaces. The implication and the base cases in Section 4
have status `proved/agent`. Universal nondegeneracy is **open**. The finite
calculations in Section 5 have only their specified `F_2` scope.

## 1. The pairing

Let `A` be a representation-finite finite-dimensional algebra over a fixed
field `k`, with `n` simple-module isomorphism classes. All modules are finite
dimensional right modules, and all indexing is up to isomorphism. Let `t` be
an indeterminate, independent of the coefficient field of the modules.

A semibrick is a set of bricks with zero Hom spaces between distinct members
in both directions. For a semibrick `S`, write `B_S` for the direct sum of its
members. Let `SB_p(A)` be the set of semibricks of cardinality `p`.

Let `GM_p(A)` consist of basic tau-rigid modules with exactly `p`
indecomposable summands which are **gen-minimal**: no summand is generated
by the other summands. Here generation means being a quotient of a finite
direct sum. Tau-rigidity means `Hom_A(M,tau M)=0`, where `tau` is
Auslander--Reiten translation, zero on projectives.

Define the matrix `H_p(t)`, with rows `S in SB_p(A)` and columns
`M in GM_p(A)`, by

    H_p(t)[S,M] = t^(dim_k Hom_A(B_S,M))
        if Hom_A(M,B_S)=0=Hom_A(B_S,tau M),
        and 0 otherwise.                                      (1)

Its entries lie in `Z[t]`. The two vanishing tests and the Hom space in the
exponent have different directions; none may be interchanged silently.
In particular this is a prescribed weighting, not a choice of independent
variables for the nonzero positions of a matrix.

The matrix is square. Indeed the gen-minimal correspondence of claim 40
identifies `GM_p(A)` with the wide subcategories of rank `n-p`, while
`S -> Filt_A(S)` identifies `SB_p(A)` with those of rank `p`. Rank symmetry,
claim 1, gives equal cardinalities. The precise categorical correspondence
and its source audit are in
[`2026-09-26-100011-two-sided-shadow-bounds.md`](2026-09-26-100011-two-sided-shadow-bounds.md),
Sections 1 and 6.

**Proposed nondegeneracy conjecture.** For every representation-finite `A`
over the chosen field and every `0<=p<=n/2`, `det H_p(t)` is not the zero
polynomial; equivalently `H_p(t)` is invertible over `Q(t)`.

This is a sufficient conjecture for the existing campaign, not a replacement
of its success condition. Its formulation makes sense over any field; the
campaign can retain `k=C`. No reverse implication from wide-Sperner is
established, and no assertion of strict logical strength is needed.

## 2. Interpretation without poset terminology

For each semibrick `S in SB_p(A)`, regard the row in (1) as a function

    f_S : GM_p(A) -> Q(t).

The conjecture says these functions are linearly independent over `Q(t)`.
Equivalently, if coefficients `a_S(t) in Q(t)` satisfy

    sum_(S: Hom(M,B_S)=Hom(B_S,tau M)=0)
        a_S(t) t^(dim Hom(B_S,M)) = 0

for every `M in GM_p(A)`, then every coefficient is zero. Thus the
Hom-counting tests recover a formal linear combination of semibricks.
For `p=1` this is a statement directly about bricks tested against
indecomposable tau-rigid modules. The higher values of `p` are required
for the reduction; the brick case alone is not shown to imply them.

Over `F_q`, the allowed entry evaluated at `t=q` is exactly the number of
homomorphisms `B_S -> M`, including the zero map. Over an arbitrary field,
the polynomial `t^d` records the dimension of that affine Hom space. These
interpretations motivate using this particular weight. Generic
nondegeneracy does not assert nonsingularity at every numerical value of
`t`, including at the size of an arbitrary finite field.

Counting Hom spaces suggests comparing with Hall-algebra constructions,
but no identification with a known Hall-algebra pairing, and no deduction
from a named Hall-algebra nondegeneracy theorem, is established here.
The new assertion imposes both perpendicular vanishing conditions and a
fixed number of summands. Nondegeneracy of an unrestricted module pairing
does not by itself imply that its restricted matrices are nonsingular.

## 3. Why nondegeneracy implies wide-Sperner

For a gen-minimal tau-rigid module put

    J(M) = {X : Hom_A(M,X)=0=Hom_A(X,tau M)}.

This is a wide subcategory of rank `n-p` when `M in GM_p(A)`.
The nonzero condition in (1) is precisely

    Filt_A(S) subset J(M).                                  (2)

To check (2), the vanishing conditions place each member of `S` in `J(M)`;
extension closure places `Filt_A(S)` there. Conversely the members of `S`
belong to their own filtration category.

Suppose `det H_p(t)` is nonzero. Its determinant expansion contains a
nonzero permutation term. Each of that term's factors satisfies (2).
Different columns give different wide subcategories by the injectivity
of the gen-minimal correspondence. Therefore this term supplies a perfect
containment matching between wide ranks `p` and `n-p`.

If the conjecture holds at every `p<n/2`, the matching criterion of
claims 32--33 proves strong Sperner, using rank symmetry and unimodality
from claim 1. Those claims include the passage from containment matchings
to disjoint saturated chains with target re-pairing. This implication does
not identify independently chosen matchings with one symmetric chain
decomposition.

Thus the remaining mathematical task in this direction is a specified
nondegeneracy theorem for module invariants. A singular polynomial matrix
would refute this sufficient conjecture, but would not refute wide-Sperner:
the determinant could cancel while its nonzero positions still admit a
perfect matching.

## 4. Cases proved without computation

At `p=0`, both indexing sets consist of the zero module and the matrix is
`(1)`. If `n=2p`, condition (2) is an inclusion between wides of equal
rank, so it is equality. Every row and column then has exactly one
nonzero entry, a monomial. The matrix is a weighted permutation matrix
and is invertible over `Q(t)`.

For a semisimple algebra, every brick and every indecomposable tau-rigid
module is simple. Both indexing sets are the `p`-subsets of its `n`
simple classes. Distinct simples have no Hom spaces, so

    H_p[S,T] = [S intersect T is empty].                    (3)

Here the bracket is a zero-or-one indicator; (3) does not depend on `t`.
The following filtration proves invertibility whenever `2p<=n`, without
requiring a formula for the eigenvalue multiplicities.

On the rational vector space of functions on `p`-subsets, let
`e_R(S)=[R subset S]`. Let `F_j` be the span of the `e_R` with `|R|<=j`.
These spaces are nested and `F_p` is the whole function space, since for
`|R|=p` the functions `e_R` are the delta functions. For `|R|=j<=p`,
direct counting and inclusion-exclusion give

    (H_p e_R)(S)
      = C(n-p-j,p-j) [R intersect S is empty]
      = C(n-p-j,p-j) sum_(U subset R) (-1)^|U| e_U(S).

Consequently `H_p` preserves the filtration and induces the scalar
`(-1)^j C(n-p-j,p-j)` on `F_j/F_(j-1)`, with `F_(-1)=0`.
This scalar is nonzero for `2p<=n`. It follows that `H_p` is invertible.
The argument permits non-split semisimple algebras as well.

The definitions factor over direct products: Hom dimensions add, the
vanishing conditions hold componentwise, and the semibrick and
gen-minimal sets decompose componentwise. This explains how to build
product test matrices. It does **not** prove that the present
nondegeneracy conjecture is closed under products: a total `p`-summand
block mixes different summand counts in its factors. The product theorem
for the different operator of claim 41 cannot be imported here.

## 5. Exact finite evidence and a necessary distinction

The [computational manifest](../../../results/wide-sperner/hom_counting_pairing.md)
records 38 specified presentations over `F_2`: twelve previous base
presentations, twenty specified products, and six additional Dynkin and
cyclic Nakayama presentations. Every one of the 69 nontrivial matrices
with `0<p<n/2` has a checked inverse at `t=2` modulo the prime `1000003`.
Each certificate proves that its polynomial determinant is nonzero.
No inference about extending these module tables to `C` is made.

The vanishing-only matrix is the specialization `H_p(1)`. This tempting
simplification is false even in the computed hereditary E6 presentation:
`H_1(1)` has rank 32 out of 36. In the computed preprojective A4
presentation it has rank 24 out of 26. Exact integer nullspaces and
invertible minor certificates establish both ranks. Both corresponding
`H_1(2)` matrices are nonsingular. Thus the counting weight supplies
information which cannot simply be discarded from the proposed statement.

These tests support investigating the conjecture; they do not supply a
uniform categorical mechanism. The first useful theoretical goal is an
independence argument for the specified functions, with the vanishing-only
obstruction kept visible. Proving only that individual semibricks give
different functions would still fall short of their linear independence.

## Canonical implications

The owner requested a representation-theoretic reduction on 2026-09-26.
Record the conditional Hom-counting reduction and its proved base cases,
and add the universal nondegeneracy assertion as an open opportunity.
The original wide-Sperner target, field flexibility, and route exclusions
are unchanged. No campaign completion or manuscript claim follows.

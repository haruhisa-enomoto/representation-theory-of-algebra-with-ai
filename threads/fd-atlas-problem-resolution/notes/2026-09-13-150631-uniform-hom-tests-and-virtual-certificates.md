# Uniform Hom tests and virtual-degeneration certificates

Date: 2026-09-13T15:06:31+09:00
Agent: /root

## Statement

Fix positive integers a,d. All algebras are associative and unital of
vector-space dimension a; all modules are unital left modules of dimension
d. An exact certificate for M≤virt N is an exact sequence

0 → U → E → W → 0, with N⊕E ≅ M⊕U⊕W.

Its size is dim E. The exact-certificate characterization, including its
converse, was checked in the
[September 10 note](2026-09-10-200439-virtual-degeneration-certificates-and-constructibility.md#exact-certificates).

The following statements are proved/agent.

1. For a fixed characteristic p (zero included), the universal Hom-order
   implication for these a,d over all algebraically closed fields of
   characteristic p is equivalent to the existence of an integer b such that,
   over every such field, Hom inequalities against all modules X of dimension
   at most b imply an exact certificate of size at most b.
2. The same equivalence holds across all characteristics at once, with one
   b=b(a,d) independent of the field.
3. Over any fixed uncountable algebraically closed field k, if the implication
   holds for all a-dimensional algebras and d-dimensional pairs, the uniform
   bound in assertion 1 exists. In particular validity over C at these
   dimensions implies validity over every algebraically closed field of
   characteristic zero at these dimensions.
4. Consequently either of the following constructions, at fixed a,d over an
   uncountable algebraically closed k, would refute FDA23-066:
   - virtual comparisons whose minimum exact-certificate sizes are unbounded;
   - non-Hom comparisons whose smallest Hom-inequality witness dimensions are
     unbounded.
   The algebra and both modules may vary in either construction.

No bound b and no family satisfying assertion 4 is constructed here. These
are equivalent-strength and obstruction results, not a resolution of the
Atlas question. In particular the second bullet is a conditional route;
finite antisymmetry bounds for truncated rank orders do not establish its
premise.

## Finite formulas for the two bounds

Use a fixed basis for k^a. A multiplication is described by a^3 structure
constants; adjoining a vector for the identity imposes polynomial unit and
associativity equations. A d-dimensional representation is described by a
tuple of a matrices in Mat_d(k), with polynomial multiplication and unit
conditions. Thus triples (A,M,N) form an affine parameter scheme P_(a,d)
of finite type over Z. No basicness or splitting condition is imposed.

For n≥1, let H_n be the set of triples satisfying

dim Hom_A(M,X) ≤ dim Hom_A(N,X)

for every A-module X of dimension at most n. For each fixed dimension e,
Hom_A(M,X) is the kernel of the matrix of the intertwining equations
f M_i = X_i f. Its nullity can be expressed by finitely many minor
equalities and inequalities. The existence of an e-dimensional X violating
the inequality is therefore an existential formula in the language of
fields with integer coefficients. Negating these formulas for 1≤e≤n
defines H_n. Equivalently, Chevalley's theorem and complementation give a
constructible set in each algebraically closed field.

Let V_n be the set of triples with an exact certificate of size at most n.
For each u,w≥0 with u+w≤n introduce module structures U,E,W, matrices
i:U→E and q:E→W, and an isomorphism h:N⊕E→M⊕U⊕W. Impose the
module-map equations, qi=0, rank i=u, rank q=w, and invertibility of h.
The equality dim E=u+w makes the sequence exact. The finite disjunction
over u,w defines V_n by an existential field formula. Zero-dimensional
terms are permitted. Thus V_n is constructible too.

Both constructions are uniform over Z. For every algebraically closed k,

H = ⋂_(n≥1) H_n is the Hom-order locus,
V = ⋃_(n≥1) V_n is the virtual-degeneration locus,
H_(n+1) ⊆ H_n, V_n ⊆ V_(n+1), and V ⊆ H.

The last inclusion is the ordinary Hom semicontinuity argument, or follows
by applying Hom to the exact certificate and cancelling direct sums.

## Compactness proof across fields

Let T be the first-order theory of algebraically closed fields, optionally
with the characteristic fixed. Add constants for the finitely many
coordinates of a triple t. Consider the theory

T ∪ {t∈P_(a,d)} ∪ {t∈H_n : n≥1} ∪ {t∉V_n : n≥1}.

A model is precisely an algebraically closed field with a counterexample
at dimensions a,d. Suppose no such model exists. The compactness theorem
gives a finite inconsistent subtheory. Choose b at least all indices n
appearing in that finite subtheory. Monotonicity then shows that

T implies: t∈P_(a,d) and t∈H_b ⇒ t∈V_b.

This is the required field-uniform bound. Conversely, such a bound sends
every point of H into V_b⊆V, so proves H=V. This proves assertions 1
and 2. The proof uses the ordinary compactness theorem, not a completeness
claim about the theory with unrestricted characteristic.

## Geometric proof over an uncountable field

We use the following elementary fact: a countable cover of the k-points of
a constructible set by constructible subsets has a finite subcover when k
is uncountable and algebraically closed.

For clarity, first an irreducible positive-dimensional variety cannot be
a countable union of proper closed subvarieties. Put the coefficients of
all varieties in a countable subfield k_0⊆k and take Noether normalization
of a nonempty affine open, after a countable field extension if necessary.
The images of the proper closed subsets under the finite normalization
map are proper closed subsets of affine space. Choose a tuple algebraically
independent over k_0 and a point above it. This point avoids them all.
For a countable constructible cover, one member must therefore be dense
and contain a nonempty open subset. Its complement has smaller dimension.
Induct on dimension, then use a finite locally closed decomposition to
handle a general constructible set. Dimension zero is finite and immediate.

Assume H=V on P_(a,d)(k). The increasing constructible sets

O_n = (P_(a,d)(k) \ H_n) ∪ V_n

cover P_(a,d)(k): a point outside H fails some finite Hom test, while a
point in H has some finite certificate. A finite subcover is contained in
one O_b, giving H_b⊆V_b over k. The sentence asserting this inclusion
has integer coefficients. By completeness of algebraically closed fields
in the fixed characteristic, it holds over every algebraically closed
field in that characteristic. This proves assertion 3.

This argument strengthens the earlier criterion with fixed A,M. Its
uniformity comes from quantifying over each bounded-dimensional test
module before applying constructible compactness on the whole parameter
space. It does not assume that the full Hom relation is closed, or even
constructible, when both endpoints vary.

## Two ways to force a counterexample

Set B_n=H_n\V_n. These sets are decreasing and constructible. If all
B_n are nonempty over an uncountable algebraically closed field, their
intersection is nonempty: otherwise their complements form a countable
constructible cover with no finite subcover. A point in the intersection
satisfies all Hom tests but no finite certificate.

An unbounded-minimum-certificate family supplies a point in B_n for each
n, since each member is already in H. An unbounded-minimum-Hom-witness
family also supplies such points: choose a pair passing all tests of
dimension at most n but failing some larger test. It belongs to H_n and
cannot belong to any V_s, since virtual degeneration implies Hom order.
This proves assertion 4. A displayed sequence need not converge in an
ordinary topology; the argument selects a point by constructible compactness.

If the dimensions a,d are merely bounded, one of their finitely many
possible pairs still has the required unboundedness. The conclusion
therefore also holds for bounded dimensions. Allowing dimensions to grow
without a bound does not give this obstruction.

There is a related characteristic guard. If counterexamples at fixed a,d
exist in arbitrarily large positive characteristics, their ultraproduct
is a characteristic-zero counterexample: each H_n and each complement
of V_n is a fixed first-order condition. Thus such a family would also
refute the characteristic-zero statement. No such family is known here.

## Checks and remaining construction problem

The definitions were checked in both Hom conventions: the note uses the
outgoing convention of the frozen Atlas, while the earlier functor
criterion uses incoming Hom. Their equality for equal-dimensional modules
is the already source-checked convention in the allocation note. The
certificate equations themselves are independent of that choice.

The compactness step must include both the bounded Hom formulas and the
negated bounded-certificate formulas. Unbounded certificate sizes for
individual pairs with unbounded module dimension are insufficient. Also,
validity only over a countable field cannot be substituted for validity
over the uncountable field in the geometric proof.

The matrix-pencil source, Derksen–Klep–Makam–Volčič,
arXiv:2109.09418v2, source `arxiv-source.tex`, lines 198–223 and 735–804,
linearizes rank tests and distinguishes ordinary from virtual degeneration.
Its orbit-separation bound is about equality of all ranks, not a bounded
test theorem for one-sided Hom inequalities. It supplies no missing premise
of assertion 4. No novel literature priority is claimed for the compactness
argument.

The next construction must therefore produce either unbounded minimum
certificates or unbounded first Hom witnesses while keeping dimensions
bounded, or a direct pair with an independent obstruction to every finite
stabilizer. This is a change in the permissible construction strategy,
not merely a numerical extension of the earlier fixed-module tests.

## Canonical implications

Claim 10 records the uniform-bound equivalence and the two counterexample
criteria. Claim 9 remains useful for its stronger fixed-locus and generic-curve
statements. FDA23-066 remains unresolved, and the Atlas resolved count stays
eleven. The new standalone goal remains active. No data/ artifact or algebra
computation is produced by this proof.

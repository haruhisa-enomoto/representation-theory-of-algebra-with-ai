# Reduced powers and extension tests over the Kronecker algebra

Date: 2026-11-21T10:55:42+09:00
Agent: Codex
Status: proved/agent for the module application. Independent checking and literature priority are pending.

## Problem and result

For a class H of module homomorphisms, Inj(H) denotes all modules X such that for each u:U → V in H, every map U → X factors through u. The maps u may be arbitrary, and H may be a proper class. Adámek and Rosický ask whether every isomorphism-closed full subcategory of a locally presentable category closed under products and retracts has this form. Under weak Vopěnka's principle (WVP) the book's positive answer follows from Theorem 6.26 and Wilson's equivalence between WVP and the semi-weak principle. Hirata adapts the reduced products of integers of Casacuberta–Gutiérrez–Rosický to give a negative answer in abelian groups in the absence of uncountable measurable cardinals. The notebook also claims an upper bound from arbitrarily large almost strongly compact cardinals, compatible with failure of WVP. The module argument here uses only the published WVP upper bound. [Book, Problem 7](https://doi.org/10.1017/CBO9780511600579.011) · [Wilson](https://arxiv.org/abs/1909.09333v1) · [Notebook, Problem 7](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.7/README.md) · [Casacuberta–Gutiérrez–Rosický, Proposition 2.6](https://www.ub.edu/topologia/casacuberta/articles/cgr.pdf)

Let k be any field, R=k[t], and A the path algebra of the two-arrow Kronecker quiver. An R-module V determines the representation J(V) with space V at both vertices and arrows the identity and multiplication by t. Its morphisms are exactly the R-linear maps. Products, sums and quotients of maps in this image are computed vertexwise. Write M=J(R), an indecomposable representation with endomorphism algebra R. For an infinite cardinal κ define

    Qκ = M^κ / {tuples supported on fewer than κ coordinates}.

Here and below M denotes the underlying A-module when taking powers or counting coordinates. Equivalently Qκ is J applied to the analogous quotient of R^κ. The diagonal dκ:M → Qκ takes a vector to its constant tuple modulo small support. Let C be the isomorphism closure of all direct summands of set-indexed products of the Qκ for infinite regular κ. This is a fixed class closed under arbitrary products, including the empty product, and direct summands.

**Theorem.** Under WVP the class C is Inj(H) for some class of maps in Mod A. In the absence of uncountable measurable cardinals, M is outside C although it satisfies every extension test satisfied by all Qκ. Consequently C is not Inj(H) for any H. Over a specified field such as ℂ these are opposite answers to the same question, independent relative to consistency of ZFC with WVP.

**Splitting criterion (ZFC).** For each infinite κ the following are equivalent.

1. The diagonal dκ is a split monomorphism of A-modules.
2. Hom_A(Qκ,M) is nonzero.
3. There exists a countably complete uniform ultrafilter on κ.

Uniform means that every member has cardinality κ. In particular the existence of an infinite regular κ for which the diagonal splits is equivalent to the existence of an uncountable measurable cardinal. When there is one, the first such κ is the first uncountable measurable cardinal. The splitting question has this precise strength; the theorem on all extension tests states two sufficient hypotheses of opposite signs.

## Maps from a product of polynomials to R

We give the polynomial argument explicitly. Its finite family of countably complete ultrafilters is the classical Łoś–Eda phenomenon for maps into a slender module. [Bergman, “Families of ultrafilters, and homomorphisms on infinite direct product algebras”, discussion of the Łoś–Eda theorem](https://math.berkeley.edu/~gbergman/papers/cap_ultra.pdf)

Let h:R^I → R be R-linear. Suppose xₙ ∈ R^I, n<ω, form a coordinatewise finite family (each coordinate occurs in only finitely many supports). Then h(xₙ) is nonzero only finitely often. Otherwise pass to a subsequence on which the polynomials pₙ=h(xₙ) are nonzero. Choose integers m₀=0 and mₙ₊₁>mₙ+deg pₙ. The coordinatewise finite sum y=Σ t^{mₙ}xₙ belongs to R^I. For each N the tail starting at N is divisible by t^{m_N} there. Hence h(y) modulo t^{m_N} agrees with the sum of the blocks t^{mₙ}pₙ for n<N. These nonempty blocks have disjoint degree ranges going arbitrarily high, which no polynomial h(y) can satisfy.

Call a subset J of I null if h kills every vector supported there. These subsets form a σ-ideal. For a disjoint family of null sets Jₙ and a vector x on its union, the successive restrictions of x to the tails of the family have constant h-value h(x). They are coordinatewise finite, so h(x)=0. General countable unions reduce to disjoint ones by taking successive differences. The quotient Boolean algebra of subsets by this ideal is finite. Otherwise it has countably many pairwise disjoint nonzero classes, by choosing distinct atoms or splitting an atomless part repeatedly. Representatives can be made disjoint by subtracting finitely many earlier ones. On each choose a vector with nonzero h-value, contradicting coordinatewise finiteness. If h≠0 the quotient is nonzero. Each of its atoms determines an ultrafilter on I consisting of the subsets whose class contains the atom. This ultrafilter is countably complete: inside a representative of the atom the complements of its members are null, and countably many such complements still have null union.

If there is no uncountable measurable cardinal, every countably complete ultrafilter on a set is principal. Indeed a nonprincipal countably complete ultrafilter has a partition into small (nonmember) pieces, and the least possible number ν of pieces is an uncountable cardinal. Pushforward to ν along such a partition gives a nonprincipal ν-complete ultrafilter. A failure of closure under fewer than ν intersections would yield a partition into fewer than ν nonmember pieces by first failure. Also ν≤|I|. Thus in the absence of measurables every atom above comes from a singleton, and h depends on only finitely many coordinates of R^I. This proof works without a restriction on |k|.

Apply the computation to a nonzero h obtained by composing Qκ → M with the quotient projection, in polynomial coordinates. Every subset of size less than κ is null. Each atom therefore yields a countably complete uniform ultrafilter on κ. This proves 2 ⇒ 3 of the criterion.

Conversely, let D be a countably complete uniform ultrafilter on κ. The ultrapower R^κ/D identifies with (k^κ/D)[t]. Indeed the countably many possible polynomial degrees, including the zero case, partition the index set. One part belongs to D, so degrees are bounded on a member of D. Extracting finitely many coefficient classes gives the claimed identification, compatibly with the constant polynomials from R. The diagonal copy of k in k^κ/D has a k-linear retraction, by vector space basis extension. Applying it coefficientwise gives an R-linear map R^κ/D → R that fixes all constant tuples from R. The map from R^κ to this ultrapower kills tuples supported on fewer than κ coordinates, by uniformity. Consequently this gives a retraction of dκ. Since dκ is nonzero, 1 ⇒ 2 follows as well. A measure on a measurable cardinal is countably complete and uniform, and the partition argument bounds the first measurable by the size of any set bearing a nonprincipal countably complete ultrafilter. This proves the assertion about the least κ.

## A module excluded from C that passes all its extension tests

Assume there is no uncountable measurable cardinal. Any map from a product of Qκ's to M pulls back along the product of the quotient maps to a polynomial-module map R^I → R on the disjoint union I of all the coordinate sets. This pullback kills each single-coordinate vector, since changing one coordinate does not affect the corresponding quotient. By the preceding calculation it is zero. The product quotient map is surjective, so the original map was zero. Hence no such product can have M as a direct summand.

The next observation uses ordinary ZFC. Fix a map u:U → V of arbitrary A-modules and suppose each Qκ for infinite regular κ passes the extension test u. Given f:U → M, take regular κ>max(|U|,|V|,|A|,ℵ₀). The map dκ f extends to g:V → Qκ. Choose for each v a representative of g(v) in M^κ. In those coordinates the additive and scalar equations for g and all the equations gu=f followed by dκ hold except on sets of cardinality less than κ. There are fewer than κ equations: they are indexed by V×V, A×V and U. By regularity one coordinate satisfies them all. Evaluation of the chosen representatives there gives an A-linear extension V → M of f. This is Hirata's single-coordinate argument applied in the full module category, so the tests may have sources and targets anywhere in Mod A.

If C=Inj(H), every member of H would be such a test and would therefore be passed by M. This contradicts M∉C. For the positive direction, WVP gives a left C-approximation a:X → C₀ for every X by Lemma 3 of *Dualizations of Approximations*. Let H be all maps u such that every member of C passes u. Then a belongs to H. If X passes every test in H, the identity of X extends across a, so X is a summand of C₀ and belongs to C. This proves Inj(H)=C. For this definable C, equality with Inj(H) for the canonical H of all its valid tests is a first-order set-theoretic assertion: each individual test and module is a set. It is equivalent to representability by any class of tests, since that class must be contained in the canonical H. [Module approximation theorem](https://doi.org/10.1007/s10485-024-09791-y)

## Canonical implications

Problem 7 has a relatively independent instance for an explicit product- and summand-closed class in the ordinary Kronecker algebra over any fixed field. The same reduced powers yield a splitting criterion for one countably infinite-dimensional indecomposable, with first splitting cardinal exactly the first measurable cardinal when one exists.

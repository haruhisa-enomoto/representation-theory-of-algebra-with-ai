# Arithmetic forms of the homological conjectures over all Artin algebras

Date: 2026-12-31T21:10:30+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

An Artin algebra is finite over a commutative Artinian ring. Use
left modules. ARC and little FDC concern finitely generated modules,
big FDC concerns arbitrary modules, GSC compares both regular
injective dimensions and CDC uses the matrix of composition
multiplicities of indecomposable projectives. These are the
[earlier formulations](2026-09-25-235043-logical-complexity-and-forcing.md)
with the indicated extensions of scope.

The following are uniform arithmetic upper bounds on the universal
assertions.

| Assertion | Arithmetic form |
| --- | --- |
| Cartan determinant (CDC) | Π⁰₁ |
| Auslander–Reiten (ARC) | Π⁰₂ |
| Gorenstein symmetry (GSC) | Π⁰₂ |
| Big finitistic dimension | Π⁰₂ |
| Little finitistic dimension | Π⁰₃ |

They hold over each of the following classes.

* All Artin algebras, allowing mixed characteristic.
* Finite-dimensional algebras over all fields, with or without a
  specified characteristic.
* Finite-dimensional algebras over all algebraically closed fields,
  also allowing a specified characteristic, or over one fixed
  algebraically closed field such as ℂ.
* Finite-dimensional algebras over a fixed finitely generated field,
  in particular a finite field.

These are upper bounds obtained directly from the mathematical tests.
They do not assert completeness at those levels. Several named
universal assertions already have known counterexamples.

In particular **if CDC fails for any Artin algebra, there is a
finite certificate of a failure verifiable by integer arithmetic**.
Thus if this assertion were independent of ZFC it would hold in the
standard natural numbers. All the assertions in the table are
invariant under set forcing.

## The coefficient rings

By [finite coefficient descent](2026-12-31-210817-finitistic-dimensions-and-finite-coefficient-data.md)
we may use finite algebras over the following computable list of rings W.

    ℚ(t₁,…,tᵣ),         (ℤ/p^h)[t₁,…,tᵣ] localized at (p).

Here p is prime and h≥1. In the field case use h=1 or characteristic
zero. Restricting scalars from a finite coefficient extension to W
does not change the underlying ring or any of the properties in the
table. The descent handles arbitrary prescribed finite modules for
ARC and preserves both finitistic dimensions of a single algebra
without a finite list of witnesses. The product decomposition of
a commutative Artinian base is harmless for these universal assertions.
A failure for one algebra product gives a failure for a factor,
since each module decomposes, dimensions take finite maxima, and
the Cartan determinant is the product of the factor determinants.

Use fractions in W, with equality by cross multiplication. In positive
characteristic the denominators are polynomials of nonzero residue,
which are non-zero-divisors by the p-adic valuation. Operations and
solvability of finite linear systems are computable. For the latter,
diagonalize by elementary operations pivoting on entries of smallest
valuation. One may divide by a power of p whenever the valuation
allows it. This gives also kernels, images, quotients and composition
lengths of finite W-modules given by presentations. Equivalently
use direct sums of cyclic modules W/(p^a), 1≤a≤h, and in the field
case use vector spaces. All matrix tests on presented modules reduce
to linear systems on finite sets of generators with the relations
included.

Enumerate such modules with multiplication tables and a unit, checking
the algebra axioms. Further module structures are also finite tables.
This gives projectivity by the splitting of a finite free surjection,
resolutions through each specified finite degree by taking kernels,
and the finite tests for Ext by computing cohomology. In particular
pd≤n for a finitely generated module is decidable on these codes.

## Certifying the semisimple quotient

Put F=W/rad W, a rational function field over a prime field. A
certificate names a nilpotent ideal J containing (rad W)A, with its
nilpotence bound, and an isomorphism

    A/J ≅ ∏ B_i

to a product of nonzero finite-dimensional simple F-algebras. The
ideal, products and isomorphism are tested by the preceding finite
methods. A correct certificate has J=rad A, and one exists for each
algebra.

Simplicity of B=B_i can be certified without recognizing division
algebras over function fields. Compute its center E by commutator
equations. Check that E is a field by the finite test below and check
the isomorphism

    B ⊗_E B^op → End_E(B)

given by left and right multiplication. Surjectivity rules out any
proper nonzero ideal, and a central simple algebra satisfies the test.
For example, for necessity take a shortest nonzero kernel relation
Σ a_j x b_j=0 for all x, with the b_j independent over E. Use
simplicity and left and right multiples of a₁ to arrange a₁=1,
keeping the same b_j by substituting right multiples of x and
multiplying on the left. Substituting yx and subtracting y times
the relation forces every a_j central by minimality, a contradiction.
Now use equality of dimensions.

Here is a finite field certificate for the commutative algebra E.
In characteristic zero give a primitive element with irreducible
minimal polynomial of degree dim_F E. In characteristic p choose a
p-power q≥dim_F E. Check injectivity of x↦x^q by checking that the
q-th powers of an F-basis are independent over F^q in E. This is
finite linear algebra using the basis of F over F^q consisting of
monomials in the variables with exponents below q. Coordinates are
computed by multiplying a fraction's numerator and denominator by
the (q−1)-st power of its denominator. In the subalgebra
E₀=F·E^q give a primitive element with irreducible polynomial of
degree dim_F E₀. These tests suffice since for a nonzero x, x^q is
now a unit, hence so is x. Conversely if E is a field then all
elements of E^q are separable over F by the bound on the degree,
and E₀ is a finite separable extension. This gives the required
primitive element even in the imperfect case.

Irreducibility over F in these tests is decidable by an elementary
finite search. Clear denominators to get a polynomial over the
integers or the prime finite field in the variables and one extra
indeterminate X. Gauss's lemma reduces reducibility to a product of
two polynomials both of positive X-degree, absorbing content into
one of them. Each individual variable degree in a factor is bounded
by its degree in the product. Over the integers bound coefficients
also by substituting successive powers of one variable with exponents
1,b,b²,… for a base b larger than all individual degrees. This keeps
all coefficients distinct by positions, both in the product and
in possible factors. Univariate integer factors have an effective
coefficient bound by the ordinary complex root bound for the given
polynomial, the degree and the bound on the leading coefficient
of a factor. This proves finiteness of the search.

## Whole blocks suffice for the Cartan determinant

Supply orthogonal idempotents e_i summing to 1 lifting the identities
of the B_i. Such lifts exist modulo the nilpotent radical. Compute
the rational matrix

    H_ij = length_W(e_i A e_j) / length_W(B_i).

Its determinant is exactly the ordinary Cartan determinant. Indeed,
write B_i≅M_(m_i)(D_i). The left projective A e_j is the sum of
m_j copies of the indecomposable projective P_j. The exact functor
e_i(−) on a composition factor S_l gives zero for l≠i and gives S_i
itself for l=i, whose W-length is length_W(B_i)/m_i. Consequently

    H_ij = (m_j / m_i) [P_j:S_i].

Thus the two matrices are conjugate by a diagonal matrix. Neither
the D_i nor their Schur indices need to be computed. This use of
whole blocks is related to the
[Schur-index comparison under specialization](../../cartan-determinant-counterexample/notes/2026-12-03-015756-specialization-with-prescribed-inseparable-rank.md#resolutions-and-ground-field).

The test gldim A≤d is precisely pd_A(A/J)≤d. All simples occur in
A/J, and every module has a finite radical filtration by semisimple
layers. Thus a code for the algebra, the quotient certificate, lifts
and a bound d determines a decidable implication from this test to
det H=1. Quantifying over all codes gives Π⁰₁. Any false instance
has a finite calculation in the standard integers which ZFC can
verify. This gives the independence implication in the introduction,
without deciding CDC.

## The remaining quantifiers

For GSC test id≤n on either side by Ext^(n+1) from A/J into the
regular module on that side. For ARC use the splitting and Ext tests.
Thus in the universal assertions the remaining existential integer
is an opposite-side injective bound when a bound on one side holds,
or an index of nonzero Ext when the finitely generated module is
nonprojective. Both forms are Π⁰₂.

For little FDC use the form

    ∀ A  ∃ b  ∀ M,n    (pd M≤n ⇒ pd M≤b)

with M finitely generated. For big FDC use instead

    ∀ A  ∃ n,c    (c certifies Findim A<n).

The [finite upper-bound certificate](2026-12-31-210917-finite-certificates-for-big-finitistic-bounds.md)
requires only a finite initial right resolution of A/J and equalities
in finite presentations of left modules, with explicit witnesses.
These are computable on the indicated codes. This gives Π⁰₃ and Π⁰₂
respectively. All semisimple-quotient certificates used to specify
an algebra may be included in its universally quantified code.
Incorrect codes make their implications vacuous.

## Field variants

For one fixed finitely generated field choose once and for all its
finite extension description over a rational function field W. Work
with that effective field for the tables, and use restriction to W
for the semisimple-quotient tests. This includes each fixed finite
field.

For algebraically closed fields use the following subclass of codes.
Give a finite extension K of the rational function field W by its
multiplication table, using the field test above. Require a K-algebra
whose semisimple quotient is explicitly a product of full matrix
algebras over K. When descending an algebra over an algebraically
closed field, include its splitting data over the smaller field.
Such models therefore suffice. Conversely under any field extension
these split models retain their radical, simple labels and Cartan
matrix. The finite module and regular injective tests persist by
flat base change, and both finitistic dimensions are unchanged by
the coefficient theorem. Thus a failure descends to a code of this
form and a failure on a code persists over an algebraic closure.

For a fixed algebraically closed field require matching characteristic
and at most its transcendence degree many variables. These are fixed
integer restrictions when that degree is finite and only the
characteristic restriction matters for infinite degree. Exactly the
required finitely generated coefficient fields then admit embeddings
into the specified field. In particular ℂ is covered.

## Canonical implications

The arithmetic bounds replace the former countable-descent bounds for
the indicated classes. CDC over arbitrary Artin algebras has the
finite-certificate property previously recorded here only over a
fixed finite field. Forcing cannot change the assertions, since it
does not change arithmetic. The truth or independence of CDC itself
remains open.

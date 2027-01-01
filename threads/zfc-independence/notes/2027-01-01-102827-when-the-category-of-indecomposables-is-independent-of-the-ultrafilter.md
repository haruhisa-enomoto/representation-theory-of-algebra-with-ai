# When is the category of indecomposables independent of the ultrafilter?

Date: 2027-01-01T10:28:27+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.
The results on ultrapowers of ordered structures and the representation
theory inputs are identified with source locators in §5.

## 1. A dichotomy

Let A be any finite-dimensional algebra over a finite or algebraically
closed field k of size at most the continuum 𝔠. Let U run through
nonprincipal ultrafilters on ℕ. Use only **finite-dimensional**
modules at each coordinate. There are two versions.

* Take sequences of indecomposable modules, identifying two sequences
  if their terms are isomorphic on a set in U. Order these classes
  by the existence of a monomorphism on a set in U. Call the
  resulting poset P_U.
* Take the category of sequences of indecomposables with morphisms
  given by sequences of morphisms modulo equality on a set in U.
  Call it C_U. The constant sequences include the original objects
  and maps faithfully.

The following are equivalent.

1. A has finite representation type or CH holds.
2. All P_U are isomorphic.
3. All C_U are equivalent, even as ordinary categories.
4. All C_U are k-linearly equivalent by equivalences fixing the
   original category of indecomposables up to natural isomorphism.

When these statements fail there are **2^𝔠** different isomorphism
types of P_U, hence equally many equivalence types of C_U. In
particular for the ordinary two-arrow Kronecker algebra over 𝔽₂
the answer to either uniqueness question is precisely CH. This
example uses a fixed finite ring over a fixed finite field. In a
forcing extension the sequences and ultrafilters range over the
sets of the extension.

The objects of C_U are families modulo U. They need not be individually
finite-dimensional over any one field. The formulation by P_U requires
only the monomorphism order on isomorphism classes in mod A and its
sequences. The restriction to indecomposables is essential for
detecting representation type. If one takes all finite modules over
any nonzero A, a strictly increasing chain is already given by finite
direct sums of a simple.

## 2. Why there are many types under ¬CH

Write P for the poset of isomorphism classes of indecomposable finite
modules under embedding. It has size ≤𝔠 by finite matrices and P_U
is precisely its order ultrapower. In infinite representation type
there are arbitrarily long finite strict chains in P. Here is why.
Indecomposables have unbounded lengths by Brauer–Thrall I. Each
has a Gabriel–Roiter filtration by indecomposables. If X is a
predecessor of Y in such a filtration, Y is a quotient of the
target of a left almost split map starting at X. That target can
be taken to have length at most a constant times the length of X,
with the constant depending only on A. Bounded numbers of filtration
steps would bound all lengths. See §5 for the precise inputs. For
the Kronecker example one may instead take the modules with arrows
the identity and a single nilpotent Jordan block in successive sizes.

By the Farah–Shelah theorem in §5 applied to the order relation on
P, under ¬CH there are 2^𝔠 nonisomorphic ultrapowers. The number
cannot be larger since this already bounds the number of ultrafilters.

C_U recovers P_U just by taking its isomorphism classes and the
relation of existence of a categorical monomorphism. In the original
full subcategory a map which is not injective is not monic, since a
nonzero indecomposable submodule of the kernel tests the cancellation
law against the zero map. Both monicity and isomorphism are first
order in the category. Thus the same characterization holds for
classes in C_U by Łoś's theorem. In elementary terms, choices of
maps or of counterexamples to cancellation on a set in U can be
extended to sequences using zero maps off this set. This proves
that even ordinary categorical equivalence cannot identify different
order types. This half applies to arbitrary fields of size ≤𝔠.

## 3. Why one type suffices

For a countable language, each nonprincipal ultrapower over ℕ is
countably saturated. To recall the argument, for a countable type
over countable parameters choose representatives. The coordinates
on which the first n formulas are jointly satisfiable belong to U.
Intersect these decreasing sets with the tails starting at n and
at each coordinate satisfy the longest available initial list.
The resulting sequence realizes the type. The same proof works
for ultraproducts. Under CH a structure of size ≤𝔠 has ultrapowers
of size ≤ℵ₁. Two elementarily equivalent such saturated structures
are isomorphic by back and forth, taking countable partial elementary
maps through ℵ₁ steps. This proves the positive assertion for the
posets, and for categories over countable k. In the latter case
use a small matrix category with objects and arrows as sorts,
composition, addition and scalar multiplication, and name the
entire diagonal category by countably many constants. Section 4
treats uncountable algebraically closed k.

Without CH, in finite representation type all object sequences
are isomorphic to constants by the finite partition property.
On constants the morphisms are the original finite Hom spaces
extended from k to k^U, the field ultrapower. This follows by
taking coordinates in fixed finite bases, with composition by
the original structure constants. For finite k this is unchanged.
For infinite algebraically closed k with |k|≤𝔠, all k^U are
algebraically closed with transcendence degree 𝔠 over k.

For countable infinite k, cardinality 𝔠 follows by coding all
binary prefixes in k, with two different branches eventually
different. This proves the transcendence degree assertion there.
For uncountable k choose x transcendental over the prime field.
For 𝔠 many positive ℚ-linearly independent real numbers r use
the sequences x^{⌊rn⌋}. They are algebraically independent over k.
In a proposed nonzero polynomial relation any two distinct
monomials give exponents whose difference tends to infinity in
absolute value. Expand the finitely many coefficients in a vector
space basis over prime(k)(x), then clear polynomial denominators.
In a nonzero coordinate the powers in the distinct terms eventually
have disjoint supports. This proves the assertion. A bijection of
transcendence bases extends to an isomorphism of the two ultrapower
fields over k, giving the desired equivalence on constant objects
and therefore on the full categories.

## 4. The CH isomorphism can fix all original complex matrices

For clarity this part avoids naming uncountably many constants in
an appeal to countable saturation. Assume k uncountable algebraically
closed, |k|≤𝔠 and CH. Use a small category with *all* finite matrix
representations of indecomposables in the chosen bases and all their
matrix maps. Include the field sort, vector space operations on
morphisms and the scalar action. Fix a countable algebraically closed
subfield k₀ containing the table of A. Every element of every sort
has a finite tuple of field coordinates and a finite discrete shape
(e.g. the sizes). Use the usual finite encodings including endpoints
of an arrow. Automorphisms of k over k₀ act on all these data.

We make a countable expansion in stages. Given a formula φ(v,y)
of the language so far, a shape for the finite tuple y, and a
finite list of polynomials f(a,Y) over k₀ in the coordinates
Y of y with scalar parameters a, add a predicate R(v,a). It holds
if there is y of that shape with φ(v,y) whose vanishing ideal over

    k₀(a, coordinates of v)

is generated by the specialized f(a,Y). These are semantic predicates
on the original structure. They need not have first-order definitions
in the old language. Iterate for countably many rounds. Every formula
in the resulting language uses finitely many symbols, hence itself
has the associated predicates. All predicates are invariant under
field automorphisms over k₀.

Take a countable algebraically closed K⊆k containing k₀ with
infinite transcendence degree over it. The substructure on matrices
and elements in K, with the predicates restricted, is elementary.
Indeed given witnesses in the large structure over finitely many
parameters in the small one, a field automorphism fixing k₀ and
those parameters moves the finitely many witness coordinates into
K. This follows by matching finite transcendence bases over the
parameter field, embedding the algebraic part and extending by
bases in k. The automorphism preserves the expanded structure,
so the elementary substructure test applies.

Here is the point of the predicates. For a diagonal tuple y from k
choose generators f(a,Y) of its vanishing ideal over K, with a in K,
using the Hilbert basis theorem. For v supported in K, the same
polynomials generate the ideal over k₀(a,coordinates of v). Indeed
extension to K and contraction preserves the generated ideal by
faithful flatness. Any y′ of that shape with the same ideal over
this smaller field is conjugate to y over it. Consequently

    φ(v,y)  iff  R(v,a)

in the large structure, uniformly for every v supported in K.
By Łoś this still holds for sequences v supported there.

Now build the isomorphism by back and forth starting with the
identity on the entire diagonal, which is elementary. At each step
there are only countably many previously chosen elements *off*
the diagonal. Choose K as above containing all coordinates in
representatives of them, of their images and of the new element.
The restriction to these elements and the diagonal of K is a
countable partial elementary map between the ultrapowers of the
K-substructure, since both sit elementarily in the large ones.
By countable saturation match the new element in the smaller
ultrapower. The equivalence of formulas just proved ensures this
choice respects all formulas over the **entire** diagonal. Indeed
put all off-diagonal arguments in v and all other parameters from
k in y, and use the predicate with the matching parameters a.
The reverse step is identical. At limits take unions. There are
only ℵ₁ elements to address, so this gives an isomorphism fixing
every diagonal object, arrow and scalar, as claimed.

## 5. Sources and two further applications

These are the precise literature inputs (proved/literature at the
stated scope).

* Ilijas Farah and Saharon Shelah, [A dichotomy for the number of
  ultrapowers, arXiv:0912.0406v1](https://arxiv.org/abs/0912.0406v1),
  source,
  lines 190–217, 250–255, 690–705 and 1703–1709. Under ¬CH an
  unstable structure of cardinality ≤𝔠 in a countable language
  has 2^𝔠 nonisomorphic ultrapowers over ℕ. Arbitrarily long strict
  chains for one formula suffice. The varying-factor theorem
  requires a chain of length i in the ith factor.
* Henning Krause, [Notes on the Gabriel–Roiter measure,
  arXiv:1107.2631v1](https://arxiv.org/abs/1107.2631v1),
  source,
  lines 620–633, 839–859, 882–889 and 947–987. These give the
  filtrations, quotient property, uniform length bound and
  Brauer–Thrall I used in §2 for Artin algebras.
* Laurent Demonet, Osamu Iyama and Gustavo Jasso, [τ-tilting
  finite algebras, bricks and g-vectors, arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6),
  source,
  lines 62–70 and 980–1006. The support τ-tilting correspondence
  identifies the relevant poset with the functorially finite
  torsion classes. In the infinite case there is an infinite
  strictly increasing chain of them, and in the finite case all
  torsion classes are functorially finite. Use the opposite algebra
  if switching module convention.

**Torsion classes.** For any field of size ≤𝔠 the ultrapowers of the
poset of functorially finite torsion classes of mod A are all
isomorphic iff CH holds or A is τ-tilting finite. In the remaining
case the number is 2^𝔠. Use the chain just cited and the size bound
by finite generating modules. Over countable fields this also holds
for the lattice of *all* torsion classes, whose size is then ≤𝔠.
Lattice operations are determined by the order. Thus for a
representation-infinite local finite-dimensional algebra over a
finite field the two uniqueness questions distinguish under ¬CH.
There are only two torsion classes since a nonzero torsion class
contains the unique simple and all its extensions.

**Finite orders alone.** Over a finite field and in infinite
representation type there is an increasing sequence of size bounds
n_i such that the *finite* submodule orders of indecomposables of
dimension ≤n_i have isomorphic ultraproducts under CH and 2^𝔠
types under ¬CH. First choose a subsequence having chains of length
i in position i by §2. Pass to a further subsequence on which every
first-order sentence has eventually constant truth value, by
diagonalizing over countably many sentences and keeping indices
increasing. The ultraproducts are elementarily equivalent, so §3
applies under CH. The varying-factor theorem cited above gives the
other assertion. No effective choice of this subsequence is claimed.

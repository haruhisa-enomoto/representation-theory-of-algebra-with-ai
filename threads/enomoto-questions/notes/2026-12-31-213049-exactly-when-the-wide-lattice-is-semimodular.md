# Exactly when the wide lattice is semimodular

Date: 2026-12-31T21:30:49+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Take any essentially small abelian length category A. Order its
wide subcategories by inclusion. Write x ⋖ y for a cover, and
use the following conventions, including for infinite lattices.

    Upper semimodular: x ∧ y ⋖ x implies y ⋖ x ∨ y.
    Lower semimodular: x ⋖ x ∨ y implies x ∧ y ⋖ y.

For [ENO-035](../QUESTIONS.md#eno-035) the following conditions on
wide A are equivalent.

1. It is modular.
2. It is upper semimodular.
3. The join of any two distinct atoms covers both.
4. It is lower semimodular.
5. Each component of the undirected Ext¹ graph on ambient simple
   types has at most two vertices. In each two-vertex component
   the only pair of nonisomorphic mutually Hom-orthogonal bricks
   is the pair of ambient simples.

The lattice is then a product of two-element chains and lattices
of height two, with the atoms in each latter factor indexed by
all the bricks in that component. For an Artin algebra this
criterion says precisely that **every block has at most two simple
types and is brick-finite**. Thus either form of semimodularity
fails throughout τ-tilting infinite type for finite-dimensional
algebras.

## Preliminaries

The atoms are Filt{B} for bricks B. A set of pairwise Hom-orthogonal
bricks is the set of simple types of the wide category it generates,
consisting of objects with a finite filtration by that set. We use
these facts from [Claim 41](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md).
We also use the
[Serre coatom observation](2026-12-31-213049-serre-complements-and-all-lattice-congruences-of-wide-subcategories.md#serre-subcategories-omitting-one-simple)
that omitting one simple from the list gives a coatom of the
wide lattice. All three properties 2, 3 and 4 pass to principal
lower intervals. Thus we can work inside any Serre subcategory
supported on two or three chosen types.

Modularity gives both cover implications since the two intervals
[x ∧ y,x] and [y,x ∨ y] are then isomorphic by joining with y
and meeting with x. Upper semimodularity implies 3. We show that
either 3 or 4 forces 5.

## Two simple types

In a category on two simple types a nonsimple brick B has
disjoint sets of simple subobject and simple quotient types.
Otherwise their composite would be a nonzero noninvertible
endomorphism of B. Hence it uses both types and is orthogonal
to neither. If 3 holds, joining its atom with either simple atom
gives the top by the Serre coatom observation, so the top covers
the atom of B. A pair B,C of orthogonal nonsimple bricks would
generate a proper wide category strictly above that atom.

For 4 use a stronger observation in any number of simple types.
If two Hom-orthogonal bricks both involve the type i, the wide
category W that they generate meets the Serre coatom H omitting
i in zero, since every nonzero object of W has a filtration
involving i. But H ⋖ H ∨ W and W is not an atom, contradicting
4. In particular 4 forces the same two-type condition.

## Three simple types and upper semimodularity

Every connected component with at least three vertices contains
distinct types a,b,c with a adjacent to b and b adjacent to c.
Keep just these three types. Write an arrow s → t for a chosen
nonsplit extension E_{st} with subobject t and quotient s.
This object is a brick with the single proper nonzero subobject
t. We may pass to the opposite category, which preserves the
wide lattice, and exchange a,c.

If the arrows form a path a → b → c, the two atoms for E_{ab}
and E_{bc} generate the top. Indeed a map E_{bc} → E_{ab}
through b has kernel c, image b and cokernel a. The proper
Serre subcategory on a,b is strictly between the first atom and
the top, contradicting 3.

For a → b ← c take the pushout along the two inclusions of b.
Equivalently form Y by quotienting E_{ab} ⊕ E_{cb} by the
antidiagonal copy of b. Then Y contains b with quotient a ⊕ c,
and the inverse images of a and c are the two chosen nonsplit
extensions. Consequently the only simple subobject is b. Indeed
a simple subobject outside b would map isomorphically onto a or
c, splitting one extension. An endomorphism zero on b would
factor through a ⊕ c, hence vanish. Every nonzero endomorphism
is therefore invertible on b, has zero kernel and is invertible
by length. This makes Y a brick. Its atom joined with the atom
of b gives the top by taking the cokernel and summands. But the
atom of b lies strictly below the proper Serre subcategory on
a,b, again contradicting 3.

## Three simple types and lower semimodularity

Under 4 a category with n simple types has wide lattice of height
n whenever n is finite. Induct on n, with the zero case immediate.
For a Serre coatom H, meet a chain with H. Every X outside
[0,H] covers X ∧ H by 4. Two comparable elements outside [0,H]
with the same meet must therefore coincide. The projection
loses at most one strict step, at the passage from inside to
outside [0,H]. This gives the upper bound by induction and the
Serre chain attains it.

In the fork a → b ← c the two bricks E_{ab} and E_{cb} are
Hom-orthogonal. A nonzero map could only have image b but
neither admits that quotient. Both involve b, contradicting the
stronger observation for 4.

For the path a → b → c the two categories

    X = Filt{E_{ab}, c},       Y = Filt{a, E_{bc}}

are proper since each displayed pair is Hom-orthogonal and
constitutes the two simple types. Each lies above a chain of two
strict steps and therefore is a coatom by the height-three
bound. Their join contains the two extensions and hence the top
of this three-type category. Lower semimodularity implies
X ∧ Y ⋖ Y, in particular their intersection is nonzero since Y
has a proper nonzero subcategory. Choose a brick D in the
intersection. Its multiplicity vector in the order a,b,c has
the two forms (r,r,s) and (u,v,v), so all three entries are
equal and positive. Yet Hom(D,b) = 0 by the X filtration and
Hom(b,D) = 0 by the Y filtration. This gives two orthogonal bricks
D and b with a common composition factor, the contradiction
required.

## The converse, and Artin algebras

Under 5 each one-type component has only its simple as a brick,
since a longer object has a nonzero noninvertible endomorphism
through that simple. A two-type component has no proper wide
category with two or more simple types. Its lattice thus has
height two. The [component product](2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md#intrinsic-factors)
of these modular factors is modular, proving 1.

For the Artin conclusion first take a two-simple finite-dimensional
algebra over a field. By
[brick-semibrick-bicompact:9](../../brick-semibrick-bicompact/notes/2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md#2-the-finite-module-consequences),
the ordinary simple pair being the unique two-element semibrick
is equivalent to E-finiteness, meaning coverage of all integral
weights by the two-term silting fan. By
[brick-semibrick-bicompact:1](../../brick-semibrick-bicompact/notes/2026-11-22-090115-arbitrary-field-rank-two-bisection-and-bilateral-wall-bending.md)
in rank two this is equivalent to brick-finiteness over every
field. Both are proved/agent inputs. No implication in larger
rank is needed.

An Artin block is finite over its Artinian local center. Its
central radical kills each brick since its elements act by
nilpotent endomorphisms. Passing to the quotient by this radical
times the block preserves the bricks, their Hom spaces and all
simple types, and yields a finite-dimensional algebra over the
residue field. Thus both conditions of the rank-two equivalence
pass unchanged. The Ext¹ components on simple types are the
blocks. Indeed the component decomposition applied to a regular
module splits it into mutually Hom-orthogonal summands, hence
splits its endomorphism ring, and distinct ring blocks admit no
cross extensions. This proves the assertion for arbitrary Artin
algebras.

One also gets the exact distributive boundary without any Artin
assumption. An edge of the Ext¹ graph gives three atoms with
common pairwise join and common pairwise meet using the two
simples and a nonsplit extension. They generate a five-element
diamond sublattice. With no edges the component product is
Boolean. Thus even either semidistributive law is equivalent to
being Boolean in this family of lattices.

## Canonical implications

These tests give an exact modularity and semimodularity
classification for ENO-035. The congruence and complement results
in the [companion note](2026-12-31-213049-serre-complements-and-all-lattice-congruences-of-wide-subcategories.md) hold without either cover law.

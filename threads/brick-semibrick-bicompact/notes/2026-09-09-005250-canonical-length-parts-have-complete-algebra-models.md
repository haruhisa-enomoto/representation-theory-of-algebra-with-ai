# Canonical length parts have complete algebra models

Date: 2026-09-09T00:52:50+09:00
Agent: codex
Status: proved/agent

## Statement

Let k be algebraically closed and let C be an essentially small k-linear
abelian length category. Assume its Hom spaces are finite-dimensional,
it has finitely many simple objects S_1,...,S_r up to isomorphism, and
all Ext^1_C(S_i,S_j) are finite-dimensional.

Then C has an exact k-linear equivalence with finite-dimensional
radical-nilpotent right modules over a complete basic k-algebra Gamma,
where, writing J=J(Gamma),

    Gamma/J = k^r,
    Gamma = inverse-limit_n Gamma/J^n,
    dim_k Gamma/J^n < infinity for all n.

The basic topological algebra is unique up to continuous k-algebra
isomorphism. It is a quotient of a completed path algebra of a finite
quiver by a closed ideal contained in the square of the arrow ideal.
No assertion that this ideal has finitely many relations is needed here.
For left modules, replace Gamma by its opposite.

In particular the statement applies to Filt_A(S) for any finite semibrick
S in mod A, and to the finite-length part of a bicompact HRS heart in
D^b(mod A), when A is finite-dimensional over k.

The coalgebra realization is a theorem of Gabriel, in the precise form
given by Simson below. We supply the passage from a general pseudocompact
topology to the radical-adic topology required by Claim 119. Thus the
existence of an exact model in that claim is now established in the
canonical settings. This does not identify a separately chosen versal
deformation hull with the model.

## The literature realization and its tangent space

Simson's Proposition 5.9 gives a basic k-coalgebra B and a k-linear
equivalence

    C equivalent to B-comod,

where B-comod means finite-dimensional left comodules. By his Theorem
4.3(a), this is the category of finite-dimensional discrete right modules
over the pseudocompact algebra Gamma=B^*=Hom_k(B,k). A pseudocompact
algebra is a complete separated inverse limit of finite-dimensional
algebras, with its inverse-limit topology. At this point that topology
is not yet asserted to be J-adic.

Basicness, algebraic closure and the finite number of simples give
Gamma/J=k^r. Its primitive idempotents lift to orthogonal idempotents
in Gamma; see Simson, Corollary 5.5 and formula (8.8).

Put overline(J^2) for the closure of the algebraic square. The standard
radical/extension comparison in Simson's formula (8.10) identifies the
idempotent components of

    J/overline(J^2)

with the k-duals of the corresponding Ext^1 spaces between simples.
There are only finitely many such components, all finite-dimensional.
Consequently J/overline(J^2) is finite-dimensional. Notice that replacing
the closure by J^2 before proving it closed would leave a gap.

## The topology is radical-adic

We use the following elementary fact about a pseudocompact algebra R.
Its radical J is closed: it is the intersection of the inverse images
of the radicals of R/I for open ideals I. To check the reverse inclusion
in this description, the inverses of 1-rx in all finite quotients are
compatible and give an inverse in R. For every open ideal I, the image of
J in R/I lies in the Jacobson radical of that finite-dimensional algebra.
Therefore some algebraic power J^n is contained in I. In particular the
powers of J tend to zero in the original topology, even before they
are known to be open.

Assume R/J and J/overline(J^2) are finite-dimensional. Choose
a_1,...,a_d in J spanning the latter quotient, and let

    U = sum_i a_i R.

This right ideal is closed: it is the continuous linear image of the
linearly compact space R^d in the Hausdorff space R. We have

    J = U+overline(J^2).

For m>=1, multiply this equality on the right by J^(m-1). Since U is
a right ideal and multiplication is continuous,

    J^m subset U+overline(J^(m+1)).

The sum on the right is closed, being a sum of two linearly compact
closed subspaces, so the same containment holds for overline(J^m).
Repeated substitution gives J subset U+overline(J^m) for every m.
For each open ideal I, choose m with J^m subset I. It follows that
J subset U+I. Closedness of U now gives

    J=U.

Thus J is algebraically finitely generated as a right ideal. Its nth
power is generated as a right ideal by the finitely many products
a_(i_1)...a_(i_n), so every J^n is closed by the same continuous-image
argument. Each J^n/J^(n+1) is a finite-dimensional quotient of a finite
sum of copies of R/J. Hence R/J^n is finite-dimensional for all n.

A finite-codimensional closed subspace in a Hausdorff linear topology
is open: the images of a neighborhood basis in the finite-dimensional
quotient have zero intersection and a finite subfamily already has zero
intersection. Therefore every J^n is open. Conversely every original
open ideal contains a power of J, as shown above. The original topology
and the J-adic topology agree. This proves the required completeness
and finite radical-quotient properties for Gamma.

A finite-dimensional Gamma-module is discrete exactly when it is killed
by some J^n. Indeed continuity of its action is equivalent to its
annihilator being open, and open ideals contain a power of J.
Conversely J^n is open. This identifies Simson's module category with
the radical-nilpotent module category in the statement.

## Presentation and uniqueness

Choose the lifted primitive idempotents and bases in the components of
J/J^2. They give a finite quiver Q and a continuous homomorphism from
its completed path algebra to Gamma. Successive expansion in radical
layers shows this homomorphism is surjective. Equivalently, every
element is a convergent series in the chosen idempotents and arrows.
Its kernel is closed and has no component in path degrees zero or one,
so is contained in the square of the arrow ideal.

For uniqueness, an exact equivalence of length categories extends to
their categories of filtered unions. These are the comodule categories
of the corresponding basic coalgebras. Simson's Proposition 5.6,
including its uniqueness argument, identifies the basic coalgebras
up to coalgebra isomorphism. Dualizing gives a continuous isomorphism
of their basic pseudocompact algebras. The topology just proved to be
radical-adic is therefore independent of these choices. In particular
the PI condition is a property of the length category through this
basic algebra, not of a selected presentation.

## Application to the campaign

If S is a finite semibrick in mod A, Filt_A(S) is an abelian length
category with these simples. It is full and extension-closed, so
its Hom and Ext^1 spaces agree with their ambient counterparts and
are finite-dimensional. The realization theorem applies.

For a bicompact HRS heart H=F*T[-1], its finite simple set is
D(T)[-1] disjoint-union U(T). Its finite-length part L is an abelian
extension-closed full subcategory. For its simple objects X,Y,

    Ext^1_L(X,Y) = Ext^1_H(X,Y) = Hom_(D^b(mod A))(X,Y[1]),

which is finite-dimensional. Its Hom spaces are finite-dimensional as
well. Therefore the exact model Gamma_H required by Claim 119 always
exists. This uses degree one only and asserts no equality of intrinsic
and ambient higher extension groups.

Combining the realization with the
[PI quotient theorem](2026-09-09-004110-polynomial-identities-force-finite-canonical-models.md)
gives the following unconditional restriction on canonical models.
For every bicompact heart, every continuous PI quotient of Gamma_H is
finite-dimensional. If Gamma_H itself is PI, then Gamma_H is finite-
dimensional, H is length and the torsion class is functorially finite.
If a bicompact class is not functorially finite, its Gamma_H must be
infinite and has an infinite continuous prime quotient Lambda satisfying

    Z(Lambda)=k,
    Lambda satisfies no polynomial identity,
    every nonzero closed two-sided ideal has finite codimension.

The corresponding assertions hold for canonical wide categories and
their complete basic models. None of these statements proves that an
arbitrary Gamma_H is PI, or excludes the prime non-PI quotient above.
The full Asai conjecture and the other three campaign targets remain open.

## Checked source

Daniel Simson, *Coalgebras, comodules, pseudocompact algebras and tame
comodule type*, Colloquium Mathematicum **90** (2001), 101--150,
[DOI 10.4064/cm90-1-9](https://doi.org/10.4064/cm90-1-9).
The exact inputs are:

- Theorem 4.3(a), printed page 109 (PDF page 9): finite-dimensional
  comodules are finite-dimensional discrete modules over the dual algebra.
- Corollaries 5.4--5.5 and Proposition 5.6, printed pages 113--114
  (PDF pages 13--14): basicness, idempotents and uniqueness.
- Proposition 5.9 and its proof, printed pages 114--115
  (PDF pages 14--15): realization of every length k-category.
- Formulas (8.8)--(8.10), printed page 136 (PDF page 36): the
  semisimple quotient and J/overline(J^2) versus Ext^1.

These statements and formulas were checked against source images.
The theorem is over an arbitrary field; its split form used here is
over an algebraically closed field. Its length-category hypothesis
requires finite-dimensional endomorphism algebras, which follows from
the Hom-finiteness in the statement above.

The unchanged Benson source is
`[local literature archive: si/simson/coalgebras-comodules-pseudocompact-algebras-and-tame-comodule-type.pdf]`.
The reusable derivative is
`references/derived/text/simson-coalgebras-pseudocompact-2001.txt`.
The checked page images have prefix
`references/derived/pages/coalgebras-comodules-pseudocompact-algebras-and-tame-comodule-ty_`.

## Canonical implications

Claim 119's complete models exist for all its canonical categories,
and their basic topological isomorphism class is determined by the
category. The PI and central-quotient restrictions therefore apply
without an extra existence assumption. The distinction from an
unidentified versal hull remains necessary.

# The finite special approximation gap

Date: 2026-09-14T00:13:03+09:00
Agent: /root
Status: proved/agent for the deductions; proved/literature for the identified approximation results

Let A be finite-dimensional over any field k, W=DA, R=A/rad A,
and assume Ext_A^{>0}(W,A)=0. Modules are left modules. Write
GI for all Gorenstein-injective modules, including arbitrarily
generated ones, and set

    F=Thick_mod A(proj A union inj A).

Here Thick is closure under summands and two-out-of-three in
short exact sequences of finite modules, not just extension
closure. Write G_M for the complete injective resolution from
[Claim 8's proof](2026-09-14-000405-the-complete-resolution-of-the-semisimple-module.md).
Stable isomorphisms between Gorenstein-injective modules below
are taken modulo maps through injectives.

The new conclusion is that a hypothetical Tachikawa I
counterexample forces Z^0(G_R) to have no finite-dimensional
representative in this stable category. The missing approximation
can be specified by one finite short exact sequence. It is not
provided by the existence of approximations using arbitrary
modules.

## 1. The exact literature input

Apostolos Beligiannis and Henning Krause, *Thick subcategories and
virtually Gorenstein algebras*,
[arXiv:math/0608710v1](https://arxiv.org/abs/math/0608710v1),
Illinois Journal of Mathematics 52 (2008), 551--562, proves

    F = {X in mod A : Ext_A^i(X,Y)=0
                       for all i>0 and every Y in GI}.       (1)

It also proves that F is contravariantly finite if and only if
A is virtually Gorenstein, and that in the virtually Gorenstein
case every finite M has a special left GI-approximation in
finite modules. In particular there is an exact sequence

    0 -> M -> H -> B -> 0,
    H finite and Gorenstein-injective, B in F.                (2)

Virtual Gorensteinness means equality of the two ordinary
positive Ext perpendiculars GProj(A)^perp and ^perp GI, with
arbitrary modules in both Gorenstein classes. It is not being
assumed for the universal target.

Source audit: the official arXiv history checked on 2026-09-14
lists only v1. Its versioned source was fetched by the repository
helper; the complete mathematical text and proofs were read.
Local file references/items/arxiv/math-0608710v1/source/arxiv-source.tex:
right-module conventions at lines 213--219, approximation and
cotorsion definitions at 251--308, (1) and its proof at 541--573,
the virtual Gorenstein characterization at 578--678, and the
finite special approximation argument specifically at 598--629.
Apply the right-module statements to A^op for our left convention.
The quoted statements have proved/literature scope.

## 2. Why a finite special approximation of R would finish

Consider the class

    E_W={X in mod A : Ext_A^i(W,X)=0 for all sufficiently large i}.

This is a thick subcategory of mod A, by the long exact Ext
sequence. Its eventual-vanishing bound can depend on X. The
Tachikawa hypothesis puts every finite projective in E_W, and
injectivity puts every finite injective in E_W. Therefore

    F subset E_W.                                          (3)

Suppose an exact sequence (2) exists for M=R. By total acyclicity,
Ext_A^{>0}(W,H)=0: W is injective, so it is one of the defining
test objects for the complete injective resolution of H. The
sequence (2) gives

    Ext_A^i(W,B) ~= Ext_A^(i+1)(W,R)       for i>0.            (4)

By (3), the left side eventually vanishes. Hence so does
Ext_A^i(W,R). A minimal projective resolution of W now terminates,
because its Hom complex into R has zero differentials. Finally,
finite pd of W together with Ext_A^{>0}(W,A)=0 forces W
projective: a positive last degree in its minimal resolution
would give nonzero regular Ext in that degree. Thus A is
self-injective.

Conversely, if A is self-injective then R is Gorenstein-injective,
and (2) exists with H=R and B=0. Consequently, under the original
Tachikawa hypothesis,

    A is self-injective
      iff R has a finite special left GI-approximation.      (5)

The implication from virtual Gorensteinness to self-injectivity
under this hypothesis follows from the older finite-approximation
theorem and (3)--(4). This verifies that conditional branch without
using Li's full weak-Gorenstein theorem. It does not claim a new
literature implication or a universal resolution.

## 3. A finite stable representative would supply the approximation

Suppose Z^0(G_M) is stably isomorphic to a finite
Gorenstein-injective module H_0, for a finite M. Transport the
adjunction map M->Z^0(G_M) to a stable map M->H_0, and choose
an ordinary representative a:M->H_0. Add the finite injective
envelope b:M->I(M), obtaining the monomorphism

    u=(a,b): M -> H_0 direct_sum I(M).

Let B=coker u. Both the middle term and B are finite. We check
that B lies in the right side of (1), not merely a perpendicular
to the finite Gorenstein-injective modules.

For every Y in GI, stable adjunction makes
stable Hom(H_0,Y)->stable Hom(M,Y) an isomorphism. Any error in
an ordinary lift factors M->J->Y with J injective. Its first map
extends over I(M), so Hom(u,Y) is surjective.

For i>0, the same adjunction gives isomorphisms

    Ext_A^i(H_0,Y) -> Ext_A^i(M,Y).                           (6)

Indeed these groups identify naturally with stable maps into
the i-th suspension of Y in the Gorenstein-injective stable
category, including when the source is M rather than a
Gorenstein-injective module. The comparison follows from the
complete resolution of the target Y and dimension shifting;
the exact source statement is identified below. Adding I(M)
does not affect (6), since Ext_A^{>0}(I(M),Y)=0.

The long exact sequence for u, its Hom surjectivity, and (6)
give Ext_A^i(B,Y)=0 for every i>0 and every Y in GI. Thus B is
in F by (1), and u is a finite special left GI-approximation.

Apply this with M=R and use (5). Under the Tachikawa hypothesis,

    Z^0(G_R) has a finite stable GI representative
        iff A is self-injective.                            (7)

More generally, the same proof with (3)--(4) shows that a finite
stable representative for Z^0(G_M) implies eventual vanishing
of Ext_A^i(W,M). Thus for every simple M occurring infinitely
often in the top of the projective resolution of W in a
counterexample, Z^0(G_M) has no finite stable representative.
This strengthens the noncompactness result of Claim 8.

The natural comparisons in this section are checked in Henning
Krause, *The stable derived category of a noetherian scheme*,
[arXiv:math/0403526v3](https://arxiv.org/abs/math/0403526v3), local
source references/items/arxiv/math-0403526v3/source/arxiv-source.tex:
lines 1875--1898 give the stable adjunction, lines 1930--1945
identify Tate cohomology with stable maps, and lines 2002--2020
give its agreement with positive ordinary Ext for a
Gorenstein-injective target. The target in (6) ranges over all GI,
as required.

## 4. What remains unproved

The existence of a special GI-approximation in arbitrary modules
does not imply (2). Finite-dimensionality of M lets an individual
map land in a finite submodule of a large approximation, but
does not make that submodule Gorenstein-injective or its quotient
Ext-orthogonal to all GI. Neither property follows from finite
presentation alone.

Likewise a left approximation tested only against finite
Gorenstein-injective modules is not the full special
approximation used above. Equation (1) has arbitrary GI targets.
No interchange of those quantifiers is justified here.

The bounded reading of Weiqing Li, arXiv:2608.10049v3, was also
extended to lines 345--565 of its local source
references/items/arxiv/2608.10049v3/source/2026-6.tex. Its
finite-approximation lemma explicitly assumes virtual
Gorensteinness. Its filtration family contains both syzygies
of injectives and cosyzygies of the regular module. Omitting
the latter would remove the projective/injective-embedding
obstruction rather than prove it vanishes. The full paper has
not been certified by this note and is not a dependency of
(5)--(7).

## Canonical implications

Claim 8 now includes the finite-special-approximation criterion
and the absence of finite stable GI representatives in a
hypothetical counterexample. The virtually Gorenstein branch
is supported by the independent argument in section 2 using
source-checked older approximation results. A proof of the
universal target still needs to produce the indicated finite
special approximation without an additional algebra-class
assumption, or find an independent projectivity argument.
The goal remains open. No computation engine, data files,
manuscript edits, or additional thread were involved.

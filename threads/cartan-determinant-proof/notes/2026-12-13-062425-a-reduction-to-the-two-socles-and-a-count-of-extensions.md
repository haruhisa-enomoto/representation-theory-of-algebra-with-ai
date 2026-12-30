# A reduction to the two socles and a count of extensions

Date: 2026-12-13T06:24:25+09:00
Agent: Codex
Status: proved/agent, no independent audit or owner check

Let A be a finite-dimensional basic algebra over a field, with radical
J. Use finite left modules, the projective cover P(X) and its kernel
ΩX. Put

    L = {a in A | Ja=0},       R = {a in A | aJ=0},
    B = A/(L+R).

Thus L and R are the socles of the two regular modules. Both are
ideals. In particular J^{h−1}⊂L∩R if Jʰ=0. Use composition columns,
tX for the multiplicity column of the top of X, S for the column
inclusion of the simple labels into the split Grothendieck group,
and C for the Cartan matrix. When gldim A=g is finite put

    P(z)=∑_{i=0}^g (−z)^i t Ωⁱ S.

Thus P(1)=C⁻¹, with no splitness assumption.

## A finite test

Assume first that k has order q and fix an odd prime ℓ dividing q−1.
Make the following finite list I of isomorphism types. Take the
nonsimple indecomposable B-modules that are quotients of an
indecomposable summand of some Ωⁱ Sⱼ, 1≤i≤g. Here and below the
syzygies are over A. For X,Y on this list count extensions over A

    ξ : 0 → Y → E → X → 0

up to equivalence fixing both ends, subject to

    soc E ∩ JE ⊂ Y ⊂ soc E + JE.                                (1)

All inclusions in this note allow equality. Give such an extension
weight (−1)^s, where s is the composition length of the image of
soc E in X. Equivalently s counts the simple direct summands of E
with multiplicity. Write d_Y for the residue division ring degree
of Y over k and u_Y=q^{d_Y}−1. Define M_{YX} to be the sum of the
weights divided by u_Y. These are integers.

Then, over the field with ℓ elements,

    det P(z) divides det(1+z M[I,I]).                            (2)

In particular if det C=−1 there must be a directed cycle on I, with
arrows X→Y having M_{YX} nonzero modulo ℓ. Even the graph using just
existence in (1) suffices for the acyclicity test. There is a dual
test using submodules of indecomposable cosyzygy summands, by applying
the result to the opposite algebra. If q−1 lacks an odd prime factor,
one can first pass to the cubic extension, which preserves the sign
by [the field reduction](../CLAIMS.md#3-finite-field-cartan-signs-stabilize-after-quadratic-extension).

The proof will also give an integral reduction of the entire polynomial
det P(z) to an operator on B-modules over **any field**.

## The operator before counting

Write V for the free abelian group on indecomposable A-modules, using
direct sums for addition. Use the same symbol for an additive operation
and its matrix on V. Divide V by the span of the simples to get V₊.
Consider on V₊ the endomorphism

    F[X] = [ΩX] − [Ω S tX].                                     (3)

This is defined since the difference is zero on the simples. On a
free group with a specified basis, if a power of a column-finite
matrix D has image in a finite coordinate span, we use det(1+zD)
on a finite-dimensional invariant rational subspace containing that
image. Such a subspace exists by adjoining the first finitely many
iterates of the coordinate span. The result does not depend on the
subspace since the operator on the remaining quotient is nilpotent.
Equivalently one can work integrally on the saturation of the invariant
lattice in a finite coordinate span. After reduction to a field the
same polynomial reduces to the corresponding determinant. Indeed the
saturated lattice is a direct summand of the free abelian group,
and the reduced quotient is still killed by the same power.

For finite global dimension,

    det(1+z F) = det P(z).                                      (4)

In fact Ω^{g+1}=0. On V take the finite span of all the simple
modules and the indecomposable summands of all their successive
syzygies. This is Ω-invariant by additivity and contains every
summand occurring in Ω S. On the quotient by this span (3) is just
Ω. On the finite span use the decomposition with the first summand
the simples and the second ker t in that span. The block of
(1+z Ω)⁻¹ on the simples is precisely P(z). Its determinant equals
the complementary principal minor of 1+z Ω because det(1+z Ω)=1.
The latter minor is the left side of (4), by the identification
of ker t with the quotient by the simple labels.

## Removing both socles

For a module X write bX=X/LX. On V₊,

    F[bX]=F[X].                                                  (5)

It suffices to consider nonsimple indecomposables. Then LX is
semisimple and contained in JX, since a simple submodule projecting
nontrivially onto the top would split off. The same projective covers
X and bX. The preimage of LX in that projective is ΩX+LP(X).
The second summand is semisimple, so the preimage is isomorphic to
ΩX ⊕ LX. This proves (5). On simples (5) holds as both sides vanish.

Every ΩX is killed by R since it lies in JP(X). Thus F lands in
the group for A/R. On that group b takes values in the group for B.
Restricting first to A/R and then dividing out the kernel of b gives
the operator on nonsimple indecomposable B-modules

    D[X] = [b ΩX] − [b Ω S tX]                                  (6)

with simple summands dropped. This still has determinant det P(z)
in the sense of (4). Indeed F is zero on the first quotient and,
by (5), on the second kernel. Equivalently the maps b and the
restriction of F to B intertwine F and D and their two composites
are the two operators on the respective groups. On the eventual
images over ℚ both operators are invertible and these maps identify
them. This argument also works after reduction to a field.

A related finiteness consequence does not use gldim A. If B has
finite representation type then the second syzygies of all A-modules
have only finitely many indecomposable summands up to isomorphism.
For any X, each nonsimple indecomposable summand U of ΩX is killed
by R. As just shown, ΩU is a summand of Ω(bU), and bU is a B-module.
Only the syzygies of the finitely many simples have to be added.

## Changing to counts of quotients

Return to the finite field. We give the calculation modulo q−1,
so no division by residue degrees modulo a prime will be necessary.
For indecomposables X,Y let

    Q_{YX} = #Epi(X,Y)/u_Y.

We use target normalization here. A copy of the residue field in
End(Y) acts by postcomposition, freely on nonzero maps when zero is
removed from the field. Such a lift exists by separability. With
fixed indecomposable target the count of epimorphisms divided by u_Y
is additive in the source modulo q−1. Indeed when both components are
nonzero on a sum of two modules, scaling just one component acts
freely on the orbits of the target field units. Thus the same
formula for a decomposable source agrees modulo q−1 with the column
of its split class. This uses the same counting principle as
[the ordinary Hom factorization](../../cartan-determinant-counterexample/notes/2026-12-03-082641-counting-rational-images-of-maps-and-the-cartan-sign.md).

The matrix Q is column finite and unitriangular modulo q−1 by
dimension. Its column at a simple is the corresponding simple vector,
and its rows at simples give t. Its inverse on the full group has
column at X

    ∑_{U⊂soc X} μ(U) [X/U],                                    (7)

where μ(U) is the Möbius function from zero in the submodule lattice.
Indeed μ vanishes off the semisimple modules. This follows by induction
and summing the values on the nonzero socle of a nonsemisimple
module. Applying Q to (7) counts epimorphisms with zero kernel by
Möbius inversion, divided by u_Y. The result is the identity modulo
q−1 since |Aut Y|/u_Y is a power of q. On a semisimple module of
length s, μ is (−1)^s modulo q−1. The lattice is a product of
subspace lattices over the simple endomorphism fields. For an
r-dimensional space over a field of order a the value is
(−1)^r a^{r(r−1)/2}, by the subspace-counting recursion.

Let Q₊ be the induced matrix after dropping simples. On all nonsimple
indecomposables, the entry at Y,X of Q₊ F Q₊⁻¹ is therefore

    ∑_{U⊂soc X} μ(U) #Epi(K_U,Y)/u_Y,                            (8)

where K_U is the preimage of U in P(X). Indeed t vanishes on (7)
modulo q−1 for nonsimple X, so the correction term in (3) disappears.
Also U⊂JX, hence K_U=Ω(X/U) up to isomorphism.

## Which extensions contribute

We prove that (8) gives exactly the signed count in (1) modulo q−1
for every nonsimple pair X,Y. Fix f:ΩX→Y. The submodules U of soc X
over which f extends to K_U are exactly the submodules of a largest
one W. To see this, push the cover sequence out by f to get ξ, and
identify Y with its image in E. A lift to K_U is equivalent to a
splitting over U, so W is the image of soc E in X. The number of
lifts over U⊂W is |Hom(U,Y)|.

All these lifts induce on U the restriction of a single map

    a : W → Y / (Y∩JE).

The cover projective maps to E surjectively modulo Y, and JE is
the sum of the image of JP(X) and JY. Intersecting with Y thus gives
f(ΩX)+JY. A lift on K_W induces
the map to this quotient and changing the lift has no effect since
soc Y⊂JY. A lift on K_U is epic precisely when a(U) is the whole
target, by testing on the top of Y.

More intrinsically, any element of W can be lifted to soc E, and its
class in E/JE lies in the image of Y there because W⊂JX. The
resulting map to Y/(Y∩JE) is a up to the choice of sign for the
pushout. Indeed subtracting the image of a lift in JP(X) gives the
value in Y, up to sign. Its kernel is the image of soc E ∩ JE,
since soc Y⊂JE. Its image is the image of soc E in E/JE. Thus a is
an isomorphism precisely under (1). In that case s counts the simple
summands of E since the image of soc E in E/JE consists of their tops.

One can discard f=0 in (8). A lift would then factor through U and
could not surject onto nonsimple Y. Group the remaining f by the
free action of the residue field units of Y. For each orbit and fixed
U the number of lifts is a power of q when a lift exists. After
normalization it therefore suffices to sum μ(U) over U⊂W with
a(U) the whole target. The sum is zero unless a is an isomorphism,
in which case it is μ(W). Indeed if a is onto, the sum of μ(U)
over the inverse-image lattice with a(U) contained in any prescribed
submodule V is zero whenever ker a is nonzero, by summing over
submodules of a⁻¹(V). Invert this identity on the target lattice.

Finally the split extension fails (1) since X,Y are nonsimple
indecomposables. The map Hom(ΩX,Y)→Ext¹(X,Y) is onto with fibers
of equal cardinality a power of q, and is equivariant for the target
field units. These units act freely on nonzero extension classes
since differences of distinct scalars are units. Passing to extension
orbits therefore changes no count modulo q−1 and proves the formula.

## The finite determinant

On B, changing basis by the quotient count for B conjugates (6)
to the restriction of (8) to the B labels. To see this, for a
module Z killed by R, the quotient count to any B-module is the
same for Z and bZ. The change of basis on columns of B-modules
uses only such modules, also in the inverse (7). This verifies the
claimed restriction, including the simple-label quotient.

Reduce now modulo ℓ. A sufficiently high power of (6) has image
in the span of the bU where U ranges through indecomposable summands
of the positive syzygies of the simples. This follows from (4)–(6),
or by iterating (3) until all terms not coming from Ω S have vanished.
After the quotient-count change of basis this image is supported on
I. The eventual image is finite dimensional, invariant and contained
in that coordinate span. On it M[I,I] acts by the original operator,
so (4) gives (2). If det C=−1, det P(z) is nonconstant modulo the odd
prime ℓ by evaluating at zero and one. An acyclic directed graph would
make M[I,I] strictly triangular up to reordering. This proves the test.

## Geometry in characteristic zero

Suppose now that k is algebraically closed of characteristic zero.
Use the same I, which can now contain infinitely many isomorphism
types. Let I' be the analogous list using submodules of indecomposable
summands of positive cosyzygies of the simples. For X,Y nonsimple
indecomposable B-modules put

    M_{YX} = ∫_{[ξ] in ℙ Ext¹_A(X,Y) satisfying (1)} (−1)^s dχ,

using compactly supported Euler characteristic. View M as a kernel,
with powers formed by integrating over the intermediate isomorphism
classes. For m≥g+1 the diagonal integral satisfies

    ∫ (M^m)_{XX} dχ(X) = ∑_{j=1}^d λⱼ^m,
    det P(z) = ∏_{j=1}^d (1+z λⱼ),       λⱼ≠0,                    (9)

and the diagonal integrand is zero off I∩I'. The λⱼ are complex
numbers with repetitions. Thus if det C=−1 there is a closed walk
of length at most g+d, where d≤g times the number of simple labels,
with nonzero M entries on its edges and at least one vertex in I∩I'.
All vertices are nonsimple indecomposable B-modules. The same
conclusion holds whenever det P(z) is nonconstant. In the negative
case the absolute values on the left of (9) also have limsup of
their m-th roots strictly greater than one.

Here are details of the integration and trace argument. Use ordinary
constructible pushforward, as in the
[geometric image count](../../cartan-determinant-counterexample/notes/2026-12-03-073428-cartan-factorization-by-indecomposable-images-of-maps.md).
In particular one needs the composition property in characteristic
zero in Joyce, [*Constructible functions on Artin stacks*](https://arxiv.org/abs/math/0403305v7),
§3, source lines 717–724. For fixed dimensions one can use a
constructible space of isomorphism classes, with no division by the
Euler characteristic of a general linear group. We give an explicit
reason. The isomorphism test on a pair of module structures is a
constructible condition, hence a Boolean combination of polynomial
tests, of some bounded degree D. To a module X assign the vector
space of polynomials of degree ≤D vanishing on its orbit. This
assignment to a union of Grassmannians is constructible, for example
by clearing the determinant denominators in change of basis and
testing the coefficients. It separates the orbits. Indeed for any
fixed module Z, each polynomial test for isomorphism to Z, with Z
fixed, has a determined generic truth value on the orbit of X.
The orbit is irreducible, so all finitely many generic values hold
simultaneously somewhere. Thus this space of vanishing polynomials
decides isomorphism to every Z. Its constructible image gives the
required parameters. Constructible invariant conditions descend by
taking images. Two such choices identify by a constructible bijection.

All ranks, submodule and quotient conditions, multiplicities of
indecomposable summands and the cover kernels used here are
constructible in bounded dimensions. For multiplicities one may
test for a direct summand of a given multiplicity by change of
basis. For covers one may test for a surjection inducing an
isomorphism on tops. In fixed dimensions the cover sizes are bounded
and the extension spaces can be computed from the kernel by ordinary
linear algebra, stratifying by ranks and choosing bases on charts.
Consequently all the kernels in the calculation are constructible
in bounded dimensions. For each fixed product and bounded dimensions
of the input module, the dimensions of all intermediate modules are
bounded. Quotients and taking summands do not increase dimension,
and taking a cover increases it by at most a factor dimₖ A. Thus
composition uses only ordinary finite-dimensional constructible
integrals.

In place of Q take χ of the variety of epimorphisms modulo common
scalars. This count is again additive in the source for fixed
indecomposable target. On maps nonzero on both summands a choice of
a first nonzero coordinate on each component gives the extra factor
k×, of Euler characteristic zero. The diagonal entry is one since
the units of a split local algebra modulo scalars form an affine
space. The inverse (7) now means integrating the multiplicity
column of X/U over semisimple submodules U with weight (−1)^{length U}.
Indeed the Euler integral of that weight on all semisimple submodules
of a nonzero module vanishes by the ordinary Grassmannian Euler
characteristics and the binomial theorem. This proves the inversion
by integrating over the kernels of epimorphisms. The triangular
inverse works on both sides, by the finite dimension bound for a
chain of proper quotients. In (8) and its proof, integrate over U
and projectivized nonzero maps. Above a fixed projective class of f
the lifts, when they exist and are epic, give an affine space.
The same submodule inversion yields precisely (1), and the passage
to projective extension classes also has affine fibers on the
nonsplit locus. Thus M is the conjugate of (6) by this integral
version of Q₊ on B.

For m≥g+1 the columns of D^m are supported on a **finite** set
of isomorphism classes, namely nonsimple summands of the bU used
in the finite determinant argument above. The kernel product for
powers of D agrees with its ordinary matrix product since each
column has finite support. The diagonal integral of D^m is the trace
on that finite coordinate span, hence the sum in (9) by (4)–(6).
Moving the quotient-count kernel past the other factors inside the
diagonal integral is legitimate by constructible pushforward. In
detail, in Q₊ D^m Q₊⁻¹ the output before the final Q₊ lies in that
finite set, and the diagonal output afterwards is a quotient of
one of its members. So every variable in this cyclic integral has
bounded dimension. The same argument shows that the output of
M^m lies in I. Applying vector-space duality to (1) gives the
transposed kernel over the opposite algebra. Indeed annihilators
interchange radical and socle, and the length s counts simple
summands. Hence the input of every nonzero entry of M^m belongs
to I'. This proves (9) and the diagonal support assertion.

When d>0 the power sums cannot vanish at all m=g+1,…,g+d, by the
Vandermonde matrix on the distinct nonzero λⱼ. A nonzero integral
provides a point with nonzero integrand, and expansion of the kernel
power there gives the claimed walk. Finally a negative sign gives
a real root of det P(z) in (0,1), hence some λⱼ<−1. The generating
function of the power sums has a pole at 1/λⱼ since equal roots
contribute with positive multiplicities. This gives the growth
assertion.

## Canonical implications

The polynomial from the syzygies of the simples can be recovered from
an operator on the modules over the quotient by both socles. The
two cycle tests use extensions over the original algebra, even
when the two ends are killed by both socles. The argument gives
necessary conditions for a negative sign and does not rule out all
cycles of this kind.

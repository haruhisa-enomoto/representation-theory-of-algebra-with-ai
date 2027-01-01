# Graded proper generators for three powers and arbitrary quantum twists

Date: 2027-01-01T05:50:32+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Fix 2≤m≤n with m≤5. Put

    h = 4   if 1/m+1/n > 1/2,
        5   if 1/m+1/n ≤ 1/2.

Over every field, the commutative algebra with three truncation
exponents 2,m,n has a ℤ³-graded generator G, one degree per
variable, with gl.dim End(G)≤h. Consequently:

* The representation dimension of a quantum complete intersection
  with these powers is at most h for **arbitrary** nonzero
  commutation parameters. Equality holds simultaneously for
  corner, generator and representation dimensions for character
  twists times roots of unity, in particular for arbitrary roots
  of unity and over algebraic extensions of finite fields.
* For a tensor product of three cyclic Nakayama algebras with
  these truncation lengths, all three dimensions are h. The
  three cycle lengths can be arbitrary, even divisible by the
  characteristic.

The commutative equalities were obtained in the
[one-power result](2027-01-01-032228-a-generator-bound-from-ideals-with-layers-of-finite-submodule-type.md),
[bound five](2027-01-01-052248-a-square-zero-variable-with-two-other-powers-one-at-most-five.md),
[cubic](2027-01-01-052723-two-cubic-variables-and-one-square-zero-variable.md),
[quartic](2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md)
and [quintic](2027-01-01-054330-a-square-zero-a-cubic-and-a-quintic-variable.md)
cases. The task here is to obtain generators compatible with
twisting and grading.

## Passing from invariance to a grading

Work over the algebraic closure K of the prime field. Suppose
an additive class of finite type of modules over a finite
dimensional ℤʳ-graded algebra defined over the prime field
is preserved by all separate degree scalings and by the
absolute Galois group. Its basic additive generator M then
has a ℤʳ-grading, and the class has a graded generator
obtained by scalar extension from the prime field.

To see this, choose a character χ:ℤʳ→Kˣ taking distinct
values on the finite box of vectors of sup norm at most
2 dim(M) b, where b≥1 bounds the degrees of homogeneous
algebra generators. Such a character exists by avoiding
finitely many proper closed subsets of the torus. The twist
by χ preserves M up to isomorphism, so there is an invertible
linear map on M conjugating the action of each homogeneous
element of degree v to χ(v) times its action. On generalized
eigenspaces its action gives a degree rule: each algebra
generator of degree v takes the space at eigenvalue λ into
that at χ(v)λ. Make the graph of nonzero such actions and
assign degrees along a spanning forest, increasing by v on
these edges. Each remaining edge is consistent because the
sum of degrees around its fundamental cycle has character
one and lies in the chosen box. This gives the grading.

All graded matrices are defined over a finite separable
extension of the prime field. Restricting scalars there to
the prime field and extending again to K gives a sum of
Galois conjugates, hence the same additive class. In particular
any endomorphism global dimension bound over K descends and
then extends to every field in that characteristic. Indeed
End commutes with extension of scalars. Over a perfect field
the semisimple quotient is separable, so the radical extends
to the radical and one can test global dimension on a minimal
resolution of the semisimple quotient before and after
extension. The generator property descends too, for example
by surjectivity of the map onto the regular module given by
a basis of maps from the proposed generator.

## Invariance of the construction

Use Bⱼ for the stable Auslander algebra of Tⱼ=K[x]/xʲ as
in the linked proofs. Every coordinate rescaling fixes the
cyclic lengths, and on Bⱼ acts by scaling the inclusion and
projection arrows. We use the same observations for Galois
conjugation. In particular on Bⱼ the generator induced from
the oriented line in the tensor algebra argument of the
[bound five](2027-01-01-052248-a-square-zero-variable-with-two-other-powers-one-at-most-five.md#a-tensor-algebra-observation)
is invariant up to additive closure: the oriented subalgebra
is preserved. Additive generators of categories of finite
representation type are automatically invariant.

On Tₘ⊗Tₙ the rectangle generator is invariant. All the
transpose enlargements U⊕Y(V) in the linked proofs preserve
invariance, provided V has invariant additive closure over
Bₘ⊗Bₙ. Indeed transport of modules commutes with Hom,
duality into the relevant endomorphism algebras and taking
syzygies up to projectives. The presentation defining Y(V)
is independent up to add U, and the endomorphism actions
on the two coordinates are precisely the ones just described.
The same holds for taking vector-space duals with the
commutative action and ordinary shifts in a class containing
projectives. Passing to the square-zero variable by
[the layer construction](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md)
also preserves invariance: the ideals are preserved, and
one uses all projective epimorphisms onto the chosen classes.
For m=2 the ideal construction itself uses invariant classes.

This already proves invariance of the generators for h=5.
For h=4 with m=3 we spell out why the diagram choices also
give invariant classes. For all n=3,4,5 use the nested
generators of the [quartic case](2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md#two-nested-generators)
with the [four shifts](2027-01-01-054213-four-shifts-and-an-invariant-generator.md),
for S=Bₙ. The stable Auslander algebra C of S has its full
additive generator available when n=4, and also when n=3
since then S is the radical-square-zero two-cycle and C is
semisimple. When n=5 use the generator over C induced from
the bipartite D₆ lift of the [quintic proof](2027-01-01-054330-a-square-zero-a-cubic-and-a-quintic-variable.md#the-invariant-generator).
This class is invariant under the induced actions of our
equivalences: they preserve the translation orbits and their
adjacencies up to graph automorphism, hence preserve both
parts of the bipartition since the trivalent vertex is unique.
The oriented subalgebra uses all arrows going from one part
to the other, and each such Hom space is one-dimensional.

Transport through the stable diagrams for B₃⊗S preserves
the chosen classes. In detail, an equivalence on S from
the given scalings or field automorphism induces an equivalence
on the stable category commuting with cosyzygy up to natural
isomorphism. It acts on the two kinds of arrows of the diagram
by transport of the epimorphisms and the extension classes,
respectively. Rescaling the arrows of B₃ additionally rescales
the epimorphisms. For an interval I(T) all such scalar changes
and twist identifications are absorbed by choosing the
identifications successively along the interval before summing
at repeated vertices. This identifies the transported interval
with the one formed from the transported T. The identifications
are natural in T. The projective presentation used there
is the one from the generating sources and the sink kernels,
so these identifications also transport the presentation.
Consequently its pushout Z_I(M) is carried to the analogous
pushout for the transported M, using minimal injective
copresentations, which are unique up to isomorphism. Thus
the chosen diagram class is preserved. All lifts of its
objects belong to the generator class by the retraction
argument there. The supplementary projectives, pure modules
and their indicated shifts are likewise preserved.

Finally the inclusion conditions needed in the two-functor
enlargement are achieved by taking those nested generators,
the [three-cosyzygy formula](2027-01-01-053310-three-cosyzygies-in-the-stable-auslander-tensor-product.md)
and the shifts in the linked proofs. The preceding transport
argument therefore applies to the final generator, proving
the required invariance. The grading assertion follows.

## Two transfer arguments

First twist by a bicharacter χ of ℤ³. On right modules use

    u*a = χ(deg u, deg a) ua

for homogeneous terms, and the analogous formula for algebra
multiplication. Choosing χ on pairs of basis vectors realizes
all nonzero quantum parameters. Each homogeneous endomorphism
f of G gives an endomorphism of the twisted module by

    f*(u)=χ(deg f, deg u) f(u).

The right module rule follows by bimultiplicativity. Linear
decomposition into homogeneous maps and the inverse twist show
that the twisted endomorphism algebra is the bicharacter twist
of the graded algebra End(G), since f*g* is χ(deg f,deg g)
times (fg)*.

This preserves the desired global dimension bound. We may
first extend scalars to the algebraic closure of our given
field: the original generator and bound hold there by their
prime-field construction, and projective dimension bounds
descend by faithful flatness or base change of Ext. Over an
algebraically closed field the radical of any finite
ℤ³-graded algebra is homogeneous by invariance under the
torus and linear independence of its characters. Hence it
suffices to bound the projective dimension of a graded
semisimple quotient. Graded module categories are equivalent
under the twist with inverse given by reciprocal scalars.
They have enough projectives given by sums of grading shifts
of the regular module. Any graded module of ordinary projective
dimension at most h has graded projective dimension at most h
by taking the degree-zero component of a splitting on the
last syzygy. Transporting graded resolutions and forgetting
the grading thus gives the bound after twisting.

We can include the regular module as a separate graded summand
before twisting, with no change to the untwisted bound since
it already belongs to add G. The resulting module is still
a generator. The quantum algebra is Frobenius by complementary
monomials, giving the representation dimension assertion.

Second, let H be a finite abelian grading group obtained by
sending the three degrees to the coordinate elements modulo
the chosen cycle lengths. For any graded algebra A and
gradable generator M with gl.dim End(M)≤h, here with A
self-injective and h≥2, the same bound holds for a generator
of the H-graded module category with degree-zero maps.
Indeed use the sum of all shifts of M. A homogeneous map
onto a graded object X from shifts of M can be chosen to
give an ordinary right add M approximation by taking bases
of all homogeneous maps. It is also a graded approximation,
by taking degree-zero components of lifts. Iteration h−2
times gives an ordinary kernel in add M, by the usual
second-syzygy argument since M is a cogenerator. A graded
object whose underlying module belongs to add M is a summand
of a sum of shifts: split an ordinary retraction into homogeneous
maps and take the degree-zero part of their composite. Thus
the proper resolution bound is h−2 as asserted.

This applies equally to the quantum algebra. Its H-graded
category is the product-of-cycles quiver with these scalar
commutations on squares. It is self-injective by complementary
paths, or by graded injectivity of shifts of the regular
module. For commutations one this is exactly the tensor
product of cyclic Nakayama algebras.

## Matching lower bounds

In fact in both assertions the lower bound h applies also
to the product of cycles with character-twist commutations
times arbitrary roots of unity. Here a character twist uses
the group with generators eᵢ and relations mᵢeᵢ=m₁e₁,
where (m₁,m₂,m₃)=(2,m,n), as in
[the product of chains theorem](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md#twists).
Use zero grid parameters if h=4 and one if h=5, available
by the [two small grids](2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md#two-small-grids).
The resulting Oppermann lower bound is h−2.

For details, in the
[finite grading construction](2027-01-01-042729-finite-gradings-and-tensor-products-of-cyclic-nakayama-algebras.md#the-graded-lift)
replace H by the product of H and (ℤ/N)³, with N a common
multiple of the root orders and each variable in its two
corresponding degrees. Keep also the original character
grading above. The coefficient parameters of the potential
have degree zero in that original grading, and we take
the powers prescribed by the enlarged finite group in the
change of parameter subring. The product class is nonzero
in ordinary Ext by the same restriction-of-scalars calculation.
It is therefore nonzero in the full grading. Now twist by the
product of the character scalars and a bicharacter on (ℤ/N)³
giving the root factors. This is an exact equivalence in the
full grading, compatible with all the parameter extensions.
On retaining only H the class stays nonzero: degree-zero
cochains in the other gradings are a direct summand, using
a resolution by shifts of graded free modules. Polynomial
modeling on the open gives the Oppermann inequality as in
that construction. The
[kernel bound](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md)
then gives c.gldim≥h. This argument works also for trivial
H, giving the quantum assertion.

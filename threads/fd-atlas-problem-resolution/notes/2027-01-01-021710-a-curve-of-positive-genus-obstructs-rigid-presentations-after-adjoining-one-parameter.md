# A curve of positive genus obstructs rigid presentations after adjoining one parameter

Date: 2027-01-01T02:17:10+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## Statement

Let Γ₀ be the algebra over the prime field in
[the finite-field construction](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md).
For **every** extension k of that prime field,

    mod(Γ₀ ⊗ k) admits a 2-cluster tilting subcategory
                ⇔ k is algebraic over the prime field.

On the existence side all such subcategories are infinite, by the
linked note. The obstruction also works in characteristic zero. For
example the two-fold trivial extension over ℚ of the tensor fifth
power of the canonical algebra of type (2,2,2,2) at ∞,0,1,−1 has **no**
2-cluster tilting subcategory after any transcendental extension of ℚ.
The obstruction even excludes presentations of every object by two
individually rigid terms. In this statement rigid means that the
object has zero first self-extension.

We prove a geometric assertion that applies more broadly. One
tangent direction suffices. It forces the residue field of a curve
to occur as a summand of a rigid object at the generic point of the
curve. A trace and a principal part rule out such a summand.

## The generic point of a curve

Work first over an algebraically closed field F. Let X be a smooth
projective variety or a quotient of one by a finite group of order
invertible in F, regarded as a stack. Suppose a dense open is a
scheme. Consider perfect complexes or perfect periodic complexes
of even period m greater than dim X. Here we use complexes of finite
vector bundles in the periodic derived category, as in
[the fivefold argument](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#the-triangulated-category).
The lemma below needs only that m exceed the codimension of the curve.

Let C be an integral projective curve in the coarse space, generically
in the scheme open. Denote by η its generic point, by B the regular
local ring of X at η and by l=F(C) the residue field. Use the same
letter C for the support upstairs when removing closed sets.

**Lemma.** If the normalization of C has positive genus and R is
rigid, the localization R_B cannot have l as a summand in any shift.

On a regular affine a finite projective periodic complex is
homotopically projective and lies in the thick subcategory generated
by the free module. Map sums of shifts of finite projectives onto
its cohomology, take cones and repeat, resolving the cohomology by
syzygies up to shifts. The remaining acyclic projective complex is
contractible since its cycles are syzygies of arbitrarily high order.
The equivariant calculation on invariant affines follows by averaging.
Local Hom groups are therefore computed by the periodic Hom complex.
They are finite over the coordinate ring and commute with flat base
change. On a quotient take invariants upstairs. On an affine of
the coarse space this gives finite modules over its ring since
the covering by the variety is finite.

We use Mayer–Vietoris for Hom on two opens. Compute Hom by the
total finite alternating Čech complex of the sheaf Hom complex
on a finite affine cover of the coarse space, taking invariants
on a quotient. Indeed the augmented Čech resolution of the target
gives a quasi-isomorphism by exactness and finite Čech length.
Its terms are direct images from affines with affine intersections.
Restriction and these exact direct images are adjoint also in the
derived categories. Thus ordinary Hom complexes compute derived
Hom from the given source into these terms in every degree by the
affine calculation, hence also into their finite totalization.
The two-open sequence follows by using both covers, with their
mixed intersections giving the double Čech calculation on the
intersection.

Suppose, shifting R, that l is a summand. Since End(l)=l by the
period bound and regularity, take the finite-dimensional l-space

    W = Hom_B(l,R_B) / {a : ba=0 for every b:R_B→l}.

Hom here refers to degree zero in the derived category.
Postcomposition defines an action of End(R_B) on W. The trace
on W of a projection P onto one chosen copy of l is 1. Indeed
the corresponding inclusion survives in W, and every composite
through that copy lies in its span. This works even in a
characteristic dividing the total multiplicity.

For an endomorphism on any open meeting C its trace on W is a
rational function on C, regular on the normalization above that
open. Indeed, near each point of the open, finiteness over the
affine coarse ring makes the endomorphism integral over that ring
by the determinant trick. Its eigenvalues on W are integral over
the image in l. So is their sum, which lies in l, proving regularity
at every branch.

Choose a smooth F-point p on C in the scheme open and f∈l with
a simple pole at p, for instance the reciprocal of a uniformizer.
Other poles are allowed. Spread out the factorization of fP through
l to one through the structure sheaf of C on some affine
neighborhood O of η in the scheme open. This follows by clearing
finitely many denominators in the Hom calculations, using a finite
locally free resolution of the structure sheaf near η. Shrink O
to avoid p. The missing points of C form a finite set {p}∪D,
where D omits p. Put U=X∖D and V=X∖{p}. On U∩V the morphism on
O glues with zero off C by Mayer–Vietoris, since it factors through
an object supported on C. Its trace on W is f.

Since Hom_X(R,R[1])=0 this morphism must be a difference of
endomorphisms on U and V. Thus f is a difference of rational
functions regular respectively over U and over V on the normalization.
The function regular over V now has a single simple pole at p.
That gives a morphism of degree one to the projective line, impossible
in positive genus. This proves the lemma.

## A moving point and a transverse slice

Let L be an algebraically closed extension of F and x an L-point
of the curve lying over η. Assume that near η the open is affine
space with coordinates t,z₂,…,z_h up to removing a closed set,
and l/F(t) is finite separable. Thus a=t(x) is transcendental.
Write Q for the residue sheaf at x on X_L. Move x along C by
t↦a+ε with ε²=0, using étaleness at the generic point to determine
the other coordinates. This gives a first extension

    Q → Q_ε → Q →ᵘ Q[1].

**Proposition.** Q cannot be a summand of Y in a triangle

    R₁ → R₀ → Y → R₁[1]

where each Rᵢ is a sum of scalar extensions of rigid objects over F.
We allow shifts and impose no orthogonality between different terms.

First, every map from such a constant object to Q lifts to Q_ε.
Indeed compute maps on an affine neighborhood of x by restricting
the dual vector bundle complex to the point, since the target is
supported there. Restrict the same complex to C. Near η its
differentials have constant ranks and the complex splits locally
as its cohomology and contractible terms. Both x and the
infinitesimal arc factor through that open. Consequently reduction
from the arc to the point is surjective on Hom.

For a projection Y→Q the composite Y→Q→ᵘ Q[1] therefore kills R₀.
It factors through R₁[1]. Precomposing with the inclusion of Q
shows that u itself factors through R₁[1].

At x restrict in the derived sense to the hyperplane t=a, with
local ring B′. The restriction of Q is the sum of the residue
field L and L[1], as is seen by resolving Q by the parameters
starting with t−a. The map induced by u from the L[1] source
summand to the L[1] target summand is an isomorphism. Indeed the
connecting map Tor₁(Q,B′)→Q⊗B′ is multiplication by t−a on a
lift in the extension, read in its submodule Q. It sends 1 to 1
because t−a acts by ε. Equivalently the Koszul calculation gives
that entry as the coefficient of the first parameter in the
tangent functional. This calculation also holds after folding.

Now B→B′ is flat local. It is obtained by base change from F(t)
to L followed by localization in the remaining coordinates.
Moreover l⊗_B B′=L by the separability condition and localization
at the chosen root. On the constant terms the derived restriction
to this slice is exactly that flat base change of the localization
at η, by the free complex calculation.

The factorization thus makes L a summand of R₁ on this slice.
Composition between maps from and to l commutes with that flat
base change. If every such composite through every constant
summand at η were zero, every composite after base change would
be zero. Some composite over B is therefore a nonzero scalar,
as End(l)=l. This contradicts the lemma.

## Descent of rigid complexes

Here are sufficient hypotheses ensuring the proposition applies
to all rigid terms. On X and X_L suppose there is a common tilting
bundle T with finite-dimensional endomorphism algebra Λ of finite
global dimension, split over F, and T thickly generates the
respective derived categories. In the periodic case suppose also
Extⁱ(T,T)=0 in ordinary coherent Ext for all i>0. In that case the
category is equivalent to the homotopy category of m-periodic
complexes in add T by the natural functor. Indeed on the source,
identified with periodic complexes of finite projectives over Λ,
the object Λ generates by the affine syzygy argument above. This
source is idempotent complete. Split off contractible pairs until
the differentials are radical. The ideal of null homotopies on
such a complex is nilpotent since its entries are radical, so
idempotents lift and split degree by degree. On T and its shifts
the functor gives isomorphisms on Hom by the Ext calculation, so
it is fully faithful and essentially surjective. The bounded
version is the usual tilting argument.

Write a rigid object over L in this form. Fix the terms as sums
of indecomposable projectives defined over F. In the affine scheme
of differentials on those terms, the tangent equation at d is

    dδ + δd = 0.

The infinitesimal changes of basis are the boundaries in the Hom
complex. Thus rigidity makes the tangent space equal to the image
of the differential of the orbit map. The orbit is open in its
closure and has dimension at least this tangent dimension, hence
its closure is an irreducible component. Components are defined
over F, and their F-points are dense after extension to L. Thus
d is conjugate to a differential over F. Its object over F is rigid
by flat base change. This proves the required descent.

## Application to the fivefold

Use one split factor over a field k containing the field of
definition of the marked line and the cyclic action in
[the construction](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md#the-reduction-for-both-possible-weights).
In characteristic zero use the curve y²=x³−x and the sign action.
Let L be an algebraic closure of k and F the algebraic closure of
the prime field in L. Assume k has positive transcendence degree.
The stable category is the periodic category on X=[E⁵/H⁵], with
period m=6|H|, and T the tilting bundle in that proof.

For clarity about imperfect k, the equivalence in
[the original argument](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#identifying-the-stable-category)
applies already over k. The generation and vanishing arguments
there use the split marks, invertibility of the group order and
smoothness. The one numerical input to intrinsic formality is
bimodule projective dimension ≤10 for Λ. This follows by extending
the algebra from its perfect field of definition along with a
bimodule resolution. The intrinsic formality result itself in
[Saito, v2](https://arxiv.org/abs/2011.14096v2), arxiv-source.tex
2282–2339 uses that bimodule hypothesis. One can thus apply it to
the two generators and their Laurent endomorphism algebras as
before. No compatibility of the resulting equivalences with scalar
extension is needed. Scalar extension within the periodic category
preserves rigidity by the Hom calculation.

Take a transcendental a∈k. Choose C on the coarse product by
using coordinates

    (t,u,t,t,t),        u²=t³−t in odd or zero characteristic,
                        u²+u=t³ in characteristic two.

Its normalization is a smooth plane cubic and its generic point
is unmarked. The equation is separable in u. A root at t=a gives
a closed point of the scheme open over k with finite separable
residue field. Its residue sheaf becomes a sum of geometric point
sheaves over L, one of them the Q of the proposition.

If the finite module category had a 2-cluster tilting subcategory,
a right approximation of any representative of the residue sheaf
would be surjective since projectives belong to the subcategory.
Its kernel lies there by the Ext equality. Passing to the stable
category and then to periodic complexes gives a triangle of the
displayed form with both terms rigid. Extending to L contradicts
the proposition and descent. For the restriction of scalars used
in the construction, the tensor of the finite constant field with
k is a product of fields each still of positive transcendence
degree. The same contradiction applies on each component, as
projection preserves the approximation and Ext properties. This
proves the assertion.

The proof in fact excludes presentations even if the two terms
are sums of individually rigid objects and the required object
is allowed to be just a summand of their cone. In particular,
approximations are essential to the use made here of the
cluster tilting hypothesis. The argument places no obstruction
of this form on maximal Ext-orthogonal families without
approximations.

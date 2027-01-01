# Distant maps between regular modules come from bounded sheaves

Date: 2027-01-01T08:18:22+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## The result

Let Λ be 2-representation infinite over an algebraically
closed field k. Use finite left modules and write

    Φ = ν₂⁻¹

for the inverse 2-shifted Serre functor. A regular module
is one which stays a module under all integer powers of Φ.

**Theorem.** If some pair of regular modules X,Y satisfies
Hom(X,Φ^m Y)≠0 for infinitely many positive m, then there
is a nonzero regular module with bounded dimensions under
all integer powers of Φ. This direction requires neither
coherence nor cluster tilting.

Suppose now that mod Λ has a 2-cluster tilting subcategory.
By the [coherence consequence](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
one has the HIO–Minamoto sheaf heart. Write B for its
subcategory of sheaves of bounded dimension in high twists.
Every regular X has a largest B-quotient qX and a largest
B-subobject tX. For each pair of regular modules X,Y,
composition with the quotient and inclusion gives

    Hom(qX,Φ^m tY) ≅ Hom(X,Φ^m Y)                    for m≫0.   (1)

In this setting the converse holds as well, and if B=0 then

    Extⁱ(X,Φ^mY)=0                       for i=0,1 and m≫0.     (2)

**Corollary.** Let H,K be the path algebras of any two
connected finite acyclic quivers of representation-infinite
type over any field, with at least one wild. If mod(H⊗K)
has a 2-cluster tilting subcategory, (2) holds on all
regular modules. Neither an inequality nor any other
condition on the growth rates is needed. In this case
Ext¹(X,Φ^mY)=0 also for m≪0 by Serre duality.

The key is to take the image of a morphism in a heart
intermediate between two translates of the module heart.
One obtains a quotient of X that can be twisted backwards
to a submodule of Y. Its class must become periodic as
the distance between the two hearts increases. The second
ingredient is a density statement on module varieties
which converts this numerical periodicity into actual
bounded modules. We prove both steps.

## Images across two tilts

Write 𝒜 for the module heart and 𝒟 for its bounded
derived category. For m≥0 let 𝒞=Φ^m 𝒜. With cohomological
conventions one has

    𝒜^{≤−2} ⊂ 𝒞^{≤0} ⊂ 𝒜^{≤0}.                              (3)

Indeed Φ^m is a derived tensor with a bimodule in degree
zero by 2-representation infinitude. Its right adjoint is
a derived Hom with this bimodule, of cohomological dimension
at most two since gl.dim Λ≤2.

Here is a useful elementary form of the intermediate
tilt argument. Set 𝒯=𝒜∩𝒞^{≤1}. It is extension closed
and quotient closed in 𝒜. For quotient closure use the
triangle for the quotient and that every kernel in 𝒜
lies in 𝒞^{≤2} by (3). Thus 𝒯 is the torsion class of
a torsion pair by finite length. Tilt 𝒜 at this pair,
getting the heart ℰ whose aisle is

    ℰ^{≤0} = {Z∈𝒜^{≤0} : H⁰_𝒜 Z∈𝒯}.

This is the usual Happel–Reiten–Smalø tilt, with heart
having cohomology in degrees −1 and zero, respectively
in the torsion-free class and the torsion class. The
aisle formula follows also by truncating at degree zero
in 𝒜 and taking the maximal torsion subobject in degree
zero. We have

    𝒜^{≤−1} ⊂ ℰ^{≤0} ⊂ 𝒜^{≤0},
    ℰ^{≤−1} ⊂ 𝒞^{≤0} ⊂ ℰ^{≤0}.

Indeed 𝒜^{≤−1}⊂𝒞^{≤1}, so ℰ^{≤0}⊂𝒞^{≤1}. For
Z∈𝒞^{≤0}⊂𝒜^{≤0}, the triangle for H⁰_𝒜 Z shows
H⁰_𝒜 Z∈𝒞^{≤0} since the negative truncation shifted
by [1] lies in 𝒜^{≤−2}.

Suppose now X and Φ^mY belong to 𝒜∩𝒞, as is the case
for regular X,Y. They then belong to ℰ. Take the image
Z in ℰ of a nonzero map X→Φ^mY. Since Z is a quotient
of X in ℰ, it lies in 𝒞^{≤0}. Indeed the kernel in ℰ
belongs to 𝒞^{≤1}. Since it is a subobject of Φ^mY
in ℰ it lies in 𝒜^{≥0}, by the dual argument. The
other two bounds follow from ℰ⊂𝒜^{≤0}∩𝒞^{≥0}.
Consequently Z belongs to 𝒜∩𝒞. Moreover

    X → Z       is an epimorphism in 𝒜,
    Φ^(−m)Z → Y is a monomorphism in 𝒜.                        (4)

For the first use that the kernel in ℰ lies in 𝒜^{≤0},
and for the second that the cokernel in ℰ lies in
𝒞^{≥0}. Every intermediate Φ^(−j) Z, 0≤j≤m, is a
module as well, by applying the one-sided bounds for
negative and positive powers of Φ from the two endpoints.

## Long intervals of a periodic class

Let A denote the integral action of Φ on K₀(Λ). For
fixed X,Y, put v=[Z] and w=[Φ^(−m)Z] in (4). These are
nonzero classes and range over finite sets by (4).
We have A^m w=v. For a given pair v,w, either there
is at most one such m, or v,w are both periodic under A.
Thus for all large m we only need periodic classes,
and we may use a common positive period l.

For a nonzero periodic class v of dimension d, let
Rep_v be the affine variety of unital module structures
on k^d with that class. Fixing the class is an open and
closed condition by the ranks of primitive idempotents.
Set Ψ=Φ^l. Denote by U,V the open sets of Rep_v on
which Ψ, respectively Ψ⁻¹, takes the input to a module.
The correspondence

    (M,N,f),                  M∈U,  N∈V,  f:ΨM≅N                (5)

is a frame bundle over each open. These assertions and
their proofs by projective bimodule complexes and matrix
reduction are as in the [density lemma for periodic modules](2027-01-01-080020-finitely-many-bounded-simple-sheaves-in-the-presence-of-two-cluster-tilting.md#periodic-modules-and-nearby-bounded-objects).
In particular they do not require the class to have a
periodic module representative.

Each frame bundle projection is locally a product with
GL_d. Hence (5) defines a bijection between the components
of Rep_v meeting U and those meeting V. Each component
is invariant under GL_d, and *every* triple with first
endpoint in a given component has its second endpoint
in the corresponding one. Indeed these components in
the correspondence are full inverse images for the
respective projections.

If M,ΨM,…,Ψ^a M are all modules, each component through
M can thus be followed for a steps under this partial
permutation. When a is at least the number of components,
that component must be on a cycle, by injectivity. The
same assertion holds with Ψ⁻¹. In particular, for all
sufficiently large m in (4), every component through
either endpoint Z or Φ^(−m) Z is on a cycle for its
class. The finitely many possible classes allow one
bound on m.


## Bounded modules on a cycle

**Lemma.** In every component W on a cycle as above,
modules which stay modules of bounded dimensions under
all integer powers of Φ are Zariski dense.

Let Ξ be the power of Ψ around the cycle. As in (5)
we have an irreducible correspondence on W with both
projections dominant, given by Ξ and frames. One can
restrict to the open sets where every intermediate step
is a module, since each step is dominant. Over the algebraic
closure of a finite field the
[Frobenius intersection theorem of Varshavsky, arXiv:1405.6381v3](https://arxiv.org/abs/1405.6381v3)
(arxiv-source.tex lines 254–270) now gives periodic modules
in each nonempty open, just as for the density lemma cited
above.

We give the argument over other algebraically closed
fields too. Here the cycle need not be known to contain
a periodic module. Choose any prescribed nonempty open
in W. Shrink it to an affine smooth open O over which
both frame bundles for the two directions are trivial.
Require both endpoints to be in O. This gives a nonempty
open part D of the correspondence which in either
frame description is an open subset of O×GL_d. In
particular both projections are still dominant.

We use good reduction of these finite data. We include
some details on the choice of model. Shrinking O again
if needed, take it to be an open in an absolutely
irreducible smooth affine hypersurface, or in affine
space. This is possible by taking a separating
transcendence basis over the perfect field k and a
primitive element, and passing to isomorphic affine
opens of the birational varieties. In the zero-dimensional
case take a point. Work over a finitely generated subfield
of k and spread out over a finitely generated domain R
over the prime field in positive characteristic or over
ℤ in characteristic zero. In positive characteristic we
may include a transcendental element. After localizations
we have the following properties.

* O has nonempty smooth geometrically integral fibers.
  In the hypersurface description absolute irreducibility
  persists after localization since reducibility of a
  homogeneous form of fixed degree is closed, by the
  projective multiplication maps of pairs of forms.
  Homogenize with the same degree, keep the chosen affine
  open nonempty and use a nonvanishing Jacobian minor.
* The two descriptions of D remain isomorphic nonempty
  open subsets of the respective copies of O×GL_d.
  Indeed all formulas and identities for the two open
  descriptions, the isomorphisms and their inverses
  involve finitely much data. Nonemptiness on fibers
  can for example be imposed by including the coordinates
  of a chosen point of D in R.
* The algebra and bounded complexes computing Ξ and Ξ⁻¹
  have models, finite free over R for the algebra and
  termwise projective as right modules for the complexes.
  On D the first module is taken to the second by Ξ
  and the second to the first by Ξ⁻¹, with cohomology
  only in degree zero. These descriptions persist on
  fibers. Use idempotents for the projective terms,
  and the matrix reductions giving the two frames,
  with the chosen minors invertible.

Choose a closed point of this model of the base, with
finite residue field. The reduced D thus gives an
irreducible correspondence on the reduced O with both
projections dominant. Varshavsky's theorem gives a
point with endpoints related by a power of Frobenius,
over a finite extension of the residue field. All
Frobenius conjugates are again in the correspondence.
Thus the first module over this extension stays a
module of dimension d upon applying either reduced
complex repeatedly. This only uses the two directions
on D, and does not require any assertion about the
global dimension of a specialized algebra.

We lift this point of O to the generic fiber. One may take R smooth over its
prime field or over a localization of ℤ, by shrinking
before choosing the closed point. Indeed the function
field is separably generated over the prime field or
over ℚ. Use the strict henselization of the local ring
of R at the chosen point. This is a domain by regularity
and has fraction field algebraic over Frac R, so this
fraction field can be embedded in k over Frac R. The
residue field is an algebraic closure of the finite
residue field. Smoothness of O gives a lift over this
strict henselization, by étale local coordinates and
Hensel lifting.

Starting with the lifted module, either of the two
complexes again gives a module free of rank d over
the local ring, with the prescribed next reduction.
Indeed matrix reduction by unit minors for a bounded
complex of free modules whose reduction has cohomology
only in degree zero splits off contractible summands
until just the degree-zero term remains. The cohomology
commutes with reduction. Apply this inductively for
each positive or negative power. Thus every integer
power of Ξ on the generic fiber gives a module of
dimension d. The intermediate powers of Φ also give
modules by the one-sided bounds, and have bounded
dimensions by periodicity of the class. The lift was
in the prescribed open. This proves the lemma.

## Consequences of the image calculation

For regular X,Y with nonzero maps X→Φ^mY at arbitrarily
large m, (4) and the lemma give nonzero bounded regular
modules, proving the first assertion of the theorem.

Now assume cluster tilting. By the
[bounded part theorem](2027-01-01-063235-the-bounded-part-of-a-hypothetical-two-cluster-tilting-subcategory.md)
and [finiteness of bounded simples](2027-01-01-080020-finitely-many-bounded-simple-sheaves-in-the-presence-of-two-cluster-tilting.md),
B is a length category with finitely many simple objects,
all periodic. It consists of regular modules, with exact
inclusion into mod Λ. In particular the converse follows
by taking a periodic simple if B≠0.

More precisely, on a component W as in the lemma the
dense set of bounded modules consists of objects of B.
Every such object admits both a nonzero map to a simple
of B and a nonzero map from a simple of B. These two
properties are closed on W, using upper semicontinuity
of Hom and finiteness of the simple objects. Hence *every*
module on W has both properties. Applying this to the
two endpoints of (4) proves

    Hom(X,Φ^mY)=0 for m≫0

whenever Hom(X,B)=0 or Hom(B,Y)=0. Indeed (4) would
otherwise give a nonzero map from X to a bounded simple
and one from a bounded simple into Y.

For clarity, the largest B-subobject tY exists for any
regular Y by the bounded part theorem. The inclusion
stays monic on sections at each cut, hence its cokernel
Y′ is again regular, and Hom(B,Y′)=0. On the opposite
algebra apply this to the ordinary dual of X, giving
by duality a quotient X→qX. Duality exchanges the
bounded categories since it exchanges twists with
inverse twists on regular modules, and the bounded
objects have bounded dimensions in both directions
by the bounded part theorem. Thus the quotient stays
epic at each cut and is the largest B-quotient by the
universal property on the opposite side. Its kernel
X′ is regular with Hom(X′,B)=0. Every map in question
therefore factors uniquely through the quotient of
X and the inclusion into Φ^mY, for m large by the
preceding vanishings for X′,Y and for X,Y′. This proves
(1). If B=0, degree zero vanishing implies (2) by the
[resolution argument](2027-01-01-070200-different-rates-of-growth-and-asymptotic-ext-vanishing-in-a-hereditary-product.md#from-maps-to-higher-extensions).

Finally for the corollary over an arbitrary field pass
to the algebraic closure by the [argument for hereditary products](2027-01-01-080020-finitely-many-bounded-simple-sheaves-in-the-presence-of-two-cluster-tilting.md#application-to-products).
There B=0 by the same result, so (2) holds. It descends
since the twists and Ext groups commute with field
extension in this setting. The assertion about negative
m follows by Serre duality. This proves the corollary.

# Rigid generation and the number of independent parameters

Date: 2027-01-01T02:32:36+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## Results

Let A be a finite-dimensional F-algebra. Write Odim for the
polynomial-lattice Oppermann dimension defined by the finite-length
test in [auslander-questions:98](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md).
Let d≤Odim(A) and let K/F have transcendence degree at least d.
Write A_K for A⊗_F K. Use finite right modules. In the bounded
derived category call X rigid if Hom(X,X[1])=0.

**Theorem.** There is a finite A_K-module outside the class
obtained in d successive terms from arbitrary rigid objects of
Dᵇ(mod A_K). One term means finite sums, direct summands and shifts
of rigid objects. At each further step take triangles extending by
one more term, allowing summands again. Thus the minimum number of
extensions necessary, even with all rigid objects available,
is at least d. In particular if d≥2, no n-cluster tilting subcategory
exists in mod A_K for any 2≤n≤d.

Over a field of infinite transcendence degree over its prime field,
every A with an n-cluster tilting subcategory therefore satisfies
Odim(A)≤n−1. For each finite object G in the subcategory one
also has Odim(End_A G)≤n+1. For a self-injective algebra the
bound for rigid generation holds already in its stable category.

There is a complementary assertion over small fields. If
Odim(A)≥n≥2, then over every infinite F a **fixed dimension**
of input modules requires unbounded indecomposable sizes among
the terms of any resolutions of length ≤n−1 by individually rigid
summands. This applies to the right and left cluster tilting
resolutions when those exist. Over a finite field there is an
exponential lower bound on the total dimension of distinct terms
needed for inputs up to a given size. We give precise formulations
below.

## A family and its extension classes

We can start with a polynomial Oppermann lattice L in e≥d
variables. Take a fixed rectangular exponent b supplied by
[the uniform test](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md#uniform-rectangular-thickenings).
For any field extension and any tuple a, set

    H(a) = F′[x₁,…,x_e]/((xᵢ−aᵢ)^b : 1≤i≤e),
    M(a) = L ⊗ H(a),

using the parameter polynomial ring for the tensor product and F′
for the field of the tuple. Doubling the exponent on coordinate i
gives an extension of M(a) by itself with class uᵢ. The product of
the e classes in any order is nonzero. Indeed before applying the
family they give a generator of top self-Ext over H(a) as coefficient
ring, and the test is nonzero on that generator. In particular the
product of the first d is nonzero. Use aᵢ=0 for i>d.

Here is a lifting observation. Extend the ground field to an
algebraically closed field of constants E. Take a₁,…,a_d algebraically
independent over E in a further extension. For any bounded complex
X over A_E every map from any shift of X into M(a), after extending
to this further field, lifts through each of the first d doublings.
Indeed regard the first d variables as indeterminates and specialize
only the remaining ones, retaining their fixed thickening. This is
a free polynomial family in d variables. To compute maps from X
into it in a given degree take a bounded-above finite-termwise
projective resolution of X. In the relevant three degrees one has
a complex of finite free polynomial modules. Near the generic point
these differentials split onto their images with free cokernels,
by matrix reduction. All substitutions into the two truncated rings
for the first d parameters factor through this open, since the
residue tuple is generic. Cohomology therefore commutes with both
substitutions and the reduction induces a surjection.

Dually all maps out to shifts of X extend across the inclusions
in the doubled modules. One can dualize the entire calculation,
using the dual family and the self-duality of each truncated
ring by taking the top coefficient. This identifies the dual of
each inclusion with reduction. In both directions the open may
depend on the degree and on X. The generic tuple works for all
of them.

## Descent and the extension bound

Take E to be the algebraic closure of F inside an algebraic closure
Ω of K. A rigid object over A_K becomes the extension of an object
over A_E upon passage to Ω. We include details for complexes to
allow infinite projective dimension. Take a bounded-above projective
resolution P over A_Ω with finite terms. Choose l below the
cohomology so that both degrees l and l+1 have zero cohomology.
The brutal truncation in degrees ≥l is rigid. Indeed a degree-one
cocycle on that bounded complex extends successively down P.
At the first step the value to be lifted is the composite of the
given degree-l component with the differential from degree l−1,
up to sign. Its image lies in the cycles in degree l+1, hence in
the image of the degree-l differential. Use projectivity and
continue. The extended cocycle is a boundary by rigidity and a
homotopy in degree zero restricts to the brutal truncation.

Since E is algebraically closed, each term of this bounded complex
is defined over E. Fix these terms and consider the scheme of
differentials. The tangent equation dδ+δd=0 and the boundaries
coming from changes of bases imply that the orbit of the rigid
differential is open on an irreducible component. Indeed its
dimension is at least the rank of the orbit differential, which
already equals the full tangent dimension. The components are
defined over E and E-points are dense after extension, so the
orbit meets an E-point. Ordinary cohomological truncation above l
now recovers the original bounded derived object with an E-model.
This extends the [rigid module argument](../../auslander-questions/notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md).

Choose the independent tuple in K. After extension to Ω the maps
uᵢ, 1≤i≤d, and their shifts kill maps from every extension of a
constant complex by the lifting observation. In particular they
kill maps from all shifts of all rigid objects over K. This holds
already over K by faithful flatness of the Hom calculation.

For clarity, if maps v₁,…,v_j successively composable each kill
all maps from the one-term class, their product kills every map
from the j-term class. Indeed on an extension U→Y→V→U[1] with U
one-term and V built in j−1 terms, v₁ composed with a map from Y
factors through V. Use induction and pass to retracts. Applying this
with the uᵢ shifted consecutively and the identity of M(a) proves
the theorem.

When A is self-injective the same argument works in stable modules.
Every positive Ext class is its stable morphism into the corresponding
shift. Shifts of stably rigid modules are again represented by rigid
modules. Thus the Hom vanishing for such modules suffices, and
the nonzero product stays nonzero.

An n-cluster tilting subcategory supplies for any input M an
exact sequence

    0 → C_{n−1} → ⋯ → C₀ → M → 0.

Take successive right approximations, which are onto since the
subcategory contains the projectives. Dimension shifting using
the approximation surjections on Hom shows the last kernel belongs
to the right perpendicular in degrees 1,…,n−1, hence to the
subcategory. All terms are rigid. The sequence uses n terms in the
derived category, proving nonexistence for n≤d. This is the step
that requires approximations. The argument says nothing against
the two perpendicular equalities alone.

Over a field of infinite transcendence degree take F to contain
the finitely many coefficients for the algebra and the polynomial
lattice. The lattice still detects over F by
[the diagonal criterion](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md).
There are still d independent parameters. This proves Odim≤n−1.

For the endomorphism assertion include A as a summand of G, since
Odim is monotone under corners by
[auslander-questions:63](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md#rational-families-and-corners).
Put B=End_A G and H=Hom_A(G,−). The functor H is fully faithful
since G contains A. Indeed a B-map is determined by its component
on A using maps A→G, and that component is A-linear. Moreover
Ext¹_B(HX,HY) embeds in Ext¹_A(X,Y). Use an epimorphic right add G
approximation of X with kernel Z. Its image under H is a projective
presentation step with kernel HZ, so the first Ext over B is the
cokernel on Hom into Y, which injects in the indicated first Ext
over A. Thus H preserves rigidity. A second syzygy of any finite
B-module is HX for a kernel X of a map in add G. Applying H to
the n-term resolution above for X preserves exactness by the
approximation property. Adding the first two B-projectives gives
an (n+2)-term rigid resolution of every finite B-module. The same
argument over a field of infinite transcendence degree now gives
Odim(B)≤n+1.

## Sizes of approximation terms

Now assume Odim(A)≥n and work over F itself. Use the first n
coordinates in the tester and set the rest to zero. Its dimension
over the field of a tuple is a constant D.

For a fixed module U there is a nonzero polynomial f_U in those n
coordinates of degree ≤c dim U, with c depending only on the
family, such that if f_U(a)≠0 then uᵢ kills every map U→M(a) for
i≤n, after the corresponding field extension. Indeed Hom is the
kernel of the linear equations for commuting with the algebra
action on the original family before taking the first n
thickenings. Their coefficients have bounded degree. Take one
nonzero minor of the generic rank, or 1 for rank zero. Its size
is at most a constant times dim U. Inverting it allows the same
lifting as above. The dual assertion uses the dual family.

Here only degree-zero maps are needed for an ordinary module
resolution. If every term of a proposed n-term resolution has
this vanishing, u₁ factors through the first boundary
M→Z₁[1] by a shifted ordinary map Z₁→M, for Z₁ the first
kernel. Composing with u₂ and using the next surjection gives
a factor through the next boundary for the same reason. At the
last term the composite is zero. This is impossible. The same
argument works for a resolution of a module having M as summand,
starting with projection to M and ending by precomposing with
its inclusion. Shorter resolutions can be padded with zeros.
Coresolutions are covered by duality.

If F is infinite, fix any bound B. Over its algebraic closure
there are only finitely many isomorphism classes of rigid modules
of dimension at most B. Each has an open orbit on a component of
one of finitely many module varieties. Take a tuple in Fⁿ avoiding
all the corresponding zero sets. The argument after extension to
the algebraic closure shows that M(a) of dimension D has **no**
n-term resolution by sums of rigid modules of dimension ≤B.
This is a dense open condition on the chosen tuples for every B.
Likewise for coresolutions, and both exclusions may be imposed
at once.

If F has q elements let l≥1. For each a∈(𝔽_{q^l})ⁿ consider M(a)
by restriction to F, of dimension Dl. Suppose n-term resolutions
are chosen for all these inputs, and let T_l be the finite set of
distinct isomorphism classes of indecomposable summands occurring
in any term of the chosen resolutions. After extension to 𝔽_{q^l}
the original M(a) is a summand by separability. Thus ∏_{U∈T_l} f_U
vanishes on the entire grid. It is a nonzero polynomial so has
total degree at least q^l, by one-variable interpolation successively.
Consequently

    ∑_{U∈T_l} dim_F U ≥ q^l/c.

Here the terms need not even be rigid. The same estimate holds
separately for coresolutions. In particular if b_l is the largest
indecomposable dimension used, then b_l is at least a constant
times √l for large l. Indeed modules in dimension j over F can
be specified with at most (dim A)j² field entries. The grid bound
is on the union of the lists of terms. It does not assert an
exponential size for any single summand.

## Application to the infinite examples

The algebras in [Claim 107](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md)
and its [finite-field](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md)
and [rational](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md)
versions have Odim at least five. Over the splitting field use the
idempotent corner at one of the diagonal blocks. It is the tensor
product of five canonical algebras. Each has a one-parameter
family with vector space of dimension one at every vertex. Put
identity on each arm up to the last map and on that map evaluate
the linear form for its mark on (1,t). The whole paths meet all
linear relations and two linear combinations give 1 and t.
The first thickening is nonsplit, since those paths give a
Kronecker module with a nontrivial Jordan block. Tensor the five
families and use the Künneth product of their nonzero extension
classes. This proves the bound over the splitting field and hence
over the original field by separable invariance and corner
monotonicity. In case of a product use any one component. For
[the ordinary symmetric version](2027-01-01-023742-symmetric-algebras-with-infinite-two-cluster-tilting-over-precisely-the-algebraic-extensions.md)
use the algebra retraction onto Λ instead of the corner. Inflate
the lattice along the quotient. The algebra section gives exact
restriction recovering the original full product.

Thus the size assertions apply to **every** 2-cluster tilting
subcategory of these algebras over the indicated small fields.
For absence over transcendental extensions the [positive-genus
argument](2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md)
already needs only one independent parameter for these particular
examples. The present theorem applies to arbitrary algebras and
extends the [tensor product obstruction](2026-11-26-090208-deformation-classes-obstruct-cluster-tilting-in-tensor-products.md).

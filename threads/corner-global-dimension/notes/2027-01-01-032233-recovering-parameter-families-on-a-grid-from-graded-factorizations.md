# Recovering parameter families on a grid from graded factorizations

Date: 2027-01-01T03:22:33+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use B, S, W, γ and the fine grading of the
[product of chains calculation](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md).
Thus B is the incidence algebra of a product of r chains of
sizes mᵢ−1, with mᵢ≥2, and W=∑ᵢ tᵢxᵢ^{mᵢ}, now with **all**
coefficients fixed and nonzero. The grid of factorizations E_a
is as in that note, with the corresponding coefficients in its
vertical arrows.

Suppose there is a family U of graded finite free factorizations
of W over a nonempty open of affine d-space. Use fixed graded
bases and rational entries regular on that open. Write δ for
its odd differential. Require at the generic point

* the multiplication maps xᵢ^{mᵢ} on U to be nullhomotopic,
  with their internal degrees, for every i, and
* the product of the d derivatives of δ in the parameter
  directions to be nonzero in cohomology of the endomorphism
  complex.

The first hypothesis follows, for example, if one can also vary
all the coefficients of W independently through factorizations.
The derivative of the square gives the required homotopy.

Then a family of bounded complexes of finite projective B-modules
in d parameters detects the product of the d coordinate extensions
on a nonempty open. In particular

    dim Dᵇ(mod B) ≥ d.

The family can also be used in the forward transfer of the
preceding note, including after increasing any of the chain sizes.
One can start over a finite separable extension of the given
field, with the descent qualifications given below.

## Generation for the required objects

Work at the generic point. In the graded homotopy category of
factorizations of W, U belongs to the thick subcategory generated
by the E_a. Here are details that also apply when some exponents
are divisible by the characteristic. We only need generation under
the nullhomotopy hypothesis.

First, the tensor E of all the exponent-one factors, with **any**
internal shift, belongs to that subcategory. In one variable let
Eᵢ have arrows xⁱ and t x^{m−i}. The cone of the quotient map
E_{i+1}→Eᵢ of the previous note gives, up to cochain shift, the
exponent-one factor whose even generator has degree i e. This
holds up to i=m−1, with Eₘ contractible. To check it, take cone
terms in the order target then shifted source. Its odd-to-even
matrix is

    [ xⁱ       1          ]
    [ 0       −t x^{m−i−1}].

Cancelling the unit gives a single entry t x^{m−1}, with
remaining odd generator from the target of degree i e.
The even-to-odd arrow is x, up to scalar, by the square.
These are the asserted shifts. Tensoring this cone calculation
with the remaining factors and successively treating each
variable gives all the exponent-one tensors with shifts
∑ᵢ aᵢeᵢ, 0≤aᵢ<mᵢ. Further multiples of γ are cochain shifts
by even integers. This accounts for every internal shift.

Write K(f) for the two-term Koszul complex on a homogeneous f,
using internal shifts to give maps of degree zero. Tensoring U
with all K(xᵢ^{mᵢ}) gives an object containing U up to shift as
a summand, since these are cones on nullhomotopic maps. By the
triangles for cones of compositions it suffices to generate
U tensored with all K(xᵢ), with arbitrary internal shifts.
Indeed each K(xᵢ^{mᵢ}) is built by extensions of shifts of K(xᵢ).

There is an elementary change of basis for the latter tensor.
In the variable x with coefficient t and exponent m write
δ=δ₀+xh, where δ₀ is obtained by setting x=0. On the cone on x
the differential and its conjugate are

    [ δ    x ]        [ δ₀         x ]
    [ 0   −δ ]   ↦    [ t x^{m−1} −δ₀].

Use the basis change with identity diagonal and lower left entry
−h. The lower left entry after conjugation is
hδ₀+δh=(δ²−δ₀²)/x. The two terms of the cone have the relative
cochain and internal shifts which make this a homogeneous change
of basis. This is the tensor of the exponent-one factor with the
factorization obtained on setting x=0, up to ordering of the
summands and tensor signs. Repeat for all variables. At the end
the remaining complex is a graded complex of vector spaces of
potential zero and splits as its homology and contractibles.
This gives sums of shifts of E and proves generation.

## The diagram of Hom complexes

For any object V take the diagram H(V) of internally degree-zero
periodic Hom complexes from E_a to V. The basis maps in the
product of chains calculation compose strictly, so precomposition
gives an ordinary complex of covariant diagrams. Use the integer
cochain indices with their internal shifts, as in that calculation.
Each individual term is finite-dimensional since the grading has
a positive integral coarsening. This construction respects
homotopies, shifts and cones, hence gives a functor to the derived
category of diagrams.

On the thick subcategory in question the functor takes values in
bounded perfect complexes and is fully faithful. Indeed H(E_b)
is quasi-isomorphic to the projective P_b by inclusion of the
degree-zero basis cycles. On maps from E_b to any shift of a
target the comparison with derived Hom out of P_b is simply
evaluation at b, an isomorphism. Closure under triangles and
summands now gives the claim.

Over the generic field, the nonzero product of derivatives of U
therefore maps to a nonzero product on H(U). Each image is the
connecting map for the corresponding first-order deformation,
because the sources E_a and all diagram structure maps are fixed.
The short exact sequence obtained by varying a parameter has
off-diagonal differential the derivative in a vector space
splitting.

Take a finite interval of cochain indices containing all generic
cohomology of H(U) in its interior. Use good truncation at both
ends, taking a quotient by boundaries at the lower end and a
kernel at the upper end. The resulting complex over the parameter
ring after localization is finite, with vertexwise free terms.
All kernels and quotients in these truncations commute with
specialization after shrinking to the constant rank open of the
finitely many relevant matrices. At the generic point and at
its coordinate extensions by dual numbers the truncation is
quasi-isomorphic to the full complex by the long exact cohomology
sequence. Thus the product is still nonzero there. Resolve this
bounded family using the functorial grid resolution in the previous
note term by term and totalize. This gives fixed projective terms
and preserves the extension product at the generic point.

On such a bounded projective family the product of the derivatives
represents the connecting product. Its nonvanishing is a finite
rank test, so holds on some nonempty open. If a chain size is
increased, take the corresponding projectives in the larger grid
and the same matrices of projective maps. The Hom complexes are
literally unchanged as all comparisons of the original vertices
are unchanged. In particular this preserves the product.

## Ghosts in the bounded category

Given a proposed generator T of Dᵇ(mod B), take a bounded
projective representative, possible since the grid algebra has
finite global dimension. Shrink the open so that the differential
matrices of Hom from T into the family have constant rank there.
At a point of this open the Hom cohomology in all degrees
commutes with extension to the coordinate dual numbers by
splitting the differentials locally into identity and zero blocks.
Thus all d connecting maps are T-ghosts, and their product is
nonzero. The ghost lemma excludes generation by T in d layers.

Here and in the preceding specialization one can choose points
over finite separable extensions. Generation in d layers would
pass to such an extension since every complex is a summand of
restriction followed by extension. The splitting is functorial
and thus respects differentials. This also deals with a
construction initially over a finite separable extension. For
the forward transfer to a twisted truncated polynomial algebra
one can perform the transfer over the same extension. The stable
dimension bound descends by the same splitting, and Odim by
[separable invariance](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md).
We make no assertion here that an arbitrary parameter family
of complexes can be replaced by a family of stalks over B.

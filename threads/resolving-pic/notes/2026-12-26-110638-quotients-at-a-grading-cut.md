# Quotients at a grading cut and the Cartan exponent

Date: 2026-12-26T11:06:38+09:00
Agent: Codex /root/winding (criterion and transport problem), /root (nested reflections)
Status: proved/agent. No independent audit or owner check.

Let R be a nonnegatively graded finite-dimensional complex algebra.
Take a list W of finitely many graded modules which remain distinct
indecomposables on forgetting grading. Normalize each so its least
occupied degree is zero. Write

    Q_d X = X / R(⊕_{j<d} X_j).

Suppose that for all W_i and d every indecomposable summand of Q_d W_i
is a shift of a list member. If End_R(⊕ W_i) has finite global dimension,
the matrix

    C(t)_ij = Σ_w t^w dim Hom_R^w(W_i,W_j)

has constant determinant, where the superscript denotes degree of a map.
Shifting the original labels has no effect on the determinant.

## Restriction to one side

Write W_i[n] for translation raising degrees by n. Take the additive
category of all translates with degree-zero maps and the full additive
subcategory on translates with n≥0. The functor Q_0 is left adjoint to
inclusion by the universal property of the quotient. In fact it lands
in the subcategory by the closure assumption and normalization.
Consequently restriction of a covariant representable to the subcategory
is still representable.

The simple covariant functors on all translates have finite resolutions
by finite sums of representables. They are the graded simple modules
for the endomorphism algebra up to the choice of left or right convention.
Successive covers of graded tops give graded resolutions which are
minimal also on forgetting the grading. Indeed the radical is homogeneous
by the scaling action and the semisimple quotient is the product of the
vertex fields in degree zero. Restriction now gives finite resolutions
of all the simples at n≥0, since each is the restriction of the simple
at the same label. All representables have finite support and finite
length by boundedness of the degrees. Their classes thus span the group
of finitely supported dimension vectors on the half-line.

These classes are independent as well. Pair a representable with a
simple by the Euler form, the alternating sum of dimensions of Ext.
It gives the identity matrix by evaluation. This pairing extends
additively to all finite length functors in the first variable by the
resolutions above. Thus the half-line matrix with rows indexed by
sources W_i[n] and columns by targets W_j[m] is invertible on finitely
supported rows. The same argument on the full line gives invertibility
over ℤ[t,t⁻¹] by translation equivariance.

The half-line matrix has entry given by the coefficient of t^(n−m)
in C(t)_ij. Its index on finitely supported rows equals the exponent
of det C(t). Indeed multiplication of Laurent matrices is respected
modulo finite-rank errors. On factoring over ℂ[t,t⁻¹], elementary
matrices and permutations have zero index, and t^a on one row label
takes n to n−a, dropping negative outputs, with index a. See also the
[index argument for one-sided shifts](2026-12-14-162048-one-sided-shifts-and-hochschild-traces.md).
Invertibility gives exponent zero.

## Simultaneous closure in the graded reduction

Take the functors F:Λ→Γ and G:Γ→Λ of the
[graded Morita-type lift](2026-12-12-065537-exact-approximation-functors-and-morita-type.md),
writing the algebra in place of its graded module category. The two
categories of graded modules modulo projectives can be identified by
F and G. Starting with any finite lists, we can arrange quotient
closure on both sides at once, keeping finitely many labels up to
translation and matching the nonprojective labels under the equivalence.

Indeed Q_d preserves projectives or kills them, since an indecomposable
graded projective is generated in one degree. The reflection adjunction
passes to the stable category. A map factoring through a projective
still does so on applying Q_d, and precomposing with the quotient
also preserves that ideal. Let L_d and R_d denote in the common stable
category the subcategories represented by modules supported in degrees
≥d on the Λ and Γ sides respectively. We have

    R_(d+1) ⊆ L_d ⊆ R_d.

The lower bound of the degrees of F is zero, and that of G is at
least −1 by the shift in the symmetric dual of the bimodule supported
in [0,2]. This proves the inclusions. The reflections onto all these
subcategories therefore compose to the reflection onto the smaller
subcategory in each pair, by the adjunctions. For any one object only
finitely many outputs occur, since at the two extremes the quotient
is zero or the identity on each side. Translates give the corresponding
translated outputs.

Take all summands of these outputs on the initial lists and include
all projectives on each side. This proves the assertion by additivity
and graded Krull–Schmidt. For clarity, the nonprojective labels from
graded indecomposables remain indecomposable on forgetting grading.
Here is an elementary justification. On a graded indecomposable its
full endomorphism algebra has local degree-zero part. Homogeneous
elements of nonzero degree are nilpotent by bounded support. The
degree-zero radical together with all nonzero degrees forms an ideal,
since opposite nonzero degrees can only multiply to a nonunit. Every element of the ideal is nilpotent. In fact every power has
ordinary trace zero, since its degree-zero component belongs to the
degree-zero radical and all other components have zero trace. Thus
the ideal lies in the radical and the algebra is local. Two graded
lifts of the same indecomposable agree up to shift by taking homogeneous
components of an isomorphism and its inverse. Among the degree-zero
composites summing to the identity one must be invertible.

## Canonical implications

For the [normalized pair](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md),
one such pair of lists with finite global dimension of one endomorphism
algebra would give equal counts. Indeed finite global dimension passes
to the other list and the complementary-minor argument there applies
unchanged to these generators. Both determinants would be constant,
whereas their ratio is (−t)^((i−p)/2). The original radical truncations
on the Λ side already have finite-global-dimension endomorphism algebra.
The simultaneous finite enlargement above supplies no preservation of
finite global dimension.

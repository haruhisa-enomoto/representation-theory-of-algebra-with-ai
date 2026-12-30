# Strict signs for conjugation in the locally finite target

Date: 2026-12-29T15:23:07+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over ℂ, with basic algebra B, strict separator θ, simple locally
finite target F and an [elementary exhaustion](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
B=S₀⊂S₁⊂… of F. All tensor powers in this note are over ℂ.

For a finite-dimensional rational B^×-representation V, its
determinant is a character with exponent vector a on the torus
of vertex scalars. Write deg V=θ·a and μ(V)=deg V/dim V for V
nonzero. These agree with the usual θ-value and slope on ordinary
B-modules. Apply the usual Harder–Narasimhan filtration, using
B^×-invariant subspaces. It exists by finite length, equivalently
by taking the largest subspace of maximal slope and iterating.
Use μ_min and μ_max for the least and greatest slopes in this
filtration. Thus μ_min>0 tests positivity on all nonzero quotients,
and μ_max<0 tests negativity on all nonzero subobjects.

## Conclusions

1. Under simultaneous conjugation, every nonzero finite-dimensional
   B^×-subrepresentation of F^{⊗m}, m≥1, has strictly negative
   degree unless it is the scalar line. The same strict negativity
   holds on the quotient by that line without exception.
2. S_j/S_i for j>i has strictly positive minimum slope under
   conjugation. For any rational S_j^×-representation its HN
   filtration computed under B^× has S_j^×-invariant terms.
   The same holds for every subobject of a semistable such
   representation having the same slope as the ambient object.
   Consequently the two semistability and stability tests agree
   and restriction is fully faithful on semistables of each
   common slope. Use degrees induced by B^× on both sides.
3. The transfer in 2 also holds at any weight g for which every
   supplier pair T,U in the first j steps satisfies

       μ_min,g(T)>μ_max,g(U).

   The separating slope here can differ from step to step.

## The negative side

Every sufficiently long label X is θ-stable at its own slope.
Indeed for a negative label every proper nonzero submodule has
strictly smaller θ-value by the positive quotient condition and
also has smaller dimension. The positive case is dual. In
particular the shifted weight θ−μ(X)1 gives stability at weight
zero, with 1 the ordinary dimension functional. The shifts tend
to zero on growing labels.

For any integral weight g making X stable of weight zero with
direction sufficiently close to θ, we can apply the conclusion
of the [semibrick theorem](2026-12-29-152307-invariant-subspaces-in-all-tensor-constructions-on-a-semibrick.md) for X alone, without assuming
global E-finiteness of B. In fact a sufficiently large positive
multiple of g satisfies all hypotheses of the
[classical interval proof](2026-12-29-145239-realizing-the-rational-slopes-of-a-classical-interval-on-one-elliptic-curve.md) at 0 with r=1.
That proof gives exactly the variation of line factors used in
the semibrick theorem. Scaling g back leaves the inequalities
and the equality cases unchanged.

Fix a finite-dimensional invariant subspace W⊂F^{⊗m}. It is
contained in S^{⊗m} for some stage S. For all sufficiently long
X embed S into End(X) by the faithful S-action. These maps
intertwine conjugation by B^×. Apply the preceding assertion
to W in End(X)^{⊗m}. Its degree for the shifted real weight
θ−μ(X)1 is nonpositive. If zero, W is GL(X)-invariant. Indeed
the stability locus of X is relatively open in the rational
hyperplane annihilating [X], with only finitely many submodule
vectors defining it. Approximate by rational points there,
imposing also the rational equality for the determinant of W
in the equality case. The shift does not change the degree
of W since scalar units act trivially on it.

Choose |X| still larger, where |X| is ordinary dimension. For
a GL(X)-invariant W the coefficient subspace in any one tensor
position, obtained by arbitrary linear contractions in the
others, is a GL(X)-invariant subspace of End(X) contained in
the image of S. But End(X) under conjugation is the sum of
the scalar line and the irreducible traceless representation
of dimension |X|²−1>dim S. Hence every such coefficient is
scalar and W lies in the scalar line. Inverse image along the
quotient by that line proves the last assertion of 1.

## Tensor products of rational B^×-representations

Tensor products add minimum slopes, for θ or any real weight g.
Here is a direct verification. Decompose under the torus into
weight spaces of characters λ, identified with integer vectors.
Use a basis of rad B homogeneous for conjugation by the torus.
The infinitesimal actions A_l of the basis elements have fixed
torus degrees. A subrepresentation is exactly a graded subspace
invariant under all these matrices, since the radical group is
generated by exponentials. On a stable representation of slope c
choose a Hermitian structure orthogonal on the grading such that

    Σ_l (A_l^* A_l−A_l A_l^*) = diag_λ(g·λ−c).                     (1)

For completeness set D equal to this diagonal matrix and start
with an arbitrary such orthogonal grading. Minimize over invertible
block-diagonal Z the expression

    (1/2) Σ_l ‖Z A_l Z⁻¹‖² + Σ_λ (g·λ−c) log |det Z_λ|,

using Hilbert–Schmidt norms. Normalize |det Z|=1 and discard the
left unitary factor. On any unbounded sequence of log singular
values divide them by their Euclidean norm, pass to limiting
values u_i and limiting right unitary bases, all respecting the
grading. If any limiting A_l entry from j to i is nonzero with
u_i>u_j, exponential growth dominates the linear term. Otherwise
the spaces of the lowest successive u-levels give a proper
invariant flag. Each proper nonempty initial space has negative
trace of D by stability. The limiting normalized linear term
Σ_i u_i D_ii is therefore strictly positive by summation by parts,
since tr D=0 and the normalized u are nonconstant. Thus in
both cases the expression tends to infinity. A minimum exists.
The derivative under Hermitian block-diagonal changes at a
minimum gives (1) in the new bases, since both sides are
block-diagonal and the scalar direction is redundant.

Conversely (1) implies semistability by tracing on an invariant
graded subspace. The result is the negative sum of squared norms
of the blocks into that subspace from its orthogonal complement.
For a tensor product the matrices are A_l⊗1+1⊗A′_l and cross
commutators vanish. Thus (1) holds with the sum of the slopes.
Stable filtrations prove the assertion for semistables by
extension closure, and the two HN filtrations give the lower
bound on minimum slope in general. Tensoring the two least-slope
quotients gives equality.

## The positive side and transfer

At each elementary step the difference S_{l+1}/S_l under
conjugation is a quotient of T⊗D U, where T,U are respectively
the positive and negative supplier labels. This follows by
passing from W/S_l to its image in the target in the elementary
construction. That tensor has strictly positive minimum slope,
since duality negates maximum slope. This proves the positivity
in 2, also in the situation of 3.

Let V be a rational S_j^×-representation, W an initial HN term
computed over B^×. Infinitesimal action gives a B^×-map

    (S_j/B) ⊗ W → V/W.

The minimum input slope exceeds the maximum output slope, so
the map vanishes. Thus W is invariant under the Lie algebra
S_j and under the connected group S_j^×. The same argument
works when V is semistable and W has the same slope. This
proves all the stability assertions and applying them to a
graph proves fullness on each slope.

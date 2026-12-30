# Fine filtrations obstruct isomorphisms between independent copies

Date: 2026-12-22T00:21:38+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let R be the [rank completion of the dyadic matrices](2026-12-21-235652-one-differential-for-all-real-weights.md)
over any field k. Thus the finite stages are tensor
products of copies of M₂(k) indexed by the first N natural
numbers. Every infinite subset I of the indices gives a unital
rank-preserving endomorphism ι_I of R by putting the successive
tensor factors on the successive elements of I. Write U^I for
the resulting copy of a finite projective module U, obtained by
applying ι_I to an idempotent and to matrices for maps. Equivalently
this is extension of scalars. It preserves exact sequences of
finite projectives since those split.

## The obstruction

Let F be an exact functor from a small abelian category to
finitely generated projective R-modules. Put λ=dim_R F.
Suppose that there is an object X with λ(X)>0 which for every
δ>0 has a finite filtration whose successive factors have
λ-size at most δ. If I∩J is finite then F^I and F^J are **not**
naturally isomorphic as R-module-valued functors. More precisely,
no R-linear isomorphism F(X)^I→F(X)^J carries the images of
every subobject of X to the corresponding images.

We prove this for right modules. The transpose anti-isomorphism
of R at finite levels extends in rank and commutes with the two
embeddings, giving the left module version.

## A finite flag calculation

Fix a flag

    0=V₀ ⊆ V₁ ⊆ ⋯ ⊆ V_s = L⊗W

of finite-dimensional vector spaces. For G=1⊗g, g∈GL(W),
let d_{ji} be the relative position numbers of V and GV,

    d_{ji}=dim (V_j∩GV_i) /
                  ((V_{j−1}∩GV_i)+(V_j∩GV_{i−1})),

where dimension is taken after forming the quotient. Over an infinite field, for a
general g at most dim L of the d_{ii} are nonzero.

Indeed choose g so that every composite V_i→L⊗W→(L⊗W)/V_i
using G and projection has maximum rank. Put J_i=V_i∩GV_i.
For every v∈J_i and a∈End(W) one has

    (1⊗a)v ∈ V_i+GV_i.                                          (1)

To prove this vary g to (1+ta)g. The derivative of a
maximum-rank matrix in the family carries its kernel into
its image, as seen by taking the linear term of a minor
bordering an invertible maximal pivot. Apply this to G⁻¹v.
The argument is valid over any infinite field.

When d_{ii}>0, choose v_i∈J_i outside V_{i−1}+GV_{i−1}.
This is possible since intersecting that sum with J_i gives
exactly the denominator of d_{ii}. Write L_i⊆L for the
span of the slices of v_i by linear forms on W. Then

    L_i⊗W = (1⊗End(W)) v_i ⊆ V_i+GV_i.

For each selected j the vector v_j lies outside the sum of
these spaces for all earlier selected i. Thus L_j increases
the span of the L_i strictly at every selected step. This
proves the bound, even for very incomplete flags.

For any endomorphism T preserving the flag one has

    rank(G−T) ≥ Σ_{j>i} d_{ji}.                                 (2)

Choose a basis adapted to both flags by lifting bases of
the successive double quotients, refining by intersections.
Indeed induction on i+j gives a direct decomposition of each
V_j∩GV_i by the lifted spaces in its lower rectangle.
For every selected basis vector b in a block j>i, apply G−T
to G⁻¹b∈V_i. The result is b modulo V_i, which is spanned
by vectors in rows strictly before j. These results are
independent, proving (2). For G⁻¹ the analogous bound uses
the transposed numbers. The same bounds hold with normalized
rank after extending finite matrices to R, for **arbitrary**
R-linear flag-preserving T. In fact the selected square
submatrix in the indicated bases is triangular by blocks with
identity diagonal, still invertible over R. A further tensor
factor acting identically just multiplies all the finite
d_{ji} and the rank denominator by the same number.

### Finite ground fields

For k finite work first over its algebraic closure when choosing
g. The finitely many nonempty open conditions above hold over
an extension of degree 2^m for large m. Indeed the union of
these finite extensions is infinite. Apply restriction of
scalars, using m extra dyadic tensor positions acting as that
extension in its regular representation. The original flag is
amplified by the extension degree. Intersections and sums are
unchanged by field extension and the k-dimensions after restriction
are multiplied by 2^m. Thus the same bounds on the number of
nonzero diagonal positions and the normalized ranks in (2)
hold, now allowing g to act on the extra positions. In the
argument below take those positions in I beyond all the finite
positions already used, disjoint from J. This also applies
to the proof with the roles of I,J interchanged.

## Proof in the completion

Realize F(X)=pR^l, with a=dim_R F(X)>0. Suppose an isomorphism
as in the assertion exists. Extend it and its inverse by zero
to square matrices B,C between the ambient free modules, so

    CB=p^I,        BC=p^J.

Take ε<a/16. Approximate C within rank ε by a matrix using
only the first N tensor positions. For every G acting identically
on the l coordinates and supported on finitely many positions
of I∖J beyond N,

    rank(GC−CG) < 2ε.

Since G commutes with every matrix using J, it preserves all the
subobjects on the J side. Thus

    CGB + G(1−p^I)

preserves every subobject on the I side and differs from G by
rank less than 2ε. The same holds for G⁻¹. The bound is uniform
over all the subobjects at once.

Put H=I∩(J∪{1,…,N}), a finite set. Choose a
filtration of X with all λ-increments less than

    a / (16 l 2^{|H|}).

This gives a flag in pR^l. Extend it by R^l as the final term.
Copy the result on the I side. It can be approximated by finite
flags using positions in I alone, so that the final increment
has normalized dimension at most l−a+ε and each earlier one
has normalized dimension less than a/(8 l 2^{|H|}). Moreover
a map preserving the original flag differs from a map preserving
the finite approximating flag by rank less than ε, uniformly
in the map.

Here are details of the approximation. Split the flag into
projective increments, including the last complement. By
comparison of equal dimensions, an invertible matrix takes
the corresponding standard interval decomposition of R^l
to this decomposition. Approximate the interval endpoints
on the dyadic grids and the matrix by finite invertibles.
Indeed the small rank deficiency of a finite approximation
to a unit can be repaired in that rank, and the inverse
changes in rank by the same amount as the unit. Hence the
individual block projections converge in rank. On a fixed
finite flag, replacing the projections in the triangular
expression Σ_{i≤j} p_i T p_j by their approximants costs at
most the sum of the errors for the finitely many factors.
This bound is independent of T. Perform this construction
before copying to I.

Use a finite level containing all these positions and H. The
approximating flag is the amplification of one on L⊗W, where
L uses the l coordinates and H, and W uses the other positions
of I at this level. Choose g general on W and let G act as g
there and identically elsewhere. The finite result bounds
the total normalized diagonal of the relative position by

    (l−a+ε) + (l 2^{|H|}) a/(8 l 2^{|H|}) = l−7a/8+ε.

Thus (2) for G and G⁻¹ gives a combined distance of at least
7a/8−ε from flag-preserving maps. The construction with B,C
and approximation gives a combined upper bound of 6ε.
This is impossible.

## Getting a fine filtration

Suppose λ is faithful. If every nonnegative integer-valued
additive function on the source is zero on X, the filtration
hypothesis holds. For δ>0 take the Serre subcategory B of
objects filtered by pieces of λ-size at most δ. Closure under
subobjects and quotients follows by intersecting and projecting
filtrations. On the whole category put

    μ(Y) = sup Σ λ(B_i),

counting just factors B_i belonging to B in finite filtrations
of Y. This is bounded by λ(Y) and additive, by splicing and by
intersecting and projecting filtrations. The difference λ−μ
vanishes on B and is at least δ on every other object, since
any such filtration has an uncounted factor of size greater
than δ. Thus the Serre quotient by B is a length category. If
X has nonzero image, the composition multiplicity of any simple
factor there pulls back to a nonnegative integer function positive
on X. This proves the criterion.

In particular, in the absence of any nonzero nonnegative integral
size, every object admits arbitrarily fine finite filtrations.
This uses more than just the absence of simple objects.

## Number of copies

There are continuum many pairwise almost disjoint infinite sets
of positions, by taking the sets of prefixes of infinite binary
strings and numbering the finite strings. The resulting copies
are pairwise nonisomorphic under the hypothesis above. Each pair
is nevertheless related, on every fixed finite set of matrices
over R, by arbitrarily accurate conjugations by finite tensor
permutations. First approximate those matrices on finitely many
tensor positions, then match their two images by a permutation
of a finite set.

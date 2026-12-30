# Dimension on all modules, the graph quotient and failure of coherence on both sides

Date: 2026-12-16T16:22:31+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [predecessor algebra](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md) of a fully faithful exact
embedding F of a split basic directed algebra A, with strictly positive
multiplicity matrix T₀ of size n≥2. Use any field k. Write

    E=colim_m End_{right A}(F^m A),       J=rad E,
    D=the union of the scalar path matrices in E.

Thus D is ultramatricial. It also embeds in E/J. Use R for **either**
E or E/J in this note, unrelated to the final ordinary Gorenstein
asymmetric algebra. Let λ be the Perron eigenvalue, r the positive
right eigenvector of sum one. An individual diagonal path idempotent
with last label i at level m has normalized rank λ^{−m}r_i.

**Theorem.** On all R-modules, on either side, there is a unique
function dim with values in [0,∞], additive on short exact sequences,
continuous on directed unions and normalized by dim R=1. Restriction
to D computes it exactly. Write 𝓝 for its zero objects on each ring.
Then restriction and induction give inverse equivalences

    R-Mod / 𝓝 ≃ D-Mod / 𝓝,
    D(R) / D_𝓝(R) ≃ D(D) / D_𝓝(D),                                   (1)

and likewise on the right. In the second line use the unbounded
derived category and the full subcategory with all cohomology in 𝓝.

The monoid of countably generated projectives on either side of R
is, in the unimodular case,

    ({0} ∪ {x∈ℤⁿ : rᵗx>0})   ⊔   (0,∞].                               (2)

The first part is the finitely generated monoid. In a sum involving
the second part add dimensions in (0,∞], reading a vector x as rᵗx.
The two copies of a common positive dimension remain distinct.

In the original five-level presentation, both rings R have **finite
left and right global dimension and are neither left nor right
coherent**. A single path combination gives an obstruction on both
sides. Its right kernel on vertex projectives is a non-finitely
generated projective with explicit dimension. Its left image also
has no finite resolution by finitely generated projectives. The
argument for the latter does not locate the first non-finitely
generated syzygy on the left.

## 1. The scalar inclusion loses zero dimension

We give the details to distinguish normalized module dimension from
k-dimension, and the quotient in (1) from metric completion. First
on D, all finite matrices can be reduced over some product of matrix
algebras. Images, kernels and cokernels of maps of finite projectives
are finite projective. Every finitely generated submodule of a
finite projective splits, by the same finite-stage calculation.
All modules on both sides are flat, for instance by the criterion
testing embeddings of finitely generated ideals, which split.

The ranks above give an additive function on finite projectives. It
is uniquely normalized there: at level m the nonnegative column of
weights w_m on primitive summands satisfies w_m=T₀ w_{m+1}, and
Perron convergence forces w_m=λ^{−m}r. Extend to a submodule N of
a finite projective P by

    d(N)=sup{rank U : U⊂N finitely generated}.

For a submodule of P⊕Q this number is the sum of the numbers for its
projection to P and its intersection with Q. For the upper bound
apply additivity to each finitely generated submodule, whose projection
is projective. For the lower bound lift any finitely generated
submodule of the projection, and add one in the intersection.

Consequently dim_D(P/N)=rank P−d(N) is independent of presentation.
Indeed for two surjections from finite projectives to the same module
apply the preceding formula to their fibre product. For a finitely
generated submodule U⊂P/N, lift generators to a map f:Q→P and put
V=N+im f. Apply the formula to the pairs (q,f(q)+x) for q∈Q,x∈N
using both projections. It gives

    dim_D U = rank Q − d(f⁻¹N) = d(V)−d(N).

Hence dimension adds for such U. For arbitrary V/N the supremum
over its finitely generated submodules is still d(V)−d(N), by
adjoining finite subsets of V. On all modules take the supremum
over finitely generated submodules. This proves additivity first
in a finitely generated ambient module, then in an arbitrary one:
for the lower bound include prescribed finite subsets of the kernel
and lifts of prescribed finite subsets of the quotient in the same
finitely generated submodule. Continuity is immediate. Conversely
the axioms force these formulas. In particular arbitrary sums and
quotients of zero-dimensional modules have dimension zero.

Now restrict R to D on either side. We have

    dim_D(R/D)=0.                                                      (3)

For the right module, take an element represented at some stage and
expand l more times. On all columns whose continuation has visited
the sink t it is already scalar: at the visit only scalar paths can
start at t. All further substitutions keep that column scalar.
Thus its class modulo D is supported on the right by a diagonal
idempotent of rank tending to zero, the columns missing t. This
rank tends to zero by positivity of T₀, or by the smaller spectral
radius on deleting t. On the left use rows visiting the source p.
This proves (3) for cyclic submodules and hence for their sum.
The same argument descends to E/J.

It follows that restriction of scalars supplies the normalized
dimension on R. To prove uniqueness, in any such dimension function
the dimensions of images of idempotents over D give the uniquely
normalized projective ranks just proved, by extension of scalars.
For a finite matrix over R the dimensions of its image and that of
its scalar reduction at a late stage differ by at most the rank of
the discarded idempotent, by restriction of the domain to the good
columns or rows. Thus the dimension of its image is forced and is
the [unique Sylvester matrix rank](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#3-the-rank-estimate).
This determines every quotient of a finite free module, by exhausting
its kernel by finitely generated submodules. It then determines all
modules by continuity.

Induction R⊗_D− is exact. Its unit on a D-module is injective by
flatness over D, and its cokernel has D-dimension zero by (3):
it is a quotient of a sum of copies of R/D as a left D-module.
By the triangle identity restriction of the counit has the same
property up to interchanging kernel and cokernel. In particular
induction also preserves dimension. The two exact functors therefore
give (1) by their unit and counit. Apply the argument on cohomology
in every degree for the second assertion. The proof on the right
uses the other side of (3).

## 2. Countable projectives

Finite projectives satisfy cancellation by descent of any finite
diagram to a common stage. For E/J one may equivalently lift modulo
the nilpotent J. The [ordered group calculation](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#5-the-two-orders-on-classes)
then gives precisely the first part of (2), on either side.

Every countably generated projective is a direct sum of finite
projectives here. In fact for any projective P and finite subset
there is an endomorphism a of P fixing that subset, factoring through
a finite free module. Embed P as a summand of a free module and
use a finite coordinate projection. Write a=uv with vu a finite
matrix. The matrix is algebraic over k since it belongs to a
finite-dimensional subalgebra. Hence so is a, by a^{l+1}=u(vu)^l v.
Choose a polynomial in a with zero constant term, congruent to 1
on the generalized 1-part and 0 on the other primary parts. For
example use a killing polynomial divisible also by z(z−1). The
result is an idempotent still fixing the finite subset. Its image
is finitely generated, since the endomorphism factors through a
finite free module. Apply the argument successively on complementary
summands along a list of generators.

The dimension of a non-finitely generated projective so obtained is
the sum of the positive ranks of the finite summands. Every finite
partial sum has strictly smaller rank. Conversely every positive
real number is such a sum: the group of ranks contains arbitrarily
small positive elements and one may approximate the number strictly
from below by an increasing sequence of group elements. Infinite rank
is allowed too. To see uniqueness at a given dimension, start with
two such infinite decompositions. A finite partial sum on the first
side embeds as a summand of a sufficiently long finite partial sum
on the other side by strict comparison of ranks. Embed the latter
in a longer partial sum back on the first side, extending the first
identification. This is possible for the complementary summands by
subtraction of the matched ranks and the ordered group calculation.
Alternate, including successively every original finite partial sum.
The isomorphism on the unions proves (2). This argument also works
with the ordered direct limit group without the unimodularity
assumption.

## 3. Finite global dimension and an obstruction to coherence

Every finite stage in E is Morita equivalent to A, with global
dimension at most n−1. For E/J use the [directed base quotient](2026-12-16-133916-closing-the-orbits-filling-the-punctures-and-the-first-fixed-point-group.md#1-a-flat-localization-over-a-directed-base)
or take the images of the finite stages. Each image is a quotient
of a matrix algebra on vertex sums by an ideal in its radical,
and is Morita equivalent to a directed algebra with the same bound.
For any left R-module M and stage R_m take

    R ⊗ᴸ_{R_m} M.

Its colimit over m is M by the bar construction. Each term has a
projective representative supported in [1−n,0]. The sequential
telescope is the cone of one map between sums of these objects, so
pd_R M≤n. This also works on the right. No flatness of the
transitions is needed. Likewise the diagonal has projective
dimension ≤n as a bimodule: take the colimit of R⊗ᴸ_{R_m}R and
use the finite bar resolutions of the directed basic algebras over
their vertex fields, transported by Morita equivalence. This last
bound is on projective dimension without a finite generation claim.

If a module M on either side is perfect, additivity of dimension
puts its dimension in the group of projective ranks. Thus a finite
matrix with rank outside this group has image of finite projective
dimension but **no** finite resolution by finite projectives, on
either side. Over a coherent ring such a finitely generated
submodule of a finite free module is finitely presented, and
successive kernels stay finitely presented. Finite projective
dimension then gives the impossible finite resolution.

In the five-level example use the [path calculation](2026-12-16-142120-the-substitution-is-an-irrational-rotation-with-split-orbits.md#5-a-rank-already-outside-the-relative-lattice).
Take a scalar unit g:p→t on old label t, and l:p→c with

    F(l)=l[b_L]+g[y]          (y distinct from b_L).

The rank in R is 1/(σλ²), outside ℤ+((λ−1)/σ)ℤ, the common
projective rank group. This proves both failures of coherence.

## 4. The right kernel explicitly

Consider left multiplication by l from e_p R to e_c R on the
right. Write paths in the order of extending a prefix, starting
at p. There is just one edge from p to each next label, in this
reading convention. Let d_{i,j} denote the diagonal projection on
the prefix starting at p, following the p loop i times, then going
to j≠p. Then

    ker l = ⊕_{i≥0, j≠p, (i=0 or j≠t)} d_{i,j} R.                     (4)

Indeed in F(l) both entries are on old input label p. One is l on
output label c, the other g on label t. At the next step the former
continues on p alone, whereas the latter is a scalar unit on t.
All their output prefixes are disjoint. Thus at order m the earlier
exits to t after at least one p loop are scalar injections on their
whole column summands. The exits listed in (4) are killed. On the
remaining all-p prefix there is the residual l,g column. For an
element of e_p R written at this stage, this last row has only
scalar entries, since no nonidentity path ends at p. Any nonzero
such entry survives under multiplication by l, even modulo J, by
the next scalar t exit. Taking a common stage for the element
proves (4). The right side is an internal direct sum by prefix
disjointness.

In particular the kernel is projective but needs infinitely many
generators, with dimension

    r_p − r_t/(λ(λ−1)) = 1/λ − 1/(σλ²).

It is the element of the second part of (2) with that value. The
right image has projective dimension exactly one: a split kernel
would be finitely generated. Here a single nonregular image in
the [rotation model](2026-12-16-142120-the-substitution-is-an-irrational-rotation-with-split-orbits.md) already distinguishes finite
projective dimension from perfectness.

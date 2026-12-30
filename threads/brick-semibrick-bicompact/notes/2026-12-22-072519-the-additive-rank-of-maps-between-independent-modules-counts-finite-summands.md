# The additive rank of maps between independent modules counts finite summands

Date: 2026-12-22T07:25:19+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k and R
the dyadic rank completion. Let ℙ be the category of coherent
covariant tests of ordinary left A-modules, with H_M=Hom_A(M,−).
For each finite indecomposable M put

    s_M = H_M / rad(M,−),       χ_M(X) = length_{End M} X(M).

Use a single M per isomorphism class. Thus s_M is the simple
coherent functor associated with M, using a left almost split
map from M (the quotient by the socle for indecomposable
injective M). Evaluation for large modules uses filtered colimits.

Let F,G be exact k-linear functors ℙ→proj R. Equivalently
they evaluate on A–R bimodules finite projective on the
right, by the presentation argument of the
[realization theorem](2026-12-22-071321-simultaneous-realization-and-ordinary-modules-over-every-field.md#a-module-at-a-maximal-interval).
Place the two functors on distinct coefficient copies ι_i,ι_j
of the [independent embeddings](2026-12-22-071945-many-independent-embeddings-of-a-single-completed-matrix-algebra.md), and take
any natural map T:F^{ι_i}→G^{ι_j}. For X∈ℙ put

    q(X) = rk T_X,
    ρ(X) = inf Σ_h q(X_h/X_{h−1})

over finite filtrations of X. By the [additive lower
bound](2026-12-22-064111-independent-copies-are-orthogonal-modulo-the-categorical-radical.md#the-additive-lower-bound), ρ is the
largest size below q.

## The formula

For **every** X we have

    ρ(X) = Σ_M χ_M(X) rk T_{s_M}.                               (1)

The sum of nonnegative reals means the supremum of finite
partial sums. There is no E-finiteness assumption. In
particular if the ordinary modules have no common nonzero
finite-dimensional summand then ρ vanishes identically.
Every map between the copies is then radical. If such a map
has exact pointwise image it is zero.

## Removing the contributions of finite modules

The largest number of s_M factors in finite filtrations of X
is χ_M(X). The upper bound follows by evaluation since the
value of s_M on M is simple over End M. For the reverse
bound, whenever X(M)≠0 a nonzero element gives a map H_M→X
whose nonzero image has s_M as a quotient. Refine using
this subquotient and repeat on the remaining parts until
the whole length on evaluation is counted. By common
isomorphic refinements, the maxima for any finite list
of different M are attained simultaneously. Thus

    ν = ρ − Σ_M ρ(s_M) χ_M

is a size, zero on each s_M. Indeed the sum is bounded by
ρ objectwise and is additive, by taking increasing finite
lists. For a simple, ρ(s_M)=q(s_M).

## A test at a simple of a Serre quotient

Let 𝒮 be a Serre subcategory of ℙ. For any exact functor
P:ℙ→proj R form the submodules

    U_P(X) = ⋂_{X/Z∈𝒮} P(Z),
    V_P(X) = closure of ⋃_{Z∈𝒮} P(Z),

using subobjects Z of X. The union is directed, as is
the intersection in the other direction. These are finite
projectives with dimensions the infimum and supremum,
by [intersections and closures in rank](2026-12-22-071607-fitting-decomposition-and-the-radical-for-modules-finite-in-rank.md#fitting-decomposition).
For arbitrary directed unions take a sequence approaching
the supremal dimension and compare with the sequence of
sums with any further member. Put

    P₀(X) = U_P(X)/(U_P(X)∩V_P(X)).

This defines an additive functor on ℙ/𝒮. Indeed functoriality
holds by inverse images for the intersections and direct
images for the unions. A monomorphism with cokernel in 𝒮
identifies the two U's and identifies the smaller V with
the intersection of the larger V with the smaller term.
For an epimorphism with kernel in 𝒮 the larger source V
is the inverse image of the target V, and the source U
maps onto the target U. For the last assertion images
of the decreasing family have the same intersection as
that using all inverse images, by adding the kernel in
the source when computing images. Intersections commute
with this fixed image operation by the dimension limits.
Likewise intersections with a fixed finite projective
subobject commute with closed increasing unions. In both
cases compare dimensions using that applying the operation
to nested subobjects increases their dimension difference
by at most zero. Thus both types of maps become invertible,
as required by the fraction description of the quotient.

Natural transformations induce maps between these functors.
This construction also commutes with taking a coefficient
copy. Finite subobject operations use split linear algebra,
and the remaining limits can be computed by compatible
projections converging in rank, preserved by the embeddings.

Suppose X becomes simple in ℙ/𝒮 and ν(X)>0 with ν₀ a
size on the quotient such that ν₀(X mod 𝒮)>0 and
ν₀≤ν after pullback. The map T then induces a **nonzero**
map between F₀^{ι_i}(X) and G₀^{ι_j}(X). Indeed for all
A₁⊆A₂⊆X with A₁,X/A₂∈𝒮 one has

    rk T_{A₂/A₁} ≥ ν₀(X mod 𝒮).

Its rank is the dimension of the image of the restriction
to the source on A₂, modulo the target on A₁. To pass to
the limit one can allow arbitrary A₁ and A₂ with the two
membership conditions, replacing A₁ by A₁∩A₂ in the
subquotient computation. Restricting to A₂ puts its target
in the value on A₂, so the rank is unchanged by that
replacement. Now intersect on the source and take the
closed union on the target. The rank loss is at most the
sum of the dimension differences of the two approximations.
This proves the assertion. The induced intertwiner respects
the endomorphism division ring of X in the quotient. Hence
that division ring is finite-dimensional over k by the
[division algebra obstruction](2026-12-22-072358-division-algebras-cannot-intertwine-across-independent-copies-in-rank.md).

## Fine filtrations for the remainder

For δ>0 let 𝒮 consist of objects filtered by pieces of ν-size
≤δ. This is Serre by intersection and projection of a
filtration. For every X let μ(X) be the supremum of the
total ν-size of factors belonging to 𝒮 in finite filtrations.
This is additive by concatenating and by cutting a filtration
along a subobject and its quotient. The difference ν−μ
descends to a size ν₀ on ℙ/𝒮 which is ≥δ on each nonzero
object, since every filtration of an object outside 𝒮 has
an uncounted factor of size >δ. Thus the quotient is length.

If nonzero, take any simple S there. The previous paragraph
gives dimₖ End S finite. Its injective envelope in the
ind-category of the quotient gives a nonzero exact
contravariant functor on the length quotient with
finite-dimensional values. This follows by composition
series, since on simples the only nonzero value is End S.
Dualize over k and pull back to ℙ. Such an exact functor
is evaluation at a nonzero finite A-module, by its value
on H_A and presentations. Therefore it is nonzero on s_M
for some M, impossible since all s_M belong to 𝒮.
Consequently every object admits arbitrarily fine finite
filtrations for ν.

## Passing from fine filtrations for ν to the vanishing of ν

Care is needed since the two original functors need not admit
fine filtrations for their own sizes. Let C be the bounded
word constant for the pair of embeddings, taking C=1 for
almost disjoint sets. If ν is nonzero there is an X with

    a=q(X)>0,       ν(X)>2C(a−ν(X)).                            (2)

Indeed start at any object of positive ν. Extract the simple
factors for a finite list accounting for all but an arbitrarily
small amount of ρ−ν, using the first argument above. On the
remaining factors refine to make the q sums as close as desired
to the ρ sums. The total ν stays unchanged while the sum of
q−ν on the remaining pieces can be made arbitrarily small.
One of them satisfies (2).

Use the [halving calculation](2026-12-22-064111-independent-copies-are-orthogonal-modulo-the-categorical-radical.md#halving-by-one-filtration)
and its [bounded word version](2026-12-22-071945-many-independent-embeddings-of-a-single-completed-matrix-algebra.md#proof-of-the-rank-estimate)
on this X. We give the changed estimates. Approximate T_X
within ε by a finite matrix on the initial positions. Denote
the actual and approximate images by H,H₀, and the ordinary
dimension of the latter there by l>0. Choose a filtration
with **ν**-increments <ε/l. Write V_h for the target flag,
d_h for the ranks on the individual factors, D=Σ d_h. Then

    a ≥ D ≥ ν(X).

The increments of H∩V_h are ≥d_h, since the images of
the source flag project onto the diagonal images. They
are therefore ≥the ν-increments. Their sum is a, so their
total excess over the ν-increments is a−ν(X). Passing to
H₀∩V_h and adding H₀ itself as a last step, any selection
of at most l increments has sum at most

    ε + a−ν(X) + ε.

Indeed first intersect H₀ with H. The flag there has no
larger increments than on H. Enlarging to H₀ adds in
total at most ε by the rank approximation. Approximate
this flag by a finite one with sum of absolute changes in
increments <ε and the same uniform approximation of
flag-preserving maps as in the halving calculation. Thus
the total size of at most l selected increments is at most
a−ν(X)+3ε.

The finite flag estimate now gives a tail unit and inverse
with combined distance at least ν(X)−4ε from preserving
the finite flag. The upper estimate uses only D and the
initial rank approximation, and is at most

    2C(a−D+3ε)+2ε.

Letting ε tend to zero contradicts (2). This proves (1).

Finally s_M(Y)≠0 for an ordinary module Y exactly when M
is a direct summand. Indeed if a map from M fails to split
in some finite submodule containing its image it factors
through the left almost split map there. If it splits in
all such submodules it is pure monic and splits by pure
injectivity of M. The converse follows by applying a
retraction. This proves the last assertions using the
[radical criterion](2026-12-22-064111-independent-copies-are-orthogonal-modulo-the-categorical-radical.md#the-additive-lower-bound).

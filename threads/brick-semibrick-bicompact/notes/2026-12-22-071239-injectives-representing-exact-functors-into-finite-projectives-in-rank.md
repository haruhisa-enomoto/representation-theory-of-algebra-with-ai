# Injectives representing exact functors into finite projectives in rank

Date: 2026-12-22T07:12:39+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let ℬ be a small k-linear abelian category and ℋ=Ind ℬ.
Let R be the [rank completion of the dyadic matrices](2026-12-21-235652-one-differential-for-all-real-weights.md#linear-algebra-in-the-completion)
over k. Write proj R for the finitely generated projective
right modules. Use faithful additive real dimension there.
An exact k-linear functor

    F : ℬᵒᵖ → proj R

gives, on forgetting R, a left exact functor represented by
an object E of ℋ. This is the description of the ind-category
by left exact functors. Write λ(X)=dim_R F(X) for X∈ℬ.

## Results

1. The object E is injective. For every finitely generated U
   of ℋ, Hom(U,E) is finite projective over R with

       dim_R Hom(U,E) = λ*(U)
                      = inf_{X∈ℬ, X↠U} λ(X).                 (1)

   In particular λ* is additive on exact sequences of finitely
   generated objects and commutes with finite nonnegative linear
   combinations of realized sizes. A simple S has no maps to E
   if it admits arbitrarily small finitely presented covers.
2. Assume in addition that ℋ has a countable list of finitely
   presented P_i detecting zero objects by Hom from them,
   and that Hom(P_i,U) has at most countable k-dimension when
   U is finitely generated. Put κ=|k|^{ℵ₀}. The same E contains
   as a subobject **any direct sum of at most κ finitely
   generated U** satisfying

       λ*(V)>0 for all nonzero finitely generated V⊆U.          (2)

   Conversely every finitely generated subobject satisfies (2).
   These statements use ordinary subobjects, ignoring the
   R-action.
3. Under these countability assumptions E is determined up to
   isomorphism by the zero set of λ* on finitely generated
   objects. More generally E is a summand of E′ from F′ iff

       λ′*(U)=0 ⇒ λ*(U)=0   for all finitely generated U.       (3)

   This also describes comparisons between different
   realizations of sizes. In particular any two realizations
   of the same size or of proportional nonzero sizes have
   isomorphic representing objects after forgetting R.
   The envelope of a direct sum of κ copies of E is again E.
4. Independently, any module over a k-algebra A with a commuting
   right R-action finite projective over R is pure-injective
   as an A-module.

## Intersections in rank

Finite intersections of finite projective submodules of a
finite projective are finite projective summands by regularity.
For a descending sequence of such summands the intersection is
finite projective with dimension the limit. Indeed choose
projections by successively splitting the differences, so any
two commute and have product the smaller. They converge to an
idempotent in rank, by completeness on matrices and the rank
of the differences. Its image is the intersection by applying
the projections to individual vectors. For a directed decreasing
family take a sequence approaching the infimal dimension.
Intersect this sequence with any further member of the family.
The limiting dimension does not change, so neither does the
intersection, by faithfulness on projectives. This proves the
general case.

Any family of translates of finite projective submodules of
the same finite projective having the finite intersection
property has nonempty intersection. Pass to finite intersections
and take a decreasing sequence x_n+U_n approaching the infimal
dimension. Write U for the intersection of the U_n and project
the x_n along U onto a fixed complement, without changing
their cosets. The rank distance between the new representatives
at n and any later stage is at most dim U_n−dim U, since their
difference belongs to the complementary part of U_n. Vectors
are maps from R, with rank given by the dimension of the image.
The limit therefore belongs to all the cosets in this sequence,
since projective summands are closed. Their intersection is
one translate of U. Intersect the sequence with any further
coset as above. Its intersection is again nonempty and has
the same direction U, so is unchanged.

## Extension of maps

For a subobject K of X∈ℬ in ℋ consider any map K→E. Write K
as the directed union of its finitely presented subobjects.
On each such subobject Y the map extends to X by exactness
of F. The extensions form a translate of F(X/Y) in F(X).
These translates have the finite intersection property and
thus a common member. This extends the map on K. It proves
injectivity by the generating family ℬ. Indeed given a maximal
partial extension to a subobject of some object, take a map
from a finitely presented object whose image is not contained
in that subobject, if one exists. Apply the extension property
on the inverse image and add the new image to the domain.

For a finitely generated U=X/K, Hom(U,E) is precisely the
intersection of F(X/Y) over these Y. Thus (1) follows by
the [small cover argument](2026-12-22-071020-uniform-quotients-preserving-size-and-distinguished-by-a-simple-module.md#sizes-of-finitely-generated-objects),
which uses only local coherence and the definition of λ.
Additivity follows by injectivity and split exactness on
finite projectives. Linearity in the size follows also by
taking the same directed limit of real numbers for all the
summands. For an arbitrary object the vanishing of Hom to E
is tested on finitely generated subobjects by injectivity.

For assertion 4, the projection to one coordinate of the
solutions of a finite system of A-linear equations in the
module is empty or a translate of a finite projective right
R-submodule. Indeed use the kernel and projection of a map
of finite projectives over R. Starting from an arbitrary
finitely solvable system, assign the variables successively.
For a new variable intersect all its possible value sets
for finite subsystems with the previous assignments fixed.
The intersection property just proved gives an assignment
retaining finite solvability. At limit steps every finite
subsystem still involves only finitely many assignments.
This is algebraic compactness.

## Independent maps

Assume the countability hypotheses. Fix a nonzero finitely
generated U satisfying (2). Put Q=Hom(U,E). Each a:P_i→U
acts on Q by the map

    b_a:Q→F(P_i),           y↦y a.

This gives an injective k-linear map on Hom(P_i,U). A nonzero
a has nonzero finitely generated image with a nonzero map to
E by (1) and (2). Such a map extends to U. We shall find κ
elements y_j of Q for which all the maps

    ⊕_j Hom(P_i,U) → F(P_i),      (a_j)↦Σ_j b_{a_j}(y_j)      (4)

are injective simultaneously.

Take countably many finite-dimensional spaces B of maps b_a
exhausting these spaces for the individual i by increasing
sequences. Choose mutually orthogonal nonzero diagonal
idempotents e_{B,n} of R, one for every B and n≥1, for
example on disjoint dyadic intervals. For each e=e_{B,n}
there exists x_{B,n}∈Qe on which evaluation is injective on
B. Indeed any nonzero b is nonzero on Qf for every nonzero
dyadic subprojection f of e. Its image is nonzero projective
and admits a nonzero map from fR by dimension comparison,
lifting by projectivity. Split e into sufficiently many
disjoint nonzero such pieces and choose successive tests
on them decreasing the dimension of the remaining kernel
in B until it is zero. Add the tests. Projection to the
individual right supports recovers them.

Choose κ linearly independent sequences (c_{j,n})_{n≥1}
over k. The sequence space has that dimension by cardinal
counting when κ>|k|, and by the Vandermonde sequences when
κ=|k|. Define

    y_j = Σ_{B,n} c_{j,n} x_{B,n}.

The series converges in rank since the dimensions of the
supports are summable. In any finite relation in (4), take
one B containing all maps in the relation and multiply on
the right by each e_{B,n}. Injectivity of evaluation gives
Σ_j c_{j,n} b_{a_j}=0 for every n. Independence proves (4).
Thus κ copies of U embed as a direct sum, since every nonzero
kernel would be detected from a P_i.

To fit a list of at most κ possibly different U, add them
by transfinite recursion using the initial ordinal of κ.
At each step fewer than κ summands have already been placed.
On each P_i their sum has Hom of dimension at most the
maximum of ℵ₀ and the number already placed, by finite
presentation. Among a direct sum of κ copies of the next
object at most that many can meet the previous sum
nontrivially. Indeed any meeting is detected from one of
the countably many P_i, giving independent vectors in the
earlier Hom spaces for each i. Choose a disjoint copy.
Directed unions preserve directness. This proves 2.

## Uniqueness

If (3) holds then each finitely generated subobject of E
satisfies (2) for λ′. A maximal independent family of nonzero
finitely generated subobjects in E has essential sum, and
cardinality at most κ by the P_i and the bound |R|≤κ from
the metric construction. Its sum embeds in E′ by 2. The
extension to E stays monic by essentiality and splits. The
converse follows from (1). Injectives embedding in each
other are isomorphic by the
[injective absorption argument](2026-12-22-070517-common-small-subobjects-and-one-injective-envelope-for-all-finite-presentations.md#matching-essential-subobjects).
Finally the same argument works with κ copies of the
essential sum, still essential in the direct sum of the κ
copies of E, and gives the last assertion of 3.

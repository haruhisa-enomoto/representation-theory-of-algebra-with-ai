# Fitting decomposition and the radical for modules finite in rank

Date: 2026-12-22T07:16:07+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any k-algebra and R the [rank completion of dyadic
matrices](2026-12-21-235652-one-differential-for-all-real-weights.md#linear-algebra-in-the-completion)
over k. Let 𝒞 be the category of left A-modules with a
commuting right R-action finite projective over R, and maps
respecting both actions. It is abelian by regularity. For
the results on summands and the radical one may take any
full additive subcategory closed under summands. Write |X|
for R-dimension and rk for dimension of the image.

## Results

1. Every endomorphism T has a canonical decomposition into
   an automorphism and a map whose powers tend to zero in rank.
2. Every map f is a direct sum of an isomorphism and a map in
   the categorical radical. The dimension of the isomorphism
   block is independent of choices. It is

       δ(f) = inf_{r radical} rk(f+r)
            = max_{g:Y→X} lim_n rk((gf)^n),     f:X→Y.         (1)

   In particular f is radical iff every gf has powers tending
   to zero in rank, equivalently iff f splits off no nonzero
   isomorphism.
3. The quotient category by the radical is abelian with all
   exact sequences split. The same object dimensions give a
   faithful additive dimension there, with image dimensions δ.
   The Hom spaces are complete in the corresponding rank
   distance.
4. If all the action matrices and the presenting idempotent
   of X use only tensor positions in an infinite set I with
   infinite complement, **every** summand P of X splits
   further with arbitrary prescribed dimensions a, |P|−a,
   0≤a≤|P|. The same is true in the quotient category.
   Thus copies on such sets of positions have no nonzero
   indecomposable summand respecting the coefficients. Their
   underlying ordinary modules can have many indecomposable
   summands, as in [Claim 235](2026-12-22-071406-which-ordinary-pure-injectives-occur-in-every-rank-realization.md).

## Fitting decomposition

All Hom spaces are complete in rank since the equations of
intertwining are closed. In the underlying finite projective
take

    P = ⋂_n im T^n,      K = closure of ⋃_n ker T^n

using rank distance on elements, viewed as maps from R.
These are finite projective summands with dimensions
lim rk T^n and |X|−lim rk T^n. For the decreasing chain see
[intersections in rank](2026-12-22-071239-injectives-representing-exact-functors-into-finite-projectives-in-rank.md#intersections-in-rank).
For the increasing chain choose compatible projections by
splitting successive increments and using complements.
To justify the latter choice for an infinite list one can
choose the projections p_n recursively. Having fixed p_n,
the next submodule is its image plus the intersection with
ker p_n. Extend p_n by a projection there. Their limit has
image the claimed closure by applying p_n to vectors. Both
P and K are A-stable, by continuity on the latter. They are
also T-stable.

For fixed m the intersection of ker T^m with im T^n has
dimension rk T^n−rk T^{m+n}, tending to zero. Thus P misses
each ker T^m and hence K, since the codimension of ker T^m
inside K tends to zero. Dimensions give X=P⊕K. On P the
restriction of T is monic, hence invertible by dimension.
The ranks of its powers on K tend to zero. The definition
shows that intertwiners preserve both summands.

## The isomorphism block

If all gf have stable rank zero then 1−gf is invertible.
The geometric series converges since any finite tail starting
at n has rank bounded by rk((gf)^n). This is the radical
test. If instead gf has stable part P≠0, then f|_P has left
inverse given by composing g with projection to P and the
inverse on that block. The complement of P in X is sent to
the kernel of this left inverse. Thus f splits off a nonzero
isomorphism. Such a map fails the radical test, by using the
inverse on that block and zero elsewhere.

To split off the full isomorphism block choose g with gfg=g.
Then gf and fg are idempotents giving this kind of splitting.
If the supremum of the possible block sizes is positive choose
one with at least half that size, then repeat on the remaining
block. Extend successive inverses by zero on the already
chosen parts. These maps sum in rank since the sizes sum to
at most |X|. For the limit g we still have gfg=g. The
complementary block cannot split off any positive-dimensional
isomorphism. Such a block would have been available at every
step, since the projections gf,fg on the partial sums are
nested inside the limiting ones. This contradicts summability.
Thus the remaining block is radical.

Adding a radical map keeps the compression to any isomorphism
block invertible, so the resulting rank is at least the size
of that block. Subtracting the radical remainder attains this
bound. Every stable part of gf gave an isomorphism block and
the chosen g attains the size by idempotency. This proves (1)
and also closedness of the radical.

## Passing to the quotient

An idempotent modulo the radical lifts. For a representative
T apply the Fitting decomposition. Its class on P is an
invertible idempotent, hence identity. On K the class of
1−T is invertible by the rank series, so the class of T is
zero. This gives the required projection. Isomorphisms in
the quotient also lift since inverse maps modulo the radical
give invertible composites. Every morphism in the quotient
is now an isomorphism on one block and zero elsewhere, proving
the split abelian assertion and the dimension formula. The
infimum in (1) is the quotient distance from zero, so the
Hom spaces are complete. Explicitly, lift successive differences
of a subsequence with summable distances by maps of those
ranks and sum upstairs.

## Further splittings

Place X in R^h, with idempotent and actions given on the
positions I. Let p be a bimodule projection on a summand,
extended by zero to R^h. It may use **all** positions.
Take a single dyadic projection e acting diagonally in the h
coordinates, of dimension α on one coordinate, using only
positions outside I and beyond some finite approximation p₀
of p. Thus e preserves X and commutes with A there, and
p₀ commutes with e. Put T=pep on the summand. As
rk(p−p₀) tends to zero, we have

    rk T − α rk p → 0,                rk(T²−T) → 0,

uniformly in the choice of α. Indeed use finite idempotents
p₀ and rk(p₀e)=α rk p₀ by separate tensor positions. The
stable rank of T lies between rk T−rk(T²−T) and rk T
by the fixed space T(ker(T²−T)). The Fitting summand
therefore gives a projection of size as close as desired
to any fraction of |P|.

For exact a>0 repeatedly take from the complement a summand
of size between one third and two thirds of the still required
amount. The corresponding orthogonal projections sum in
rank to an idempotent of size a. This proves 4, including
the quotient by lifting idempotents.

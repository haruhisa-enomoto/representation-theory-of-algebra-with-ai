# Many independent embeddings of a single completed matrix algebra

Date: 2026-12-22T07:19:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let k be any field, κ=|k|^{ℵ₀} and R the rank completion of
dyadic matrices over k. An embedding ι of R gives a copy of
a finite projective and all its maps by applying ι to entries
of idempotents and matrices, equivalently by extension of
scalars. Write F^ι for this operation on a functor.

## The assertion

There are κ unital isometric copies ι_i of R in R, all
conjugate by k-algebra automorphisms of R and approximately
conjugate by units on every finite list of matrices, with
the following properties.

1. Let F,G be exact functors on a small abelian category to
   proj R. If one admits arbitrarily fine filtrations on
   every object with respect to its R-dimension, every
   natural map F^{ι_i}→G^{ι_j}, i≠j, is radical. In fact

       inf Σ_h rk T_{X_h/X_{h−1}} = 0                          (1)

   for every X and every such map T, using finite
   filtrations of X. Thus a map whose pointwise image is
   exact vanishes.
2. In particular for any nonzero Y_λ of
   [Claim 235](2026-12-22-071406-which-ordinary-pure-injectives-occur-in-every-rank-realization.md) the copies give κ pairwise
   orthogonal objects modulo the radical of the bimodule
   category. The underlying ordinary A-module is unchanged
   up to isomorphism, with its many indecomposable summands.
   No copy has any nonzero indecomposable summand respecting
   R. In fact every summand splits with arbitrary real
   dimensions as in the [Fitting theorem](2026-12-22-071607-fitting-decomposition-and-the-radical-for-modules-finite-in-rank.md).

For countable k the [almost disjoint construction](2026-12-22-002138-fine-filtrations-obstruct-isomorphisms-between-independent-copies.md)
and [the radical estimate](2026-12-22-064111-independent-copies-are-orthogonal-modulo-the-categorical-radical.md) already suffice,
with the infinite sets all having infinite complements.
We give the construction for all infinite k to reach κ even
when it exceeds the continuum.

## Three positions at a time

Group the tensor positions into triples. In each triple use
k²⊗k⁴, designating the first factor for the copy of R and
using the other two positions as auxiliary ones. Let H be
the group 1₂⊗GL₄(k). Use matrix units E_{ij} on k² and
e_{ab} on k⁴. For α∈k let

    U_α = diag(1₂, 1₂+α E_{12}, 1₂+α E_{21}, 1₂)

in blocks indexed by the basis of k⁴. Embed a copy of M₂(k)
as U_α(M₂(k)⊗1₄)U_α⁻¹. Its commuting units include
U_α H U_α⁻¹.

For α≠β any element of SL₈(k) is a product of a uniformly
bounded number of elements alternating between the two
commuting groups for α and β. Here the groups commute
with their own copies, and need not commute with each other.
Conjugate back by U_β so they become U_{α−β} H U_{α−β}⁻¹
and H. Conjugate 1+t(1₂⊗e_{21}) by U_{α−β} and multiply
by the inverse of the original transvection. The result is

    1+t(α−β) E_{12}⊗e_{21}.

Using e_{31} gives E_{21} instead. Permutations in H yield
both off-diagonal matrix units on the first factor times
any off-diagonal matrix unit on the second, with arbitrary
coefficient. Commutators through a third distinct auxiliary
index give E_{11}⊗e_{ab} and E_{22}⊗e_{ab} for a≠b, in the
same transvection sense. For instance multiply E_{12}⊗e_{ac}
by E_{21}⊗e_{cb} in that order. A final commutator through a
different auxiliary index gives E_{12}⊗e_{aa} and E_{21}⊗e_{aa}.
These are all elementary transvections. Gaussian elimination
uses a bounded number in this fixed dimension. Indeed a
signed interchange and a determinant-one scaling on two
coordinates are products of at most six, using the three
transvections giving a signed interchange with reciprocal
coefficients. Padding the alternating product by identities
gives a uniform length independent of the two parameters
and of the matrix.

For a sequence α of parameters, take the tensor product
of these embeddings on successive factors of the dyadic
algebra, and extend by continuity. The result is the
standard copy on every third position followed by an
automorphism, itself a limit on each finite list of
matrices of conjugations by finite units. Use a family
of κ sequences any two of which are eventually different:
code every finite initial string of an arbitrary sequence
by a distinct element of the infinite field k.

## Uniform generation on a tail

In the coordinates of either of two copies, the interchange
of its designated position with the first auxiliary position
has determinant one on the triple, since the transposition
on k²⊗k² occurs twice. On every sufficiently late triple
one can therefore make that interchange by the bounded
word above. On any finite set of such triples take the tensor
products of the successive letters. Each letter still
commutes with the entirety of one of the two copies.
Consequently **every** unit on the designated positions
in such a set is a product of at most C such alternating
units, with C independent even of the number of positions.
Indeed interchange, act by the required joint matrix on
the auxiliary positions, and interchange back.

## Proof of the rank estimate

We explain the modification of the
[halving argument](2026-12-22-064111-independent-copies-are-orthogonal-modulo-the-categorical-radical.md#halving-by-one-filtration)
because bounded length is important. Use the coordinates
of the target copy. For B=T_X between ambient free modules,
let B₀ use the first N triples with rk(B−B₀)<ε. Include all
exceptional triples among these. Put a=rk B, H₀=im B₀ and
write U_i,V_i for the flags of the two functors on a
filtration. Put D=Σ_i rk T_{X_i/X_{i−1}}. As in that
argument, for each unit g on later triples commuting with
the **source** copy, there is a flag-preserving map on
H₀ for the flag H₀∩V_i within rank

    a−D+3ε

of the action of g there. The only inputs are gH₀=H₀,
g U_i=U_i and rk(gB−Bg)<2ε. A unit on later triples
commuting with the **target** copy preserves this flag
exactly. Thus any unit on later target positions alone
is within C(a−D+3ε) of a flag-preserving map, by composing
the approximants and using the rank inequality on the
telescoping difference. The same applies to its inverse.

For a>0 take ε arbitrarily small and a filtration as in the
halving argument with target increments <ε/l, where l is
the ordinary dimension of the finite image of B₀ at the
first N triples. The flag in H₀ can be computed on just
those triples and subsequent target positions, since the
target uses no other later positions. Approximation by a
finite flag and the [finite flag estimate](2026-12-22-002138-fine-filtrations-obstruct-isomorphisms-between-independent-copies.md#a-finite-flag-calculation)
therefore give, for a suitable unit on later target
positions and its inverse,

    a−5ε ≤ 2C(a−D+3ε)+2ε.

In particular a filtration with D≤(1−1/(4C))a exists by
taking ε small enough. Iterate on the factors. This proves
(1) with the hypothesis for G, and transposing and dualizing
gives it for F. For the dual argument the bounded word
property passes to the transposed copies by inverse transpose.
The ideal and radical conclusions follow from the additive
lower bound of the halving argument.

Finally, the small category at a maximal interval has no
simples and is Serre simple. Thus it admits arbitrarily
fine filtrations for all sizes. A bimodule map is exactly
a natural transformation of the corresponding realizations
by the [presentation formula](2026-12-22-071321-simultaneous-realization-and-ordinary-modules-over-every-field.md#a-module-at-a-maximal-interval).
Consequently 1 applies. Changing the coefficient action by
a k-automorphism leaves the ordinary module isomorphic by
applying that automorphism on each free coordinate. The
splitting result also transports by these automorphisms.

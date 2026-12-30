# Stable maps which become negligible under forward syzygy

Date: 2026-12-24T15:17:59+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The linear functional in the
[classification of stable modules](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md)
can change whether an actual module is a counterexample.
In the [construction with universal limits](2026-12-24-145429-every-module-in-the-exceptional-category-has-nonconvergent-syzygies.md)
the same piece of data disappears from the limiting profiles.
Here we identify exactly which **maps** are lost by measuring
their ranks under iteration. The quotient on the exceptional
subcategory therefore has an intrinsic description even if
one forgets the construction.

## 1. A growth rate for a stable map

Use a finite-dimensional self-injective algebra R. Take finite
left modules, writing |M| for the dimension of the representative
without projective summands. For a stable map u:M→N define

    l(u) = min { |Z| : u factors through Z in the stable category }.

This is also the smallest ordinary linear rank of any module
map representing u. Indeed take the image of a representative
and remove projective summands, or compose representatives of
the factorization with the indicated Z. In particular l is
subadditive on sums of maps and l(1_M)=|M| by Krull–Schmidt.
The two growth rates

    γ₊(u)=limsup l(Ω^n u)^{1/n},      γ₋(u)=limsup l(Ω^{−n} u)^{1/n}

are invariant under **any** triangle equivalence of such
stable categories. In fact object sizes are comparable
by fixed positive factors. In a stable triangle the middle
size is at most the sum of the two outside sizes, since
a stable triangle is represented by a short exact sequence,
and one can split off projectives in the outside terms.
Apply this bound to composition series, using the images
of the finitely many simple modules. Use the inverse
equivalence for the reverse bound. Taking the minimum on
factorizations proves the comparison on l, and the triangle
equivalence commutes with syzygy.

## 2. The second rate and the quotient

Use the R and constants λ>B>1 of
[the syzygy theorem](2026-12-24-145429-every-module-in-the-exceptional-category-has-nonconvergent-syzygies.md#1-statement)
for the finite-dimensional algebra C with test module Y.
Write 𝒲⁺ for the stable subcategory of all objects with
forward growth below λ. Its nonzero objects have forward
rate B, and all other nonzero objects have forward rate λ.
Both rates occur: the lift of the regular module C and
the marked simple give examples. Reduction gives the exact
functor

    π:𝒲⁺ → 𝒟_Y={X∈Dᵇ(C-mod) | RHom_C(X,Y) bounded}

from [the prescription theorem](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#3-all-stable-objects-with-a0).
Let u:M→N be a morphism of 𝒲⁺ and f=πu. Then

    f=0     ⇔     γ₊(u)<B     ⇔     l(Ω^n u)/B^n → 0.                  (1)

For f≠0 the ratios in (1) are bounded above and bounded
away from zero for large n. For f=0 they go to zero
exponentially, with a common exponential bound up to
a multiplicative constant depending on the map.

It follows that the ideal of maps with rate below B
inside 𝒲⁺ is square-zero. The additive quotient by it
is precisely the category of pairs (X,ξ) with the
intertwining rule of
[the functional theorem](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#1-a-category-of-pairs).
The zero-functional objects there give a full copy of
𝒟_Y. We do not need to single out that copy intrinsically
to obtain invariance of the category of pairs.

## 3. The maps that can be represented on a small summand

Suppose πu=0. The exact sequence on tails in
[the calculation of maps](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#4-lifting-maps-and-identifying-the-two-sided-objects)
says that u has a representative with only entries from
DA, using A=K⊗C in the construction. Its class can be
taken from

    D Hom_{Dᵇ(C-mod)}(πN,πM[−1]).

We need the size of the representative in every late
projective term, including for nonzero functionals on
the two objects. Use [the small summand construction](2026-12-24-145429-every-module-in-the-exceptional-category-has-nonconvergent-syzygies.md#3-a-representative-of-the-functional-on-a-small-summand)
with the two different resolutions L_M,L_N of πM,πN
in place of L there, and the following change of degree.
Take a finite-support cocycle β:L_M→νL_N of degree **one**
representing the desired functional by the trace pairing.
Then t⊠β_Q⊠β in the notation there has degree zero and
is a cocycle on the negative tail. Under the pairing
against 1⊠1⊠h of degree −1 it gives the desired value,
up to the common choice of trace sign. Indeed the
differential hits only t, with value β_P, and the two
fixed factors pair to one. The degree-one perturbations
on the two objects make no difference, since products
of entries in DA are zero. The tail description thus
gives an actual representative of u up to homotopy on
minimal projective tails.

In degree −n this representative is supported on projective
summands of total size O_u(r^n) for a fixed 1<r<B, as
in that proof. Only the resolution of the first simple
S' can have growing indices in the supported summands.
Passing to the last cokernels in a tail gives a map
representing Ω^n u. Its rank is at most the same bound,
giving this direction of (1).

## 4. Detecting every remaining map by high Ext

There is an explicit formula here. Use K,S from the
construction, K₀=K/rad K on the left, and i for
inflation from A to R. Then

    β = lim B^{−n} dim Extⁿ_K(S,K₀) > 0

by the convergence of projective classes in
[§§2–4 of the syzygy theorem](2026-12-24-145429-every-module-in-the-exceptional-category-has-nonconvergent-syzygies.md#2-choosing-the-isolated-simple).
Indeed those of the K-resolution are obtained already
by induction from the tensor product with the universal
resolution, with a nonzero term from degree zero of the
other factor. For every bounded finite C-complex Z let

    D_Z = i(K₀ ⊠ Z).

The following ranks use precomposition and maps in
the indicated bounded derived categories. Then

    lim B^{−n} rank Hom_{Dᵇ(R)}(u,D_Z[n])
        = β ∑_{j∈ℤ} B^{−j} rank Hom_{Dᵇ(C)}(f,Z[j]).                 (2)

The expression on the left is well-defined in high degrees
for stable u. The sum on the right is bounded below in
its indices. The positive tail converges by the bound
O_Z((dim C)^j) on the dimensions of the groups up to a
factor depending on the fixed source. To see this bound
resolve the source, using free covers over C on the tail.

By derived adjunction the map on the left is computed on
the reductions A⊗ᴸ_R M and A⊗ᴸ_R N. In D_sg(A) these are
S ⊠ πM and S ⊠ πN and the map corresponds to 1 ⊠ f.
For fixed Z every perfect cone is invisible to maps
into (K₀ ⊠ Z)[n] for n sufficiently large depending on
that cone. Use common roofs for these finitely many
identifications and the equality of the two arrows
in the quotient. Thus the high ranks are exactly those
from 1 ⊠ f. The tensor product of resolutions and the
ordinary Künneth formula give the sum over j≤n with
coefficient dim Ext_K^{n−j}(S,K₀). After scaling by B^n
the bound above permits passage to the limit, proving (2).

If f≠0 use Z=πN. Already j=0 contributes positively
by applying precomposition to the identity. Fix a positive
integer h above all cohomology degrees of D_Z plus one.
Dimension shifting identifies the rank on the left before
normalization at n+h with that of

    Hom_{Dᵇ(R)}(Ω^n u,D_Z[h]).

This map factors through the derived Hom from any module
through which Ω^n u factors stably. The latter space has
dimension at most a constant times the module size by
the finite list of simples and exact sequences. This
gives the required positive lower bound on l(Ω^n u)/B^n.
The upper bound follows from the sizes of the two objects
in the syzygy theorem. This finishes (1).

The same calculation also shows why the test target Z
in (2) ranges over complexes. For a general derived map
one cannot assume a nonzero action on the cohomology
modules. Precomposition on its own target always sees it.

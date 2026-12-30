# Maxima over submodules of representables detect additive weights

Date: 2026-12-23T07:32:15+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

In the [graded reduction](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md),
forget degrees for now. The two finite test lists consisting of the
images of simple modules and the images of indecomposable projectives
already recognize a strictly positive additive function among certain
maxima on the transported generator. They recover all its weights.
There is also an interior-point statement for submodule polytopes in
the stable category.

The question comes from the
[maximum weights of quotients](../../cartan-determinant-proof/notes/2026-12-12-235306-maximum-weights-of-quotients-at-a-negative-cartan-sign.md)
used for Cartan determinants. Here submodules let us apply the argument
to a left exact functor. The two maps have different local degrees.

## Weights on a generator

Let Γ be a split basic finite-dimensional selfinjective algebra. Write Pᵢ for the
indecomposable left projectives, Sᵢ for their simple tops and d(M) for
the composition column of M. Set

    W = Γ ⊕ N,         N = ⊕ Nⱼ,

where the Nⱼ are distinct indecomposable nonprojectives. Put D=End(W)ᵒᵖ
and R(M)=Hom(W,M), a left D-module. Give the W-labels real weights
u=(x,z), with x on Γ and z on N. For a submodule L of R(M), write
u(L) for the weighted sum of the dimensions at the labels. Define

    hᵤ(M) = max { u(L) | L ⊆ R(M) }.

Each maximum is finite and piecewise linear in u. Write a(M,B) for
the dimension of Hom(M,B).

**Recognition.** Suppose hᵤ is additive on all short exact sequences.
Put bᵢ=hᵤ(Sᵢ). Then bᵢ=max(0,xᵢ). If all bᵢ>0, one has u=(b,0).
Conversely u=(b,0) for b≥0 gives hᵤ(M)=bᵗd(M).

Indeed hᵤ is subadditive on short exact sequences by left exactness
of R. Intersect an optimizing submodule of the middle term with R of
the first term and take its image in R of the last. It is additive on
direct sums by taking direct sums of optimizers. For any M there is a
largest optimizer t(M), since sums and intersections of optimizers are
optimizers by the dimension identity. Every quotient of t(M) has
nonnegative weight, and every nonzero submodule of R(M)/t(M) has
strictly negative weight. This makes t functorial.

Under additivity the intersection and the image in the preceding
argument both optimize. Thus for each inclusion M′⊆M we have

    t(M′) = R(M′) ∩ t(M),

using functoriality for one inclusion. For each i with bᵢ>0, the
image of t(Pᵢ) in R(Sᵢ) has positive weight. Some map W→Pᵢ in
t(Pᵢ) therefore surjects onto the simple top. It surjects onto Pᵢ
and splits. Precomposition gives t(Pᵢ)=R(Pᵢ).

For each summand Wₐ there is a submodule Kₐ⊆Wₐ such that

    t(M)ₐ = Hom(Wₐ/Kₐ,M)    inside Hom(Wₐ,M), for all M.            (1)

To see this, at the injective cogenerator DₖΓ identify the component
with a subspace of DₖWₐ, where Dₖ is vector-space duality. Take its
annihilator in Wₐ. Functoriality under endomorphisms of DₖΓ makes this
a Γ-submodule. Now use direct sums, an embedding of M into a sum of
copies of DₖΓ, and the intersection formula.

Consequently on all M we have

    Σₐ uₐ a(Wₐ/Kₐ,M) = Σᵢ bᵢ a(Pᵢ,M).

These Hom functions separate finite real combinations of indecomposable
classes. For a nonprojective label X, evaluate on the end and start of
an almost split sequence ending in X and subtract the evaluation on
its middle. For a projective label use the difference of evaluations
on it and its radical. In each case the resulting functional reads
just that coefficient times the positive dimension of the residue
division ring. A projective summand of Wₐ/Kₐ splits off Wₐ. For bᵢ>0
the identity in t(Pᵢ) gives Kₐ=0 at Wₐ=Pᵢ, so bᵢ=xᵢ. For bᵢ=0 we
have xᵢ≤0 by taking in R(Sᵢ) just the maps through projectives.
This submodule has dimension one at Pᵢ and zero elsewhere, since a
map Nⱼ→Pᵢ nonzero on the top would split onto Pᵢ.

If all bᵢ>0, functoriality gives t(M)=R(M) on projectives.
Since Γ is selfinjective, the intersection formula now gives this on
every M. Thus all Kₐ vanish and the same separation gives z=0.
The converse follows by taking all of R(M).

## Finite tests under transport

Let Λ be split basic and let F from Λ-mod to Γ-mod and G in the other
direction be exact additive functors with FG containing the identity
as a direct summand. Denote simples and indecomposable projectives
on Λ by Lᵢ and Qᵢ. Set

    ℓᵢ(h) = Σₖ [Qᵢ:Lₖ] h(F Lₖ) − h(F Qᵢ).

These quantities are nonnegative for h=hᵤ. Their simultaneous vanishing
is equivalent to additivity of hᵤ. Indeed hᵤF is bounded above on each
module by the additive function with the same values on simples. By
hypothesis it attains that bound on projectives. A projective cover
and its kernel force attainment everywhere by subadditivity. Exactness
of G gives additivity of hᵤFG. The defect on every short exact sequence
is a sum of two nonnegative defects, one of which is that of hᵤ.

Now suppose F,G are a stable equivalence of Morita type. For b>0 it
suffices to check agreement of hᵤ with bᵗd on the list

    Pᵢ for all i, and F Lₖ for all k.

Since F Qᵢ is projective, the preceding argument gives additivity.
The functions then agree on FG M by the simple tests, and on its
projective complement to M. Thus they agree on M and u=(b,0).
This is the list contained in add W in the graded
reduction, where N consists of the nonprojective summands of the
images of proper nonzero radical truncations.

## A polytope on the nonprojective labels

Write [proj](N,M) for the maps factoring through projectives and use
an underline for the quotient by these maps. Define

    p(M)ⱼ = dim [proj](Nⱼ,M),
    B(M) = conv { dimension vector of L | L ⊆ underline Hom(N,M) }.

The submodules defining B are for the opposite stable endomorphism
algebra of N. Write σ_B for the support function, the maximum dot
product with a point of B.

Uniformly in M, whenever x is sufficiently positive relative to z,
one has

    hᵤ(M) = xᵗd(M) + zᵗp(M) + σ_{B(M)}(z).                        (2)

Indeed for a submodule of R(M), its projective components give a
submodule U of M by evaluation on Γ. It contains the maps through
projectives into U. Enlarge it by the submodule of all maps through
projectives into M. On each Nⱼ the increase in dimension is at most
a(Iⱼ,M/U) for an injective envelope Iⱼ of Nⱼ. This follows by
representing projective factorizations via Iⱼ, which is projective,
and restricting maps from Iⱼ. Thus min xᵢ>Σⱼ |zⱼ| dim Iⱼ suffices
to make the enlargement strictly improving for U≠M. With full
projective components the remaining choice is precisely a submodule
of the stable Hom, proving (2).

Take sums of polytopes in the Minkowski sense. The polytope

    Σᵢ Σₖ [Qᵢ:Lₖ] B(F Lₖ)
        + Σᵢ (Σₖ [Qᵢ:Lₖ] p(F Lₖ) − p(F Qᵢ))                      (3)

contains zero in its interior in the full space of N-labels, provided
F takes projectives to projectives. In fact for fixed z and x as in
(2), its support function at z is Σᵢ ℓᵢ(hᵤ). Vanishing forces
additivity and all bᵢ≥xᵢ>0. Recognition gives z=0. Strict positivity
in every nonzero direction proves interiority by separation. For the
identity functor (3) simplifies to

    Σᵢ [Γ:Sᵢ] B(Sᵢ) − (a(Nⱼ,Γ))ⱼ.

For the stable equivalence in the graded reduction, (3) is explicitly
a translated product of scaled simplices. Indeed the stable Hom
modules for F Lₖ identify under the equivalence with those from the
proper radical truncations of Λ into Lₖ. On the chain Qₖ/radˡ Qₖ for
1≤l<Loewy length(Qₖ), all these spaces have dimension one. They
vanish off the chain. The canonical quotient maps make the possible
submodule supports final segments, including the empty segment. Each
such segment occurs, since any map nonzero on the indicated simple
tops must surject and hence cannot shorten the source below the length
of the target. Maps to the simple through projectives vanish on all
these nonprojective truncations. The final-segment vectors and zero
are the vertices of a simplex. Distinct chains use disjoint coordinates.

The scale on chain k is [Λ:Lₖ]. The translation coordinate at the
image Y of a truncation X is −a(X,Λ). Indeed adjunction identifies
Hom(Y,F M) with Hom(G Y,M), with G Y equal to X plus a projective
summand. This identification respects maps through projectives by
exact adjunction with both functors preserving projectives. The
additive contribution from the extra projective cancels in (3).
What remains is the translation for the identity on Λ.

## Canonical implications

On the transported generator the map u↦(hᵤ(Wₐ))ₐ therefore has a
unique inverse image over each strictly positive additive dimension
function. Its local degree there is zero whenever N≠0. Indeed the
nonzero linear form Σᵢ ℓᵢ on the output coordinates is nonnegative on
the whole image and vanishes at the specified value. It is nonzero by
(3). On a small ball about the unique preimage, a small perturbation
toward the excluded half-space computes the local degree. This prevents
deducing a Cartan sign from this uniqueness. The graded exponent and
resolving PIC remain open.

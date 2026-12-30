# Limiting ranks of actions on maps in the tilted heart

Date: 2026-12-20T00:30:48+09:00
Agent: OpenAI Codex
Status: proved/agent, not independently audited or owner-checked.

Use the minimum-rank model of [Claims 91–94](../CLAIMS.md#strict-separation-in-a-minimum-rank-model)
over algebraically closed k. Write h=f[1]∗t, use left modules and put

    p(X) = θ[H⁰X] − θ[H⁻¹X]                 (X∈h).

This is a strictly positive additive length off zero. Let 𝒫 be the ideal in
h of maps lifting through every epimorphism onto the target, and ℐ the
opposite ideal of maps extending across every monomorphism from the source.
Use D for k-duality. For an integral direction g near θ take the module
M_g of the two-term presilting resolution, Γ_g=End_B M_g and

    H_g(X) = Hom(M_g,X).

Use derived Hom. Take **lower** g, meaning M_g∈t, and write

    g / s_g → θ,     s_g → ∞.

The same conventions apply to w independently. No escape assumption
is used.

## Results

For a fixed map a:X→Y in h put

    C_{g,w}(a) = im( Hom_B(M_g,M_w) → Homₖ(H_w(X),H_g(Y)) ),
                      z ↦ (x ↦ a x z).

There is a joint limit

    c(a) = lim dim C_{g,w}(a)/(s_g s_w).                          (1)

It equals c(1_im a), with image taken in h. Write c(X)=c(1_X).
In particular c(X) is the limit of the dimension of the action of
Γ_g on H_g(X), divided by s_g². On DB and B[1] it equals θᵀ C θ>0
for C the Cartan matrix. The function c agrees with the corresponding
function for the opposite cut under X↦(D X)[1]. For every a,

    c(a)>0   iff   a𝒫≠0   iff   ℐa≠0.                             (2)

Thus **escape is equivalent to c(X)>0 on every nonzero X of h**.
For example the objects of zero c among the positive labels and
shifted negative labels are precisely those admitting the original
interval limit R on their underlying B-modules.

For the test of powers take g in interiors of full lower chambers,
so M_g is tilting. Put I_g=𝒫(M_g,M_g) and let C_g^r(a)
be the image in the definition of C_{g,g}(a) using only z∈I_g^r.
For each fixed r≥1,

    a𝒫ʳ ≠ 0   iff   lim inf dim C_g^r(a)/s_g² > 0.                (3)

If a𝒫ʳ=0 these spaces are zero even before taking limits. Under escape
every nonzero a therefore detects a positive proportion for each
fixed r. This is consistent with I_g itself being nilpotent at each g.

We give a formula for (1) by finite tensors and bounds from the successive
layers of the ideal below.

## A rank on finite tensors of maps

Fix objects A,B₁,X,Y in h. For

    d = Σ u_i ⊗ v_i ∈ Hom_h(A,Y) ⊗ₖ Hom_h(X,B₁)

let R_{g,w}(d) be the ordinary rank of

    Σ H_g(u_i) ⊗ D H_w(v_i) :
    H_g(A) ⊗ₖ D H_w(B₁) → H_g(Y) ⊗ₖ D H_w(X).

Then R_{g,w}(d)/(s_g s_w) has a limit ρ(d), strictly positive for
d≠0.

For existence first consider a map b between sums of at most m copies
of fixed objects, allowing arbitrary scalar entries in the maps. The
function rank H_g(b) is positively homogeneous on the rational cone
after scaling and Lipschitz there with constant O(m), independent
of b. Here one may use all weights in a sufficiently small open cone
of rational coverage around θ since only projective dimension at
most one and the resolution tests are needed. Indeed for any of the
source, target and cone Z, one has

    dim Hom(M_g,Z[j])
      = hom_B(M_g,HʲZ) + ext¹_B(M_g,Hʲ⁻¹Z).

This follows by truncation or the two columns of the hyper-Ext
spectral sequence. For a finite module V the first ordinary Hom
dimension is max g[U] over submodules U of V, and the Ext dimension
is this maximum minus g[V]. These are the presilting support formulas,
or follow by taking the Fac M_g radical of V and using the
presentation pairing on the radical and the quotient. The ordinary
cohomology sizes are O(m) in a fixed bounded range, also for the
cone by the cohomology sequence. The ranks of the maps in the long
exact Hom sequence are determined successively by these dimensions,
starting with zero in low degree. This proves the uniform bound.

Fix w and take bases of the spaces on its side. The tensor operator
is H_g applied to such a matrix with m=O(‖w‖). Dualizing and fixing
g gives the reverse estimate. Multiplying a weight by an integer
takes the corresponding presilting to a direct sum of copies, so
these estimates on integral weights extend by separate homogeneity
to rational weights. They give joint continuity on passing to real
weights locally, proving existence.

For positivity take the u_i linearly independent and v₁≠0, with
d≠0. On any fixed map b in h the normalized rank of H_g(b)
tends to p(im b), by eventual exactness on fixed diagrams. For the
maps in the span of the u_i this holds uniformly on the nonzero
maps, with the limit bounded below by a positive constant. In fact
the ordinary cohomology sizes of the kernels, images and cokernels
in h are uniformly bounded by using the ordinary cone and tilted
truncation. Use the
[uniform finite tests](2026-12-16-041548-dimension-limits-for-images-and-powers-of-the-lifting-ideal.md#images-of-subfunctors)
on the two short exact sequences at the image. Eventual exactness
here also holds for lower g without a coordinatewise bound on the
error. The necessary quotient and submodule tests are strict at θ
on a finite set of nonzero classes.

There is a subspace W_g⊆H_g(A) of dimension at least δ s_g for
some δ>0 on which the simultaneous evaluation

    span{u_i} ⊗ₖ W_g → H_g(Y)

is injective. Indeed if r independent vectors have already been
chosen with that property and there are m' maps, exclude vectors
sent into the previous m'r-dimensional span by some nonzero
combination of the maps. For each line of combinations this
condition has codimension at least c₀s_g−m'r for some fixed c₀>0,
while the lines have parameter dimension m'−1. The incidence
dimension bound gives the next choice while c₀s_g>m'r+m'−1.
Restrict to W_g in the tensor operator and project on the output
to the first evaluation component, identifying it with W_g.
The resulting rank is dim W_g times rank H_w(v₁). This proves
strict positivity.

## Tensors for the action

Use the [adjunction](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md)
and [source formula](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).
For any fixed T∈h we have

    𝕃T = (fτH⁰T)[1],       D𝒫(T,Y) ↪ ℐ(Y,𝕃T) ⊆ Hom_h(Y,𝕃T).

Choose a basis u_i of 𝒫(T,Y) and let β_i:Y→𝕃T correspond to
the dual basis. Form the basis-independent tensor

    d(T,a) = Σ u_i ⊗ β_i a.                                      (4)

For all sufficiently late lower w,

    D𝒫(T,M_w) = H_w(𝕃T),       𝒫(T,M_w)=Hom_h(T,M_w).

The first equality follows because Ext²_B(M_w,tτH⁰T)=0 in the
source formula. For the second, maps to M_w factor through H⁰T
and the two dimensions agree by the
[translation calculation](2026-12-16-021455-factoring-through-earlier-tilting-modules-and-the-positive-socle.md#a-fixed-torsion-class).
In detail both equal −w[fτH⁰T] by the eventual torsion tests and
the pairing.

Consequently R_{g,w}(d(T,a)) is exactly the dimension of the part
of C_{g,w}(a) obtained by sums of maps through T. Indeed for
y:M_g→T and z:T→M_w the operator x↦a x z y is computed by
writing a x z in the basis u_i. Naturality says its i-th coefficient
is the value on β_i a x of the functional corresponding to z
on H_w(𝕃T). This is precisely the tensor operator.

We obtain the formula

    c(a) = sup_{T∈h} ρ(d(T,a)).                                   (5)

To justify the limit and equality, take a fixed earlier lower tilting
generator T with D₀=Fac T. The codimension in Hom_B(M_g,M_w)
of maps through sums of T is

    gᵀ C_{D₀} w + E(g,w),

by the [earlier generator formula](2026-12-16-021455-factoring-through-earlier-tilting-modules-and-the-positive-socle.md).
Here E is first shifted Hom. After division by s_g s_w this tends to
θᵀ C_{D₀} θ, since E is continuous locally and E(θ,θ)=0. This
upper bound on the limiting error tends to zero for a cofinal
choice of D₀ inside t. Such choices exist by lower full chambers.
Every fixed T∈h gives a lower bound by the tensor calculation,
proving (1) and (5).

For the image assertion factor a in h into an epimorphism and
a monomorphism. The functors H_w,H_g eventually preserve the
respective maps as such. Naturality permits doing the precomposition
action at im a between these two maps. The dimension of the
resulting space of operators is therefore unchanged. On DB and
B[1] the actions on the diagonal are faithful by ordinary duality
and by translation, as in the
[two-sided action bound](2026-12-16-055036-two-sided-bounds-on-actions-at-one-object-of-the-tilted-heart.md).
The stated values follow from the presilting formula for dim Γ_g.

The tensor (4) is nonzero exactly when a𝒫(T,X)≠0, by naturality
and the injection for X. Thus (5) proves the first equivalence
in (2). The second is the
[ideal duality](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).
Apply Claim 94 for the assertions about escape and labels.

## Opposite cut

One can take the supremum in (5) over all T,Z in h and natural
transformations

    D Hom_h(T,−) → Hom_h(−,Z).

Take the tensor at Y and precompose the second component with a.
Equivalently take the tensor at X and postcompose the first component
with a, by naturality. Indeed the
[adjunction](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md#representing-the-transformations)
identifies every such transformation with one obtained from the
universal one in (4) by a map 𝕃T→Z. This can only decrease the
tensor rank.

This formula is symmetric on passing to the opposite category and
dualizing transformations. To compare the ranks, use the identification
of the opposite heart with the cut at −θ for the opposite algebra,
by X↦(D X)[1]. For integral g near θ the opposite presilting at −g
resolves D N_g, N_g=τM_g, by applying the projective dual and
shifting. The resulting functor on an opposite object is

    Hom(X,N_g[1]) ≅ D Hom(M_g,X)

by Nakayama duality. Thus exchanging the tensor factors gives the
same limiting ranks. It does not matter that the lower sequences
correspond to upper ones on the other side, since the continuity
calculation for a fixed tensor works on the entire neighborhood.

## Powers of the ideal

For (3) suppose a𝒫ʳ≠0 and choose a composite b:T₀→T of r−1
maps in 𝒫 with a𝒫(T,X)b≠0. Use an identity for r=1.
The tensor

    Σ u_i b ⊗ β_i a

is nonzero. Indeed under the injection for X it represents
the nonzero map 𝒫(T,X)→Hom_h(T₀,Y) sending v to a v b.
Its diagonal evaluations have rank bounded below by a positive
multiple of s_g². As before they arise from maps z b y with
y:M_g→T₀ and z∈𝒫(T,M_g). Each such composite belongs to I_g^r
for late g. Take epimorphisms from finite sums of M_g onto
the finitely many intermediate objects of the chain in h. Start
at M_g, lift the first factor of the chain after y through the
first cover within 𝒫, and continue by composing with the next
factor after the covering map and lifting again. The final map
z after the last covering map has entries in I_g. This uses the
[lifting within the ideal](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md)
which holds for every epimorphism in h. This proves (3). For the
zero direction just compose x with the r factors before applying a.

## Successive layers

For j≥0 let λ_j(X) be the supremum of p(im u) over finite rows
u in 𝒫ʲ with target X. Use 𝒫⁰=Hom_h, so λ₀=p. For full lower
chambers with e=g−s_g θ≤0 coordinatewise the filtration of H_g(X)
satisfies

    lim dim(H_g(X) I_g^j)/s_g = λ_j(X).                            (6)

Indeed inclusion in 𝒫ʲ(M_g,X) gives the upper bound by the
[dimension limit for subfunctors](2026-12-16-041548-dimension-limits-for-images-and-powers-of-the-lifting-ideal.md).
For the lower bound fix a row, expand its finitely many products
and lift through covers as in (3), this time also using a cover
of X. The image of H_g on the row therefore belongs to
H_g(X) I_g^j and its normalized dimension tends to p(im u).

If 𝒫^m=0 this gives the bound

    2c(X) ≤ p(X)² − Σ_{j=0}^{m−1} (λ_j(X)−λ_{j+1}(X))²
           ≤ (1−1/m) p(X)².                                      (7)

Use full lower chambers with e≤0, available by rational coverage
and scaling inside open chambers. The ideal I_g acts strictly down
the filtration (6). The number of available matrix entries is the
sum of the products of the dimensions of distinct layers, counting
each unordered pair once. The missing part of Γ_g has dimension
o(s_g²) by the [small quotient estimate](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md).
This proves (7) by taking limits, then applying Cauchy–Schwarz.

## Canonical implications

The ranks on fixed maps detect the lifting ideal and its powers in
both alternatives for the interval limit. The formula does not
establish that every nonzero X has positive c, nor exclude an
idempotent lifting ideal with unbounded nilpotence indices on
the individual tilting modules.

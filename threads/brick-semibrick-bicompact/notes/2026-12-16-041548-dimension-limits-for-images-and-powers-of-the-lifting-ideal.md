# Dimension limits for images and powers of the lifting ideal

Date: 2026-12-16T04:15:48+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k with strict separator θ for the cut (t,f).
In the small heart h=f[1]*t put

    p(X) = θ[H⁰X] − θ[H⁻¹X].

It is additive on short exact sequences and positive on nonzero
objects. Write 𝒫 for the ideal of maps lifting through every
epimorphism onto their target. Use the
[lower choices](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md)
g=sθ+e integral with s>0, ‖e‖/s→0, e≤0 coordinatewise. Thus
M_g∈t, the presilting of class g is a resolution of M_g of
length at most one and its Nakayama image is N_g[1], N_g=τM_g.
We specify when g must lie in the interior of a full chamber.
Write hom and ext for dimensions over k.

## Images of subfunctors

For any k-linear subfunctor J of Hom_h(−,X) we have

    lim dim J(M_g)/s = sup p(im u) =: λ(J) ≤ p(X),                (1)

where u runs through finite rows of maps in J and images are
in h. This gives a valuation on the subfunctors, with
λ(J+J')+λ(J∩J')=λ(J)+λ(J'). It preserves directed suprema and
vanishes only on the zero subfunctor.

In fact for each fixed Z∈h we eventually have

    hom_h(M_g,Z) = g[H⁰Z] − g[H⁻¹Z],     Ext¹_h(M_g,Z)=0.        (2)

Indeed Hom_B(M_g,H⁻¹Z)=0 and H⁰Z belongs to Fac M_g eventually
by strict positivity on all its nonzero quotients. Use the
presentation pairing, projective dimension at most one and
the cohomology sequence. These assertions hold uniformly if
the two cohomology dimensions are bounded, since there are only
finitely many possible quotient classes to test.

It follows that the image on Hom_h(M_g,−) of any fixed row u
has dimension asymptotic after division by s to p(im u). This
gives the lower bound. For the upper bound let Z_g be the image
of a row consisting of a basis of J(M_g). Then H⁰Z_g belongs to
Fac M_g by right exactness on h and H⁻¹Z_g embeds in H⁻¹X.
Consequently (2) holds at Z_g even though Z_g varies with g.
Writing |−| for ordinary dimension, we obtain

    dim J(M_g)/s ≤ hom_h(M_g,Z_g)/s
                 ≤ p(Z_g) + ‖e‖∞ |H⁻¹X|/s.

Here we used e≤0 only for the H⁰ term. This proves (1).
The valuation identity follows by evaluating at M_g, and
continuity on directed unions by the finite rows in (1).

For a fixed J, let a vary over Hom_h(X,Y) with Y fixed. The limit
in (1) for aJ is uniform in a. To see this, for each fixed row u
the functions rank Hom_h(M_g,a u)/s converge uniformly to
p(im(a u)). Indeed the kernel, image and cokernel in h of a map
between fixed objects have bounded ordinary cohomology dimensions.
Take the cone, whose ordinary cohomologies are bounded by the
endpoints, and truncate in the tilted heart by the ordinary
torsion decomposition in degree −1. Use (2) on the two resulting
short exact sequences. The ranks before taking limits are lower
semicontinuous for the Zariski topology, hence so is p(im(a u)).
For any real number c the locus λ(aJ)>c is the union over u of
the opens p(im(a u))>c, so a finite subfamily suffices by
Noetherianity. Take finitely many thresholds in a fine mesh in
[0,p(Y)] and concatenate all the rows obtained. The resulting
single row approximates λ(aJ) uniformly from below to within the
mesh size. The preceding upper estimate with Y is uniform as well.

## Powers and the first defect

For r≥1 put λᵣ(X)=λ(𝒫ʳ(−,X)). For a:X→Y the rank of
postcomposition by a on 𝒫ʳ(M_g,X), divided by s, tends to
λᵣ(im a), uniformly on each fixed space of maps. This follows
because 𝒫ʳ sends epimorphisms in its last argument to surjections
by the [lifting argument](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md).
It also preserves monomorphisms there, so λᵣ is superadditive on
short exact sequences. The same reference gives

    p(X) − λ₁(X) = lim hom_{Dᵇ(B)}(X,(tN_g)[1])/s.                (3)

Indeed D𝒫(M_g,X) is the image of Hom(X,N_g[1]) in
Hom(X,(fN_g)[1]), and Hom(X,fN_g)=0.

Write b for the [common limiting weight](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md)
of the regular modules of the original interval limit R. Then

    [tN_g]/s → b.                                                  (4)

To check the i-th coordinate take X=B e_i[1] in (3). In the
large heart the sum of images for 𝒫 into X is (R/B)e_i, by
projection from B[1] in the lifting argument. This is the directed
union of the (A_j/B)e_i, where A_j are the finite interval images
in R. Indeed A_j belongs to f on the left, A_j/B belongs to t
and the inclusions give subobjects in h of B[1]. The finite row
images in (1) and these subobjects are cofinal among themselves
by finite presentability in Ind h. Thus λ₁(X) equals the supremum
of θ[(A_j/B)e_i], giving (4) by the regular weight formula.
In particular b=0 implies λ₁(X)=p(X) for every X, since for fixed
X the numerator in (3) is bounded by a constant times |tN_g|.

## Products in a single endomorphism algebra

Now restrict g to interiors of lower full chambers. Set
Γ_g=End_B(M_g), I_g=𝒫(M_g,M_g), q=θᵀ C θ>0 for the Cartan
matrix C of B in basic coordinates. Then for every fixed r≥1,

    𝒫ʳ≠0  ⇔  lim inf dim I_gʳ/s² > 0.                            (5)

Moreover if b=0 then

    lim dim I_gʳ/s² = q = lim dim Γ_g/s²                           (6)

for every r. All the I_g are nilpotent. The powers here are
taken in Γ_g, so (5) and (6) concern products through the one
chosen M_g.

For (5) only the forward direction needs proof. Choose a fixed
composite δa≠0 with a a composite of r−1 maps in 𝒫 and δ in
𝒫. For r=1 take a to be an identity. We may suppose every
object of the diagram belongs to t. Indeed each receives an
epimorphism in h from a sum of copies of a sufficiently late
fixed lower tilting generator. Precompose the arrows by the
source covers and lift to the target covers in 𝒫. The resulting
composite is nonzero by the initial epimorphism.

Write a:Y→T. For all sufficiently late g the space

    Hom_B(T,M_g) a Hom_B(M_g,Y)                                    (7)

of sums of composites lies in I_gʳ. In fact every map T→M_g
is in 𝒫 by the [translation dimension formula](2026-12-16-021455-factoring-through-earlier-tilting-modules-and-the-positive-socle.md)
and the [source test](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).
For the latter comparison use Ext²_B(M_g,tτT)=0. Starting at the
right of (7), lift through covers by sums of M_g at the r−1
intermediate vertices after the first factor in 𝒫 is applied,
always lifting in 𝒫. The last arrow into M_g then also gives
entries in I_g. This proves the inclusion, including when r=1.

Put U=im_B a and let D_g be the space of restrictions to U of
Hom_B(T,M_g). It has dimension at least c s for some fixed c>0.
Indeed, writing 𝕃X=(fτH⁰X)[1] as in the
[adjunction](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md), the translation formula gives

    lim dim D_g/s = p(𝕃T) − p(𝕃(coker_B a)) = p(im_h 𝕃a).

For the last equality the cokernel in h has H⁰ equal to the
ordinary cokernel and 𝕃 is right exact. Also 𝕃a≠0, since
precomposition by a is nonzero on 𝒫(T,−) by δ. Use the
natural inclusion D𝒫(T,−)↪Hom_h(−,𝕃T) of the adjunction.

Let A_g=a Hom_B(M_g,Y) regarded as maps into U. For each nonzero
linear form ξ on U the dimension of ξ A_g is at least c' s
uniformly for some c'>0. Indeed take K the largest B-submodule
of Y in ker(ξ a). Maps from M_g into K land in tK. Thus

    dim ξ A_g = hom_B(M_g,Y) − hom_B(M_g,tK) = g[Y/tK]

by uniformity in (2). This is bounded below as asserted by the
finitely many classes of nonzero quotients of Y.

Starting with D_g choose an output linear form on M_g nonzero
on the image of some map of the current space, and replace that
space by the subspace killed by this form. Each step loses at
most |U| dimensions, and on the corresponding product space
with A_g the form has image of dimension at least c' s. The
next product space lies in its kernel. Summing these losses
gives dim D_g A_g ≥ c' s dim D_g / |U|. This proves (5).

For (6), b=0 forces escape by Claim 89. Hence 𝒫ʳ=𝒫 for all
r≥1 by the adjunction note, and λᵣ=p by (3) and (4). Fix an
earlier lower tilting generator L and put D=Fac L. For r≥2 and
any ε>0 choose a fixed finite row u in 𝒫ʳ⁻¹ into L with
p(im_h u)>p(L)−ε. Its image on Hom_h(M_g,−) has codimension
at most (ε+o(1))s in Hom_B(M_g,L). Postcomposing this image
by Hom_B(L,M_g) gives maps in I_gʳ by the lifting used for (7),
applied to finitely many factorizations. Since hom_B(L,M_g)/s
has a finite limit, letting ε decrease to zero shows that
modulo I_gʳ the maps through add L have dimension o(s²).
By the [earlier generator formula](2026-12-16-021455-factoring-through-earlier-tilting-modules-and-the-positive-socle.md) we obtain

    lim sup dim Γ_g/I_gʳ / s² ≤ θᵀ C_D θ.

The right side tends to zero as D tends up to t. This proves
(6) for r≥2, hence also for r=1. Use opposite modules for all
the corresponding upper assertions.

These results sharpen the nilpotence test. They still allow
the indices to grow with g.

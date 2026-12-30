# A resolution of the Grothendieck groups of wide subcategories by sincere bricks

Date: 2026-12-22T12:27:58+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a nonzero finite-dimensional E-finite algebra over
any field. Regard its wide subcategories of finite modules
as a poset ℒ. Put K(V)=K₀(V) with maps induced by the
inclusions. A brick X in W is sincere in W if every simple
of W occurs in X. Write r(W) for the number of simple types of W.

## The resolution

The following chain groups, with a boundary described below,
give a projective resolution of the covariant functor K on ℒ.

    C_{r−1}(V) = ⨁ ℤ e(X,W),           r≥1,                     (1)

over all W⊆V of rank r and all sincere bricks X of W.
Maps along inclusions keep the generators. In degree zero
identify e(X,Filt X) with X. Augment by X↦[X]_V.
Each generator has boundary supported on **proper** subcategories
of W, with coefficients determined inside W. This works on the
whole poset at once, possibly with infinite direct sums.

In degree one there is a unit triangular choice of signs
and basis within each W for which the boundary is precisely

    X − aU − bV′,                                                (2)

where U,V′ are the two simples in W with multiplicities a,b
in X. Thus the linear relations on brick classes are generated
by pair filtrations, all relations on these by rank-three
wides, and so on. Compare also the
[polynomial relations](2026-12-22-122624-refining-semibricks-and-relations-among-pair-filtrations.md).

For any abelian group D let D_W be the functor supported just
at W with value D. Then for W nonzero,

    Ext^j(K,D_W) = ∏_{X sincere brick of W} D       if j=r(W)−1,
                  0                                 otherwise.   (3)

In particular the projective dimension of K equals **one less
than the largest ordinary support size of a brick** of A.

## Coordinates and taking a subquotient

All the wides here have E-finite module models, the maps on
K₀ are injective and strict inclusion increases rank. Every
wide inside a wide is the full semistable category of some
weight there. We use [Claim 9 and its proof](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
and [descent](../CLAIMS.md#11-orthogonality-and-descent-to-smaller-categories).
Write E_W=Hom(K(W),ℝ). For M∈W set

    h_M(θ) = max { θ[L] : L⊆M in W },           θ∈E_W.

Take the least and greatest subobjects attaining this maximum,
denoted L⁻ and L⁺. They exist by modularity of θ on the
subobject lattice and finite length. Put

    M_θ=L⁺/L⁻,          S_W(θ)=the θ-semistable category in W.

Here semistable means weight zero with all subobjects of
nonpositive weight. M_θ belongs to S_W(θ). The maximizing
subobjects are exactly the preimages inside L⁺ of the subobjects
of M_θ in this category. In particular, for ξ∈E_W,

    h_M(θ+εξ) = h_M(θ) + ε( ξ[L⁻]+h_{M_θ}(ξ|_{S_W(θ)}) )        (4)

for all sufficiently small positive ε. In the same way
M_{θ+εξ} is the result of first taking M_θ, then taking
its corresponding subquotient inside S_W(θ) at the restricted
weight. This uses only finitely many possible subobject
classes. For a fixed θ-semistable object the same finite
test shows that it stays semistable at θ+εξ iff it is
semistable in S_W(θ) for the restriction, for small ε.

Use the free abelian group P(W) of virtual functions generated
by the h_M. The **brick basis** consists of the h_X of bricks
in W. In the expansion of h_M only bricks of length at most
that of M can occur, and all are strictly shorter if M is
nonzero and not a brick. Here length can be ambient ordinary
length throughout.

We recall the argument of
[integral brick coordinates](2026-11-28-122115-integral-brick-coordinates-for-submodule-polytopes.md)
to specify the field and length generality. At a generic
point on a hyperplane of bending, the semistable category
has one simple X, by independence and avoiding all independent
integral equations. By (4) the jump in gradient towards
positive evaluation on X is an integer times [X]. A nonzero
jump for M exhibits X as a subquotient. For M=X the
coefficient on the open stable locus is one. Testing a
longest term proves independence, as each brick is stable
for some weight. For spanning take any finite integral
combination and a longest brick X labeling a nonzero jump.
The coefficient on the relative interior of the stability
cone of X, including zero coefficients, is constant. Indeed
use a finite arrangement subdividing all linearity regions,
and the stability cones of all possible jump labels, finite
by [Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension).
At a generic transverse crossing inside this stable locus
the semistable category has rank at most two with one simple
X. All incident jump labels are semistable there. Any other
label besides the simples would be strictly longer than X,
as it would use both simples. Thus independence of the one
or two classes and summation of gradient changes around the
crossing give constancy across it. Generic paths inside the
stable locus suffice, with the one-dimensional ambient case
immediate. Subtracting that coefficient times h_X leaves only
shorter jumps in place of the X jumps. Repeat over the finite
list. A remaining linear function vanishes by the negative
orthant. This proves the stated brick basis and length bounds.

Factor P(W) by the subgroup generated by functions of objects
missing some simple of W. The result P°(W) is free with basis
the sincere bricks, since the expansion for any proper Serre
subcategory uses just its own brick basis, with the weights
restricted from W. Identify it with the summand in (1)
for W, writing ⟦M⟧_W for the image of h_M.

## Boundary formula

Choose an orientation of each E_W. For a ray θ≠0 with
S_W(θ)=V of rank r(W)−1, let σ(θ)=±1 be the sign in E_W
of θ followed by lifts of a positive basis of E_V. The
restriction to E_V is onto with kernel ℝθ. For r(W)≥2 put

    ∂ ⟦M⟧_W = Σ_θ σ(θ) ⟦M_θ⟧_{S_W(θ)},                          (5)

over those rays. In rank one use the augmentation instead.
The formula is independent of the positive scale of a ray.
There are only finitely many nonzero terms. If M_θ is sincere
in V, its subobject classes in V span K(V) over ℝ by a
composition series. Thus the maximizing face of the convex
hull of the subobject classes in W has dimension r(W)−1.
There are only finitely many resulting normal rays, including
both directions if that hull is itself of this dimension.

The formula descends to P(W) by (4). In any relation of
functions, the corresponding sum of h_{M_θ} is linear, hence
zero by evaluation on the open negative orthant of E_V.
It descends further to P°(W). Indeed if M belongs to a
proper Serre subcategory, any V with M_θ sincere lies inside
that Serre subcategory by taking the composition factors of
M_θ in V. Hence the Serre subcategory must equal V by rank.
The two rays killing V are opposite, both have semistable
category V, and both give M. Their signs cancel.

Orient rank-one weight spaces by positive evaluation.
For r(W)=2, rotating a weight once around the plane, the
changes in the class of the maximizing subobject are the
signed [M_θ], by (4). This uses sign σ(θ) since the positive
transverse motion is tested on the simple of S_W(θ).
The sum is zero, proving compatibility with the augmentation.

## Two successive boundaries

Fix U⊆W with rank r(W)−2>0. In the plane
T=ker(E_W→E_U) orient the circle of rays by the orientation
of E_W followed in the quotient by the specified orientation
of E_U. More precisely a positive basis of T followed by
lifts of a positive basis of E_U is positive in E_W.

Away from finitely many rays consider the following function
on this circle with values in P°(U). Give a ray ω the value
⟦M_ω⟧_U if U⊆S_W(ω) and M_ω∈U, zero otherwise. It is
piecewise constant. Indeed the first test uses semistability
of the finitely many U-simples, and the maximizing objects
for M are locally fixed on each open sector of a finite
subdivision.

At any ray θ a nonzero value on either adjacent side implies
U⊆S_W(θ) by closedness. If S_W(θ)=U then both side values
agree. The U-simples stay stable on a neighborhood in T,
and the second subquotient operation of (4) there uses
the zero weight on U.

The remaining possibility with U⊆S_W(θ) is V=S_W(θ) of
rank r(W)−1. The two directions ψ in E_V killing U come
from the two transverse directions in T. On each side
U is semistable at a small perturbation precisely when
U⊆S_V(ψ) by the finite test following (4), hence precisely
when S_V(ψ)=U by rank. The value on that side in this
case is ⟦(M_θ)_ψ⟧_U by (4), and on a side failing the test
it is zero. The product of the two signs in (5) is positive
for the forward side and negative for the backward side,
by concatenating the two oriented bases. Thus the contribution
to ∂² at U through θ is exactly the jump. This computation
also applies if ⟦M_θ⟧_V vanishes, since (5) descends to
the quotient. Summing around the circle proves ∂²=0.

## Exactness

Filter by ordinary length of the brick on a generator.
In (5) a term of unchanged length on e(X,W) occurs precisely
for a V of rank one less in W containing X as a sincere
object. Indeed we must have X_θ=X by the length bounds,
and conversely every such V is a semistable category inside
W. Its ray is unique, since X is sincere and the convex
hull of its W-subobject classes spans dimension r(W).
Both opposite rays cannot make it semistable. The unchanged
term is ±e(X,V).

Consequently the layer at X in C_•(V₀), for any V₀ containing
X, has one generator per wide in V₀ in which X is sincere.
The poset of these wides is the refinement lattice for X
inside V₀. By the [face description in Claim 222](2026-12-22-060513-the-face-ring-of-semibricks-and-alternating-inversion.md),
when X uses s≥2 simples of V₀ this is the face lattice of
a convex polytope of dimension s−2, including its empty
face. Indeed remove the lineality of the semistability cone
and take a section of its dual. The bottom Filt X represents
the empty face. The differential of this layer has coefficient
±1 on every cover and zero elsewhere. Since it squares to
zero, these are the augmented cellular signs up to choices
of signs on generators. To see this compare the ratios to
ordinary incidence signs along any saturated chain from
the bottom. Products agree across each diamond by squaring
to zero, and all chains with fixed endpoints are connected
by diamond changes as above in the [pair argument](2026-12-22-122624-refining-semibricks-and-relations-among-pair-filtrations.md).
The layer is therefore exact by contractibility of the
polytope. If X is simple in V₀ its layer consists only
of its generator in degree zero.

This finite-length filtration on each individual cycle proves
acyclicity in positive degrees, by removing top terms
successively. In degree zero all generators reduce to the
simples of V₀. These give a basis of K(V₀), proving exactness
also at the augmentation. In rank two the coefficient of X
in its own boundary is ±1 and the other nonsimple terms are
shorter, so triangular elimination and the augmentation give
(2).

Finally every summand indexed by (X,W) is a free abelian
representable on W. The boundary goes strictly down in the
poset, giving zero differential on applying Hom(−,D_W).
This proves (3). If X is sincere in W, the ordinary Serre
subcategory on the support of X contains W by taking
subquotients, so r(W) is at most the ordinary support size.
Equality is realized in that Serre subcategory itself.
Formula (3) and (1) now give the projective dimension.

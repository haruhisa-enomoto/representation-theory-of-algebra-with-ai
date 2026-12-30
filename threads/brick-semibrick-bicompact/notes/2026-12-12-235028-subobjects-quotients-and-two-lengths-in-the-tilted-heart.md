# Subobjects, quotients and two lengths in the tilted heart

Date: 2026-12-12T23:50:28+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
F of the minimum model B at the strictly separated cut (t,f) over
algebraically closed k. Put 𝒯=lim→ t and 𝓕=t^⊥. Use the
[large tilted heart](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
H of this pair, with h its finitely presented part. Put

    p(X)=θ[H⁰X]−θ[H⁻¹X]          (X∈h).

Let R denote the original interval limit. No assumption on escape
for R is made here. Modules are on the left unless indicated, and
D is k-duality.

## Subobjects and quotients

The fully faithful exact embedding F-Mod→H taking Y to Y[1] has
image closed under **all subobjects and quotients**. Equivalently
for our purposes, the unit of its left adjoint

    X → V(X)[1],       V(X)=H⁻¹(F⊗ᴸ_B X),

is always epic. In particular each finite X has a largest quotient
in this image. We do not deduce closure under extensions in H.

Indeed F⊗_B 𝒯=0 by the perpendicular conditions on the right
regular module and filtered colimits. Thus F⊗ᴸ_B X has cohomology
in degrees at most −1, giving the adjunction on the whole heart.
The embedding preserves filtered colimits, by the HRS description
for a torsion pair of finite type, and is fully faithful by ring
epimorphy. Exactness follows from the triangles of shifted short
exact sequences.

For X∈h we know V(X) is finitely presented by Claim 96. Consequently
V(X)[1] is finitely generated in H. Indeed F[1] is a quotient of
B[1] because F/B∈𝒯 and B,F∈𝓕. Any finite generating set now
suffices, by exactness. The cokernel of the unit, if nonzero,
would have a simple quotient by finite generation. But by the
simple correspondence this simple is G[1] for some F-module G.
This would give a nonzero map V(X)[1]→G[1] zero on X, impossible
by the adjunction. Every object of H is a filtered colimit from h,
so the unit is epic everywhere. Given a subobject of Y[1] with
Y an F-module, the inclusion factors through its unit, which is
therefore invertible. Closure under quotients now follows by exactness
and fullness.

In particular for every inclusion Y⊆Z of B-modules with Y an
F-module and Z∈𝓕, the quotient Z/Y is in 𝓕. Otherwise the inverse
image of a nonzero torsion submodule would give a nonzero subobject
of Y[1] concentrated in degree zero.

The same holds on the right at (D f,D t) with −θ. To see the
symmetry of the inputs, the absence of an integral weak separator
is unchanged by duality. All right modules of F satisfy the required
perpendicular conditions, the one-sided tests of Claim 95 apply
on both sides and the label weight limits have both signs. Thus the
simple correspondence proof applies equally to the opposite heart.

## The length of an extension

For any finitely generated F-module V choose a finite B-submodule
V₀ with V/V₀∈𝒯 by mapping a finite free module onto V. Put

    b_l(V) = −sup θ[V']        (V₀⊆V'⊆V finite).

Use the analogous b_r(W) for a finitely generated right module W
with −θ on the opposite side. These are the
[additive limiting weights](2026-11-28-135727-finite-slope-filtrations-of-modules-at-an-irrational-cut.md).
Choose increasing exhaustive sequences of finite submodules V_i
and D T_j of V and W starting with such generators. Here V_i∈f
and T_j∈t. All subsequent increments are in t and D f respectively.
Take a derivation

    d:B→V⊗ₖW.

View it as an extension of D W by V with middle L=V⊕D W, using
evaluation on the second tensor factor. Use the discrete topology
on V and the pointwise topology on D W, over discrete k. We will
measure it by

    m(d) = inf_U ( θ[D W/πU] − θ[U∩V] ),

where π is the projection to D W and U runs through the open
linearly compact B-submodules of L.

Begin the indices late enough to include the finitely many
coefficients. The extension of T_j by V_i at that pair of indices
has middle E_ij and gives a heart map T_j→V_i[1]. Let I_j[1] be
the image of T_j→V[1] in H. By the preceding result I_j is an
F-submodule of V. It is finitely generated, being the ordinary
image over F of V(T_j) by adjunction and epicity of the unit.
On the right use the transposed maps D V_i→W[1] to define the
images J_i[1]. Both sequences of modules decrease, by composition
of the maps to the finite quotients. Then

    m(d) = inf_j b_l(I_j) = inf_i b_r(J_i).                         (1)

For the proof, the [finite lattice calculation](2026-12-12-163603-lengths-of-core-quotients-on-both-sides-of-a-strict-cut.md#the-extension-and-all-its-lattices)
gives

    m(d) = inf_{i,j} m_ij,       m_ij=θ[T_j]−θ[t E_ij].

In detail every U is between the kernel of D W→T_j, sitting in
the second summand, and V_i⊕D W for some i,j. Use openness for
the first inclusion and finite-dimensionality of its projection
to the discrete first summand for the second. Conversely the inverse
image of any submodule of E_ij in this pair gives such a U. The
minimum at that pair is attained at the torsion radical. Also m_ij
is the p-value of the image of T_j→V_i[1], by the heart exact sequence

    0 → t E_ij → T_j → V_i[1] → (E_ij/t E_ij)[1] → 0.

It is nonincreasing in both indices by composition.

For j fixed take the union E_j of the extensions over i.
The torsion radical commutes with this filtered colimit, and the
epimorphism V[1]→(E_j/𝒯 E_j)[1] has kernel I_j[1]. Here 𝒯 E_j
denotes the large torsion radical. Both ends are shifted F-modules,
so that on ordinary modules V surjects onto E_j/𝒯 E_j with kernel I_j.
Equivalently 𝒯 E_j maps onto T_j and meets V in I_j.
Since T_j is finite, t E_ij already maps onto T_j eventually.
For those i put K_ij=V_i∩t E_ij. These exhaust I_j and

    m_ij=−θ[K_ij].

They eventually contain a finite generating submodule for I_j in
the sense of b_l, so the limit is b_l(I_j). Indeed any finite
enlargement of such a generator is generating and has weight at
least that of the generator. This proves the first equality in (1).
Dualize the finite calculation and interchange indices for the
other equality. In particular in the opposite order, for i fixed
and j large the intersection V_i∩t E_ij vanishes, by duality of
the torsion decompositions.

## A noninner derivation in the case of two positive lengths

Take θ extremal among weak separators. If b_l(F), b_r(F)>0,
then for any 0<ε<1 there is a relative simple or a shifted relative
simple X∈h of the appropriate sign, with

    V=V(X),      W=Vᵒᵖ((D X)[1]),      b_l(V)+b_r(W)>(2−ε)p(X),

and a derivation d:B→V⊗ₖW with m(d)>(1−ε)p(X). It extends to a
derivation on R via the map R→F. The statement does not require
an extension of d to F.

Here Vᵒᵖ is the right-hand reflection, without the shift on its
output. With the unit now known to be epic, the
[simultaneous filtration proof](2026-12-12-163603-lengths-of-core-quotients-on-both-sides-of-a-strict-cut.md#simultaneous-approximation-by-finite-flags)
applies. Explicitly both length functions on h are subadditive by
right exactness of reflection, additivity of limiting weights on
exact sequences of finitely generated modules and monotonicity
under quotients. The unit from X factors through epimorphisms
X→V_i[1] for all large i by finite presentation. Indeed along
the system of epimorphisms V_i[1] the cokernels have colimit zero,
so vanish eventually by finite generation of the first cokernel.
Dually one has subobjects T_j→X. Thus both functions are bounded
by p. Their suprema of sums over filtrations are additive by
intersecting and projecting filtrations along exact sequences,
so are multiples of p by extremality. Both multiples are one.
For example the shifts of the finite generating stages of F map
epimorphically onto F[1], and their p-values tend to b_l(F)>0.
Take filtrations approximating both suprema on a nonzero object,
use a common refinement of the factor lists by the modular law,
and refine by relative simples and their shifts. Some factor
satisfies the displayed strict inequality. Represent T_j→X→V_i[1]
at a starting pair by a derivation and include its coefficients
into V⊗ₖW. At all subsequent pairs the p-value of the image is at
least p(T_j)+p(V_i[1])−p(X), giving the desired bound. An inner
derivation would give a continuous splitting whose graph has
value zero in the infimum.

To see the extension to R for any d as above, set P=V⊗ₖW with
its outer F-bimodule actions. Form the triangular extension of
the left regular module F by P, with off-diagonal map at b taking
x to d(b)x. Its terms and middle belong to the extension-closed

    𝒳 = t^⊥ ∩ {}^⊥f

of B-modules. Every module there has its natural R-action and
maps among them are R-linear. Indeed they are unions from each
fixed defining interval, the [direction of the action argument](2026-12-07-062106-simple-actions-and-the-category-of-all-modules-at-a-cut.md#absorption-and-the-perpendicular-category)
using no escape. The action on the ends is through R→F by
uniqueness. Two extensions of the B-action on an
object of 𝒳 to R agree since R/B∈𝒯 on the left and the object is
in 𝓕. Right multiplication by F on the triangular module is
B-linear and therefore R-linear. Evaluate the new off-diagonal
entries at 1 to obtain the derivation. Its uniqueness follows
from the same left test on P.

## Wall estimates

All the [joint wall estimates](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md)
of Claim 90 hold using F and b_l(F) in place of R and b_l(R).
Use the epimorphisms X→V_i[1] above. In the factorization proof
for maps to long lower wall labels U_a[1], the module ultraproduct
of the U_a admits an F-action. Indeed each fixed stage acts on
the whole tail, and the compatibility of any two fixed stages
holds on a tail. The adjunction therefore kills every composite
into this ultraproduct from the kernel of X→V_i[1]. As in the
cited proof, finite presentations transport the vanishing back
to all sufficiently long U_a. All the other arguments for the
paths, the joint bound, the approximation and the limit of the
individual ratios use only this factorization and the finite
wall properties there.

## Canonical implications

Claim 96 includes subobject and quotient closure and the exact
length formula (1). Claim 90 applies unconditionally with F.
The length overlap statement of Claim 88 has an unconditional
version with the indicated B-derivation extending to R, using
F for the two lengths and the coefficient modules. Its stronger
conclusion about a derivation on the same ring as the coefficients
still uses the hypothesis there.

# A square-zero variable with two other powers, one at most five

Date: 2027-01-01T05:22:48+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let Tₘ=k[x]/xᵐ and take tensor products over k. Over any field,

    c.gldim (T₂⊗Tₘ⊗Tₙ) = gen.dim (T₂⊗Tₘ⊗Tₙ)
                         = rep.dim (T₂⊗Tₘ⊗Tₙ) = 5

whenever 2≤m≤n, m≤5 and 1/m+1/n≤1/2. This includes (m,n)=(3,n)
for n≥6 and m=4 or 5 with n≥m. In particular it gives the exact
value five in characteristic two for every abelian group

    C₂ × C₄ × C_{2ᵃ},       a≥2.

The improvement over the [earlier transfer for small powers](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md)
is that the upper bound requires only one of the two auxiliary
stable Auslander algebras to be representation-finite.

## The sharper transfer

Use the notation of the earlier transfer: D=Tₘ⊗Tₙ, U the
rectangle generator, E=End_D(U), and B=Bₘ⊗Bₙ where Bₘ is the
stable Auslander algebra of Tₘ. Then

    rep.dim (D⊗T₂) ≤ max(5, rep.dim B).                            (1)

Indeed in the proof of
[the highest-dimension reduction](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
take V an Auslander generator of the right B-modules. The actual
D-generator there, say W⁺, has

    gl.dim End_D(W⁺) ≤ max(3, rep.dim B).

Moreover Ω_D⁻¹ U belongs to add W⁺. To see this directly, every
rectangle is self-dual under vector-space duality with the
commutative action. Its first syzygy has a proper U-resolution
of length at most one, with first relative Ext into U projective
over B by
[the rectangle ideal calculation](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#the-first-syzygies-of-u).
Duality therefore makes each cosyzygy a module Y whose
H′Y=Hom_D(Y,U) has projective dimension at most one and whose
QY=Ext_E¹(H′Y,E) is right B-projective. Here the duality
anti-isomorphism of E preserves the ideal of the boundary
vertices since their labels are self-dual. Now use the
transpose lifting in that reduction and the inclusion of
projectives in add V. This proves the assertion.

Dualize W⁺ to W⁻. Its endomorphism global dimension is unchanged
and add W⁻ contains U and Ω_D U. Thus in the two layers defined
by the square-zero variable we may take U at the top, of proper
resolution dimension at most two, and W⁻ at the bottom, of
proper resolution dimension at most max(1,rep.dim B−2).
The latter follows by the second-syzygy argument since W⁻
contains the injectives. The
[layer criterion](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md#the-layer-criterion)
now gives (1).

## A tensor algebra observation

For every n≥2, Bₙ is self-injective and has an Auslander
generator of endomorphism global dimension at most three.
The upper bound for Dynkin preprojective algebras is familiar.
Here is the elementary tensor algebra argument for this use,
so the assertion needs no restriction on the field.

As in the highest-dimension reduction Bₙ is the preprojective
algebra of type A_{n−1}. Choose the linearly oriented subquiver
on the forward arrows and write H for its path algebra. Then

    Bₙ = T_H L

for the H-bimodule L of paths with one backward arrow, modulo
the relations. Indeed before imposing relations the double
quiver gives the tensor algebra of the free bimodule on the
backward arrows. All defining relations have exactly one
backward arrow. The universal property gives the indicated
tensor algebra after quotienting that bimodule by their
H-bimodule span.

For any right T_H L-module X the sequence

    0 → X⊗_H L⊗_H T_H L → X⊗_H T_H L → X → 0

is exact and splits over H. The last map is action and has the
section x↦x⊗1. The first sends x⊗l⊗t to x⊗lt−xl⊗t. Its term
raising the tensor length on the right is the identity onto
the positive-length summands under the associative tensor
identifications. Hence the map is injective and the cokernel
is exactly X by descending tensor length. No flatness over H
is needed.

The algebra H is of finite representation type over every
field by interval decomposition. Take the sum of the right
H-indecomposables induced to Bₙ. This gives a finite generator,
a cogenerator by self-injectivity, and both terms of the
resolution belong to its additive closure. The H-splitting and
adjunction give properness. This proves the dimension bound.

Finally Bₘ has finite representation type for m≤5 by
[the two-term flag argument](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#the-exponents-four-and-five).
Tensor its additive generator with the generator just constructed
for Bₙ, working first over the prime field to ensure separability
of the semisimple quotients. The result gives rep.dim B≤5,
and the generator bound extends to every field by the same
scalar extension argument. The upper bound follows from (1).
The [lower bound](2027-01-01-043937-the-exact-stable-dimension-of-every-finite-abelian-p-group-algebra.md)
is five since 1/2<1/2+1/m+1/n≤1.

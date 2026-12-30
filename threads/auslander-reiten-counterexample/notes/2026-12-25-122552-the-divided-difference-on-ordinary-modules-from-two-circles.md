# The divided difference on ordinary modules from the two circles

Date: 2026-12-25T12:25:52+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the two ordinary circles and the one lift of [the changed
period](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#1-statement), now over a field k with a
unit q of infinite order. This includes arbitrary characteristic.
We give the finite-difference alternative with an ordinary
module at the end, using the same syzygy bound. The two twists,
the two rows of weights and the idea of shifting a coefficient
by two places are from [the sphere and two twists](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md)
and [the coefficient construction](2026-12-16-151402-a-coefficient-in-degree-one-and-a-760-dimensional-example-over-fields-with-an-infinite-order-unit.md),
both proved/agent. We specialize and combine them with the
ordinary inputs here. We give the map on the tensor of the two
sources directly from the two first extensions, and convert the
comparison into one ordinary pushout. This avoids a resolution
specific to the input algebras.

Let M_i over R_i have regular Ext zero above h_i≥1, and assume

    Ext*(M₁,M₁)=k⊕kx,   Ext*(M₂,M₂)=k⊕ky,   |x|=|y|=1,
    RHom(M_i,R_i) ⊗ᴸ_{R_i} M_i = 0.

Take any bimodule extension δ of R₁ by itself acting by x on M₁.
Then the algebra Λ and the ordinary Λ-module Z in §4 satisfy

    Ω^{1+h₁+h₂} Z violates Auslander–Reiten.

In particular the [Kronecker motion](2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md#3-a-twisted-square-zero-extension)
and its [exceptional pairs on trees](2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md) work with the
**third syzygy** over every such field, by scaling the second
arrow at the point (1,1). No iteration of a lift to larger and
larger windows is involved. This second proof costs more than
the direct change of a period in characteristic zero. It has
an extra class of degree −1 on the quotient of the self-map
complex by finite-support maps.

All modules are finite left modules, all algebras ordinary
finite-dimensional. Use cochain grading. In computations write

    O(U,V)=RHom(U,V),     I(U,V)=RHom(U,regular) ⊗ᴸ V,
    Q(U,V)=cone( I(U,V) → O(U,V) ).

The tensor product in I uses the relevant algebra. We recall
precisely the elementary calculus of Q that we need. Choose
bounded-above resolutions by finite projectives. The ordinary
map complex takes products along each diagonal. The subcomplex
with direct sums along the diagonals computes I, by termwise
evaluation. Thus the quotient computes Q. This works for bounded
complexes too. A map of finite support remains so after composition
with any homogeneous map. Cones compute triangles for all three
complexes. Bounded projective complexes disappear from either
argument of Q. In particular taking a syzygy in both entries
preserves Q. In this note we denote cohomology by a superscript.
An unadorned tensor in the construction is ordinary.

## 1. What the constant term will test

Adjoin a source of projective radical M_i to each R_i. Put

    B_i = ( k   0  ),     p_i the new vertex,    s_i its simple,
          ( M_i R_i)
    B=B₁⊗B₂,      p=p₁⊗p₂,       s=s₁⊠s₂,        T=B/Bp.

Here ⊠ denotes tensor over k with the actions on separate factors.
Write L_i=B_i p_i as a bimodule, so Bp=L₁⊠L₂. For either i,
suppress subscripts. Write j for extension by zero at the source.
The sequence jM→L→s gives

    O(s,s)=k,      O(s,L)=k[−2],     O(s,R⊗ᴸ_B s)=O_R(M,M)

with B here the single B_i. Indeed O(jM,L)=O_R(M,M) and
O(L,L)=k maps to the identity. In the last formula R⊗ᴸ_B s
is jM[1] and O(L,jM)=0. The regular height of s_i is at most
h_i+1, by testing also into the old projectives. Furthermore
I(s_i,L_i)→I(s_i,s_i) is an isomorphism. Its cone is
I(s_i,jM_i[1])=0, by adjunction and the hypothesis on M_i.
In detail restriction of O(s_i,B_i) to the old columns is
O_{R_i}(M_i,R_i)[−1], and j is induction at the old block.

Tensor these calculations. From Bp→B→T and Bp⊗ᴸ_B s=Bp we get

    O_B(s,s)=k,                I_B(s,s)=k[−4],
    O_B(s,T⊗ᴸ_B s)=k⊕k[−3],    I_B(s,T⊗ᴸ_B s)=0.                         (1)

We need a three-extension γ from B to T as bimodules representing
the last degree-three generator at s. We give a direct construction
as in [the characteristic image on a join](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md).
Use on the first side B₁→R₁ followed by δ, with values in R₁[1].
It evaluates on s₁ to the class x in O(s₁,R₁⊗ᴸ s₁). The quotient
map evaluates to the connecting map s₁→jM₁[1] and δ then acts
on M₁.

On the second side use y as a two-extension B₂→L₂[2]. To see
this identification drop the subscripts and put f=1−p. The
bimodule sequence

    0 → Bf⊗_R M⊗ₖ pB → L ⊕ (Bf⊗_R fB) → B → 0

uses the difference of the two inclusions of the lower left
entry and addition. Mapping into L gives O_R(M,M) on the
first term and k on the middle term. For this last assertion
use f L f=0, and that induction from R on both sides computes
the derived induction on the regular R-bimodule since Bf is
free on the right over R. Thus the group of two-extensions
is Ext¹_R(M,M). After tensoring on the right with s the
sequence becomes jM→L→s, giving the same identification on
evaluation. In particular y gives the nonzero evaluated class.

Take the external product and include R₁⊠L₂ in T. The quotient
is B₁⊠R₂, whose evaluated O from s lives in degrees 0,1 only.
Hence the product stays nonzero in degree three. This is γ.

## 2. Test two values of a scalar

Use the ordinary dual numbers D=k[z]/z² with weight one on z.
Put V=D/(z) of weight zero, E=B⊗D and M=s⊠V. Its regular height
is at most r=h₁+h₂+2. Write U=Q_E^*(M,M). The only weight-zero
part is the identity. More explicitly

    weight −m, m≥0        one line in degree m,
    weight  m, m≥1        one line in degree 4−m.

Indeed the resolution of V repeats multiplication by z, with
generator weight increasing by one. O_D(V,V) has lines of
weights −m in degree m. I_D(V,V) has lines of weight m in
degree 1−m for m≥1 because the regular dual is the socle line
of weight one. Tensor (1) with these calculations and take the
cone. The weights do not overlap. For these external products
use tensor resolutions for O and direct-sum totalization for I.
The weight calculation can also be read as simultaneous
eigenvalues of scaling z. The long exact sequence has disjoint
eigenvalues on its two rows in each degree since q has infinite
order.

Write H=Endₖ(D) with (a h b)(v)=a h(bv). Use the bimodules

    K=T⊠H,       P=P₁⊕P_q,     P_b=B⊠D_b    (b=1,q),

where D_b has usual left action and right action twisted by the
automorphism σ_b(z)=b z. Both K and P are projective on the
left. P is also projective on the right and K has right pd
at most one, since Bp is a sum of copies of pB on the right
and H is projective on both sides. On a homogeneous module,
identify tensor by D_b with the original module by

    a⊗v ↦ a b^{wt(v)} v.

For clarity this formula is on the twisted tensor of a graded
module, with D acting on the left in the usual way after the
identification. It scales homogeneous maps of weight w by b^w.
Thus on U the two actions are 1,q^w in weight w, by the same
calculation on graded resolutions and their finite-support maps.

Use bimodule maps

    ρ_b:D_b→H,       ρ_b(u)(v)=b⁻¹u σ_b(v).

At V the target H⊗_D V identifies with D by evaluation at z
and both maps send the generator to z. It follows that
O_D(V,H⊗_D V) is a single line of weight zero generated by this
map. From (1),

    O_E(M,K⊗ᴸ_E M) ≃ Q_E(M,K⊗ᴸ_E M) ≃ k⊕k[−3]

with both lines of weight zero. Take the three-extension

    g = (γ⊠ρ₁, −γ⊠ρ_q) : P → K[3].                                     (2)

On the two ordinary identities of M this takes the difference
times a generator. On Q it has the same effect in weight zero
and vanishes in every other weight.


## 3. The ordinary bimodule and its comparison

Take the first two terms of any finite-term projective bimodule
resolution of P. Write P' for its second syzygy and represent
(2) by dimension shifting, as an ordinary extension

    0 → K → W → P' → 0.

Thus W is projective on the left, of right pd at most one. Put

    Λ = ( E  0 )
        ( W  E ).

Write i,j for induction from the first and second blocks. Use
derived induction for complexes. It preserves bounded cohomology
and takes perfect complexes to perfect ones. Between two induced
resolutions the diagonal map complexes modulo finite support are
exactly those over E. Maps from i to j are zero, and from j to i
one uses maps over E into W⊗ᴸ_E−. Indeed the same assertions
hold on the projective terms and their finite-support subspaces.

Put F=fib(g). We use F only to calculate a map and its effect
on cohomology. There is a natural map

    F → W[2]

whose cone is a bounded complex of projective bimodules up to
quasi-isomorphism. To see it, use the map P→P'[2] from the
resolution. Composing it with the extension P'[2]→K[3] gives
(2). The resulting map of fibres has the same cone as P→P'[2].
After applying to M this cone is perfect. Moreover the element
(1,1) from M to P⊗_E M lifts to an ordinary derived map

    v : M → F⊗ᴸ_E M,

since (2) kills this element. Its image in W[2]⊗ᴸ_E M will be
denoted v'.

We compute the two actions on v in the quotient of map complexes
by finite support. These actions make sense because all kernels
in the fibre calculation preserve perfects and bounded objects.
Equivalently choose bounded-above projective resolutions, on
which a bounded bimodule complex projective on the left sends
finite-support maps to finite-support maps. For g one can work
with the bounded complexes of the chosen two-step resolution
and the extension, all projective on the left.

Put J=Q_E^*(M,F⊗ᴸ_E M). The exact sequence of (2) maps J to
U⊕U with image both copies in nonzero weights and the common
scalar line at weight zero. The kernel is just one line in
degree −2. Indeed Q_E^*(M,K[3]⊗ᴸ_E M) has lines in degrees
−3,0. Its degree-zero line is hit and its degree-minus-three
line contributes one degree later.

The two actions on v give a difference map Δ:U⊕U→J. After
projection to the two twists it reads in weight w as

    (a,b) ↦ (a−b, q^w a−b).

Thus its projection hits the entire indicated image of J.
The kernel of the projection of Δ consists only of the common
scalars, and these already act by zero under Δ. Consequently
Δ has this kernel and one cokernel line in degree −2. The
same holds with v' in place of v because the cone lost on
passing to W[2] is perfect.

## 4. The ordinary module

Fix a projective resolution of M, with projectives D_j in
homological degree j. Write M_j=Ωʲ M. Compose v' with the map
arising from M→M₁[1] to obtain

    M → (W⊗_E M₁)[3].

The tensor on the right is ordinary since W has right pd at
most one. This is an Ext³ class. Represent it by a map
f:M₃→W⊗_E M₁, using the resolution. Define Z by the exact
sequence

    0 → jM₃ → iM₁ ⊕ jD₂ → Z → 0,

with components f by adjunction and the syzygy inclusion.
This is the promised ordinary pushout. The first induction
is exact on a resolution of M₁ by the same right pd bound.

In Q the summand jD₂ disappears. Both diagonal terms have
self-maps U. The cross group is J with the shifts already
accounted for. Indeed the maps M→M_j[j] are isomorphisms
modulo bounded projectives, and so are their images under W.
Under these identifications f is v' by the description of an
Ext³ class on the third syzygy. Thus the difference map for
the two ends is exactly Δ.

For detail, resolve the two ends and take the cone of a chain
map representing the injection. On its endomorphism complex
modulo finite support one can delete jD₂ up to homotopy,
since maps to or from a bounded complex are finitely supported.
The resulting matrix has one zero off-diagonal block. Projection
to the diagonal is a surjection of complexes with kernel the
other cross complex shifted by [−1]. The connecting map on the
two diagonal cohomologies is composition on either side of f
with opposite signs, using the usual shift of maps. Therefore

    0 → coker Δ^{n−1} → Q^n_Λ(Z,Z) → ker Δ^n → 0.

This gives precisely two lines, in degrees 0 and −1. The
regular height of Z is at most r−1. Indeed the two projective
columns are tested by adjunction. The first induction tests
M₁ into E and the second induction tests M₃ into E⊕W, with
W left projective. Their bounds are respectively r−1,r−3
and the exact sequence adds one at M₃.

Pass to Ω^{r−1} Z. The quotient Q remains unchanged and its
identity survives, excluding projectivity. Positive regular Ext
vanishes by dimension shifting. In positive degrees the full
self-Ext now agrees with Q because the regular dual lives in
degree zero, as in [the ordinary period proof](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#6-from-the-comparison-to-ordinary-modules).
This proves the assertion since r−1=1+h₁+h₂.

## 5. What the change of comparison achieves

In the direct construction the two periods differ by a
commuting square-zero term. In characteristic p every pair
of this form has identical p-th powers. Here two twists
instead give coefficients q^w−1, for all nonzero integers w
including negative ones. Their common constant requires the
extra condition (2). Omitting it would leave two independent
constant values and one positive class in the final cone.
The extra class that actually survives is negative and
therefore harmless for ARC. The earlier [two-twist argument](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md#6-the-polynomial-is-the-connecting-map)
also explains how this negative class gives a polynomial
self-extension ring on a simple of infinite grade.

# A stable brick with one positive extension suffices in the two-twist argument

Date: 2026-12-25T12:34:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [elementary period proof](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md) has no
negative-degree hypothesis. The [two twists and pushout](2026-12-25-122552-the-divided-difference-on-ordinary-modules-from-two-circles.md)
also work without it. There one can even allow an ordinary
endomorphism ring larger than k.

## Statement

Let k have a unit of infinite order. Take two finite modules M_i
over finite-dimensional algebras R_i with

    stable End(M_i)=k,    dim Ext¹(M_i,M_i)=1,
    Extʲ(M_i,M_i)=0  (j≥2),       Extʲ(M_i,R_i)=0  (j≥1).

Suppose a bimodule extension on the first side induces a
nonzero first extension there. Then the ordinary module Z
of the two-twist construction has Ω³Z violating ARC. In
particular one can take the second input to be a nonprojective
indecomposable over a self-injective algebra satisfying

    stable End(M)=k,     τ M≃M,     stable Hom(M,ν^i M)=0    (i≠0),

using the ordinary two-arrow example with multiplicative
motion for the first. The stable Hom computation of
[§5](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#5-an-input-entirely-in-a-self-injective-category)
uses only the stable endomorphisms for these Ext dimensions.

## Proof

Use the notation O,I,Q of the two-twist proof, where Q is
the cofiber of I→O. Put a bar on an endomorphism space to
denote the quotient by the scalar identity. For a single
factor let B_i be the one-point extension by M_i with source
simple s_i and source projective L_i, and drop subscripts.
The computations of that proof give

    O(s,s)=k,      O(s,L)=overline{Ext*(M,M)}[−1]  on cohomology,
    I(s,jM)=I_R(M,M)[−1].

Here j means extension by zero. The last object is supported
in degrees ≤1 since the regular dual of M is in degree zero.
Apply I(s,−) to jM→L→s. In degree one the map to I(s,L)
is onto. Indeed I(s,L)→O(s,L) is an isomorphism since L
is projective, and under evaluation it is the composite

    Hom_R(M,R) ⊗_R M → End_R(M) → End_R(M)/k.

Its first image is precisely the maps through projectives,
and the second arrow is onto on this image by the stable
endomorphism hypothesis. Consequently I(s,s) is supported
in degrees ≤2 with a single line at 2, coming from I(s,L),
and zero in degree one. The regular height of s is at most
two by its radical sequence.

Return to B=B₁⊗B₂, s=s₁⊠s₂ and T=B/Bp deleting the double
source. By tensoring, I_B(s,s) is supported in degrees ≤4,
with a line at 4 coming from I_B(s,Bp), and zero at 3.
Moreover Bp is perfect and Bp⊗ᴸ_B s=Bp. It follows that

    Q_B(s,T⊗ᴸ_B s) ≃ Q_B(s,s)

has just one line in degrees ≥2, in degree three. The
ordinary-to-quotient map on O_B(s,T⊗ᴸ_B s) induces an
isomorphism on this line. Indeed O_B(s,s)=k and in the
triangles from Bp→B→T the top degree-four groups for I
at Bp and B are isomorphic, with evaluation at Bp invertible.
Equivalently I_B(s,T⊗ᴸ_B s) has zero cohomology in degrees
≥3. The same three-extension γ of the earlier proof gives
a generator. The calculation by the inclusion R₁⊠L₂→T in
degree three still works because the quotient B₁⊠R₂ gives
no cohomology in degrees ≥2 on this test.

Now take the auxiliary dual numbers D and the module s⊠V
with V the simple. For U=Q^*_{B⊗D}(s⊠V,s⊠V) the ordinary
self-extensions still have weights −m, m≥0, with only the
identity of weight zero. The finite-support terms all have
strictly positive weight from the D factor. The degrees in
I_B(s,s) are bounded above, so only finitely many weights
occur at any one degree. The two twists still give an
invertible comparison at every nonzero weight. At weight
zero their difference still hits the degree-three line
just computed.

More explicitly, in the notation of [the comparison and
pushout](2026-12-25-122552-the-divided-difference-on-ordinary-modules-from-two-circles.md#3-the-ordinary-bimodule-and-its-comparison),
ker Δ is the scalar identity and coker Δ in degree n is
Q_B^{n+2}(s,T⊗ᴸ_B s) modulo the degree-three generator
when n=1. This is because taking the fibre of the comparison
to K[3] contributes that shifted group one degree later.
Thus coker Δ vanishes for n≥0. The pushout formula gives
Q^i_Λ(Z,Z)=0 for i>0 and the identity survives in degree
zero. The ordinary lift v in that proof exists as before
because the two maps on V agree already in ordinary derived
maps. The same height bound with r=4 applies, proving the
assertion by three syzygies.

In this generality the negative part can be larger than one
line. We make no claim of an infinite-grade simple on this
particular output algebra.

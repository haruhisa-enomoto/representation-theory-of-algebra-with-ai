# Thirteen regular cone summands in the balanced injective enlargements

Date: 2026-11-18T11:50:11+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Every balanced 1104-dimensional injective enlargement for the
[four-dimensional matrix coefficient](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md) has both regular
injective dimensions infinite. At each old vertex a=0,1,2,3 its
primitive right projective e_a R has infinite injective dimension.
This holds for arbitrary extension data. A further construction
within this class makes H₀ permanently nonzero and passes the
coefficient tests on every two-sided-annihilated Lie input and
every cyclic exterior quotient with invertible return matrix.

## The first tensor on T

Let 0→K→U→V→0 be any injective enlargement for the old matrix
module T, and let X be the associated pushout. Put F=X⊗_Γ^L−.
Write X₀ for the universal bimodule with coefficient K and F₀ for
its left tensor functor in this note. There is a bimodule sequence

    0 → X₀ → X → V⊗D T → 0.

The complex D T⊗^L T has one-dimensional cohomology in degree zero
and dimension thirteen in degree −1. Indeed at vertices 4,3 this
is the five-arrow Kronecker representation of dimension (2,2).
Its endomorphisms are the scalars since z=I and the other matrices
generate the full matrix algebra. The Euler form gives
χ(T,T)=4+4−5·4=−12, and higher Ext into T vanishes since a second
syzygy is supported at most at vertex two. This gives dim Ext¹(T,T)=13.

The connecting map on the original K in the triangle for F₀T
is the identity by evaluation at id_T. It follows that F₀T≅K¹³[1].
For the pushout, the same connecting map is the injection K→U,
giving H⁰(FT)=V and H⁻¹(FT)=U¹³. These are its only cohomologies.
If Ext²(V,K)=0, this complex splits as

    FT ≅ V ⊕ U¹³[1].

Indeed the triangle from X₀→X has connecting map
V⊕V¹³[1]→K¹³[2], after splitting the middle field tensor. Its
restriction to V is zero by the Ext assumption. Taking the fiber
and using the two computed cohomologies gives the stated splitting.
In particular Ext²(V,K)=0 whenever V is supported at most at
vertex three. From K→I₀⁴→P one has Ext²(V,K)=Ext¹(V,P), and a
first syzygy of such V is supported at most at two while P is
supported at 3,4.

## Persistence at each right projective

At every vertex a the sequence of right modules obtained by
multiplying the bimodule extension on the left by e_a is the
universal row extension pushed out along the vector-space injection
e_aK→e_aU. Any complement yields a splitting

    e_a X ≅ e_a X₀ ⊕ (D T)^{dim e_a V}

as right Γ-modules. Thus for e_a V≠0 the source of the regular
evaluation for the dual of e_a R contains FT. Under the displayed
derived splitting its summand U¹³[1] maps to zero in the ordinary
target D(e_a Γ). Each right-projective regular cone therefore
contains a shift of U when e_a V≠0 and Ext²(V,K)=0.

If V≠0 and Hom(V,T)≠0, all ordinary tensor powers of X on U
are nonzero. They surject onto

    (V⊗D T)^{⊗n}⊗_Γ V = V ⊗ₖ (D T⊗_Γ V)^{⊗ₖ n},

by the two epimorphisms X→V⊗D T and U→V. The field factor is the
dual of Hom(V,T). Thus the [regular cone criterion](2026-10-07-094556-square-zero-dual-regular-test.md)
gives infinite injective dimension of every e_a R specified above.

At total dimension 1104 with the required balanced vector, dim U=12v
and dim V=(8,28,32,12,0)ᵀ. In particular V has a top at vertex three
which maps nontrivially to the socle of T at three. Ext²(V,K)=0
and the recurrence applies at all a=0,1,2,3. The other regular
side is infinite by the [48-versus-20 column bound](2026-11-18-114613-a-uniform-column-bound-for-every-injection-or-quotient-of-the-linear-coefficient.md).

For larger V, a necessary condition for a finite right regular
side, assuming V≠0 and Hom(V,T)≠0, is dim Ext²(V,K)≥13.
In detail, FT has a truncation class V→U¹³[2]. Each of its
thirteen coordinates comes from Ext²(V,K) under K→U. This
follows by taking the component V→K¹³[2] in the preceding triangle
and pushing along the extension of V¹³ by K¹³ from its other
component; on degree −1 that extension is U¹³. Changing the field
splitting only changes the representing lift. If the thirteen
coordinates span a space of dimension less than thirteen, an
invertible scalar change of basis leaves an unused U[1] as a direct
summand of FT. The same evaluation and persistence argument applies
at each vertex with e_a V≠0.

## Removing the nonsingular exterior tests

Start from the [construction with permanently nonzero H₀](2026-11-18-114920-a-persistent-reflected-endpoint-and-an-exterior-module-detecting-the-opposite-side.md).
For all twelve summands choose Lie subalgebras conjugate to
b=span(F,H+t), with distinct nilpotent lines. Keep four shifted
two-form cochain modules. For each of the remaining eight use at
vertex three the induced E-module

    E⊗_{Λ(g*)} Λ(b*),

where exterior forms restrict to b. Its ordinary graded spaces are
Λ(b*)⊕sΛ(b*), of dimensions 1,3,3,1. Contraction in the independent
s-coordinate contracts RHom(N(W),−), as for the earlier induced
modules. The actual s-relations on b are retained by induction.

The space of exterior forms killing the top is span(e,h−z) in
the unrotated coordinates. Every form on that plane has singular
D_x. Conversely, if D_x is invertible, the restricted form on b
is nonzero and its exterior wedge complex on Λ(b*) is exact. On
the induced module the subspace Λ(b*) and its quotient sΛ(b*)
both have this exact x-action up to sign, so the full x-complex
is exact. It is exact on the shifted cochain modules as well.
For the cyclic exterior quotient B_x at vertex four this says
RHom(B_x,V)=0. The cyclic resolution also gives RHom(B_x,T)=0
since T_x=adj(D_x)ᵀ is invertible. Using its projective dual
D B_x[−4] and D B_x⊗^L J=0, both coefficient tests on B_x vanish.
The proof of these last identities for e+f in the
[exterior-module calculation](2026-11-18-114920-a-persistent-reflected-endpoint-and-an-exterior-module-detecting-the-opposite-side.md) works for any nonzero
exterior x with invertible D_x.

Each of the induced summands still admits a nonliftable map to P.
For the unrotated b its top image under a lift to I₀⁴ would have
to lie in e(h−z)⊗k⁴, because both indicated exterior forms
annihilate the top. Its image under π is in the single line
spanned by e₁⊗e₁+e₂⊗e₂, as follows from
D_e⊗T_{h−z}−D_{h−z}⊗T_e. Choose γ_i outside the transported
line, and nonzero on each of the two-form modules. Modules at
distinct flags have distinct two-dimensional killed planes, so
their top scalars force zero Hom between distinct summands. The
old idempotent argument again excludes a split kernel coefficient.
The computed cohomology on L_j is unchanged, and QH₀ remains
a nonzero sum of shifts of D T, which survives every further
right tensor.

This example thus removes the exterior quotient which proved
infinity in the preceding example and all its nonsingular forms.
The thirteen-copy calculation nevertheless gives infinite right
injective dimension at the same four old vertices.

## Canonical implications

At balanced dimension 1104 an injective enlargement of the linear
coefficient forces four individual right regular summands to be
infinite independently of its attachment choices. The source is
the degree-one endomorphism group of T and the first tensor of
its dual regular row. The construction with distinct restricted
Borels passes the tests on nonsingular exterior forms and keeps
the reflected endpoint nonzero at all depths. Larger injective
enlargements with a recurrent V require at least thirteen
independent second-extension coordinates for a finite right side.

# Linear maps on commutators and perturbations from top to socle

Date: 2026-12-12T23:17:09+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
F of the minimum-rank model B over an algebraically closed field k.
Write [F,F] for the linear span of commutators [x,y]=xy−yx. Call
a linear operator F→F elementary if it is a finite sum of x↦a x b
with a,b∈F. Write ad_x for [x,−].

## A single linear map for all commutator relations

There is a linear bijection between the following spaces.

* The derivations d:F→F⊗ₖF for the outer actions.
* The linear maps P:[F,F]→F such that P ad_b is elementary for
  each b∈B.

It is given by

    P([x,y]) = Σ_i v_i y u_i     if    d(x)=Σ_i u_i⊗v_i.           (1)

The derivation is inner exactly when P is the restriction of a
single elementary operator. The latter operator is then unique.
In every case P maps [A,A] to A for every finite stage A with
d(B)⊆A⊗ₖA. The point of (1) is its compatibility with arbitrary
linear relations between different commutators, including ones
that involve elements beyond any prescribed finite stage.

Indeed take a relation Σ_j [x_j,y_j]=0. Work in a finite stage A
containing all those elements and the coefficients on B of d.
By [Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md)
we have d(A)⊆A⊗ₖA. On every sufficiently long label W the
derivation d_Z(a)=Σ u_i Z v_i on A with any Z∈Endₖ W is inner,
using here d(a)=Σ u_i⊗v_i. Hence

    Σ_j tr(d_Z(x_j) y_j)=0,

by cycling the common implementer past the other factors. Cycling
instead to Z gives zero against the claimed sum on the right of
(1). The matrix trace pairing is nondegenerate and W is faithful
on A. This proves the relation and the finite-stage assertion.

For the converse the linear map

    F⊗ₖF → Endₖ F,      u⊗v ↦ (y↦v y u)

is injective. Indeed in a nonzero relation of minimum tensor length
both lists are independent. By simplicity one can replace the first
v by 1, applying to all the v's a common finite sum of left and
right multiplications. This preserves relations by left multiplication
and substitution for y, and the result is nonzero as a tensor by
independence of the u's. Commuting all the new v's with any element
of F now gives a shorter relation. Thus all are central, hence scalar
since F is simple locally finite over an algebraically closed field.
Length one with v=1 is impossible.

Let P be given. In fact P ad_x is elementary for every x∈F.
For [x,y] express x⊗1−1⊗x as a sum of outer multiples of differences
for B by ring epimorphy. To spell out the implication, write

    x⊗1−1⊗x = Σ_i (r_i b_i⊗s_i − r_i⊗b_i s_i).

Apply the linear map u⊗v↦v y u. This gives

    −[x,y] = −Σ_i [b_i,s_i y r_i].

In particular [B,F]=[F,F], taking spans. This proves the required
elementary property by composition. Define d via the unique tensors
in (1). The commutator identity

    [xz,y]=[x,zy]+[z,yx]

gives d(xz)=d(x)z+x d(z) by injectivity. Inner derivations
x↦x t−t x give precisely restrictions of the elementary operators
w↦−Σ v_i w u_i for t=Σ u_i⊗v_i. If such an operator kills
[F,F] the corresponding t commutes for the outer actions with
all x. A nonzero such tensor would give a nonzero finite-dimensional
left ideal by taking independent second coefficients. This is
impossible in the infinite-dimensional simple algebra, proving
uniqueness.

## A finite endomorphism calculation

Take any stage A. Pass for this paragraph to basic A by Morita
equivalence. Let W be the image under that equivalence of a
sufficiently long label with its A-action. Write N=rad W, S=soc W
and T=W/N. For a vertex i use S_i,T_i for the respective vertex
spaces and X_a for the arrow action. Define Γ to be the algebra
of endomorphisms of the map of A-modules

    N → W/S

in the morphism category. Thus its elements are pairs of endomorphisms
making the square commute. There is a surjective derivation with
kernel the scalars

    Γ → ⊕_{a:i→j} Homₖ(T_i,S_j),        Z ↦ ([X_a,Z])_a,           (2)

using the natural actions on T and S. In particular

    dim Γ = 1 + Σ_{a:i→j} dim T_i dim S_j.

Here are the details. Over A, W is a nonsimple brick, so S⊆N and
the supports of S and T are disjoint. Indeed a common simple would
give a nonscalar endomorphism. Also the simple quotients of W are
all positive and its simple submodules negative, by the fixed-label
tests. A map from a fixed positive label to a long W, or from W
to a fixed negative label, is impossible by relative simplicity
and size. This reasoning applies before Morita reduction.

An element of Γ induces compatible maps on S,N,N/S,W/S,T. At each
vertex one of S_i,T_i is zero, hence the maps lift uniquely to
a vertex endomorphism Z of W preserving N,S. Conversely the lifted
endomorphisms are exactly those preserving N,S with all arrow
commutators taking values in S and killing N. Products lift as
products. This proves the derivation assertion and the description
of the kernel.

An arbitrary tuple on the right of (2) defines an infinitesimal
self-extension of W by perturbing the arrows, since each perturbation
lands in S and kills N and all relations have length at least two.
The extension is a sum of pullbacks and pushouts of extensions of
positive simples by negative simples via simple top quotients and
socle inclusions. After returning from Morita equivalence and
restricting to B it has zero trace form. In fact for each such
summand and each b∈B the off-diagonal matrix is a composite
i d(b) p with p the top projection and i the socle inclusion.
Here d represents the extension of the two restricted simples
by a vector-space splitting. The composite p i is zero. Trace
injectivity on W over B from Claim 97 therefore splits the
extension over B. This splitting is A-linear by the finite map
tests since the source is a long label. Thus all the perturbations
are obtained by commutators with one vertex endomorphism. Any such
endomorphism preserves N, since N is the sum of the arrow images
and contains S. It also preserves S, since the perturbations kill
S and S is the common kernel of the arrows. This proves (2).

For example for each arrow a:i→j one must have

    ker X_a ⊆ N_i     or     S_j ⊆ im X_a.

Otherwise a rank-one choice on that arrow violates the fact that
its commutator sends the kernel into the image. The same test
applies to every lift of an arrow basis modulo the radical square.
The ideal of Γ acting by zero on T and S has square zero. Indeed
the derivation of a product in this ideal vanishes, so the product
is scalar and kills T.

## Canonical implications

Claim 97 provides a linear map on all commutators and a simultaneous
perturbation test over every fixed stage. The condition for innerness
in the linear description remains open.

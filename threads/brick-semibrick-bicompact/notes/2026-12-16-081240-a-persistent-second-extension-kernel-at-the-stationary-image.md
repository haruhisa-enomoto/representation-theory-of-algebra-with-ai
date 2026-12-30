# A degree-two restriction kernel at the stationary image

Date: 2026-12-16T08:12:40+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k. Suppose the original interval simples
stabilize. Write R for the interval limit, F for the simple target,
A=im(R→F), I=ker(R→A), and use left modules and k-duality D.
Recall B⊆R and B⊆A. Use outer bimodule actions on tensors and
write |−| for k-dimension.

## Statement

There exist a positive label P and a negative label U over A, and a
class ξ∈Ext²_A(P,U) vanishing over R, with the following property.
For **all** positive labels T and negative labels Y over A the map

    Hom_A(T,P) ⊗ₖ Hom_A(U,Y) → Ext²_A(T,Y),
    a⊗d ↦ d_* a* ξ                                                 (1)

has no nonzero decomposable element in its kernel. It is injective
on the tensor of any subspace of the first factor giving a joint
surjection onto copies of P with the whole second factor.
Its image restricts to zero over R and hence over B. If the
coordinates of θ are rationally independent one can take P
arbitrarily long, or dually take U arbitrarily long.

In particular, with a constant c>0 independent of the long labels,

    dim ker( Ext²_A(T,Y) → Ext²_B(T,Y) ) ≥ c |T| |Y|                (2)

for all sufficiently long T,Y of these signs. At the same time
restriction is an isomorphism in degree one by
[Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md).

There is also a statement for Fᵉ=F⊗ₖFᵒᵖ. Give it the usual
left and right regular actions of Fᵉ, using the first one for
the coefficient bimodule. The right Fᵉ-module

    ker( HH²(A,Fᵉ) → HH²(R,Fᵉ) )                                   (3)

is a generator. In other words some finite direct sum has the
right regular module as a summand. The classes in (3) restrict
to zero over B.

## Minimal torsion submodules

By [Claim 114](2026-12-16-080608-a-small-quotient-with-the-full-induced-top-at-stabilization.md)
there is a finite left R-module X in t with 0≠I X∈f. When the
coordinates of θ are rationally independent we can even make
θ[X] arbitrarily small. Indeed fix the first nonzero coordinate
and take s=m/|θ₁| for positive integers m. The remaining
coordinates of sθ are dense modulo one, since each nonconstant
integral Fourier character has mean zero along this sequence
by the geometric sum formula, and trigonometric polynomials
approximate continuous functions on the torus. Choose m→∞
so that the fractional parts all tend to zero. Round down to
g, so e=g−sθ≤0 and ‖e‖→0. Use the lower weights in Claim 114.

Take a t-submodule L of X of smallest dimension with I L≠0.
Every t-submodule is R-stable since (R/B)⊗_B t=0, by the
relative signs on finite interval images. Thus the sum N of
all proper t-submodules of L is killed by I. It belongs to t
and is proper. Hence P=L/N is a positive label, since the
preimage of any t-submodule would belong to t. It admits A.
Indeed take a B-surjection onto P from a sufficiently long positive
label admitting A. This exists by Claim 95 and is R-linear by the
same source test. Thus I L⊆N. Also I L belongs to f since it
is in I X, and is killed by I. Take a shortest nonzero f-quotient
U of I L. This is a negative label, and its quotient map is
A-linear by the target test. Multiplication now gives a nonzero
A-bimodule map

    α: I/I² → Homₖ(P,U),                                          (4)

by acting on a lift in L and projecting I L onto U. Also θ[P]≤θ[L]≤θ[X] by
the t-submodule choices. Strictness and finiteness of the set
of composition classes in bounded dimension now give the optional
length assertion. Apply the same argument over the opposite
algebra for the other sign.

## The connecting map

Let M be either Y⊗ₖD T for the labels of (1), or Fᵉ with its
outer actions. There is a natural isomorphism

    Hom_{Aᵉ}(I/I²,M) ≅ ker( HH²(A,M) → HH²(R,M) ).                   (5)

Here the restriction uses R→A. To see the map choose a k-linear
unital section σ:A→R of the quotient and use the two-cocycle

    (a,b) ↦ λ(σ(a)σ(b)−σ(ab) mod I²)

at λ on the left. Associativity gives the cocycle identity and
a different section changes it by a coboundary. Over R this
cocycle is the coboundary of x↦−λ(x−σ(x̄)), writing x̄ for the
class in A and suppressing reduction mod I². Conversely if a
normalized two-cocycle on A pulls back to the coboundary of a
one-cochain f on R, use pairs with at least one entry in I.
They show f(I²)=0 and f on I is bimodule-linear. On pairs
σ(a),σ(b) the coboundary formula then writes the given cocycle
as the sum of a coboundary over A and the cocycle for −f|_I.

A class for λ vanishes on A precisely when λ extends to a
derivation R→M. Indeed use a one-cochain on A giving the
coboundary as the values of the derivation on σ(A). Every such
derivation kills I. First its restriction to B extends to A,
by Claim 97 for Fᵉ. For Y⊗D T use the extension isomorphism in
Claim 97, since derivations to Homₖ(T,Y) describe extensions
modulo inner derivations and an inner derivation on B extends
by the same implementer. Subtract the resulting derivation on
R through A. The difference factors B-bilinearly through R/B
and is zero since R/B is a union of modules in t and M on the
left has zero Hom from t. This proves (5).

For finite T,Y we use HH²(A,Y⊗D T)=Ext²_A(T,Y) and likewise
for R, compatibly with restriction. Indeed the ordinary bar
resolution tensored with T computes the latter and gives the
same cochains by adjunction. Take ξ from (4) under (5) with
T=P, Y=U.

## Size of the kernel

By naturality (1) corresponds to the maps x↦d α(x) a.
Every nonzero a is surjective since its image is in t, and
every nonzero d is injective by the dual argument. This proves
the first assertion. If a₁,…,a_m give a joint surjection
T→Pᵐ, vanishing of Σ d_i α(x) a_i for every x implies each
d_i α(x)=0 separately. This gives the subspace assertion.

For all sufficiently long T the dimension of Hom_A(T,P) is at
least c₁|T| for a constant c₁>0, by the opposite form of
[Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
applied to the shift of D P. Use the same estimate for Hom_A(U,Y)
with constant c₂>0. The B-maps here are A-linear by the source
or target test. We can take m proportional to |T| in the preceding
paragraph. For clarity, suppose the first m dual maps D P→D T
have independent images, with sum W of dimension m|P|. For a
fixed nonzero v∈D P the space of choices for the next dual map
sending v into W has dimension at most m|P|, by injectivity of
evaluation at v. Varying the line of v adds at most |P|−1 by
the incidence dimension bound. Thus as long as
m|P|+|P|−1<c₁|T| we can continue. This proves (2).

Finally embed U and D P on their respective sides in F, using
[the label embeddings](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md)
over A. Composing (4) with their tensor gives a nonzero λ
in the left side of (5) for Fᵉ. Choose x with λ(x)≠0. The ring
Fᵉ is simple. Indeed a nonzero tensor ideal contains a tensor
of minimal positive length. Arrange that the first coefficient
in F is 1 by taking a sum of left and right multiples on that
side, using simplicity of F and independence on the other side.
Commutators on the first side then vanish by minimality. The
center is k since F is simple locally finite over algebraically
closed k, so the tensor lies in 1⊗Fᵒᵖ and generates the ring.
Write 1=Σ r_i λ(x) s_i in Fᵉ. The right-linear map from copies
of the left side of (5) given by (λ_i)↦Σ r_i λ_i(x) is surjective,
using λ_i=λ s_i. It splits since the target is free, and (5)
is right-linear. This gives (3).

## Canonical implication

These are necessary conditions in Claim 114. The degree-two
kernel is for restriction from A to R and then to B. No statement
about restriction from F to A is needed.

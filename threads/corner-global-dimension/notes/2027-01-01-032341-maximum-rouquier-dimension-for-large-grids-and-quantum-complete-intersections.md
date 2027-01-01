# Maximum Rouquier dimension for large grids and quantum complete intersections

Date: 2027-01-01T03:23:41+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Fix r≥2 and m₁,…,mᵣ≥2r. Let B be the incidence algebra of a
product of r chains of sizes mᵢ−1. Over **every field**,

    dim Dᵇ(mod B) = r−1.

A family of bounded projective complexes detects a product of
r−1 coordinate extensions. For the commutative truncated
polynomial algebra with exponents mᵢ, and every character twist
A in the [forward transfer](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md#twists), this implies

    dim(stable mod A) = ext.dim A = Odim A = 2r−2,
    c.gldim A = gen.dim A = rep.dim A = 2r.

In particular, if the common exponent is m≥2r, every choice of
commutation scalars among m-th roots of unity works. For the
standard quantum complete intersection at a primitive m-th root
this attains the upper endpoint of the interval r+1,…,2r of
[Bergh–Oppermann](https://arxiv.org/abs/0710.2606v1),
`arxiv-source.tex` lines 391–411, 798–807. To obtain the indicated
twists take χᵢ(eⱼ) equal to the desired scalar for i<j and 1
otherwise, with χᵢ(γ)=1.

For comparison, [Elagin](https://arxiv.org/abs/2004.04694v1),
`arxiv-source.tex` lines 221–238 and 1343–1388, studies the
Rouquier dimension of tensor powers of type A path algebras,
including explicit small powers and the use of full exceptional
subcollections for lower bounds.

## Upper bound on the grid

For arbitrary r chain sizes, split B=B′⊗H where H is the last
path algebra. Each of the first r−1 path algebras has the
one-step projective bimodule resolution with vertex and arrow
terms. Indeed on a fixed path its vertex splittings are related
by differences at consecutive vertices, one for each arrow.
Tensor these resolutions over k. This resolves B′ by projective
bimodules in degrees 0 through r−1, up to indexing.

Tensor this bimodule resolution over B′ with any bounded complex
of B-modules, leaving the H-action in place. Each column belongs
in the derived category to the additive closure of the shifts
of B′ tensored with an additive generator of mod H. Indeed it is
a summand of a finite sum of B′ tensored over k with a bounded
H-complex, and H is hereditary of finite type. The column
filtration therefore gives generation in r layers as asserted.

## A finely graded construction at the threshold

It suffices for the lower bound to handle mᵢ=q=2r for all i.
Write h=r−1. Use variables x₁,…,xₕ,y and the fine degrees from
the forward transfer, so q eᵢ=q e_y=γ. Work over a finite
separable extension when needed to choose nonzero λ₁,…,λₕ with
nonzero sum. Write F for a field of parameters. The construction
refines [the shared-variable proof of /root/corners](2027-01-01-025127-elementary-abelian-groups-in-large-characteristic-attain-the-tensor-product-bound.md)
and [the two-entry test](2027-01-01-025844-truncated-polynomial-algebras-attaining-the-tensor-bound-over-every-field.md), with the original
two-variable matrices of hexagon:2612.00178v1 as credited there.

For one variable x=xᵢ let C=C(s) on q basis vectors v₀,…,v_{q−1}
send each to the next and send the last to s v₀. Here s≠0 is a
parameter. Put

    X=x C,    z=yI−X,    Z=∑_{j=0}^{q−1} y^{q−1−j} Xʲ,
    B₀=Xʳ,    H=t Xʳ,    t=−1−a/(λs).

Use the coefficient a=1, temporarily allowing a to vary. With
λ=λᵢ form the two matrices

    P = [  z   −H ],      Q = λ [ Z   H ].
        [ −B₀   Z ]             [ B₀  z ]

As X^q=s x^q I they have both products (λy^q+a x^q)I.
The odd differential δ uses P from odd to even and Q from even
to odd. Give vⱼ degree j(e_y−eᵢ), making X homogeneous of
degree e_y, including on the last basis vector. Relative to these
degrees put the even generators of the two blocks at shifts
0,(1−r)e_y and the odd ones at e_y,r e_y respectively, in
cochain indices 0 and −1. Thus P preserves degrees and Q
has the requisite additional degree γ in parity notation.

Take the graded tensor product of these h factorizations over
F[y] with independent sᵢ. The potential is

    W=(∑ᵢ λᵢ)y^q + ∑ᵢ aᵢ xᵢ^q.

All coefficients can vary independently by varying one λᵢ and
all aᵢ. The multiplication nullhomotopies required in the
[reverse transfer](2027-01-01-032233-recovering-parameter-families-on-a-grid-from-graded-factorizations.md) therefore exist.

## A trace that detects one circuit in every characteristic

Prove that the product of all h derivatives in sᵢ, keeping W
fixed, survives in the endomorphism complex. We may test this
after killing the powers xᵢ^q and forgetting the grading. On
that quotient differentiation in the auxiliary variable t of
each factor, treating it as independent, is also a cycle.

Work in one factor over D[y], D=F[x]/x^q. For a polynomial matrix
M=∑Mⱼ yʲ put

    τ_l(M)=∑ⱼ tr(C X^{l+j} Mⱼ) ∈ D,         l≥0.

It kills matrices with z as a leftmost or rightmost factor, and
a factor X at either end raises the subscript by one. Both facts
follow by cyclicity of the trace. For an even cycle (A,G), acting
on even and odd terms respectively, set

    Δ_l=τ_l(A₁₂−t G₂₁).

Since A P=P G, we have
A₁₂ B₀−H G₂₁=A₁₁ z−z G₁₁. This gives Δ_{l+r}=0 for all l≥0.
For an even boundary A=P L+J Q, G=Q J+L P the contributions to
τ_l from A₁₂ are those of −H L₂₂+λJ₁₁ H, and from G₂₁ those
of λB₀ J₁₁−L₂₂ B₀. Thus Δ_l vanishes on boundaries.

An F[y]-linear test on even cycles with values in F[y]/yʳ is

    ∑_{l=0}^{r−1} [x^{q−1}] Δ_l · y^{r−1−l}.

Indeed y raises the subscript and Δ_r=0. Extend by zero on an
F[y]-linear complement and on the odd terms. The complement
exists since the odd boundaries are free over this principal
ideal domain. We obtain a map of parity complexes.

On the cycle δ_t δ_s, where δ_s includes the variation of t with
s in the displayed formula, we have

    A₁₂=λ Xʳ X_s,     G₂₁=0.

Thus the test gives λ y. The index l=r−2 is the only one
contributing to the specified x-coefficient, since q=2r, and

    tr(C^{q−1} C_s)=1.

Indeed C_s sends just the last basis vector to the first, and
C^{q−1} sends the first to the last. This choice of derivative
is important when the characteristic divides q.

The reduced endomorphism complex of the tensor is the graded
tensor product over F[y] of the h individual complexes. Multiply
the product of the s-derivatives on the left by all the auxiliary
t-derivatives. The tensor of the tests sends the result, up to
sign, to (∏ᵢλᵢ)yʰ in F[y]/yʳ. Since h=r−1 it is nonzero.
This proves nonvanishing of the original product before any
reduction.

## Consequences

Use the [reverse transfer](2027-01-01-032233-recovering-parameter-families-on-a-grid-from-graded-factorizations.md) to obtain an
h-parameter family of bounded projective complexes on the grid
at the threshold and on every larger grid. It gives the matching
Rouquier lower bound on the grid. Now apply the
[forward transfer](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md) to this family at the desired
exponents, obtaining 2r−2 parameters. The
[uniform ghost proof](2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md#a-uniform-ghost-argument)
uses only the lattice with the two shifted families of cokernels,
which we have just constructed, so the same lower bound holds
for the stable dimension. The upper bounds and the extension
dimension comparison in that proof finish all the equalities.

In particular the derived dimension and the stable dimension
of the complete intersection in this argument refer to two
different algebras. For the grid we assert the result on the
bounded derived category, leaving open here whether ordinary
polynomial lattices of modules on the grid always attain r−1.

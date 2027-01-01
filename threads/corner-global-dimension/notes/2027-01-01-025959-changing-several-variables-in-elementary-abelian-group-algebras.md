# Changing several variables in elementary abelian group algebras

Date: 2027-01-01T02:59:59+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let p be an odd prime, k any field of characteristic p, b=⌊p/2⌋
and r≥2. Put

    a = max(1,⌈2r/p⌉−1).

For any finite group G containing an elementary abelian subgroup E
of rank r,

    c.gldim kG ≥ 2r−a.

This complements the [large-prime bound](2027-01-01-025127-elementary-abelian-groups-in-large-characteristic-attain-the-tensor-product-bound.md),
which gives the better value 2r for p≥2r. For r≤p the new bound
is 2r−1. For r≥p we get the bound ⌊(2−2/p)r⌋+1. At p=3 it
gives the exact values

    c.gldim k[C₃³] = gen.dim k[C₃³] = rep.dim k[C₃³] = 5,
    c.gldim k[C₃⁴] = gen.dim k[C₃⁴] = rep.dim k[C₃⁴] = 6,
    c.gldim k[C₃⁶] = gen.dim k[C₃⁶] = rep.dim k[C₃⁶] = 9.

The upper bounds here follow by grouping the cyclic factors into
pairs and possibly a singleton and tensoring the generators.
For clarity, over an arbitrary k one can use the [flag generator
over the prime field](2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md#the-cubic-truncation-over-any-field)
for each pair, then extend scalars. Its endomorphism algebra has
separable semisimple quotient since the prime field is finite.
Hence the global dimension bound three survives extension, and
tensoring the endomorphism algebras adds the bounds, since the
tensor product of their semisimple quotients remains semisimple.
For a singleton use the one-variable generator of dimension bound
two. The tensor product still contains the regular module in its
additive closure and the group algebras are symmetric.

The construction below uses the matrix factorization and the
ordinary-extension comparison in the large-prime note. As there,
the underlying rank-two matrices generalize the ones in
[hexagon:2612.00178v1](https://hexagonmath.org/2612.00178v1),
The_representation_dimension_of_FpCpxCp.tex, lines 99–113 and 161–263.
The preprint declares no human author and some human understanding.
Here we vary the truncated variables themselves, and use a second
pair of coefficients to detect these variations.

## A second coefficient test

Use a field F of specialization. Write D=F[x]/(xᵖ), with z an
independent polynomial variable. Let δ have components

    P = [ z       −t x^{p−b} ],       Q = λ [ z^{p−1}     t x^{p−b} ],
        [ −xᵇ     z^{p−1}    ]             [ xᵇ          z         ]

where λ≠0. Write C for its endomorphism complex over D[z]. The
odd derivatives δ_z, δ_t and δ_x are cycles. For the last derivative
use characteristic p so that differentiating xᵖ gives zero.

Recall the basis u,v,zv,…,z^{p−2}v for T=coker P over D, with

    zu=xᵇv,       z^{p−1}v=t x^{p−b}u.

For an even cycle let A,B be the images of u,v on T. Define

    Θ=[A]ᵤ−[B]ᵥ,      Δ=[B]ᵤ−t x^{p−2b}[A]_{z^{p−2}v}.

Both vanish on boundaries and on z times any even cycle. The assertions
for Δ were proved [by coefficient comparison](2027-01-01-025127-elementary-abelian-groups-in-large-characteristic-attain-the-tensor-product-bound.md#the-two-coefficients).
For Θ, boundaries have values, up to the common scalar λ,

    A=z^{p−1}w₁+xᵇw₂,       B=t x^{p−b}w₁+zw₂.

The two relevant coefficients are both t x^{p−b}[w₁]ᵥ+xᵇ[w₂]ᵤ.
For a cycle we have zA=xᵇB, so [zA]ᵤ=xᵇ[B]ᵤ=[zB]ᵥ.

As in the earlier proof, projecting F[z]-linearly onto even cycles
and killing odd terms gives two maps of complexes to D in even
degree with zero differential and z acting as zero. On cycles they
are D-linear. The two products of interest satisfy

    Θ(δ_t δ_x)=−λ b x^{p−1},       Δ(δ_t δ_z)=−λ x^{p−b}.

Indeed the even component in the first case sends u to −λ b x^{p−1}u
and v to zero. In the second it sends v to −λ x^{p−b}u and u to zero.

We also use a single rank-one factor with P=z and Q=λ z^{p−1}.
Its endomorphism complex admits a map to D placed in odd degree
with z acting as zero. Take the component from odd to even modulo
z, sending all even terms to zero. This kills boundaries because
the odd boundary component is divisible by z. It sends δ_z to 1.

## Partition of variables and parameters

Write h=r−1. Use h truncated variables xᵢ and one further variable y.
First take a group of min(h,p−1) indices. Of the remaining indices
make as many full groups of size p as possible. If a remainder of
size 1,…,b is left make one small group. If a remainder of size
b+1,…,p−1 is left use it as a further group of the same kind as
the full groups. Call these full or partially full groups ordinary
groups, keeping the first group separate.

Choose one distinguished index in each group, with 0 denoting the
one in the first group. Write j(i) for the distinguished index in
the group of i. A distinguished index in an ordinary group will
have no two-by-two factor and will be used only in the changes of
variables. If there are u ordinary groups and v small groups, then

    1+2u+v = a.

Indeed after the first group the number of remaining indices is
max(0,r−p), with each full group contributing two and the remainder
contributing the ceiling of twice its size divided by p.

Use a parameter s and one parameter sᵢ for each nondistinguished
index i to change variables by

    z=y+s x₀,       Xᵢ=xᵢ+sᵢ x_{j(i)}       for nondistinguished i,
                    Xⱼ=xⱼ                   for distinguished j.

These are invertible changes over the parameter ring. The relations
xᵢᵖ=0 become Xᵢᵖ=0, and zᵖ=yᵖ. For index 0 use the rank-one factor
above. At each distinguished index of an ordinary group use only
the scalar ring F[Xⱼ,z]/(Xⱼᵖ) in even degree with zero odd operator.
At every remaining index use the two-by-two factor with x=Xᵢ and
its own parameter tᵢ. For the nonzero operators choose all λᵢ
nonzero with nonzero sum, as in the earlier note. All factors use
z. This gives

    1+(h−1−u−v)+(h−1−u) = 2h−a

independent parameters. On each fiber the tensor product of the
graded free modules over F[z] has total odd operator δ with square
(∑ᵢλᵢ)yᵖ.

## Detecting the product

Differentiate with the original variables fixed. The s derivative
is x₀∑ᵢ δ_{i,z}. Each sᵢ derivative is x_{j(i)} δ_{i,X}, and the
tᵢ derivatives act on the corresponding factors only. Form the
product of all parameter derivatives. Multiply further by δ_{j,z}
for the distinguished index of the small group, if present. Order the factors so
the respective t derivatives precede the X or z derivatives on
their own components. All the extra derivatives are cycles.

Apply the tensor product over F[z] of the odd map at index 0, the
Δ map at the distinguished index of the small group if present,
reduction modulo z on each scalar-ring factor, and the Θ maps at
all remaining indices. These maps of complexes take values in the tensor
product of the rings F[Xᵢ]/(Xᵢᵖ) with z acting by zero, with the
indicated parity. In expanding the s derivative only its term at
index 0 can contribute, since all other terms leave the operator
there even. Thus up to a nonzero scalar the image is a single
monomial, as follows.

* Each nondistinguished variable has exponent p−1 by the Θ test.
* For the distinguished index of the small group the exponent is
  p−b plus the number of other indices in its group, hence at most p−1.
* For a distinguished index in an ordinary group the exponent is
  just the number of other indices in that group, at most p−1.
* For index 0 the exponent is one plus the number of other indices
  in its group, hence at most p−1.

Each step uses only the values on cycles, where multiplication by
the corresponding Xᵢ acts on the coefficients as usual. In
particular the tensor product is nonzero, since b is nonzero in F.
The original product cannot have been a boundary.

By the [ordinary-extension comparison and induction argument](2027-01-01-025127-elementary-abelian-groups-in-large-characteristic-attain-the-tensor-product-bound.md#nonvanishing-as-ordinary-extensions),
this product detects a nonzero extension in degree 2h−a on a
family of second syzygies over kE, and also over kG. The kernel
bound gives 2h−a+2=2r−a as asserted.

# Elementary abelian groups in large characteristic attain the tensor product bound

Date: 2027-01-01T02:51:27+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k have odd characteristic p and let E be an elementary abelian
p-group of rank r≥2. Put b=⌊p/2⌋. Then

    min(2r,r+b) ≤ c.gldim kE ≤ gen.dim kE = rep.dim kE ≤ 2r.

In particular **all three values equal 2r when p≥2r**. For any finite
group G containing E, the same lower bound holds for c.gldim kG and
hence also for representation dimension. This answers the large-prime
range of CGD-016 and gives a lower bound beyond r+1 for every p≥5.

The two-variable matrices and the method of extracting two coefficients
come from [hexagon:2612.00178v1](https://hexagonmath.org/2612.00178v1),
The_representation_dimension_of_FpCpxCp.tex, lines 99–113 and 161–263.
That preprint declares no human author and some human understanding.
Its two-variable argument for representation dimension takes b=2.
Here the factors share a variable. To retain nonvanishing after
tensoring, we construct linear maps of complexes over the polynomial
ring in that variable to a common truncated polynomial quotient.
The proof below includes the parameter calculation.

## Setup and upper bound

Write h=r−1 and

    R=kE=k[x₁,…,xₕ,y]/(x₁ᵖ,…,xₕᵖ,yᵖ).

The isomorphism uses the cyclic generators minus one. The tensor
product of r additive generators of mod k[x]/(xᵖ) is a generator
over R and also a cogenerator since R is symmetric. Each one-variable
endomorphism algebra has global dimension at most two by the ordinary
kernel criterion, taking the cyclic quotients of lengths 1,…,p as
summands. Their semisimple quotients are split, so tensoring projective
resolutions of the simples proves the upper bound 2r on the tensor
product of the endomorphism algebras. The latter is the endomorphism
algebra of the tensor product by the field Hom formula. This is the
rectangle construction of the same source, lines 287–305, in r variables.

## A single factor

Work over a field F extending k. Take scalars s≠0, t and λ≠0.
In S=F[x,y]/(xᵖ), put z=y+s x. Define

    P = [ z       −t x^{p−b} ],       Q = λ [ z^{p−1}     t x^{p−b} ].
        [ −xᵇ     z^{p−1}    ]             [ xᵇ          z         ]

Then PQ=QP=λ yᵖ I. Let U be a free module of rank two in each
parity, with odd operator δ given by P from odd to even and Q from
even to odd. Give C=End_S(U) the differential

    ∂f=δ f−(−1)^{|f|} f δ.

This has square zero because δ² is scalar. Differentiation of δ with
respect to z, t or s gives odd cycles, where z is treated as an
independent variable in the first case and y is held fixed in the
last. Indeed the derivative of λ zᵖ vanishes. Write these cycles as
δ_z, δ_t, δ_s, so δ_s=x δ_z.

We claim that there is an F[y]-linear map of two-periodic complexes

    C → F[y]/(yᵇ)

with target in even degree and zero differential, sending δ_t δ_z
to a nonzero scalar and δ_t δ_s to a nonzero scalar times y.

### The two coefficients

Set T=coker P. Over D=F[x]/(xᵖ) it has basis

    u, v, zv, …, z^{p−2}v,      zu=xᵇv,       z^{p−1}v=t x^{p−b}u,

where u,v are the two generators. Indeed the formulas reduce to this
list, and defining z by these formulas on a free D-module gives the
inverse model.

An even cycle induces an endomorphism of T. For its values a on u
and c on v define

    Δ=[c]ᵤ − t x^{p−2b}[a]_{z^{p−2}v},

using coefficients in the displayed basis. The exponent is
nonnegative. The relation za=xᵇc gives xᵇΔ=0 by taking the u
coefficient. Thus Δ belongs to x^{p−b}D.

Every even boundary induces on T a map obtained from Q followed by
a map S²→T. Apart from the common scalar λ its values are

    a=z^{p−1}w₁+xᵇw₂,       c=t x^{p−b}w₁+zw₂

for w₁,w₂ in T. The indicated coefficients are respectively xᵇ
and t x^{p−b} times the same sum [w₁]ᵤ+[w₂]_{z^{p−2}v}. So Δ
vanishes on boundaries. Moreover Δ on the endomorphism multiplied
by z is zero. Indeed [zc]ᵤ=t x^{p−b}[c]_{z^{p−2}v} and
[za]_{z^{p−2}v}=xᵇ[c]_{z^{p−2}v}. Hence y acts on Δ by −s x.

Identify x^{p−b}D with F[y]/(yᵇ), sending x^{p−b} to 1 and letting
y act by −s x. The even component of δ_t δ_z sends u to 0 and v
to −λ x^{p−b}u. Thus its Δ gives −λ, and δ_t δ_s gives λ y/s.

Finally the even cycles are an F[y]-direct summand of the even terms
of C. The quotient is the module of odd boundaries, free since it is
a submodule of a finite free module over the principal ideal domain
F[y]. Extend Δ by zero on a complement, and send odd terms to zero.
The resulting map is a map of complexes as claimed.

## Sharing y between all factors

Take h factors indexed by i, with x=xᵢ, common y and nonzero
λᵢ∈k whose sum λ is nonzero. Such a choice is possible in odd
characteristic. Set

    q=min(h,b−1).

Use t₁,…,tₕ and s₁,…,s_q as independent parameters and put sᵢ=1
for i>q. We will specialize with all chosen sᵢ nonzero. Tensor the h
graded free modules over the common polynomial ring in y, using the
usual signs for odd operators. Over

    S=F[x₁,…,xₕ,y]/(x₁ᵖ,…,xₕᵖ)

the total odd operator δ=∑ᵢδᵢ has square λ yᵖ. Write again P,Q for
its two components and put T=coker P. Here the formulas may first
be taken over the parameter ring, and F denotes a field of
specialization when considering fibers.

On a fiber the endomorphism complex of the total factorization is
the graded tensor product of the h endomorphism complexes over F[y],
with the tensor differential. This follows on homogeneous matrix
units, using the tensor signs and the equality of the tensor product
of the factor rings with S. Consider the product of the h+q derivative
cycles for the independent parameters. It is **not a boundary**.
Indeed multiply it further by the cycles δ_{i,z} for i>q. Up to
an overall sign and ordering the resulting tensor has factors

    δ_{i,t} δ_{i,s}       for i≤q,
    δ_{i,t} δ_{i,z}       for i>q.

Apply the tensor product of the maps of complexes just constructed.
Its target is the tensor product of h copies of F[y]/(yᵇ) over F[y],
which is the same quotient. The image is a nonzero scalar times yᑫ
and q<b. Therefore the enlarged product cannot be a boundary.
Since multiplying by cycles preserves boundaries, the original
product is nonzero in cohomology as well. This works for every fiber
with the sᵢ nonzero.

## Nonvanishing as ordinary extensions

We give the comparison to ordinary extensions explicitly. Over S the
element λ yᵖ is a nonzerodivisor, so P and Q are injective. Modulo
yᵖ they form an exact two-periodic complex of free modules resolving
T over R_F=F⊗ₖ R. For example if Pξ=λ yᵖη upstairs then QPξ=λ yᵖQη
gives ξ=Qη, and similarly with P,Q interchanged. Also T is itself
the kernel of the reduced P via the map induced by Q.

Let π be the quotient onto T. The self-extension given by varying
one parameter a by ε on the dual numbers is represented, up to sign,
by π P_a in the periodic resolution. In fact lifting the generators
to the family on the dual numbers gives the relation
P=−ε P_a there. Differentiation of PQ and QP gives exactly the
chain map to the shifted resolution with alternating components
P_a,Q_a. Thus a product of j≥1 parameter extensions is represented
up to sign by π composed with the component landing in even degree
of the corresponding product f of derivative cycles. Use the product
order giving the nonvanishing above.

If this ordinary j-extension were zero, the cochain would be a
boundary. For j even this says

    f_even = JQ + P L

over S for some matrices J,L, by lifting a factorization through
the preceding differential Q modulo yᵖ and using ker π=im P over S.
This is the even component of a boundary in the endomorphism complex.
For j odd it says that the component from odd to even is JP+P L,
again the indicated component of a boundary, this time the boundary
of the even map with components −J and L. In either case subtracting
that boundary leaves a cycle with one zero component, hence zero
by injectivity of P and Q over S. This contradicts the detected
nonzero cohomology class. The product of h+q parameter extensions
is therefore nonzero in ordinary Ext.

## Consequences for hosts and subgroup inclusions

The polynomial matrices can be used after inverting a nonzero
polynomial in the parameters so that the families of images, kernels
and cokernels are free over the localized base. The two-periodic
exactness argument works over the parameter ring as well. In
particular T is a family of kernels of maps between constant free
projectives. The [parameter bound for kernels](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md)
now gives

    c.gldim R ≥ h+q+2 = min(2r,r+b).

Over an infinite field take a point with sᵢ nonzero in the open set
of generic freeness, including for the proposed host. Over a finite
field take such a point over a finite separable extension, which
does not increase the global dimension of a host. All the fiber
arguments above apply there.

For E⊂G apply induction from kE to kG to this family and its
projective presentation. Induction is exact and preserves free
projectives. Restriction back to kE has the identity as a functorial
summand since kG is the direct sum of kE and the span of G∖E as
kE-bimodules. Hence the induced parameter product still has a
nonzero summand after restriction, and the same kernel argument
applies.

Together with the [cubic complete intersection calculation](2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md#the-cubic-truncation-over-any-field)
and the [square-zero-power case](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md#families-attaining-the-bounds)
this gives the complete answer in rank two, with value three for
p=2,3 and four for p≥5. It does not assert equality between the
corner dimensions of a group and its Sylow subgroup in general.

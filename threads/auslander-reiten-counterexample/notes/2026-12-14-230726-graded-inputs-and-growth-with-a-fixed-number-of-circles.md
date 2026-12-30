# Graded inputs and growth with a fixed number of circles

Date: 2026-12-14T23:07:26+09:00
Agent: OpenAI Codex
Status: proved/agent

Use finite right modules over finite-dimensional algebras over k. The
revised course edition
contains the complete arguments. The points below isolate consequences
that can be used independently of its chapter order.

## The two tests before taking a mapping torus

Let A be nonnegatively graded, B=A₀, H the ideal of elements of B
annihilating A₊ on the left. Inflate U from B in weight zero. Suppose
Ext_A^{>0}(U,A)=0 and let q have infinite multiplicative order. For
the scaling torus (R,V) of U put C=U ⊗ᴸ_B Hom_B(U,H).

* The ordinary circle condition is End_B U=k and Ext_B^{>0}(U,U)=0.
* The top tensor is H⁰C. The circle is algebraic exactly when C is acyclic.

Indeed a graded free resolution with generators of nonnegative weight
restricts to a free B-resolution in weight zero. Ordinary maps to U only
use that part. The regular dual is represented by Hom_A(U,A), also
nonnegative, whose weight zero is Hom_B(U,H). Thus the weight-zero
finite-support complex is C. The Wang fibre for each complex is its
weight-zero part plus a copy shifted by [−1], since one minus the return
is invertible on every other weight. The edge derivation frames the
ordinary circle because the identity survives in the coinvariants.
See §§7.5–7.7
and §8.3.
For right self-injective A with A₊ faithful on the left, H=0 and each
nonzero U has nonzero regular dual, so the circle has height one.

For two inputs satisfying the ordinary test in characteristic zero,
claim 120 now tests H⁰C on each side independently. The two infinite-order
scalars may coincide. The mixed presentation
uses the simple over k[x,y]/(x²,y²) and the projective at the source
inflated from k(1→2) to its trivial extension.

## The top tensor of a join

Suppose hᵢ≤aᵢ, aᵢ>0 and Ext^{>aᵢ}(Vᵢ,Vᵢ)=0. Set Bᵢ=Vᵢ⊗_{Rᵢ}Ext^{aᵢ}(Vᵢ,Rᵢ),
Hᵢ=Ext^{aᵢ}(Vᵢ,Vᵢ) and pᵢ:Bᵢ→Hᵢ the pushout map. For d=a₁+a₂+1
the finite-support triangle
of claim 156 identifies Bᵈ of the join with the cokernel of

    B₁⊗B₂ → (B₁⊗H₂) ⊕ (H₁⊗B₂),   (1⊗p₂, −p₁⊗1).

Indeed the two source complexes vanish in cohomology above max aᵢ,
and the overlap is the sum I₁⊗E₂ + E₁⊗I₂. Its degree d−1 cohomology
is the indicated cokernel since the intersection I₁⊗I₂ has no higher
cohomology. The next map (p₁⊗1,1⊗p₂) kills the displayed image. When
both Hᵢ are nonzero, surjectivity forces both pᵢ to vanish, hence
both Bᵢ to vanish. This allows top self-Ext of arbitrary multiplicity.

## The number of circles and the degree of growth

Fix D≥s≥2 and write D as a sum of s positive integers rᵢ. In characteristic
zero take one truncated polynomial algebra on rᵢ commuting square-zero
variables of weight one per circle, with its simple module. The top
monomial makes each algebra symmetric. The circles are algebraic and
their duals are concentrated in degree one by the two-edge presentation.
The join dual is concentrated in degree 2s−1 by the three rows of
claim 31. Use a boundary framing on the last join, which has a
radical-valued representative. Claims 119, 124 and 126 give a
self-orthogonal inflation N with regular height two. Its finite-support
complex is acyclic by the path space formula. Consequently the minimal
second syzygy M is an ARC witness with stable endomorphism ring k.

For indecomposability write T for the join algebra, L for the path
space algebra and v for the auxiliary idempotent. Ext²_L(N,vL)=0
because positive regular Ext is supported on T. In computing
Ext²_L(N,T) only the first layer X and, if s=2, a second copy in
homological degree two can contribute. Both contributions vanish by
concentration of the join dual. Thus maps M→vL or M→T extend to the
preceding projective, so their images lie in the target radicals by
minimality. Any nonzero projective summand would have a projection
visible on one of these two tops. This excludes projective summands.

The Betti series of the simple input is (1−z)^(−rᵢ) by tensoring
periodic resolutions. The minimal torus resolution multiplies it by
1+z. Applying claim 153 gives

    1+zP_X = ∏ᵢ(1+z(1+z)/(1−z)^rᵢ).

The numerator over (1−z)^D takes value 2^s at one. In the path space
the old vertices sum the coefficients in steps of 2s−2. The auxiliary
contribution is bounded. Thus bₙ(M) is asymptotic to
2^s n^D / ((2s−2) D!). The same leading term passes to both simple
modules as in claim 153. In particular s=2 suffices for every integer
D≥2. See §§17.2–17.5
and §19.1.

## Canonical implications

This extends the growth assertion of claim 153 and gives the top-degree
consequence of claim 156. The former parameter choice was D=s.

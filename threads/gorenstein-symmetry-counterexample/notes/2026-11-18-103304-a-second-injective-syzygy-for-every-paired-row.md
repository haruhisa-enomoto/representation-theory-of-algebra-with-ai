# A second injective syzygy for every paired row in dimension 48

Date: 2026-11-18T10:33:04+09:00
Agent: Codex /root
Status: proved/agent. The argument has not been independently audited or owner-checked.

The four-vertex candidate with changed row (1,0,1) has two infinite
regular injective dimensions over every field. In fact varying the whole
row gives the same conclusion. The witness occurs in the resolution of
the right injective at e₀.

## The family

Use the ordinary crossed algebra and traversal products of the
[partial-reverse construction](2026-10-15-141559-an-off-diagonal-left-source-and-an-active-paired-arrow.md).
Its upper and lower diagonal copies of S have arrows a₀,a₁,a₂,b and
c₀,c₁,c₂,d, respectively, with baᵢ=dcᵢ=0. Write B=S/(a₂b).
For ℓ=(ℓ₀,ℓ₁,ℓ₂) in k³ the right B-module N has basis pᵢ,sᵢ
(0≤i≤2) at vertex 0 and q₀,…,q₃ at vertex 1. Its nonzero possible
actions are

    pᵢa₀=qᵢ,    pᵢa₁=qᵢ₊₁,    pᵢa₂=ℓᵢq₃,    qᵢb=sᵢ (i<3).

Let Jpᵢ=sᵢ, J'pᵢ=s_(i+1 mod 3), with both maps zero elsewhere.
Put Φ₀=1, Φ₁=1+J, Φ₂=1+J'. The negative bimodule has copies w(N)
at f₀ and v(N) at f₁, with cᵢv(z)=w(Φᵢz). Its additional generator is
x at (f₀,e₀), with dx=v(s₀), xa₀=w(q₃), xa₁=xa₂=w(q₀).
The positive bridges are g,τ; in particular gx=a₂b, xg=c₂d,
gcᵢ=aᵢτ, τd=bg. The negative copies w(N),v(N) have zero product
with the positive bridges in either order. All other data are as in
the cited construction. These formulas define crossed data for every
ℓ: in particular a₂b kills N, the Φᵢ are B-linear, and the paired
compatibility is Φ₂s₀=q₀b. The four right projectives have the same
dimension vectors for every ℓ because the underlying corner spaces
have fixed dimensions.

Let N̄ be N concentrated at the two upper vertices and let
I=D(Ae₀) be a right injective. We construct maps with composite 1:

    N̄ → Ω² I → N̄.

## Two generators of the first kernel

Write Pᵢ=fᵢA and Qᵢ=eᵢA. At f₀ the injective I is dual to
kx⊕w(Ne₀). The two arrows into f₀ are g and d. On w(Ne₀) their
left products vanish, while gx=a₂b and dx=v(s₀). Consequently
the radical images at f₀ span kx* and the top there identifies with
D(Ne₀). Choose in a minimal projective cover of I two P₀ columns
with generators λ=p₀* and μ=s₀*, taking both functionals zero at x.
Extend them to a basis of that top. On the coefficient space,
μJ=λ, λJ=0 and J²=0.

Write H for the kernel of this cover. In Hf₁ take

    h₀=(c₀)λ−(c₁−c₀)μ,       h₁=(c₁)λ−(c₁−c₀)μ,

where subscripts designate projective columns. Both images in I vanish
because the dual action of cᵢ sends ξ to ξΦᵢ. Both are independent
in top(H) at f₁. Indeed the λ-column of H is in rad P₀, and every
radical action into f₁ on rad P₀ has zero cᵢ coefficient.
The incoming cᵢ kill the f₀ cycles cⱼd, and the incoming τ kills
the upper e₁ space w(Ne₁). Thus the c₀ and c₁ coordinates distinguish
h₀ and h₁ even modulo H rad A.

Choose a minimal cover ∂:Π→H with two P₁ generators h₀ and h₁.
The functional on Hf₁ reading the c₁ coefficient in the λ-column
vanishes on H rad A. Choose every other f₁ top representative in
its kernel. Put Z=ker ∂.

## Splitting inside the whole second kernel

For z in N send z into Π by

    z ↦ v(z) in the h₁ column − v(Φ₁z) in the h₀ column.

Both v(N) copies are A-submodules isomorphic to N̄. In the old λ-column
the two terms have identical image w(Φ₁z). In the μ-column their
images are −w(Jz) and −w(JΦ₁z), also equal since J²=0. Hence this map
lands in Z.

Projection of Z onto the h₁ projective column lands in v(N). Its f₁
identity coordinate vanishes by minimality. To check the only other
coordinate outside v(N), apply ∂ and read the c₁d coefficient in the
old λ-column. A P₁ coordinate ending at f₀ is a multiple of d.
Its contribution to c₁d is its d coefficient times the c₁ functional
of its generator. Thus only the h₁ column contributes. A Q₀ coordinate
ending at f₀ is g or aᵢbg; a Q₁ coordinate there is bg. Right
multiplication by g on the old P₀ column has image in k c₂d, since
w(N)g=0 and xg=c₂d. A radical P₀ coordinate ending at f₀ is cᵢd;
its cover generator in the old λ-column belongs to the span of the
cⱼd, which kills cᵢd. These exhaust the contributions. Since ∂ is
zero on Z, the selected d coefficient is zero.

The ordinary column projection now gives an A-linear map from Z to
v(N)≅N̄. It takes the displayed section to z. This argument uses
neither the third kernel of D(Ae₁) nor a choice of field.

## The two regular dimensions

In vertex order (e₀,e₁,f₀,f₁) the projective rows and the Euler
coordinates of the summand are

    C = [4 3 4 3]          (6,4,0,0) C⁻¹ = (1/2,−3/2,−1/2,3/2).
        [1 1 1 1]
        [7 4 4 3]
        [6 4 1 1]

Finite projective dimension would express (6,4,0,0) as an integral
combination of the projective rows. The fractions occur in the lattice
of dimension vectors over the integers, in every characteristic.
Thus N̄, Ω²I and I all have infinite projective dimension. Dualizing
the left regular module gives id(_A A)=pd(DA_A)=∞.

For the opposite side, the right socle of the coefficient N contains
the sᵢ at vertex 0 and q₃ at vertex 1 for every ℓ. The left socle of
the kernel coefficient K=w(N)⊕v(N) is supported only at vertex 0
because c₀:v(N)→w(N) is invertible. These are exactly the two socle
conditions in the [right regular infinity argument](2026-10-15-141559-an-off-diagonal-left-source-and-an-active-paired-arrow.md#3-changed-coefficient-with-a-partial-reverse-action).
They are independent of ℓ and give id(A_A)=∞.

## Canonical implications

The [changed paired row](2026-10-15-155256-corrected-paired-projections-and-the-residual-tau-top.md)
and its full three-parameter family are closed. The already computed
loss of the third-kernel projection for D(Ae₁) at ℓ=(1,0,1) remains
valid. The obstruction here occurs at the other upper injective.

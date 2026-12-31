# Obstructions to extending the five-object embedding

Date: 2026-12-31T21:10:54+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, without independent audit or owner check

The [global-dimension-two embedding on five generators](2026-12-31-210228-a-global-dimension-two-embedding-for-five-of-the-six-generators.md)
for CGD-027(b) cannot be completed inside the same host, even with
only three of the images prescribed. Adjoining the missing object
as a new source of that host also fails. A relation detected at
the auxiliary vertex z forces at least 2r² dimensions of a Tor
group that must vanish for such a source. These statements concern
particular constructions. They leave the unrestricted embedding
problem open.

## Setup

Use the notation of the cited note and its [six-object input](2026-12-31-210050-a-directed-derived-partner-still-has-a-level-three-corner.md).
We work with linear categories, composing in traversal order and
writing h_i=Hom(i,−) for the covariant projective right module.
We use the perfect hull of the linear category with Hom(i,j)
in the specified direction. This is equivalently the perfect
category of contravariant modules, with the same global dimension
bounds by opposites.

Write L,U,V,u,z,v for T_L,W′_u,W′_v,T_u,T_z,T_v in Γ. Its
hereditary full subcategories on the first and last triples are
X and Y. Write A_i=[L^{m_i}→W′_i] in degrees −1,0, where
m_u=2r and m_v=4r. The terms on the left are canonically
L⊗C(L,i)² and the maps are given by the corresponding arrows
of Γ. Also T_s=[L→zʳ] in degrees 0,1 with entries d_j.
Write N=Γ(L,−)|Y. The crossing from W′_i to Y is

    Y_i = ker[ P_i ⊕ (D C(L,i))²⊗N → I_i² ],

for P_i=Y(i,−) and I_i=D Y(−,i). On the second term the map
is path evaluation. Composition from L into W′_i reads the
corresponding slot of the second term. Precomposition along
an arrow x:U→V acts on elements with first component zero
by D C(L,x) on both dual slots. These formulas follow from
the universal triangles, as in the six-object calculation.

The linear host Γ̂ is opposite to the additive category generated
by the h_i and the pure Y modules in the finite submodule list of
the five-object embedding, using one copy per indecomposable.
Thus in addition to Γ we have objects E_Z for the nonprojective
indecomposable Y-submodules Z of sums of N and Y-projectives.
Here nonprojective refers to Z as a Y-module. In particular

    Γ̂(i,E_Z)=Hom_Y(Z,h_i|Y),     Γ̂(E_Z,i)=Z(i),

where Z is extended by zero to X.

## An Euler identity

Write χ for the Euler pairing on the perfect hull of Γ̂. Every
object S in that hull satisfies

    χ(A_u,S) + 2χ(S,u) = 11χ(S,A_u) − 6χ(S,A_v) + χ(u,S).

It suffices to check the identity on the indecomposable objects
of Γ̂, since they generate the Grothendieck group. On L,U,V,u,z,v
the four expressions on the left or right have values

    S                         L    U    V    u    z    v
    χ(A_u,S) + 2χ(S,u)        0   −1   −6    1    0    2
    χ(S,A_u)                  0    1    0    0    0    0
    χ(S,A_v)                  0    2    1    0    0    0
    χ(u,S)                    0    0    0    1    0    2

by the path spaces and the displayed kernels. For example the
dimensions of Y_u(u),Y_v(u) are 2r²−1 and 4r²−4.

For S=E_Z there is no nonzero map of Y-modules Z→P with P
projective. Its image would be projective by hereditariness and
split from Z. Thus Z embeds into some Nᵃ. The evaluation map

    (D C(L,i))² ⊗ Hom_Y(Z,N) → Hom_Y(Z,I_i)²

is surjective. Every functional on Z(i) extends along the inclusion
into N(i)ᵃ, and one may use the corresponding coordinate maps to
N. Consequently χ(A_u,E_Z)=−2 dim Z(u), precisely cancelling
2χ(E_Z,u). All three terms on the right vanish.

The missing A_s would have χ(A_s,A_u)=χ(A_s,A_v)=χ(A_s,u)=r
and χ(A_u,A_s)=χ(u,A_s)=0 by the two blocks and the crossing
in the six-object input. This gives 2r=5r, impossible. Thus the
three fixed images A_u,A_v,u alone already prevent an extension
inside Γ̂. The argument also works if they are shifted together.

## An obstruction to adjoining a source

Suppose a new source with scalar endomorphisms is adjoined to Γ̂
and represents A_s, retaining the five original images. Its outgoing
maps to Γ̂ form a covariant module R of projective dimension at
most one if the enlarged algebra has global dimension at most two.
Indeed R is the radical of the projective at the source, and
projective resolutions of modules supported on Γ̂ use only old
projectives. Put R₀=R|Γ.

First, any R of projective dimension at most one has

    Tor₁^X(R₀|X, Γ(−,z)|X) = 0.

To see this, restrict a length-one projective resolution to Γ,
obtaining

    0 → G₁ → G₀ → R₀ → 0

with each G_i a sum of h_j and pure Y terms. The restrictions to
X are projective. For each G_i the multiplication map

    G_i|X ⊗_X Γ(−,z)|X → G_i(z)

is injective by the form of the summands. Naturality and the
injection G₁(z)→G₀(z) give the desired Tor vanishing.

Next, the required Hom from A_s to T_s has zero degree-zero part,
by the nonzero trace at the source. Hence for E=R₀(L) the map

    E → R₀(z)ʳ,     e ↦ (R₀(d_j)e)_j

is injective. The Hom from A_s to each A_i for i=u,v gives
exact sequences

    0 → E ⊗ C(L,i)² → R₀(W′_i) → M_i → 0

compatible with the two arrows a,b. Indeed one computes these Hom
groups by applying R₀ to the displayed complexes for A_i, and
the arrow maps are the lifts from the universal triangles.

For each l lift the l-th basis vector of M_u to w_l∈R₀(U).
Write x_l=b−λ_l a and let B_l∈E⊗C(L,v)² be the unique vector
whose image is R₀(x_l)w_l. On X write p_i=X(i,−). There is an
exact projective presentation

    0 → p_V^r → p_U^r ⊕ (E⊗p_L) → R₀|X → 0,

with l-th relation (x_l,−B_l) using x_l in the l-th p_U slot.
Indeed E⊗p_L maps injectively by the exact sequences and the
quotient has the standard Kronecker presentation of M.

Define a functional φ_l on C(L,v) by

    φ_l(c_h a)=δ_hl,     φ_l(c_h b)=λ_l δ_hl.

It kills every d_j t and every c_h x_l. Place φ_l in either of
the two dual slots, giving φ∈(D C(L,v))². For every j the vector

    ν_j=(0,φ⊗d_j) ∈ Y_v(z)=Γ(V,z)

belongs to the kernel defining Y_v since φ_l kills d_j t.
Moreover x_l ν_j=0 since φ_l kills C(L,u)x_l. Composition with
an arrow L→V evaluates that arrow by φ and multiplies d_j.
Applying R₀ to x_l ν_j=0 gives

    0 = R₀(ν_j) R₀(x_l) w_l = R₀(d_j) ((1⊗φ) B_l).

Joint injectivity now gives (1⊗φ) B_l=0. After tensoring the
presentation with Γ(−,z)|X, the vector ν_j in the l-th relation
slot therefore maps to zero in both components. The r choices
of l, two choices of slot and r choices of j give 2r² independent
elements of Tor₁. This contradicts the necessary vanishing.

The Tor argument also excludes any other enlargement of Γ in
which every representable restricts to a module G with G|X
projective and multiplication G|X⊗_X Γ(−,z)|X→G(z) injective,
followed by adjoining A_s as a source. It uses neither a general
bound on projective dimensions after restriction to corners nor
any assertion about arbitrary complexes in larger hosts.

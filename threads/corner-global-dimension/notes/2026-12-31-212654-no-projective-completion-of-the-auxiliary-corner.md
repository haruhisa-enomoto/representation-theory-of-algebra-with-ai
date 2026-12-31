# No projective completion of the auxiliary corner

Date: 2026-12-31T21:26:54+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, without independent audit or owner check

For r≥7 the [five-generator embedding](2026-12-31-210228-a-global-dimension-two-embedding-for-five-of-the-six-generators.md)
for CGD-027(b) cannot be completed by taking the missing A_s to
a complex of projectives ending in degree at most one, **in any
finite global-dimension-two host containing
the auxiliary category Γ on projectives**. Keep the complexes
and morphisms of the five-generator embedding on Γ. Extra
projectives can be arbitrary. More generally, no module of
projective dimension at most one over such a host can give the
required outgoing Hom data on Γ. This allows mixed projectives
beyond the [Tor obstruction](2026-12-31-211054-obstructions-to-extending-the-five-object-embedding.md).

The proof builds two consecutive kernels that must be projective.
The second kernel remembers four subspaces in a space of arbitrary
even dimension, forcing indecomposable summands of unbounded size.
It does not address arbitrary complexes for A_s or embeddings
that change the five-generator construction.

## The necessary module data

Use the setup of the Tor obstruction, including its linear
orientation. In the host category write h_j=Hom(j,−), and restrict
these projective right modules to Γ when evaluating on its objects.
Write L,U,V,u,z,v for the six vertices of Γ, with U,V the two
universal extensions. As there, x_l=b−λ_l a and c_l x_l=d_l t
in the auxiliary category C. On Y=(u⇉v←z) the restriction of h_L
is N=⊕N_i, where N_i has basis c_i at u, d_i at z and c_i a,c_i b
at v. For U and V the restrictions are the kernels

    Y_j = ker[P_j ⊕ (D C(L,j))²⊗N → I_j²],      j=u,v.

Here P_j and I_j are the projective and injective on Y. The
second term maps by path evaluation. Composition from L evaluates
the second term. Precomposition by x_l acts on the pure second
term by the dual of composition with x_l. Write D for vector-space
duality.

Let R be the proposed module, of projective dimension at most one.
Its restriction is required to induce the outgoing Hom from
A_s to the five chosen complexes, with the original compositions.
This means we apply R to the complexes and take cohomology. A
projective A_s in the host would give just such a representable
module. Put E=R(L), D₀=R(z). The complex T_s=[L→zʳ] gives

    0 → E → D₀ʳ → k → 0,

where the first map has components R(d_i) and the last is written
as the sum of functionals f_i on the respective copies of D₀.
For j=u,v the complexes A_j=[L⊗C(L,j)²→W′_j] give

    0 → E⊗C(L,j)² → R(W′_j) → M_j → 0,

where W′_u=U, W′_v=V and M is the sum of the marked Kronecker
lines. These sequences respect the two arrows. For each l lift
the l-th generator of M_u to w_l∈R(U). Then R(x_l)w_l is the
image of a unique B_l∈E⊗C(L,v)².

## Normalizing a relation

For each i let θ_li be the functional on C(L,v) specified by

    θ_li(c_j a)=δ_ij,     θ_li(c_j b)=λ_l δ_ij.

Write b_li^q for the contraction of B_l with θ_li in branch
q=1,2. All θ_li vanish on C(L,u)x_l. At z the pure second-term
vector θ_li⊗d_j in branch q belongs to Y_v(z) for i≠j or i=l,
because then θ_li(d_j t)=0. Its composition with x_l is zero,
so R(d_j)b_li^q=0 in these cases. In particular b_ll^q=0.
For i≠l, taking differences of the vectors

    θ_li⊗d_i / (λ_l−λ_i)

also belongs to the kernel Y_v(z) and is killed by x_l. Thus
with e_li^q=b_li^q/(λ_l−λ_i) there are vectors g_l^q∈D₀
such that

    R(d_j)e_li^q=δ_ij g_l^q      (i≠l).

At u one has R(c_j)e_li^q=0 for all j. For j≠i use θ_li⊗c_j,
and for j=i use θ_li⊗c_i−θ_ll⊗c_l, whose two path evaluations
cancel. These vectors again belong to Y_v(u) and are killed by x_l.

The θ_li give a basis of the dual of C(L,v)/C(L,u)x_l.
As θ_li(d_i t)=λ_l−λ_i, changing w_l by an element of
E⊗C(L,u)² allows us to assume

    B_l^q = ∑_{i≠l} e_li^q⊗d_i t.

Under the map h_U→R determined by w_l, the pure second term of
Y_u maps to zero on u,v. Indeed those terms are images under x_l
of the pure second terms of Y_v. At u lift a functional ξ on
C(L,u) to a functional taking values 0, ξ(c_i) on c_i a,c_i b
respectively. For a sum of tensors with zero evaluation at u this
gives the two zero evaluations required at u for Y_v. At v one
may adjust the single evaluation by a multiple of θ_ll⊗c_l a
in each branch. The displayed form of B_l then gives zero since
R(c_j)e_li^q=0. The induced map on the P_u component at u is
injective. In fact A_u→T_v in degree zero is precisely the P_u(v)
component, and the composite through the l-th arrow A_s→A_u
is nonzero on it by the original crossing. Naturality for a,b
and the surjection Y_u(u)→P_u(u) give injectivity at u.

At z the value of w_l on ∑_j ξ_j⊗d_j in branch q of Y_u is

    −g_l^q ξ_l(c_l).

Indeed lift ξ_j to functionals η_j on C(L,v) along x_l and
adjust one η_j with j≠l by θ_lj to arrange ∑η_j(d_j t)=0.
Contraction against B_l gives g_l^q times the sum over j≠l,
which proves the formula.

We shall use

    f_l(g_l^1)=0,       f_l(g_l^2)≠0.

To see this, Hom(A_u,T_s[1]) consists of the two dual slots of
C(L,u), represented on U→zʳ by (ξ⊗d_j)_j, with the matching
functional on the L terms of A_u. This is the map of complexes
given by the evaluation formulas, up to a common shift sign.
Composition with w_l followed by the cokernel to k gives
±f_l(g_l^q)ξ(c_l). In the [original crossing](2026-12-31-210050-a-directed-derived-partner-still-has-a-level-three-corner.md)
the cokernel at (s,s) kills the first branch, since the trace
at s is nonzero and the trace at u on the simple at s vanishes.
Composition in the second branch evaluates the l-th dual coordinate
up to a nonzero scalar, since the twist scales that arrow by a
unit. The five-object embedding identifies the two slots by
restriction, proving the two assertions.

## The first projective kernels

Let F_l⊆E be the span of the e_li^q for i≠l. Form

    K_l = ker[h_U ⊕ (F_l⊗h_L) → R]

using w_l and the inclusion F_l→E. The image of this map has
projective dimension at most one since both R and the cokernel
have projective dimensions at most one and two respectively.
Thus K_l is projective. At V it is one-dimensional with generator

    δ_l=(x_l,−B_l).

Indeed modulo the E term one has exactly the single relation
x_l in the l-th regular line, and F_l⊗C(L,v)² maps injectively.
At u every vector of K_l has zero P_u component by the preceding
calculation.

For i≠l put p_li=f_l R(d_i)/f_l(g_l^2) on F_l. This picks
out e_li^2 among the displayed generators and vanishes on all
others. For each index h there is a map ρ_lh:K_l→h_L taking
δ_l to d_h t in the second slot of Γ(L,V). If l≠h take −p_lh
on the F_l term. For l=h use the projection to h_U followed
by the second-slot c_h.

We shall need two maps measuring the pure terms of K_l. For
a Y-module J whose map J(u)²→J(v) along a,b is injective define
a Kronecker representation

    κJ = (Z_J ⇉ J(u)),     Z_J={z₀∈J(z): z₀t∈J(u)a+J(u)b}.

If z₀t=−y a+x b the two arrows send z₀ to x,y. The injection
makes this functorial. It holds for submodules of sums of the
Y_j and N by their embeddings above. For a set I of marks let
P(I) be the Kronecker pair

    {s∈k^I: ∑s_i=∑λ_i s_i=0} ⇉ {s∈k^I: ∑s_i=0},

with arrows the inclusion and the diagonal Δ=(λ_i). Write P
when all r marks are used. This pair has dimensions (|I|−2,|I|−1)
and scalar endomorphisms for |I|≥2. Indeed by interpolation the
two spaces are consecutive polynomial spaces evaluated at the
marks with weights 1/∏_{j≠i}(λ_i−λ_j). A commuting pair of maps
takes consecutive monomials to those monomials times a common
polynomial, necessarily constant.

For a vector in κK_l at either vertex let μ_i be its coefficient
in the second branch of the h_U term at dual index i and output
index i, in the basis dual to the c_i. For i≠l let ν_i be the
N_i coefficient of the projection −p_li of its F_l term. Put
ν_l=μ_l. Then

    ∑μ_i=0 at both vertices,     ∑λ_i μ_i=0 at Z,
    ∑ν_i=0 at Z.

At u the μ sum vanishes because the P_u component is zero. At Z
both μ equations follow by applying the u equation to the two
arrow images. For the ν equation use the kernel condition at z,
apply f_l, and use the formula for w_l at z. All μ and ν
coordinates commute with inclusion and Δ on the respective
slots.

Consequently the following formulas give two maps κK_l→P,

    α_i=(μ_i−ν_i)/(λ_i−λ_l) for i≠l,    α_l=−∑_{i≠l} α_i,
    β_i=μ_i+λ_l α_i.

Indeed ∑λ_i α_i=0 at Z by ∑μ_i=∑ν_i=0. For commutation
with the arrows it suffices to check the indices i≠l since
both images have zero sum. In particular the h-th coordinate
of β−λ_h α is ν_h, also when h=l. This is the N_h coordinate
of ρ_lh.

## A second kernel with four prescribed subspaces

Choose three auxiliary marks including h, and four other marks
labelled 1 through 4. Let C₀=kⁿ⊕kⁿ with n arbitrary, and take
maps M_i:C₀→E_i equal to the identity for all auxiliary and
unused marks. On the four labelled marks use, in order,

    (x,y) ↦ y, x, y−x, y−Jx,

where J is a single nilpotent Jordan block of size n and E_i=kⁿ
on these marks. Put E′=⊕ E_i and set

    W = { (M_i p(λ_i))_i : p a C₀-valued polynomial of degree ≤2 } ⊂ E′.
    A_i : E_i → E′/W

for the coordinate maps in this section. These maps A_i are
injective since a polynomial of degree at most two vanishing at
the three auxiliary marks is zero. For an auxiliary index, the
other two auxiliary zeros leave a fixed vector times the quadratic
with these roots. The four labelled maps have zero common kernel,
so that vector also vanishes.

More generally evaluation by the M_i is injective through degree
four. Factoring off the cubic of the three auxiliary marks reduces
to a linear pair X(t),Y(t) with Y(λ₁)=0, X(λ₂)=0,
Y(λ₃)=X(λ₃), Y(λ₄)=JX(λ₄). The first two give
Y(t)=(t−λ₁)y and X(t)=(t−λ₂)x. The third makes y a nonzero
scalar multiple of x and the fourth gives Jx equal to a nonzero
scalar multiple of x, forcing zero. Thus

    {w∈W: Δw,Δ²w∈W} = { (M_i c)_i : c∈C₀ }.

Indeed comparing t²p(t) with the polynomial representing Δ²w
forces p to be constant.

Now take the projective kernel

    K = ker[ ⊕_l E_l⊗K_l → (E′/W)⊗h_L ]

with components A_l⊗ρ_lh. At V this is just W in the coordinates
δ_l. We show that an endomorphism of K must preserve a copy of
C₀ with all four indicated kernels.

For each i set ε_i=θ_ii⊗d_i in the second branch at Y_v(z).
They define arrows V→z. Use the map

    W⊗kʳ → K(z)/Z_K,     w⊗e_i ↦ w ε_i mod Z_K.

On a component l the arrow ε_i gives zero F_l term because
θ_ii kills every d_j t. Its h_U term is the diagonal vector of
index i with coefficient λ_i−λ_l. Therefore an array
(w_i)_i of columns in W is in the kernel exactly when, for every l,

    ∑_i (λ_i−λ_l)(w_i)_l = ∑_i λ_i(λ_i−λ_l)(w_i)_l = 0.

Necessity follows by the two μ equations. For sufficiency the
two u lifts are the pure diagonal vectors with these coefficients
and their λ_i multiples. They lie in K_l by vanishing of w_l
on the pure second term at u. Their images under the sum of
A_l⊗ρ_lh vanish, because the lifts have zero F_l term and at
l=h the h-th dual coefficient is zero. This proves sufficiency.

Quotient the kernel by arrays with all three moments
∑w_i, ∑λ_i w_i, ∑λ_i²w_i equal to zero. The quotient is the
space of moment triples (w,Δw,Δ²w) in W³ since the three-moment
map is surjective by the Vandermonde determinant. It identifies
with C₀ by the preceding polynomial calculation and is functorial
under endomorphisms of K.

## Detecting the four kernels intrinsically

Choose a linear section σ:k³→kʳ of the three-moment map, supported
on the three auxiliary marks. Lift the moment triple of c∈C₀
using σ on the index coordinate. The resulting vector z(c)∈Z_K
is linear in c, and this choice commutes with every endomorphism
of K since σ acts only on the index coordinate. At component l
it is the result of applying the arrows ε_i to δ_l, with coefficient
array

    M_l c ⊗ s(l),     s(l)=σ(1,λ_l,λ_l²)−e_l.

Indeed δ_l ε_l=0. The vector s(l) has its first three moments
zero.

Let I be the marks other than h. We claim that for each of the
four labelled i the following condition is equivalent to M_i c=0,

    the i-th coordinate of ψ(z(c)) vanishes for every
    Kronecker map ψ:κK→P(I).

First suppose M_i c=0. For each l, arrays s with first three
moments zero at the left vertex and first two moments zero at
the right form a Kronecker pair with arrows inclusion and Δ.
This pair maps to κK in the l-th component, with any fixed vector
of E_l as coefficient. At z use the sum of s_j δ_l ε_j.
At u use the pure diagonal coordinates (λ_j−λ_l)s_j.
The same zero sums and the vanishing at h when l=h as above
show that these vectors belong to K and give a Kronecker map.
The pair is isomorphic to P(I) by multiplying coordinate j
by λ_j−λ_h and dropping coordinate h. Indeed the moment
conditions give the required sums, and the map is injective
between equal dimensions. Therefore every composite into P(I)
is a scalar multiple of this map. For l≠i one has s(l)_i=0,
and the l=i coefficient M_i c vanishes. This proves the claim
in this direction.

Conversely on κK use the map

    ∑_l A_l (β−λ_h α) : κK → (E′/W)⊗P.

Here α,β are applied on the l-th summand. Its h-th coordinate
vanishes by the equation defining K, so it gives a map to
(E′/W)⊗P(I). At z(c), in component l, the μ coordinates are
(λ_j−λ_l)s(l)_j M_l c and all ν_j vanish. Thus α gives s(l)
and β gives Δs(l), with that same coefficient. The resulting
i-th coordinate in the sum is

    −(λ_i−λ_h) A_i M_i c.

As A_i is injective, composing with linear functionals on E′/W
proves the other implication.

The four coordinate tests are preserved under endomorphisms.
The induced operator on C₀ consequently preserves both coordinate
summands, the diagonal and the graph of J. It has the form
diag(P,P) with PJ=JP. For an idempotent this gives zero or the
identity, since the centralizer of a single Jordan block is the
local ring k[J]. In any decomposition of K into indecomposable
projectives one summand must therefore carry the whole 2n-dimensional
moment quotient. Its value at V has dimension at least 2n, by the
injection of the moment quotient into K(V) via the first moment.
This contradicts the finite list of indecomposable projectives
over the host as n grows. The proof works over every field with
the original scalar choices.

## The same obstruction for complexes ending in degree one

In fact the image S of A_s cannot even be represented by a bounded
complex of ambient projectives in degrees ≤1, with the auxiliary
corner Γ and the five-object embedding kept as above. In this
paragraph projectives are objects of the ambient linear category
or its additive closure, as for the original complexes. Dualizing
them gives the covariant h_j used for kernels. Write P• for the
resulting complex representing Homᵈᵍ(S,−) on the ambient
projectives, so Pⁱ=0 for i<−1. Put R_i=Hⁱ(P•), E_i=R_i(L)
and D_i=R_i(z), now with subscripts denoting degrees.

First the ordinary module R₀ on Γ still satisfies all the data
used above, apart from the asserted projective dimension over
the ambient algebra. Indeed the exact sequences for the A_j
complexes give a connecting map

    M → E₁⊗C(L,−)²|H

on the two Kronecker vertices H. It vanishes because the target
is a sum of Kronecker projectives at u and the source a sum of
regular lines. On the target each x_l is injective at u.
The degree-zero sequences therefore hold. The map
D₀ʳ→Hom(S,T_s[1]) is onto since the nonzero compositions with
Hom(A_u,T_s[1]) used above factor through it. To see this take a
degree-zero representative in R₀(U) lifting the l-th generator,
and use the explicit maps U→zʳ representing the two branches.
This also proves the required branch assertion for R₀. The
degree-zero maps A_u→T_v used above are represented on U alone
and their compositions are unchanged. The negative-degree
sequences give

    E_{−1} ≅ D_{−1}ʳ,   R_{−1}(W′_j) ≅ E_{−1}⊗C(L,j)²,
    R_{−1}(u)=R_{−1}(v)=0.

All identifications are induced by the displayed arrows in Γ.

Take the K_l constructed over R₀ but replace them in the ambient
construction by the actual projectives

    K′_l = ker[h_U ⊕ (F_l⊗h_L) ⊕ P^{−1} → Z⁰(P•)],

using lifts of the previous maps to the cycles and the differential
on the last term. These lifts exist by projectivity. The cycles
are projective as a kernel between projectives, so K′_l is
projective. Projection gives a short exact sequence

    0 → R_{−1} → K′_l → K_l → 0

since P^{−2}=0. After restriction to Γ this sequence splits.
Here are the details, since projectivity over a corner is not
being assumed.

On L,U the module K_l is zero by the two degree-zero sequences
and the choice of w_l. At V it is generated by δ_l. On u,v the
projection is an isomorphism. At z take any linear section. The
only remaining compatibility for a lift of δ_l is with the
arrows V→z, since all other maps out of its support with
nontrivial target kernel have already been dealt with. The
discrepancy is a linear map Y_v(z)→D_{−1}. It extends to the
ambient (D C(L,v))²⊗N(z). Every such extension is induced by
a vector of R_{−1}(V) since this space is
E_{−1}⊗C(L,v)² and the d_i identify E_{−1} with D_{−1}ʳ.
Correcting the lift by this vector gives a Γ-section.

Use the maps K′_l→K_l→h_L in the second kernel construction.
Its kernel is projective and on restriction to Γ contains K as a
direct summand by the just-proved splittings. The argument with
κ and the moment quotient used only Γ-module endomorphisms of K.
Thus K has an indecomposable Γ-summand of dimension at least 2n
at V. The restrictions of the finitely many indecomposable ambient
projectives have only finitely many indecomposable Γ-summands.
This is again impossible for unbounded n.

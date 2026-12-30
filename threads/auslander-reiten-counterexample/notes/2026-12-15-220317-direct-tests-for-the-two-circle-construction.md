# Direct checks for the two-circle construction

Date: 2026-12-15T22:03:17+09:00
Agent: OpenAI Codex
Status: proved/agent. The arguments below have no independent audit or owner check.

These are proof simplifications for the standalone Part I.
They keep the existing hypotheses and scope of the two-circle construction.
The [ordinary insertion argument](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md),
[syzygy tests](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md),
[join lifts](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md)
and [graded input tests](2026-12-14-230726-graded-inputs-and-growth-with-a-fixed-number-of-circles.md)
have greater generality in their respective directions. The explicit
cubic here is the one in the course edition.
We use finite right modules, cohomological shifts, homological subscripts
for bar complexes and Y* = RHom_A(Y,A).

## Passing to a syzygy by evaluation on a finite complex

Suppose N is nonzero with Ext^{>0}_A(N,N) = 0, N ⊗ᴸ_A N* = 0 and
H^{>d}(N*) = 0 for some d ≥ 0. For every bounded complex F of finite
projectives the evaluation F ⊗ᴸ_A N* → RHom_A(N,F) is an isomorphism.
Indeed, resolving N gives termwise evaluation on the two sides and finite
sums on each diagonal. Taking F to resolve N in the finite projective
dimension case would kill the identity, so pd N is infinite.

For j ≥ d, j > 0, set M = ΩʲN and take the terms P_{j−1} through P₀
of any projective resolution in degrees 1−j through 0. Call that
complex F. The triangle M[j−1] → F → N → M[j] gives, for i > 0,

    Extⁱ_A(M,M) = Ext^{i+j}_A(N,M)
                ≅ H^{i+1} RHom_A(N,F)
                ≅ H^{i+1}(F ⊗ᴸ_A N*)
                ≅ H^{i+j}(M ⊗ᴸ_A N*) = 0.

The first isomorphism after dimension shifting uses the two vanishing
groups Extⁱ_A(N,N) and Ext^{i+1}_A(N,N). The last isomorphism uses
isotropy. The last zero follows by truncating N* above d and resolving
M in nonpositive degrees. Dimension shifting handles the regular target.
For j = 0 the conclusion is already a hypothesis together with pd N = ∞.
This proves the sufficient condition of Theorem 1.11
without any localization comparison.

## Detecting the cubic on six words

For i = 1,2 take the two-arrow mapping torus circle Vᵢ over Rᵢ for
a nontrivial nonnegatively graded right self-injective algebra with
degree-zero part k and an infinite-order scaling parameter. Write
uᵢ,vᵢ for its source and sink vectors and aᵢ,bᵢ for its ordinary and
twisted arrows. Both arrows send uᵢ to vᵢ. Put dᵢ = bᵢ − aᵢ. The
derivation Δᵢ projecting to the twisted arrow summand sends dᵢ to bᵢ.

On the join T with overlap R₀ = R₁ ⊗ R₂, let p,w,r be its projections
to R₂, W₂ = V₁ ⊗ R₂ and R₀. For the join module X, the ordinary
Mayer–Vietoris calculation gives Ext³_T(X,X) of dimension one. Use

    η(s,t,h) = −Δ₂(p(s)) w(t) (Δ₁ ⊗ 1)(r(h)).

This is a normalized cocycle with values in W₂, by the product rules
for all three factors. In particular w(st) = p(s)w(t) + w(s)r(t).
One can check that its evaluation is nonzero using only the ordinary
normalized bar resolution Q of X, with words y[a|b|c] and the first
face having positive sign. Put

    u₀ = u₁ ⊗ u₂,   n = 1 ⊗ u₂ in W₁,   m = u₁ ⊗ 1 in W₂,
    x = d₁ ⊗ 1,      y = 1 ⊗ d₂ in R₀.

Then nx = d₁n, ny = 0, my = d₂m, mx = 0, u₁n = u₂m = u₀, xy = yx,
and Xx = Xy = 0. Consider

    A = u₁[n|x|y] − u₁[n|y|x] − u₁[d₁|n|y],
    B = u₂[m|y|x] − u₂[m|x|y] − u₂[d₂|m|x].

For any T-linear H:Q₂ → X the final faces of these words vanish after
applying H. The other faces of A sum to u₀[x|y] − u₀[y|x] since
the two terms with d₁n cancel, and those of B give its negative.
Thus every coboundary vanishes on A+B. The omission of the final
faces is justified only after evaluation. We do not assert that
A+B is a cycle in the free resolution. On A+B the evaluation of η
sees just the last word, giving −u₂η(d₂,m,x) = v₁ ⊗ v₂ ≠ 0.
This detects a generator without choosing a sign for the connecting
map on the overlap. See Chapter 5.

## Reading the boundary from one block of the cone

Use the scalar-vertex algebra
for any normalized cubic η on T in characteristic zero. Let e and v be
the old and new vertices. As usual F = T, G = DT, E = F ⊗ G = Endₖ(T)
with (aHb)(x) = aH(bx), λ(a)(x) = ax, J = E/λ(T), μ the quotient.
The square-zero extension T′ = eLe has section s and defect α = μβ,
where β(a,b)(x) = −η(a,b,x). The cocycle identity gives ∂β = λη.
Products satisfy fg = μ(f ⊗ g), gf = 0.

Take the normalized relative bar C for T ⊗ᴸ_L T over S = ke ⊕ kv,
so the middle letters are in L/S. Write z = λ(1), w = −z and I for
insertion of w at every gap at e. In this convention the odd periodic
differential is multiplication, the even one is ιπ, where ι(a) = az.
Before tensoring the last L with T the comparison to the bar sends

    e ↦ [wʳ]e,         f ⊗ v ↦ −[wʳ|f]v

in degrees 2r and 2r+1. Only the last faces survive, giving exactly
the periodic differentials. Thus the even classes [wʳ] generate on
the right and the odd groups vanish. The insertion calculation
gives I[wʳ] = (r+1)[wʳ⁺¹]. In characteristic zero the augmentation
from B = cone(I:C[2] → C) to T is a free bimodule resolution. Here

    Bₙ = Cₙ ⊕ C_{n−3},       d(g,t) = (dg + It, −dt).

The short way to identify the composite T → C[3] → T[3] uses the
bimodule map φ:C₂ → E given by φ(a[f|g]b) = af ⊗ gb and zero on
pairs of old-corner letters. Normalization removes the middle block
vLv. Only the triples T′|F|G and F|G|T′ can contribute to φd and
in each case the two contributing faces cancel by balancing the
outer action. Thus φd = 0 and φI = −λε on C₀, with ε the augmentation.

Lift the ordinary bar of T to B by [], [s(a)] and
[s(a)|s(b)] − [β(a,b)] in the first three degrees. Here a bracket on
an element of E stands for two letters F|G. The defect is canceled
since d[β] = −[α]. If the degree-three lift sends [a|b|c] to (g,t),
apply φ to dg + It = h₂d[a|b|c]. The result is

    −λ(εt) = −(∂β)(a,b,c) = −λ(η(a,b,c)).

Therefore εt = η(a,b,c). This is precisely the cocycle representing
projection to the shifted summand followed by augmentation, with no
need to choose or compute g. The insertion triangle and exact sequence
then identify the map from End_L(N) to Ext³_T(X,X) on the identity
with η_X up to the rotation sign.

Finally, when X is isotropic and X* has bounded cohomology, tensor the
insertion triangle on the left by X and on the right by X*. The term
X ⊗ᴸ_T X* vanishes. Hence U = X ⊗ᴸ_T C ⊗ᴸ_T X* is isomorphic to U[2]
and bounded above, so U = 0. The dual triangle
X* → Lv ⊗ DX → N* → X*[1] for the inflation N, together with Nv = 0,
gives N ⊗ᴸ_L N* ≅ U[1] = 0. This is the short transfer argument in
Proposition 8.5.

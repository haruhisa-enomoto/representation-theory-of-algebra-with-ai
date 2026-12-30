# Sharp lower bounds for extra maps on Bongartz's domain

Date: 2026-11-28T07:50:45+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Write D for the full category of finite two-arrow Kronecker modules (V,W;α₁,α₂) without the simple injective I₀=(k,0) as a summand. Equivalently the combined map h:V→W² is monic. For a faithful exact functor G define the excess at Pₙ,Iₘ, n,m≥1, to be dim Hom(GPₙ,GIₘ)−(n+m).

Over algebraically closed k a finite-dimensional algebra A is E-infinite if and only if some faithful exact k-linear G:D→mod A has excess strictly less than n(m−1) at a single pair n≥1,m≥2. One may instead use the full source mod K₂ and threshold nm. Indeed the [regular parameter grids](2026-11-28-074616-regular-jets-detect-fullness-between-the-transjective-tails.md#an-inequality-in-e-finite-type) give the lower bounds in E-finite type. In E-infinite type the [two-extension functor](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md) is exact, is faithful since both simple images are nonzero, and has bounded excess for all n,m. This equivalence asks for a faithful exact functor; the forward construction does not assert preservation of every indecomposable in D.

Both lower bounds in E-finite type are optimal, even on D if one asks for a representation embedding. The examples below work over every k. Their targets are split local algebras, hence brick-finite: a module of length larger than one has a nonzero noninvertible endomorphism obtained by mapping its simple top quotient to a simple submodule.

## The whole-source bound

Take the local algebra with two loops and radical square zero. Send X to V⊕W with its two loops acting by α₁,α₂ from V to W and by zero on W. This is faithful and exact on all modules. On D the common kernel of the loops is precisely W, so an A-map preserves W and induces a Kronecker morphism on V,W. Its additional block V→W′ is arbitrary. The comparison has a functorial retraction with square-zero kernel. Thus indecomposables and isomorphism classes are preserved and reflected on D. The same is true on the full subcategory excluding the sink simple: there W is the sum of the loop images, so all maps again preserve it. On Pₙ→Iₘ the additional block has dimension nm. Thus the whole-source bound is attained at every pair.

## The bound after excluding the simple injective

Take the local algebra on four loops a₁,a₂,b₁,b₂ with all paths of length three zero. For X∈D put C_X=W²/h(V) and let γᵢ:W→C_X be the coordinate inclusions followed by quotient. On the vector space V⊕W⊕C_X make aᵢ act by αᵢ from V to W and bᵢ by γᵢ from W to C_X, with all other blocks zero. The construction is functorial. Since h is monic on D, its cokernels give an exact functor there by the kernel-cokernel sequence. Thus the resulting functor G is exact.

The common kernel of a₁,a₂ is W⊕C_X and the sum of the images of b₁,b₂ is C_X. Every module morphism preserves this filtration and recovers a Kronecker morphism (p,q) on V,W. Its induced map r on C_X is precisely the map induced by q⊕q. Conversely a Kronecker morphism acts by these three diagonal blocks. The kernel of the retraction on Hom strictly decreases the three-step filtration, so its cube is zero. Units lift along the diagonal section, and an object has local endomorphism ring exactly when its image does. The functor is a representation embedding on D.

For the exact count, the three possible off-diagonal blocks of a map GX→GY are
```
u:V→W′,       w:W→C_Y,       v:V→C_Y.
```
Commutation with the four loops says γᵢ′u=0 and wαᵢ=0 for both i, with v arbitrary. For X=Pₙ the sum of the two αᵢ-images is all W, so w=0. For Y=Iₘ the representation (W′,C_Y;γ₁′,γ₂′) is its source reflection with vertices interchanged, namely Iₘ₋₁. When m≥2 its combined source map is monic, so u=0. Since dim C_Y=m−1, the excess is exactly n(m−1) at every n≥1,m≥2, simultaneously for this one embedding.

At m=1 the zero lower bound on D is also attainable by a representation embedding. Apply source reflection and interchange of vertices from D onto the subcategory without the sink simple, then apply the two-loop functor above. The reflection is exact on D and preserves the Hom spaces. It sends Pₙ to Pₙ₊₁ and I₁ to I₀=(k,0), so the extra block into the target sink has dimension zero. In particular for the restricted source fullness on Pₙ→I₁ alone cannot imply fullness on the regulars, explaining the index m≥2 in the [tail criterion](2026-11-28-074616-regular-jets-detect-fullness-between-the-transjective-tails.md).

In a putative counterexample to Démonet every faithful exact functor obeys the bounds, while some such functors also occur in brick-finite type with exactly the minimum possible excess. The outstanding implication needs a reason, specific to infinitely many bricks in the target, to produce a functor violating a bound.

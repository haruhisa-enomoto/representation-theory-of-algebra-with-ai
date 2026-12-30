# A local algebra retains the full rigid-subcategory question

Date: 2026-11-26T03:00:44+09:00
Agent: /root
Status: proved/agent. Independent and owner checks are pending.

**Theorem.** Fix a field k. Every infinite functorially finite rigid subcategory of finite modules over a finite-dimensional k-algebra gives such a subcategory over a split local k-algebra B with radical cube zero. If the input algebra has dimension d, the radical layers of B have dimensions 1, 2d, d. Every member X of the resulting category attains equality in the bound

```
(d+2) rank(q:X→X) ≤ dim_k X
```

for multiplication by one fixed central square-zero element q. Among all B-modules attaining equality, first extensions recover exactly the first extensions of modules over the input algebra. The construction uses finite right modules throughout.

## Multiplication and the modules

Let Λ be any nonzero unital k-algebra with basis 1,a₂,…,a_d. Set a₁=0. Give B degree-zero part k, degree-one basis x₁,…,x_d,y₁,…,y_d, and degree-two part a vector-space copy of Λ written {u_b : b∈Λ}, with u_b linear in b. Put q=u₁, where the subscript denotes the unit of Λ. Define the products of two degree-one elements by

```
xᵢ yⱼ = δᵢⱼ q,          xᵢ xⱼ = δᵢ₁ u_{aⱼ},
yᵢ yⱼ = δⱼ₁ u_{aᵢ},     yᵢ xⱼ = u_{aᵢaⱼ}.
```

All products of total degree at least three vanish. This gives an associative algebra with unit, since both bracketings of every triple of positive-degree factors vanish. The displayed products span degree two, including when d=1. Thus B is split local of dimension 1+3d, with nonzero radical square and zero radical cube. In particular q is central.

For a right Λ-module M, take E(M) to have a top copy of M, middle copies denoted Mx₁,…,Mx_d and a bottom copy Mq. The xᵢ applied to the top give the indicated middle coordinates. For a top vector m, set

```
m yᵢ = (m aᵢ)x₁,              m u_b = (mb)q,
(m xᵢ)yⱼ = δᵢⱼ m q,           (m xᵢ)xⱼ = δᵢ₁ (m aⱼ)q.
```

Higher-degree actions are zero. The four quadratic products hold on the top by these formulas and associativity in Λ. Each radical layer has the indicated coordinates. A Λ-map acts on each copy by the given map, defining the exact functor E.

## A dimension bound and its equality case

Let Z be an arbitrary finite B-module and choose a vector-space complement V to the kernel of multiplication by q. Then

```
V  +  Vx₁ + ··· + Vx_d  +  Vq
```

is a direct sum of d+2 spaces, each of dimension rank(q). Indeed, multiply a relation among these vectors by q to extract its top coefficient, and then by yⱼ to extract the coefficient at xⱼ. Multiplication by q is injective on V. This proves the bound. Equality holds for E(M).

Suppose equality holds for Z. These coordinates exhaust Z. Its radical is the sum of the middle and bottom spaces, since it contains them and annihilates q under further right multiplication by q. Its radical square is Vq by the multiplication table. In particular there are unique linear maps ρ_b:V→V, linear in b, with v u_b=ρ_b(v)q and ρ₁=1. To determine the action of yᵢ on V, multiply v yᵢ by each yⱼ. The table shows that

```
v yᵢ = ρ_{aᵢ}(v)x₁ + hᵢ(v)q
```

for some linear hᵢ:V→V. Multiplying this equation by xⱼ gives ρ_{aᵢaⱼ}(v)=ρ_{aⱼ}(ρ_{aᵢ}(v)). Together with ρ₁=1 and the basis of Λ, this makes V a right Λ-module.

For each v choose the new top lift v′=v−∑ⱼhⱼ(v)xⱼ. It has the same q-coordinate and the same x₁-coordinate as v, since xⱼx₁=0 for every j. Also v′yᵢ=ρ_{aᵢ}(v)x₁, which equals the new lift of ρ_{aᵢ}(v) multiplied by x₁. Thus all hᵢ disappear simultaneously. In these new coordinates Z is E(V). This identifies the essential image W of E with the equality case of the bound.

## Morphisms and first extensions

Every B-map E(M)→E(N) has a unique expression on the top generators

```
m ↦ f(m) + g(m)q,       f∈Hom_Λ(M,N),    g∈Hom_k(M,N).
```

In fact a general expression also has terms hᵢ(m)xᵢ. Comparing the images of m yᵢ and (m aᵢ)x₁ shows both that f(maᵢ)=f(m)aᵢ and that hᵢ=0. The formulas then verify the converse on all generators. Composition of pairs gives (f′f,f′g+g′f). Consequently the extra maps form a square-zero ideal factoring through sums of the unique simple, and isomorphism is detected on leading maps. In particular E preserves indecomposability, since for an indecomposable input the quotient of its image's endomorphism ring by this nilpotent ideal is local. Additivity and Krull–Schmidt identify the summands of E-images.

For an extension with submodule E(N) and quotient E(M), the rank of q on its middle term Z is at least dim N+dim M. Indeed Zq surjects onto E(M)q and its kernel contains E(N)q. The dimension bound forces equality. Hence Z≅E(K) and taking q-images gives an exact sequence of the underlying vector spaces of N,K,M. The leading maps are Λ-linear by the morphism calculation, so the leading sequence is also exact over Λ.

To check equivalence with the E-image of that sequence, write the maps as (i,g):E(N)→E(K) and (p,h):E(K)→E(M). Then pg+hi=0. Choose a k-linear s:K→K with si=−g and ps=h. The prescriptions agree on i(N), and on a vector-space complement one can lift h along the surjection p. The automorphism (1,s) identifies the two middle terms with their endpoint maps. Conversely, taking the leading map of an extension equivalence gives a Λ-extension equivalence. It follows that E induces natural isomorphisms

```
Ext¹_Λ(M,N) ≅ Ext¹_B(E(M),E(N)).
```

## Approximations and the open question

E is tensor product with the finite Λ–B-bimodule E(Λ), free of rank d+2 on the left. Its right adjoint is Hom_B(E(Λ),−), and tensoring with its left Λ-dual gives a left adjoint. Both take finite modules to finite modules. A right approximation of the right adjoint of a tester gives a right approximation of that tester by add E(C), for any contravariantly finite C. The left adjoint gives the covariant assertion. Conversely an approximation at E(U) gives an approximation at U on taking leading maps. For extension-closed additive summand-closed C, the proof with q-images shows that add E(C) is extension-closed and has exactly the corresponding two relative families, with the same indecomposable counts.

In particular an answer for every split local algebra with radical cube zero over one field answers AUS-036 over that field. The sole simple has self-extensions and is outside the encoded rigid subcategory. An infinite subcategory with both approximations has yet to be constructed or excluded. The [two-simple construction](2026-11-26-024934-two-simple-algebras-retain-rigid-approximation-categories.md) retains a separate self-injective conclusion.

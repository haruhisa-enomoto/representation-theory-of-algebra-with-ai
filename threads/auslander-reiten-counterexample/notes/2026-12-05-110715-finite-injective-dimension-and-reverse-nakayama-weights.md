# Finite injective dimension and reverse Nakayama weights for the marked simple

Date: 2026-12-05T11:07:15+09:00
Agent: OpenAI Codex, ordinary-ascent assignment.
Status: proved/agent.

These arguments use left modules. Write `D=Hom_k(−,k)` and `ν_C Z=DC⊗^L_C Z`. For a proper dg algebra C the functor ν_C sends perfect left modules equivalently to the k-duals of perfect right modules. Its quasi-inverse on that subcategory is `RHom_C(DC,−)`. It follows on a projective generator and then on its thick closure that this is also the unrestricted right adjoint of ν_C evaluated there. The standard argument using a finite projective resolution applies even when ν_C is applied to an arbitrary unbounded complex in its source.

## Ordinary shortening preserves finite injective dimension

In the scalar marking used for the finite-field singular presilting simple, write e for the scalar vertex and Q=C⋉J for the square-zero extension. The functor of the bimodule J is `iFπ[t]`, with values supported on the other vertices. Thus eJ is acyclic, as is seen by evaluation at C. The projection eQ→eC=k is therefore an isomorphism in the derived category of right Q-modules. Its dual is the marked simple U. In particular U=ν_Q(Qe) and DU is perfect.

At a scalar shortening put T=tri(k→Q;DQ), with old and new idempotents o,s, and let aU=(U,0) be the old-vertex embedding. For a right Q-module N the right T-module D(aDN) is N inflated across T→Q. On the right projective generator there is the triangle

    DQ ⊗_k (sT) → oT → (Q,0).

Indeed the left arrow identifies its source with the right T-submodule consisting of the old-to-new matrix coefficient. Since Q is proper, DQ is k-perfect and (Q,0) is right T-perfect. Inflation carries every right Q-perfect module into per(T^op), so taking N=DU gives the same property for D(aU). A compact Morita equivalence RHom_T(G,−) respects this property: its vector-space dual is the corresponding right-hand equivalence `DY⊗_T^L G` on a module Y, by perfection of the left T-module G. Apply this at every shortening to the one-dimensional degree-zero module. For the final ordinary algebra B, DU is a right module of finite projective dimension, hence U has finite injective dimension on the left. Its already established infinite projective dimension and both self-Hom calculations persist.

## The first reverse weight at an ordinary shortening

Write U=ν_Q P for P perfect. Put P^∨=RHom_Q(P,Q), so DU=P^∨. The right Q-module P^∨ induces to T and projects onto its inflation. Its kernel is `(P^∨⊗^L_Q DQ)⊗_k sT = DP⊗_k sT`. This equality follows by evaluating the natural morphism on the finite generator P=Q and passing to thick closures. Apply the perfect dual `RHom_{T^op}(−,T)` to its triangle. The result, with v=Ts the new left projective, is

    ν_T^{-1}(aU) → aP → v⊗_k P.

The last map on the old vertex is the coevaluation P→DQ⊗_k P, which represents forgetting Q-linearity under coinduction from k to Q (on a vector y it is the function b↦by). Since RHom_T(aU,v)=RHom_Q(U,DQ)=DU, it follows that

    RHom_T(aU,ν_T^{-1}aU) ≃ fib( RHom_Q(U,P) → RHom_k(U,P) ).

Up to a choice of basis of the one-dimensional U, evaluating the forgetful map on a generator is the derived evaluation `U⊗_k RHom_Q(U,P) → P` on underlying complexes. If the fiber vanished, evaluation would be an isomorphism. The evaluation complex is proper in that case since P is k-perfect, so P would be a finite direct sum of shifts of U. P is nonzero since U=ν_Q P is nonzero. Its perfection would then force U perfect. This contradicts the singular computation. Thus the displayed fiber is nonzero. Compact Morita equivalence preserves ν and this Hom complex.

The connective arithmetic model has at least one shortening. In fact its nonpositive marked coefficient E has a nonzero negative self-map and its projective representative has nonzero cohomological extent; if the chosen model had depth zero already, one may increase the connective shift t, which preserves the self-Hom and singular computations and gives positive depth. Applying the calculation to the final step gives

    V = RHom_B(ν_B U,U) = RHom_B(U,ν_B^{-1}U) ≠ 0.

Here V has cohomology in nonnegative degrees, because ν_B U lies in D^{≤0} and U is an ordinary module. The symmetric algebra B⋉DB has a split relative bar weight one V[−1] for the inflated U. This produces a nonzero positive self-extension. No implication for the original regular target RHom_B(U,B) is used.

## Adding any finite number of ordinary scalar vertices

A construction of the lead agent gives an ordinary injective simple after one ordinary scalar marking. Repeating it admits a uniform calculation of the initial reverse weights. Put A₀=B, X₀=U, and for j=1,…,r let Aⱼ=tri(k→Aⱼ₋₁;Xⱼ₋₁) and Xⱼ be its new scalar simple. Subsequent old-vertex embeddings identify all previously constructed modules with their extensions by zero. Each Xⱼ is one-dimensional and `RHom(Xⱼ,Xⱼ)=k` at its stage; it remains exceptional after extension by zero. If i is the old embedding, the triangle `iXⱼ₋₁→pⱼ→Xⱼ` at each step gives ΩXⱼ=iXⱼ₋₁. The embedding is fully faithful on singular categories by its perfect- and proper-preserving left adjoint cofiber. The final Xᵣ therefore recovers the original singular self-Hom and has infinite projective dimension.

For r≥1, denote by pⱼ=Aᵣeⱼ the projective column at vertex j in Aᵣ. Since each new arrow has radical-square-zero composition with the preceding one, the injective column D(eⱼAᵣ) is pⱼ₊₁ for 1≤j<r and is Xᵣ for j=r. The old-to-first coefficient U does not enter these right rows. Therefore νpⱼ=pⱼ₊₁ for j<r, νpᵣ=Xᵣ. Successive Nakayama adjunctions give

    RHom_Aᵣ(νᵐXᵣ,Xᵣ) = RHom_Aᵣ(Xᵣ,pᵣ₊₁₋ₘ)       (1≤m≤r).

For j≥2 each pⱼ on the right is injective, with socle Xⱼ₋₁. Its Hom from Xᵣ vanishes. For j=1, successive dimension shifts reduce the right side to `RHom_A₁(X₁,p₁)[1−r]`: the omitted projectives p₂,…,pᵣ have zero Hom into p₁ because p₁ vanishes at their top vertices. Finally RHom_A₁(X₁,p₁) is the fiber of the unit k→RHom_B(U,U), and this is zero by ordinary exceptionality of U.

For the next weight, the same adjunctions give `RHom_Aᵣ(νXᵣ,p₁)`. At a single triangular marking of an exceptional Z, `νX_new = i(ν_old Z)[1]`. Its new scalar value is D RHom(X_new,p_new)=0, while its old value is the k-dual of RHom from X_new into the old projective columns, i.e. ν_old Z[1]. These identities follow by applying Hom(−,–) to `iZ→p_new→X_new`. Applying this r times gives `ν_{Aᵣ}Xᵣ=iʳ(ν_B U)[r]`, and Hom from an old-vertex module to p₁ is Hom over B to U. Consequently

    RHom_Aᵣ(νᵐXᵣ,Xᵣ) = 0                  for 1≤m≤r,
    RHom_Aᵣ(νʳ⁺¹Xᵣ,Xᵣ) = V[−r] ≠ 0.

The weight r+1 of the trivial extension `(Aᵣ⋉D Aᵣ)` therefore contributes `V[−2r−1]` to the self-Hom of Xᵣ, giving positive ordinary self-Ext. A cyclic internal-grading cover can remove an individual weight when its cover order fails to divide the weight. These calculations assert no nonvanishing at all multiples of an arbitrary cover order.

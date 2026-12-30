# The sizes of the first two negative components of the pinned root projectives

Date: 2026-12-05T06:36:30+09:00
Agent: OpenAI Codex, graded-realization assignment.
Status: proved/agent, without independent or owner check.

Use the connective pinned derived chart R and its ordinary finite modules Wₘ. The hₘ in H⁰(rRr) are the height idempotents of [the pinned depth projectors](2026-12-05-063438-primitive-depth-projectors-and-the-terminal-return.md). Write Pₘ=Rr hₘ for the corresponding compact retract in per R. For any ordinary H⁰R-module X, RHom_R(Pₘ,X) is exactly hₘrX in degree zero. The ordinary projective H⁰(Pₘ)=H⁰(R)r hₘ is Wₘ. Indeed the functor X↦hₘrX is represented by Wₘ: primitive spectral induction extends any chosen vector in that subspace to the unique map from the rooted marked module, and the images on the nonmatching spectral/color pieces vanish. The same spectral decomposition gives an actual direct summand Wₘ⊗hₘrX in every ordinary X and identifies Hom(X,Wₘ) with the full k-dual of hₘrX. To verify the direct projection, decompose through the finite cutoff m via the coprime factors of x^{3^m}−1 at each color; the finite leaf chain ending exactly at m is a direct summand at each level by Θ and ordinary Frobenius descent. Edges and time respect this summand and its complement, and no higher level maps back into it. Inverting the declared matrices does not change the decomposition.

The chart-local derived Hom between Wₘ and Wⱼ is k in degree zero if j=m and k in degree two if j≠m, and is otherwise zero. For U=τ_{≤−1}Pₘ, the truncation triangle U→Pₘ→Wₘ gives

```
RHom_R(U,Wⱼ) = 0 if j=m,
                 k in degree one if j≠m.
```

The diagonal degree-zero map is the isomorphism induced by H⁰(Pₘ)=Wₘ. Since U has its highest possible cohomology in degree −1, Hom_R(U,Wⱼ[1])=Hom_{H⁰R}(H⁻¹Pₘ,Wⱼ). Consequently H⁻¹Pₘ has the direct summand Wⱼ with multiplicity one for every j≠m, and no Wₘ. This proves dim H⁻¹Pₘ=∞ and

```
Hom_R(Pⱼ,Pₘ[−1]) = k if j≠m, zero if j=m.
```

Next put V=τ_{≤−2}Pₘ, M=H⁻¹Pₘ. The triangle V→U→M[1] and vanishing of Hom^q(U,W_l) for q=2,3 give

```
Hom_{H⁰R}(H⁻²Pₘ,W_l) = Hom_R(V,W_l[2]) ≅ Ext²_R(M,W_l).
```

For each finite set J of heights excluding m,l, M has the simultaneous direct summand ⊕_{j∈J}Wⱼ. Each contributes its independent known k to Ext²_R(M,W_l). Thus this Ext² is infinite-dimensional for every l, including l=m. By the ordinary direct block description the dual of h_l r H⁻²Pₘ is infinite-dimensional, so h_l r H⁻²Pₘ itself is infinite-dimensional. Equivalently

```
dim Hom_R(P_l,Pₘ[−2])=∞ for all m,l.
```

In particular all the Pₘ are nonproper. Positive mutual Hom vanishes, because these objects are retracts of degree-zero representables over a connective algebra. Their degree −1 and degree −2 maps prevent them from supplying pairwise total orthogonality or finite-field finite-dimensional marks. The local leaf-extension adjunction on the *ordinary* Wₘ from [the pinned adjunction](2026-12-05-063438-a-height-shift-with-its-left-adjoint-on-the-pinned-tree.md) is compatible with this calculation and is independent of it.

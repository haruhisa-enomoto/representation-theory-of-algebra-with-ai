# The degree-minus-one coefficient of the universal height projector

Date: 2026-12-05T06:50:51+09:00
Agent: OpenAI Codex, graded-algebra assignment.
Status: proved/agent, without independent or owner check.

This uses [the earlier calculation](2026-12-05-063438-a-mixed-localization-separating-equal-heights.md) and the all-ordinary-target comparison of [the earlier calculation](2026-12-05-063438-a-height-shift-with-its-left-adjoint-on-the-pinned-tree.md). The argument below and the two-cell pinned module resolution are `proved/agent` without independent audit. The constructions are in the chart or in a finite mixed test. The conclusion concerns the entire slice against objects of the pinned chart, and does not identify the finite-window slice against a nonlocal test.

Write R for the pinned tree chart and Wₘ for its height-m module. Let r select its root. For each ordinary H⁰R-module Y the previously obtained canonical formula is

```
Hom_R(Wₘ,Y)=hₘrY,    Ext²_R(Wₘ,Y)=(1−hₘ)rY,
Ext^q_R(Wₘ,Y)=0 for q outside {0,2}.
```

The degree-two identification is induced by the pin boundary, from the root Ext¹ of k[t] on two trivial-time inputs. Each vector β:rWₘ→rY gives an actual extension triangle Y[1]→C_β→Wₘ→Y[2]. Forgetting the pin identifies C_β with Wₘ⊕Y[1]; forgetting instead to the pinned root identifies its root with rWₘ⊕rY[1]. In the pullback over k[t] the equivalence between these two identifications is 1+εβ, up to the sign of the boundary convention, where ε generates Ext¹_{k[t]}(k,k). This follows directly from the fiber defining mapping spectra in a homotopy pullback: the boundary is represented by an underlying zero morphism on both sides and the indicated loop on their overlap. Equivalently in a relative free presentation of the pin by an arrow s of degree −1 with ds=t−1, specify on this graded direct sum the old arrows block-diagonally and s with only the β off-diagonal component.

## The mixed class

In the mixed localization of the two pinned charts from [the earlier calculation](2026-12-05-063438-a-mixed-localization-separating-equal-heights.md) let U denote the right projective at their joint root. That proof constructs an actual E₀-linear idempotent on E₀⊗U, where E₀=C*(ℤ;k). Choose the square-zero associative cochain model k⊕kε, |ε|=1, with its augmentation. For example the simplicial circle with a unique nondegenerate 1-simplex has these normalized cochains and represents the chains of Bℤ up to associative quasi-isomorphism. Then

```
H⁰ End_{E₀}(E₀⊗U) = H⁰ End(U) ⊕ ε·H⁻¹ End(U).
```

Write the pre-augmentation projector as p̃=p+εb. Its identity p̃²=p̃ gives b=pb+bp, hence p b p=(1−p)b(1−p)=0. Use the component b₁₀=(1−p)b p: from the selected summand to its complement, of degree −1. Form the right mixed test

```
J = fib( pU → (1−p)U[−1] ),
```

using the indicated closed morphism. This is a compact object and [J]=[U]. Thus it lifts to an honest finite perfect mixed test over the original pair of finite windows by dense lifting through the stated compactly generated localizations. No extra summand is needed for this test. The same class argument applies over the unwindowed two pinned charts; the representation theory asserted below is independent of the choice of compact lift.

Fix Wₘ in either variable. In the other variable the degree-zero operator is hₘ on every pinned module, by the preceding universal-height result. Put e=hₘ, Aₘ=Rr e and Bₘ=Rr(1−e) as compact left modules. With this variable free, b₁₀ corresponds by Yoneda to a degree-zero map uₘ:Bₘ[1]→Aₘ. Thus J against an arbitrary local X computes RHom_R(Vₘ,X), where Vₘ=Cone(uₘ).

## Identification of the two-cell cone

First take any ordinary pinned Y and the extension Cβ above. With the second input fixed to Wₘ, the mixed return giving p̃ uses only the unpinned Frobenius-equivariant diagram until its *final identification* of the joint-root cochains as E₀⊗U by the two pin trivializations. Indeed the group invariant, the root and live/terminal projections, the Shapiro map, and the invertible return transformations are all defined before using the pin. Their inversions are equivalences on the unpinned diagram underlying this input: it is Wₘ⊕Y[1], where they are equivalences on both summands separately by the fixed-height calculation. Therefore before applying the pin trivialization p̃ acts on the old direct sum as diag(1,e_Y). For each of the two ordinary summands there is no possible ε-coefficient after evaluating its root in degree zero. The root of the other Wₘ input has its standard identity pin, and the paired time acts by the time on the variable factor. On cochains a degree-one root time class is multiplication by ε, since projection Γ→ℤ induces the isomorphism of augmented root cochain algebras here.

Passing to the pinned direct sum conjugates this diagonal matrix by 1+εβ. Its ε coefficient sends the lifted root vector of Wₘ to ±(1−e_Y)β in the second root vector space. This formula computes the *actual* b₁₀ on every such extension, including arbitrary-dimensional ordinary Y. The one sign is harmless for identifying the cone. The calculation with the two mixed factors interchanged is identical, as the paired time restricts to the free variable in both cases.

The canonical map Aₘ→Wₘ determined by its root generator extends uniquely to Vₘ→Wₘ, since Hom_R(Bₘ[a],Wₘ)=0 for a=1,2. On every ordinary target Y, maps out of Vₘ are e rY in degree zero and (1−e)rY in degree two by its two cells. The comparison from Wₘ is the root identification in degree zero. In degree two the obstruction to lifting the root generator through Cβ is the image of that generator under uₘ, which is the just-calculated ±(1−e_Y)β. This is an isomorphism on the quotient giving Ext²_R(Wₘ,Y). Thus Vₘ→Wₘ induces isomorphisms of all Hom groups to all shifted ordinary targets. Both source and target are bounded above, and any nonzero bounded-above cone admits a nonzero map to its highest nonzero heart cohomology in the relevant shift. The comparison is consequently an isomorphism.

It follows that for every derived pinned X and every height m,

```
J evaluated on (X,Wₘ) ≃ RHom_R(Wₘ,X),
J evaluated on (Wₘ,X) ≃ RHom_R(Wₘ,X).
```

Equivalently the one-sided specialized compact right R-module is the perfect dual Wₘᵛ=RHom_R(Wₘ,R) in both variables. The conormal calculation also explains the single-chart expression supplied by the injective assignment: if a is an unpinned degree-zero depth word lifting hₘ, equipped with z of degree −1 satisfying dz=[t,a], then (1−e)([s,a]−z)e is the same normalized conormal, as tested on the Cβ. No simultaneous raw lift of the *mixed* height projector is required: the unaugmented E₀-linear return already records the necessary coefficient.

An actual finite ambient adjunction would require controlling the one-sided marked slices against nonlocal window modules, or constructing chart adjoints with the requisite compact restrictions; those assertions do not follow just from the two displayed identities for all **local** X.

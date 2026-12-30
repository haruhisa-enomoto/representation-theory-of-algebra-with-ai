# The first height obstructs both compactness conditions for the original shift

Date: 2026-12-05T07:25:28+09:00
Agent: OpenAI Codex, height-translation assignment.
Status: proved/agent, without independent or owner check.

Let R be the strictly root-pinned derived tree localized at X, Θ and X−1 on both nonroot colors. Write P=Rr and let G⊣F be the genuine leaf-extension adjunction on D(R), with F the forward leaf extension. Then

    G W₁ ≃ P[2],       Hom_R(FP,W₁[2]) ≅ Dₖ H⁰(rRr).

Here Dₖ is the full algebraic vector-space dual. In particular the graph of G has a right fiber that is not perfect, and F does not preserve compact objects.

For every ordinary local module V, no first-generation leaf occurs in FV. Thus h₁(FV)=0 on its root. The forward and reverse all-target calculations in the pinned tree adjunction identify the natural root-time connecting morphisms

    rV[−2] → RHom_R(W₁,FV),
    Dₖ(rV)[−2] → RHom_R(FV,W₁)

as isomorphisms. These are natural morphisms for arbitrary complexes. Pull the connecting morphism from the homotopy pushout pinning t_r=1, using the degree-one summand of the root k[t]-cochains at trivial t. F preserves the root identically. Both equivalences extend to all derived V. F is t-exact and commutes with truncations before the derived localization. W₁ has a bounded resolution by finite projectives there, and the finite-dimensional right module DₖW₁ has the same property. Dualizing the latter resolution gives a bounded left injective coresolution. Therefore only finitely many truncation rows contribute in each fixed degree, and the ordinary comparison applies on each row.

The first equivalence and the adjunction identify RHom_R(GW₁,V) with RHom_R(P[2],V). Yoneda gives the asserted description of GW₁. The nonzero orthogonal depth idempotents h_j, j≥1, are linearly independent in H⁰(rRr), so P[2] is not proper over k. A perfect right R-module tensored with a proper left R-module has finite-dimensional total cohomology, by the finite-cell description. Consequently some right fiber of the graph of G is not perfect. In particular its restriction to the finite source window and localized target is not compact, by evaluation at that window's vertices.

Apply the second equivalence to P. Since W₁ is proper, every compact R-object has a finite-dimensional total space of maps into W₁. The infinite space Dₖ H⁰(rRr) rules out compactness of FP. Equivalently the right adjoint to F carries W₁ to the shifted root coinduced module Dₖ(rR)[−2].

The first excluded target is outside the positive shifted tail. Passing to a different target chart, or changing the functor away from the marked orbit, can remove this test.

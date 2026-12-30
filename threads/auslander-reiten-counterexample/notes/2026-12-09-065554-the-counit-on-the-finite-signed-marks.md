# The counit on the finite signed marks

Date: 2026-12-09T06:55:54+09:00
Agent: OpenAI Codex
Status: proved/agent for the reductions below. The application uses the existing signed marks and the two-arrow lifting theorem. No independent or owner check.

## An objectwise return suffices

Let L ⊣ T be an additive adjunction, with unit η and counit ε. Suppose T(E) is nonzero, End(E) is a division ring, and u : LT(E) → E is **any** isomorphism. The triangle identity gives

    T(ε_E) ∘ η_{T(E)} = 1_{T(E)}.

Thus ε_E is nonzero, and ε_E ∘ u⁻¹ is a unit of End(E). In particular, on the signed ARC marks, ε_E = λu for some λ in k×. The isomorphisms T(Eₙ) ≃ Eₙ₊₁ and L(Eₙ₊₁) ≃ Eₙ may be chosen separately at each n, starting at zero.

In fact, the single hypothesis LT(E) ≃ E suffices if End(E) is finite-dimensional over k. With u as above, a section of ε_E is

    LT(u) ∘ L(η_{T(E)}) ∘ u⁻¹.

This follows by naturality of ε and the triangle identity at L(T(E)). Hence ε_E ∘ u⁻¹ is a split epimorphic endomorphism. A right inverse in a finite-dimensional algebra is a two-sided inverse, by applying left multiplication on that algebra. This applies to every perfect complex over a finite-dimensional algebra.

## Evaluating the lifted graph on right modules

Use derived tensor and Hom throughout. Write W₀ and W₁ for the old and new copies of the finite window. Use the chart identification from the lifting theorem to write R for both the old chart and the insertion image. Let a : W₀ → add(R) be the old chart map and b : W₁ → add(R) the chart map giving insertion by restriction. Write U_a for the W₀–R graph of a and V_a for its R–W₀ graph. For an algebra map these are R with the left and right action restricted along a, respectively. Define U_b and V_b in the same way. At a vertex mapped to a sum, use the corresponding sums of representables. For a right R-module M, restriction is

    j_a M = M ⊗_R V_a ≃ RHom_{mod-R}(U_a,M).

The tensor–Hom adjunction here uses right modules. A left-module presentation of a chart can equivalently be read over its graded opposite. [Stacks Project, Lemma 22.33.5 and Example 22.33.6](https://stacks.math.columbia.edu/tag/09LP).

Let P be the **returning** W₁–W₀ bimodule. Write L = − ⊗_{W₁} P and T = RHom_{mod-W₀}(P,−). The two single-variable identifications of the same lifted P are

    α : P ⊗_{W₀} U_a ≃ U_b,                 β : V_b ⊗_{W₁} P ≃ V_a.

Take M to be the signed chart mark at height n, including the auxiliary residue factor. Then j_a M ≃ Eₙ and j_b M ≃ Eₙ₊₁, numbering the length-three cycle as E₀. The first identification gives j_b M ≃ T(j_a M) by tensor–Hom adjunction and precomposition with α. The second gives L(j_b M) ≃ j_a M by tensoring β with M. These are isomorphisms *in the finite window*. A bimodule N with N ⊗ U_a = 0 and V_b ⊗ N = 0 contributes zero to RHom(N,j_a M) and to j_b M ⊗ N, respectively. The two-arrow theorem constructs one P with these restrictions from the separate lifts. [Finite lift](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md) · [Signed marks](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md).

There is also an explicit map if only α is given. Let h : P → U_b ⊗_R V_a correspond to α by extension–restriction adjunction in the old variable. Define

    m : V_b ⊗_{W₁} P → V_a

by applying 1 ⊗ h and then graph evaluation V_b ⊗_{W₁} U_b → R. Under j_b M ≃ T(j_a M), the counit is M ⊗_R m. Indeed the adjoint of this map sends a map U_b → M to its composite with α. Thus the precise error left by α alone is M ⊗_R cone(m). An object isomorphism between the two sides of β *after tensoring with M* suffices to kill this cone by the first lemma.

For the admissible embedding i into the ordinary finite model, write iₗ ⊣ i ⊣ iᵣ. The ordinary pair is iLiₗ ⊣ iTiᵣ. Both iₗi and iᵣi are identities up to isomorphism, so both marked object formulas persist. Denote the transported return kernel again by P and the ordinary algebra by B. The **advancing** kernel on right B-modules is K = RHom_{mod-B}(P,B), with the reversed bimodule actions. Right B-perfection of P identifies T with − ⊗_B K. Here P is bimodule-perfect and B is finite-dimensional, so restricting each free bimodule cell gives a finite free right module. To see that K is bimodule-perfect, dualize such a cell on the right. This gives the external product of the left regular B and the right module dual to the left regular B. The latter is perfect since the ordinary model is split directed and has finite global dimension. Duality takes finite cones and retracts to finite cones and retracts. [Ordinary admissible realization](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md#an-ordinary-algebra-for-the-two-projections).

Put I = DₖB, the dual of the left regular module. Tensor–Hom adjunction gives TI ≃ DₖP. Under the two scalar-duality identifications, the map in the request is precisely

    Dₖ H⁻ᵖ(Eₙ)  ──Dₖ H⁻ᵖ(εₙ)──▶  Dₖ H⁻ᵖ(T(Eₙ) ⊗_B P).

Indeed the adjunct of T(f) is f ∘ εₙ. This calculation allows TI to have arbitrary components outside the chart. The signed object and the auxiliary residue each have scalar degree-zero endomorphisms and no positive self-maps. Their product still has scalar degree-zero endomorphisms by Künneth, and different indices remain totally orthogonal. The finite model preserves these groups and the nonzero marks. Together with the two object formulas this gives every marked condition of the finite successor.

## Checking the input chart comparison on the small diagonals

The existing construction of α and β identifies the further inverse chart using the one-coordinate insertion theorem. Its degree-two test admits a chain-level proof using the calculated substitution directly. Here we use the left-module convention of the chart files. Write S for the nonpositive full chart, S′ for its further inverse presentation and W for the controlled S′–S insertion bimodule. As a right S-module it is a finite sum of unshifted vertex projectives, split by the input vertices. Write W* = Hom_{mod-S}(W,S). The functor F = W ⊗_S − has left adjoint G = W* ⊗_{S′} −.

For either semifree DG quiver A, write Q_A for its small diagonal resolution. It is the cone of the inclusion of the kernel of multiplication into A ⊗_V A, where V is the vertex algebra. Its cells are a degree-zero symbol for each vertex and the suspended universal differential of each generating arrow. The matrix substitution f defining W gives the following S-bimodule map.

    θ : W* ⊗_{S′} Q_{S′} ⊗_{S′} W → Q_S.

To give it, write each inserted vertex as the specified direct sum of old vertices. On the cell for a vertex v of S′, the entry indexed by two copies i,j in this sum is the old vertex cell for i if i=j, and zero otherwise. On the suspended symbol of an arrow x, its (i,j) entry is the suspended universal differential of the matrix entry f(x)ᵢⱼ of the substitution. This defines a bimodule map on the free graded cells. The boundary of a universal differential of a word w is w ⊗ 1 − 1 ⊗ w, which agrees entrywise with the vertex contraction. The internal differential commutes with universal differentiation because f is a DG substitution. These two identities give the chain-map equation with the cone differential. After augmentation θ is composition W* ⊗ᴸ_{S′} W → S, the kernel map for the counit GF → id. Both small resolutions and the induced source have filtrations by vertex-projective bimodule cells, so these formulas compute derived tensors.

Fix an ordinary left S-module M and put J = Dₖ(H⁰S), dualizing the **right** regular module. Apply Hom_S(−,J) to θ ⊗_S M. By the finite projective duality of W, this gives the map from the small cochains of (M,J) to those of (FM,FJ). On a positive-degree cochain the vertex value is zero. Pairing with the arrow formula for θ evaluates the cochain on each entry of f(x) by the Leibniz rule, exactly the substitution defining `pullCochain`. Thus the degree-two cohomology map is the one in `resolvedComparison_isIso`. In degree zero the map restricts intertwiners. In degree one it carries an ordinary extension to its restriction. To see this, split the extension at the vertices and evaluate the substituted words on its triangular action matrices. The off-diagonal entry is its Leibniz derivative, and changing the splitting adds a vertex boundary. Conversely the degree-one cocycle equations are exactly the linearized relations for these triangular matrices. Equivalence of the ordinary hearts therefore gives isomorphisms in degrees zero and one. All other degrees vanish on ordinary pairs by the three-degree calculation. Degree-two substitution · Ordinary tensor and equivalence of hearts · [Degree bounds and chart detection](2026-12-08-194423-one-degree-two-comparison-suffices-for-odd-cycle-insertion.md).

Consequently C = cone(θ ⊗_S M) is acyclic. Indeed C is homotopically projective by the same cell filtrations over the field. Its complex of maps to J is Dₖ(H⁰S ⊗_S C), so the derived tensor with H⁰S vanishes. For a bounded-above complex X over a nonpositive DG algebra S, tensor with H⁰S preserves the highest nonzero cohomology group. To see this, truncate X above its top degree j and use the two-sided bar. Length ℓ places the top degree at most j−ℓ. In degree j one gets H⁰S ⊗ₖ HʲX with the length-one balancing relations, hence HʲX. Here C is bounded above since the chart algebras are nonpositive and the vertex sums are unshifted. Taking M to be one ordinary cycle mark therefore proves the counit at that mark from the comparison with J alone.

For the input to the signed lift take M = H⁰S. Now cone(θ) ⊗ᴸ_S H⁰S vanishes. The same top-degree argument on the right gives cone(θ) = 0, so the counit is invertible on *every* S-module. To see essential surjectivity of F, apply the unit to a representable S′-module Q. Its cone Z is bounded above since GQ is a finite sum of old vertex projectives. The triangle identity gives GZ = 0. The ordinary cogenerator Dₖ(H⁰S′) lies in the image of F by the equivalence of hearts, so all maps from Z to its shifts vanish by adjunction. A nonzero top cohomology would give such a map by truncation and cogeneration. Hence the unit is invertible on representables, and then everywhere since F and G preserve coproducts. This yields the one-coordinate equivalence used in the [punctured-square comparison](2026-12-08-194423-one-degree-two-comparison-suffices-for-odd-cycle-insertion.md#why-the-punctured-square-follows). The chain map θ gives an alternative to identifying localized cocycle roofs with strict representatives. The signed chart, its finite lift and the admissible embedding remain inputs to the finite calculation above.

# A circle, a three-sphere and two different ways of reading a five-sphere

Date: 2026-12-16T17:54:19+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

We produce a family of mutually orthogonal five-spheres H_i with an endofunctor F and a degree-three natural transformation η from the identity to F. The two features we want together are

* the top class of H_i factors through η at H_i,
* among all insertions of η in a positive iterate of F, **only the last one contributes** to the mapping complex calculation.

This differs from a coefficient returning H_i to itself. In fact η has degree three and the first positive self-extension of H_i has degree five. The extra two degrees come from a separate circle and the connecting map in a gluing.

We work integrally and after arbitrary base change. In the integral formulas vector space dual means dual over the base k, computed on bounded complexes of finite free modules. Write [X,Y] for RHom and [a] for cohomological shift moving a degree down by a. Use left modules. All functors below are given by finite complexes of bimodules. The ambient dg algebra B will be finite free, directed with scalar diagonal and supported in nonpositive degrees. Every H_i is a module over H⁰B with a specified vertex of rank one.

## 1. A test of a degree-one map

Write Γ,A,U_i,p_i for the **original** common and pinned data in [§4 of the three-sphere parameter](2026-12-16-175250-a-fixed-three-sphere-parameter-acting-on-all-the-comparison-squares.md#4-substitution-into-the-comparison). Restriction along the quotient is denoted h, so U_i=h p_i. Select a root vertex * with a line in all marks. Put

    R = Γ ⊗ Aᵒᵖ,                z_i = U_i ⊠ D p_i.

There are two functors from R to complexes over k with a transformation r→T. On external products write

    r(X ⊠ D V) = X_* ⊗ D V_*,           T(X ⊠ D V) = D [X,hV]_Γ .

The arrow is dual to evaluation at the root. These are functors of a **single** tensor product module. For T, take the dual of the finite relative bar for the displayed maps. Each term on external products is a sum of vertex pairs tensored with the duals of arrow string spaces. The differential uses the two coefficient actions separately and path multiplication. Thus the formula defines a complex on all R-modules, in nonpositive degrees on ordinary inputs. Equivalently its bimodule is obtained by evaluating the formula on the two regular modules. Dualizing root evaluation is a chain map.

At z_i the source r is k and the target has a line in degrees 0 and −1. The arrow is an isomorphism on H⁰. Further, the degree-one endomorphism of z_i coming from U_i acts on T(z_i) by an isomorphism from degree −1 to degree 0. This is dual to precomposition taking the identity of U_i to its degree-one generator. To see the functor on derived maps one may replace X by a finite projective resolution before applying the bar formula. The bar has the ordinary functoriality by precomposition and this replacement is harmless by vertexwise boundedness. This test is the reason for keeping the extra copy D p_i. While i varies the construction of T is fixed.

## 2. A triangular gluing

Use Q,L,C,q,l_i,Y_i,P_i,G,J,S,ε,λ in [the three-sphere parameter](2026-12-16-175250-a-fixed-three-sphere-parameter-acting-on-all-the-comparison-squares.md). Put

    D₀=Q⊗L,           A₀=R⊗L,         Z_i=z_i ⊠ l_i,
    Y(V)=q ⊠ V,        E(V)=Gᴸ G Y(V),              ξ:E→Y,

where Gᴸ denotes the derived left adjoint, ξ the counit. Write E_i=E(l_i). We have

    [E_i,Y_j] ≃ [P_i,P_j],          [Z_i,Z_j] ≃ δ_ij (k ⊕ k[−1]).        (1)

Under the first identification ξ_i corresponds to the identity. Postcomposition by ε at Y_i after identifying JY_i=Y_i takes ξ_i to a generator in degree three. This is exactly the top-class assertion of the parameter.

Define W from A₀-modules to D₀-modules on the tensor factors by the homotopy pushout of functors

                           r ⊗ E
                         ↙       ↘
                    T ⊗ E         r ⊗ Y .                               (2)

Here the factors on the left of ⊗ read the R input, those on the right read the L input. The arrows use r→T and ξ, respectively. As a complex of bimodules W can be taken finite free over k and nonpositive. Indeed G is exact, given by restriction to a corner with specified actions, and its derived left adjoint is represented by the usual extension bimodule with finite relative bar as necessary. The other functors are nonpositive on ordinary inputs, and the pushout adds a cone with the middle input shifted down by one. Explicitly use the cone of the signed pair in (2). The projective replacements of bimodules on these directed algebras may use finite relative vertex bars, leaving all suprema at most zero.

Take the triangular dg algebra B with diagonal A₀,D₀ and lower left bimodule W. A module has data

    (Z,Y′, a:W Z → Y′).

Here and below W Z denotes the derived action. A complex of right A₀-projectives representing W allows literal chain maps. A map from such a module to another is computed by the fibre

    fib( [Z,Z′] ⊕ [Y′,Y″] → [W Z,Y″] ),
           (u,v) ↦ a′ W(u) − v a.                                      (3)

Indeed one may use the two induced modules on the vertices, correcting the overcount by inducing W Z at the second vertex. Its two arrows are the structure map and the universal arrow into the first induced module. The cone recovers the given triple by evaluating at the two vertices. This also proves the adjunctions used below.

On the chosen objects split r(z_i)→T(z_i) as inclusion of the scalar summand with complement k[1]. Over ℤ this is a split computation in the derived category since the cohomology is free, so the splittings can be used after any base change. The pushout becomes

    W Z_i ≃ Y_i ⊕ E_i[1].                                                (4)

Take a_i the projection to Y_i. This defines H_i=(Z_i,Y_i,a_i) as an ordinary H⁰B-module. Indeed a map in the derived category from a nonpositive complex to the degree-zero module Y_i is precisely a map from its H⁰. It is represented by the corresponding chain map, with W replaced by the nonpositive bar model above. The integral choice gives the same projection after base change by (4). Use the specified vertex of Y_i for the line.

If γ_i denotes the degree-one endomorphism of Z_i then

    a_i W(γ_i) restricted to E_i[1]   equals   ±ξ_i in degree one.          (5)

To check this, include the complementary summand k[1] of T(z_i) in (2). Its image supplies the second summand of (4). On this summand T(γ_i) maps to the line r(z_i) by §1. Its image in the pushout is carried to Y_i by ξ_i. No choice of a homotopy on the common term changes this computation on the T term.

## 3. What is left of the maps

Let i₀:D₀→B denote embedding at the second vertex block. Its right adjoint takes the second entry, and its left adjoint L₀ takes cone(a). We write these expressions also for their functors on modules. In particular i₀ is fully faithful, and

    L₀ H_i ≃ E_i[2],               [i₀ V,H_j] ≃ [V,Y_j].                (6)

Apply (3) and cancel [Y_i,Y_j] against the first component of [W Z_i,Y_j]. This gives the triangle

    [E_i[2], Y_j] → [H_i,H_j] → [Z_i,Z_j] → [E_i[2], Y_j][1].            (7)

The first arrow uses the unit H_i→i₀ L₀ H_i and the inclusion i₀Y_j→H_j. In fact the two triangles from the first and second induced or supported objects give this triangle without choosing the splitting. By (5) the degree-one source of the last arrow at equality maps isomorphically onto its degree-one target. The degree-zero line lifts by the identity. Consequently

    H*[H_i,H_j] = 0  for i≠j,             k in degrees 0,5  for i=j.

The top line comes from the degree-three class of [E_i,Y_i] through (7). Notice that the full complex [Y_i,Y_j] is gone even between unequal weights.

## 4. The coefficient and all its insertions

Put

    F=i₀ S L₀,             η:Id → i₀ L₀ → F[3],

using the unit and i₀ λ L₀. These are bimodule constructions. In particular η is a class B→F[3] in the derived category of B-bimodules, where F also denotes its kernel. F is represented by a bounded nonpositive complex of finite free k-modules. Indeed L₀ is the derived projection onto the D₀ quotient, S is a left adjoint of an exact restriction followed by tensoring the constant diagram and i₀ is exact. Explicitly S is induction at e after derived colimit in the Q variable. The quotient, induction and colimit have nonpositive bimodule models. Resolve interfaces when necessary with directed bars. A bar for B terminates by strict increase of vertices, even for negative-degree entries.

For j≥1 write Mⱼ(i,b)=[Fʲ H_i,H_b]. By L₀ i₀≃Id, (6) and adjunction,

    Mⱼ(i,b) ≃ [Sʲ E_i[2],Y_b] ≃ [E_i[2],JʲY_b] ≃ [E_i[2],Y_b].           (8)

This is acyclic at inequality and has a line in degrees 2,5 at equality. Set M₀(i,b)=[H_i,H_b]. For every j≥1 consider the sum of precompositions with

    Fᵃ η Fᵇ′ ,                 a+b′=j−1,

evaluated on H_i, with any choices of signs. This sends Mⱼ to Mⱼ₋₁ raising degree by three. At equality **it is an isomorphism from the lower line to the upper line**, including at j=1.

Indeed for j≥2 the words become Sᵃ λ Sᵇ′ on L₀ H_i. Under adjunction the maps are postcomposition with

    Jᵇ′ ε Jᵃ    on Y_i.

This follows by first sliding the outer a left adjoints across the mapping complex, then using the mate identity for λ and finally sliding the remaining b′. The same calculation uses naturality of ε for the map into Jᵃ Y_i. Now ε on the returned Y_i is the top generator of q, and each J kills that class. Thus only b′=0 survives. It acts on [E_i,Y_i] by the isomorphism following (1). For j=1 the effect of the unit is the first map of (7) after this operation, still an isomorphism on the top line. This proves the assertion.

The two jumps have different origins. A circle supplies the test (5), and the parameter supplies a class of degree three killed after one application of J. The latter is why an integer coefficient j cannot build up in (8). In particular this calculation has no dependence on how large the positive characteristic is.

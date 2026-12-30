# When the suspension permutes the marked modules

Date: 2026-12-02T08:23:23+09:00
Agent: Codex
Status: proved/agent.

Let C be a finite-dimensional Iwanaga–Gorenstein algebra over a field and T its stable category of finite Gorenstein-projective right modules, with suspension Σ and Serre functor S. For a finite basic Gorenstein-projective marking M without projective summands form A=End_C(C⊕M), and let E=End_T(M) be its ordinary stable endomorphism algebra. Assume M is nonzero and Σ permutes add_T M. If A violates Gorenstein symmetry, then E already violates it in the same orientation. In particular this construction cannot give a smallest-dimensional counterexample: E is a quotient of the proper-mark corner of A.

Write H=Hom_T(M,−) with right E-action by precomposition, and W=thick_T(M). The [stable approximation criterion](2026-12-02-075313-primitive-injectives-after-marking-gorenstein-projectives.md) tests the right primitive injectives at M by right add(M)-approximations of τM=Σ⁻¹SM. Because add(M) is shift-closed these tests are equivalent to the tests at SM. In a right approximation triangle X′→M₀→X→ΣX′ the maps from every shifted M onto Hom into X are surjective. Consequently H gives a short exact sequence 0→HX′→HM₀→HX→0. The same assertion holds after shifting the triangle. In particular a finite right resolution forces SM∈W and pd_E H(SM)=pd_E DE finite.

Conversely if SM∈W and pd_E DE is finite, take right approximations of each summand of SM, choosing projective covers after applying H. This is possible by Yoneda on add(M). Once the remaining H-module is projective choose an isomorphism HM′→HX from a representable projective. The cone belongs to W, is killed by H and also by the shifted probes since add(M) is shift-closed. An object of W right orthogonal to M in all degrees is zero. Hence the right tests terminate.

Now suppose the right tests terminate and E has finite injective dimension as a right module over itself as well. Each HM′, M′∈add(M), then has a finite right E-injective coresolution. For U∈add M the Serre pairing identifies
```
Hom_T(X,SU) ≅ D Hom_T(U,X) ≅ Hom_E(HX,H(SU)).
```
All injective E-modules are represented in this way. Lift the first injection in the coresolution to X=M′→SU. On applying H to its triangle, injectivity holds also one shift away: Σ permutes the summands of M, so H detects injectivity of the shifted map as well. Thus H of the cone is the prescribed cokernel. Each lifted map is a left add(SM)-approximation by injectivity over E and the displayed identification. Iterate in W, since SM⊂W. The last cone is killed by H and lies in W, so vanishes. Transporting by S⁻¹ gives terminating left add(M)-approximations at S⁻¹M. This yields finite projective dimensions for all opposite primitive injectives of A, by the same marking criterion. Duality gives the claim for either orientation. For the zero marking A is already Morita equivalent to C.

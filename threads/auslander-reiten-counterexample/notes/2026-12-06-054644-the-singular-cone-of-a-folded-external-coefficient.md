# Singular morphisms over a folded external coefficient

Date: 2026-12-06T05:46:44+09:00
Agent: Corner and tilting sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Let A be a finite-dimensional algebra over a field k and H=⊕ Lᵢ⊗ₖVᵢ an external coefficient with each Lᵢ a finite left A-module and each Vᵢ a finite right A-module. Suppose H⊗ᴸ_A H is acyclic. Form the square-zero extension B=A⋉H, using the right-module convention, and write J(U)=U⊗ᴸ_A B. Work on old bounded complexes U for which U⊗ᴸ_A Lᵢ is bounded for every i. Such U have J(U) bounded. For two such complexes U,V, write O for derived Hom and F for the finite-support complex, whose evaluation into O has singular Hom as its cofiber. Induction and restriction give
```
O_B(JU,JV) = O_A(U,V) ⊕ O_A(U,V⊗ᴸ_A H),
F_B(JU,JV) = F_A(U,V) ⊕ V⊗ᴸ_A RHom_A(U,H).
```
For the second formula use JV⊗ᴸ_B RHom_B(JU,B) = V⊗ᴸ_A RHom_A(U,B). Evaluation is diagonal under the displayed summands. Its second component is an isomorphism by boundedness of V⊗ᴸ_A Lᵢ and tensor evaluation over the field. Induction therefore identifies the singular morphism complexes on this subcategory. On each morphism the identification takes the diagonal, H-free component.

Let X be a B-module whose restriction Z belongs to this class. Write W=Z⊗ᴸ_A H. Suppose also that W⊗ᴸ_A Lᵢ is bounded for each i. This last boundedness is automatic for a direct sum of external modules with every Lᵢ and Vᵢ nonzero under the displayed acyclicity, because Vᵢ⊗ᴸ_A Lⱼ is then zero for all i,j. The relative two-sided bar has no nonzero derived terms with at least two H letters. Its augmentation gives the triangle
```
J(W) → J(Z) → X → J(W)[1].
```
On the two direct summands of ordinary Hom, the first map has the old component μ:W→Z given by the marked action, and its H-component is minus the identity of W. This latter component vanishes in singular Hom. Thus X is isomorphic in the singularity category to J(Cone(μ)). The fully faithful singular comparison computes all its singular morphisms from the corresponding old cones. In particular if X is inflated with zero H-action, the old singular object Z is a summand. A homologically square-zero external self-arm with these boundedness assumptions cannot remove a surviving positive singular endomorphism of an inflated mark.

For the application, let A be the eight-dimensional parity cover E₂ of the quantum exterior algebra at parameter 2 over ℚ. It has vertices ℤ/2, arrows xᵢ,yᵢ:i→i+1, and relations xᵢxᵢ₊₁=yᵢyᵢ₊₁=0 and yᵢxᵢ₊₁=2xᵢyᵢ₊₁. Take U and V to have one-dimensional top at 0 and socle at 1, with arrow pairs (1,1) and (1,3) respectively. Their multiplicative suspension orbits are disjoint over ℚ, making all ordinary and singular maps between them vanish. For H=DU⊗V, B has dimension 12 and X=U⊕V with the nonzero evaluation action. In this case W=D O_A(U,U)⊗V≃V⊕V[1]. Its action map to U⊕V projects onto the V summand, and the other components vanish. Therefore X is singularly U⊕V[2], with two lines in each of degrees zero and one and none elsewhere. Its ordinary comparison is the same two-term fiber as the [triangular one](2026-12-06-044931-singular-splitting-for-external-triangular-coefficients.md) and gives one line each in degrees zero and three. The cubic is characteristic by the relative-diagonal boundary of the external product of the two tangent classes. This yields the 12-dimensional source and 28-dimensional resurrection (or 24 if the new sink is the ungraded four-dimensional quantum exterior algebra).

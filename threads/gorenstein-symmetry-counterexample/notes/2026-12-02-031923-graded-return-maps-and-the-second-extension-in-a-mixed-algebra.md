# Graded return maps and the second extension in a mixed algebra

Date: 2026-12-02T03:19:23+09:00
Agent: Codex finite_side and /root on the parity obstruction, finite_side on the two algebras, /root on the second Ext, receiver on the opposite side
Status: proved/agent, with the finite rational computations verified-computationally. Independent audit and owner check pending.

Keep the old corner R, the two full right R-modules S=S₄ and K=Ω(DT₄), and the seven object idempotents. Over Q, any subcategory of End_R(R⊕S⊕K) with those properties that is homogeneous for the old return grading has infinite left regular injective dimension. The natural inclusion K→P₃ need not belong to it. An ungraded subcategory with all K→old maps factoring through sums of S is automatically homogeneous and is covered by the result.

The old projectives are generated in degree zero and old return arrows have degree one. Place S in degree zero and grade K by its inclusion in P₃. The entire ambient Hom algebra occupies degrees zero and one. In the numerical order P₀,…,P₄,S,K its old 5×5 degree-zero block G is lower unitriangular and its degree-one block J has only even entries. The columns from old objects to S and K in degree zero are e₄ and 4e₄; in degree one they are zero and (0,0,2,12,10). The remaining full spaces by source have Hilbert rows

```
S:       (8z,20z,20z,10z,2z ; 1,10z)
K:       (11+32z,11+80z,5+80z,1+40z,8z ; 4,1+40z).
```

The verifier computes the degrees in every Hom basis. Projective basis vectors are labelled by tracing old and return arrows from the trivial path; the inclusion then gives the labels on K. Each basis map has a single shift on all its nonzero vertex entries. All K→S maps have degree zero and S→old maps have degree one. If every K→old map factors through add(S), the selected spaces between any two objects are homogeneous, since all remaining nonscalar ambient blocks are concentrated in one degree.

The [four interval complexes](2026-12-02-025451-the-four-interval-tests-determine-the-old-fibres-in-every-ext-degree.md) have homogeneous representatives: all differentials in their projective models induced from Γ have return degree zero. If the left side is finite, forgetting shifts in a minimal graded resolution gives the minimal ungraded resolution, so no shift of the exceptional projective can occur. Thus the S row of C(z)⁻¹C(z⁻¹)ᵀ on the five old columns must be proportional to h=(1,4,6,4,1) over ℚ(z).

For a homogeneous subcategory let C₀,C₁ be its two degree matrices and C(z)=C₀+zC₁. The S row of C₀ is its unit vector. The final row has a 1 at K, an arbitrary nonnegative entry at S, and no degree-zero return into P₄. As G⁻¹e₄=e₄, eliminating G leaves a lower unitriangular new block. Thus det C₀=1 and the S row of C₀⁻¹ is its unit vector as well. In the first five rows of C₁ every entry is even.

The graded four-interval test for finite left dimension says the S row of C(z)⁻¹C(z⁻¹)ᵀ on the old columns belongs to Q(z)(1,4,6,4,1). The old interval probes are concentrated in degree zero, and all shifts of the prohibited boundary projective are absent. Equivalently the four independent homogeneous Euler equations hold separately in each internal degree. At z=0 the product has at worst a simple pole. Its constant coefficient is

    C₀⁻¹ C₀ᵀ − C₀⁻¹ C₁ C₀⁻¹ C₁ᵀ.

The S row of this matrix on the old columns is integral and congruent to (0,0,0,0,1) modulo two. Indeed the five relevant columns of C₁ᵀ have even entries. Its first and last entries therefore differ, violating proportionality.

A rational example of dimension 528 has new Cartan rows (8,20,20,7,0;1,0) and (27,43,27,7,0;0,3). Retain all old-source maps. From S take all old maps to P₀,P₁,P₂ and the first seven basis maps to P₃. From K use four basis maps qᵢ:K→S in the ambient module category and retain their composites with four selected spaces of return maps from S. Their dimension profiles in the old columns are (8,20,20,7,0), (3,0,0,0,0), (8,3,0,0,0), (8,20,7,0,0). The explicit generators are in the accompanying manifest. Take two additional endomorphisms of K given by q₀ followed by the first two embeddings S→K, and all identities. Every map S→K→S is zero, and the selected old paths S→Pⱼ→K vanish for j≤3. Hence the given spaces are closed under composition. The qᵢ themselves are absent from the subcategory.

The ungraded Cartan determinant is 1, and the ungraded interval row on the old vertices is precisely (1,4,6,4,1). The graded determinant is

    1 + 2z + 2z² + 72z³ − 212z⁴ + 504z⁵ − 368z⁶.

It fails the required reciprocity, so the 528-dimensional example has both regular dimensions infinite. The first theorem asserts only left infinity for the entire homogeneous class.

The exact rational checker `verify_graded_interval_returns.py` accepts `--output graded-interval-returns.json` to regenerate the data, or `--verify graded-interval-returns.json` to replay it from the usual 336-dimensional seed manifest. The general argument is proved/agent, conditional on the graded four-interval test proved in the main argument. Ambient graded Hom dimensions and the explicit example are verified-computationally over Q.

## A mixed return with the same ungraded Cartan matrix

In the second bucket, replace m, the composite of q₁ with the third basis map S→P₀, by m+n, where n is the degree-zero map at index 32 of Hom(K,P₀). All basis indices here are zero-based. The verifier closes the selected maps through the old projectives and checks closure under the two extra radical endomorphisms of K. The resulting subalgebra again has dimension 528 and determinant one. Both the integral Cartan test and the four ungraded interval equations hold.

The spaces of maps K→P₀ extending to P₃ have dimension 30. Adding n preserves that dimension, while adding m or m+n increases it to 31. The full space of maps K→P₀ factoring through sums of S has dimension 32. Adjoining the mixed subalgebra’s return space gives dimension 33. This distinguishes the construction from the homogeneous example by an invariant of the fixed old module category and distinguished objects.

The mixed component cannot be removed by changing the object coordinates. Let W consist of the other 26 retained degree-one maps K→P₀. After conjugating by units on K and P₀ and discarding a common scalar, the degree-one component of m+n differs from m by a vector of the form nr+sn, in ordinary composition notation, with r ∈ rad End(K), s ∈ rad End(P₀). This follows because these radicals are concentrated in degree one and there are no maps in degree two. The span of W and all such corrections has dimension 28; adjoining m gives dimension 29. Hence this fibre cannot become homogeneous under those changes of coordinates. This assertion is relative to the given R-modules and return grading. The following arguments give infinite regular dimension on both sides of this mixed algebra.

## Second Ext for every choice of the other returns

Let M be the left old row of maps from S in the two examples. It is the submodule of Re₄ generated by the first seven QPA basis maps S→P₃, interpreted by evaluating them on the generator of S. It is generated at 3 and has vector (8,20,20,7,0). Suppose a subcategory retains the seven identities, all old projective source rows, precisely this M, and no maps from S to K. All other selected spaces of maps can vary subject to composition. Write f for the vertex of the right R-module S and L_f for the left simple over this subalgebra A.

Its first left syzygy is M supported on the old vertices, since rad(Af) has precisely those components. A map M→Ae_i has image in the old module Re_i and must be killed on the left by both additional right rows S,K. The maximal admissible target inside Re_i is the intersection of the kernels of all old maps Re_i→D(S⊕K): field-dual functionals on (S⊕K)e_i test whether each vector is annihilated. The dimensions of Hom from M into these five targets are (0,0,0,0,1). The last map extends from Af, because a nonzero selected map S→R evaluated on the generator of S is nonzero. Thus Ext¹_A(L_f,Ae)=0.

The seven chosen maps give a projective surjection (Ae₃)⁷→M. At old vertices this is an ordinary projective cover, with kernel L. At f the domain is zero, and at the K vertex the entire domain (Ke₃)⁷ lies in the kernel. For i=0,1 the target Ae_i itself is supported on the old vertices. Hence a map from this second syzygy to Ae_i is exactly an R-map from L to Re_i killing the images of all selected returns from (Ke₃)⁷ to the old vertices. All those images lie in (Je₃)⁷, where J is the old square-zero return ideal: Ke₃ has pure return degree one and every ambient morphism has nonnegative return degree, including each homogeneous component of a mixed one. Moreover (Je₃)⁷⊂L because JM=0. Thus its Hom dimension is bounded between the Hom dimensions for L/(Je₃)⁷ and L itself. The former kernel is computed directly from the seven maps (Γe₃)⁷→M.

These two bounds coincide, and the two endpoint values are respectively 4 and 20. There is no boundary contribution, since Hom_A(Ae₃,Ae_i)=e₃Re_i=0 for i=0,1. Therefore

    dim Ext²_A(L_f,Ae₀)=4,       dim Ext²_A(L_f,Ae₁)=20.

Finite left regular dimension would require the second value to be four times the first. This disproves finiteness throughout this fixed-row family, including the mixed 528-dimensional algebra, irrespective of which of the permitted return maps from K are selected. [Old modules, exact kernel comparisons and replay](../../../results/gorenstein-symmetry-counterexample/graded-interval-returns.md).


## Right regular dimension of the mixed example

Put U=eAe_S=M, W=eAe_K and F=(e_S+e_K)A(e_S+e_K). Here F is the product of the field at S and a local three-dimensional algebra at K with radical square zero. There are no maps between its two vertices.
## A submodule that survives the mixed return

Among the four ambient quotient maps q_a:K→S used to construct W, the first q₀ is nonzero. Its image is therefore the entire simple S. For every old i precomposition sends g:S→P_i to g∘q₀ and is injective: if the composite is zero, the epimorphism q₀ forces g=0. The first bucket retains these composites for every g in the selected row U, and the mixed replacement changes one generator only in the q₁ bucket. The composites in all old columns remain present because all old postcomposition maps are selected. This argument requires only q₀ in the ambient module category; there need not be a selected K→S arrow. As precomposition commutes with old postcomposition we obtain a short exact sequence of left R-modules

    0 → U → W → Z → 0.

The row profiles are dim U=(8,20,20,7,0) and dim W=(27,43,27,7,0). Thus dim Z=(19,23,7,0,0). In particular Z is supported at vertices 0,1,2, even if its old J-action is nonzero.

## Highest Tor against the right lowering modules

Let H_j=D L_j denote the right lowering modules of the old seed. Put QY=Y⊗^L_ΓJ on right Γ-modules. One has QH₀=0 and QH_j≅H_{j−1}⊕H_{j−1}[1] for j>0, with homological [1] raising degree by one. Each H_j has an old right Γ-projective resolution with term (e_iΓ)^{j+1} in degree i=0,…,4. The right R-projective dimension of H_j is 2j+4. [Lowering, splitting, and the regular top group](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md)

For any left R-module N supported at vertices ≤2, Tor^R_q(H_j,N)=0 for q>2j+2. Indeed H_j⊗^L_Γ N has no terms beyond degree 2 by the displayed projectives, where N is restricted to Γ. Write i for inflation Γ→R along the projection in module notation. The distinguished triangle i(QH_j)→H_j⊗^L_Γ R→iH_j→i(QH_j)[1] gives the claim by induction: at j=0 the first complex vanishes, and at j>0 the shifted first complex after tensoring with N has top degree at most 2(j−1)+2+2. This bound applies to the actual quotient Z without imposing a grading.

The row U is inflated, being a submodule of Je₄. Indeed the full S→P_i spaces identify by evaluation on its generator with the old right-socle component (soc P_i)e₄. They are entirely in return degree one and exhaust e_i J e₄, as is also seen from their full dimensions (8,20,20,10,2). Every vector of Je₄ is annihilated by the right radical: e₄Γ is a simple projective and J²=0. Thus U has the full first three spaces of Je₄, a seven-dimensional subspace at 3, and zero at 4. In particular J kills U on the left as well.

Since QH₀=0, the complex H₀⊗^L_Γ Je₄=(QH₀)e₄ is exact. With its spaces listed in increasing homological degree its dimensions are (8,20,20,10,2). The ranks of the differentials from degrees 1,2,3,4 must be 8,12,8,2. On the subcomplex for U, the first two differentials have the same ranks because the first three spaces are unchanged. The third has rank at most seven. Hence Tor₂^Γ(H₀,U) has dimension at least (20−12)−7=1, regardless of the position of the seven-dimensional subspace.

Both H_j and U are inflated. Their relative bar is the direct sum, by old return weight p, of (Q^pH_j⊗^L_ΓU)[p]. The p=j term contains (H₀⊗^L_ΓU)[2j] as a direct summand by iterated lowering. Consequently Tor^R_{2j+2}(H_j,U) is nonzero for every j≥0. Let s_j be the top Tor degree against U. It exists by finite pd of H_j, and 2j+2≤s_j≤2j+4. The long exact Tor sequence for U→W→Z identifies the top degree against W as s_j: for q>s_j both outer groups Tor_q(H_j,U) and Tor_q(H_j,Z) vanish, while at q=s_j the map Tor_{s_j}(H_j,U)→Tor_{s_j}(H_j,W) is injective, since Tor_{s_j+1}(H_j,Z)=0. This proves the assertion also when s_j=2j+2 and Tor_{s_j}(H_j,Z) itself need not vanish.

## The opposite-side obstruction

As a right module over the product F=fAf, the highest Tor of H_j with eAf has nonzero components at both primitive idempotents. Each component is nonzero over its local factor and therefore has nonzero socle. Thus the full top Tor has socle at both boundary vertices. This holds in every j and s_j tends to infinity.

Apply the point obstruction of [the local-boundary theorem](2026-12-02-023320-one-additional-primitive-vertex-cannot-repair-the-five-vertex-algebra.md) to Aᵒᵖ, using the reflected right lowering modules H_j of R and the reflected perfect point complex of that theorem. For clarity, if the left regular dimension of Aᵒᵖ were finite, the induced dual point complex would be a bounded complex of right Aᵒᵖ-projectives. Its old restriction is not perfect over Rᵒᵖ but has zero derived tensor against all H_j, so at least one boundary projective occurs. In a bounded minimal representative use the last such column p and choose any boundary label occurring there. At (p,s_j) of its restricted hyper-Tor spectral sequence choose a nonzero socle vector at that label. All radical matrix entries of the horizontal differential kill that vector and no first differential enters from a later boundary column. Higher outgoing differentials reach rows above s_j; higher incoming differentials come from later old-projective columns in positive vertical degree for large j. The nonzero class survives, contradicting vanishing of the point tensor. Thus id(A_A)=∞. This proves the right infinity separately for the specified mixed multiplication.

# The return on the pencil and all phased Beilinson projectives on the cubic host

Date: 2026-12-02T09:07:04+09:00
Agent: finite_gluing
Status: proved/agent.

Let D be the reduced union of m≥2 concurrent distinct rational lines in P², let h=m−1, and let M consist of the first h dual point jets P_i=D(O_p/m_p^i) and two consecutive twists on each line. Write B=End(O⊕O(1)⊕O(2)), F=B⋉(DB)_φ with the right twist of the moving-point construction, and A=End_F(F⊕M). Use right modules. For the two twists 1,2 the usual Beilinson representatives of all marks are ordinary B-modules. The argument below uses this ordinary simultaneous realization. Common twists of the tilting slice give the same analysis. No claim here requires a simultaneous ordinary presentation for arbitrarily far apart twists on different branches.

The graded singularity category of A, using the dual-return grading, is equivalent to Dᵇ(coh P²). Under this equivalence its internal shift (1) is the autoequivalence
```
g(X)=(σ⁻¹)*X ⊗ O(m−3)[3].
```
Forgetting the grading gives a fully faithful additive geometric orbit, whose objects generate the ordinary singularity category under triangles and summands. For its objects the ordinary stable Auslander–Reiten translate is Φ(X(−3)[1]). In particular m=3 cancels the line-bundle part of the deck transformation exactly; it does not cancel the canonical bundle in the Auslander–Reiten translate.

On this cubic algebra, mark any subset of the nine stable Gorenstein-projective objects Φ(O(i)[a]), i=0,1,2 and a=0,1,2, and take projective-free actual Gorenstein-projective representatives. The new ordinary algebra is End_A(A⊕marks).
* If every i is represented in at least one phase, the new algebra has finite global dimension, at most fifteen.
* If the subset is nonempty and omits an i, every proper primitive injective has infinite projective dimension on both sides.
* The empty set leaves A, which has both regular dimensions four and infinite global dimension by the pencil computation.

## A triangular algebra and its return evaluation

Write H=End_B(M). It is triangular, with one diagonal factor a product of Kronecker algebras for the normalizing line pairs and the other the finite-global-dimension point truncation endomorphism algebra. Thus H has finite global dimension. With ordinary endomorphism-matrix multiplication the return-degree-zero part C and the degree-one ideal J of A are
```
C=[ B 0 ],      J=[ (DB)_φ  Hom_B(M,(DB)_φ) ].
  [ M H ]         [   0             0        ]
```
The product J² vanishes. The structure of its right C-action includes evaluation of a map in the upper-right block on M. Left C acts through the old quotient B. Indeed an inflated module M maps into F with image annihilated by the faithful ideal DB, hence contained in DB. Write e for the old idempotent and c:C→B for the quotient; C has finite global dimension by triangularity. As a B-C bimodule J is D(Ce) with left B-action twisted by φ⁻¹: use φ⁻¹ on the dual to move the right twist on DB to its left. The block X=Hom_B(M,(DB)_φ) accordingly becomes the same left twist of DM, and its evaluation becomes the ordinary dual C-action on D(Ce).

Set L(Y)=Y⊗ᴸ_C B, i(X)=X⊗_B eC, and j=ν_C i, where ν_C is the Serre equivalence on per(C). Both i and j are fully faithful, since eC is [B,0] and (iX)e=X. As j(X)=X⊗ᴸ_B D(Ce), the return G=−⊗ᴸ_C J factors as j(−)_φ L.

Let T=−⊗ᴸ_H M and R=RHom_B(M,−). The usual triangular-module evaluation description gives
```
L j(X)=cone(T R(ν_B X) → ν_B X).
```
Indeed the two components of jX are ν_B X at e and D RHom_B(X,M)=RHom_B(M,ν_B X) at H, with multiplication by M the natural counit. For any right C-complex with components V_e,V_H and this structure arrow, L computes the cone of V_H⊗ᴸ_H M→V_e. This follows by resolving V_H by projective H-modules, or by the two-term triangular resolution of the quotient B.

## Evaluation along the singular divisor

Write b:D→P² and n:Ñ→D for the Cartier inclusion and the normalization. Let N be the sum of the indicated line-pair bundles on Ñ. Put P=⊕P_i and Q=P_h. Write T_D for the functor per H→Dᵇ(coh D) evaluating the actual sheaves n_*N and P, so T=b_*T_D. We prove its counit T_D RHom_D(M,Y)→Y is invertible for Y∈per(D). It suffices for the surface application to check every restriction of a vector bundle and then take cones; the following proof applies directly to any vector bundle Y on D.

The normalization sequence and its tensor with Y give
```
0 → Y → n_*n^*Y → Q_Y → 0,
```
where Q_Y is a direct sum of copies of Q up to trivialization near p. In fact the conductor is m_p^h and the normalization quotient is its finite-length dual P_h. Degree-d evaluations on the m branch directions prove the conductor assertion and Gorenstein curve duality proves the last identification; see the line-Cartan note. The intersection of Y with its individual normalized branch Y_b inside n_*n^*Y is Y_b(−hp), using the conductor. Thus each branch embeds its length-h jet J_b=Y_b/Y_b(−hp) into Q_Y. Its image is exactly the submodule annihilated by the b-th line equation: each branch injection gives h·rank(Y) independent vectors, equal to the dimension of that annihilator inside Q_Y.

The triangle Q_Y[−1]→Y→n_*n^*Y induces a map
```
Hom_D(M,Q_Y)[−1] → RHom_D(M,Y).
```
Here the first Hom is the ordinary, projective right H-module (Q_Y∈add M). Its map to the derived Hom is the ordinary-to-derived comparison followed by the connecting extension. On the P component it is an isomorphism: Hom_D(P,n_*n^*Y)=0, while Ext¹_D(P,Y)=D(P) tensored with the local free factor by one-dimensional Gorenstein duality. Its dimension equals Hom_D(P,Q_Y), and higher Ext into the locally free Y vanishes. The cone K of the displayed map therefore has zero P-component and comes from the triangular quotient H→K_N=End_Ñ N. This inflation identifies its category with per(K_N) and T_D there is n_*(−⊗ᴸ_(K_N) N). Concretely K_N projectives inflate to the full H-projectives at the normalization labels, since Hom_D(P,n_*N)=0.

On the b-th normalization component RHom_D(n_*N_b,Y) identifies with RHom_L(N_b,Y_b(−hp)). The sheaf Hom is the conductor on b with the indicated bundle twist, and the higher sheaf Ext vanish, since the branch is maximal Cohen–Macaulay over the one-dimensional Gorenstein local ring and Y is free there. The b-th component of Hom_D(M,Q_Y) is Hom_L(N_b,J_b), also the derived Hom from the locally free N_b since the target is finite-length. The connecting map
```
Hom_L(N_b,J_b)[−1] → RHom_L(N_b,Y_b(−hp))
```
comes from 0→Y_b(−hp)→Y_b→J_b→0. Indeed its pushout along Y_b(−hp)→Y equals the pullback of the normalization sequence along J_b→Q_Y: their middle term is the actual submodule Y+Y_b inside n_*n^*Y. Thus K on this component is RHom_L(N_b,Y_b). Under evaluation its map to the b-th component Y_b in the normalization is the usual tilting counit, an isomorphism, because two adjacent twists generate Dᵇ(P¹). These componentwise statements give a morphism from the evaluated triangle to Q_Y[−1]→Y→n_*n^*Y: the first term is the identity on Q_Y, the middle map is the counit, and the third is precisely the sum of the componentwise tilting evaluations just calculated. The first and third maps are invertible. This proves the assertion.

Adjunction for the Cartier divisor now gives T R(X)≅b_*b^!X for every perfect surface X, compatibly with the respective counits. Here b^!X=b^*X⊗O_D(D)[−1] is perfect on D. The divisor sequence, tensored with X(D), identifies cone(b_*b^!X→X) with X(D). Consequently
```
L j(X)≅ (ν_B X)(D) ≅ X(m−3)[2].
```
The functor G carries all of per C to j(per B). Its restriction there, in the coordinates j, is the equivalence (σ⁻¹)*⊗O(m−3)[2]. The geometric action of the right twist (−)_φ is the one fixed in the original moving-point note.

## Graded and ordinary singularities

Here are details for the passage through the square-zero grading. Use ⟨n⟩ to raise an object's internal weight by n, i.e. the usual module shift (−n). For C-perfect complexes P,Q inflated in weight zero, the triangle J→A→C iteratively supplies
```
Q → GⁿQ⟨n⟩[n]
```
whose cone is A-perfect, a sum of successive extensions of shifts of bounded complexes induced from C. These targets compute maps from P in the graded singularity category by taking the colimit of their ordinary derived Hom. To check cofinality directly, every map in every cohomological degree from a fixed graded perfect complex to these pure-weight targets vanishes when n exceeds its finitely many projective generating weights. Thus any roof with perfect cone lifts into one such target by the Hom exact sequence, and equality is detected after passage farther. Moreover, dimension shifting using the source triangles for P shows
```
Hom_Dᵇ(gr A)(P,GⁿQ⟨n⟩[n+r]) = Hom_Dᵇ(C)(GⁿP,GⁿQ[r]).
```
Every intermediate induced term has generating weight less than n and no maps to this target in any degree. At weight n, derived Hom between the two pure-weight objects is ordinary derived Hom over C, by the same first triangle and the fact that complexes generated in weights >n cannot map into pure weight n. This last fact also follows by taking a graded projective resolution with generating weights ≥ the object's initial weight. The transition is application of G, by naturality of the source and target triangles. In the colimit these Hom spaces equal the eventual values, since G lands in j(per B) and acts there equivalently.

Consequently the composite j:per B→D_sg^gr(A) is fully faithful. Its image contains all pure C-complexes up to internal and cohomological shifts by the displayed triangles. On the image its internal shift (1) is application of G followed by [1], an equivalence; hence all shifts lie there. A finite graded module has a filtration by its weights, so the fully faithful exact image comprises the whole graded singularity category. This proves the asserted deck formula.

Because A is 4-Iwanaga–Gorenstein, a sufficiently high syzygy of any finite graded module is an ordinary Gorenstein-projective with a compatible grading, and graded and ordinary stable Hom for such lifts decompose by homogeneous degree on forgetting. For completeness the complete resolution of a graded Gorenstein-projective can be chosen graded: take graded projective presentations, and the dual presentations for their reflexive duals, splicing at the module. Exactness and total acyclicity are detected after forgetting. A map factoring through an ordinary projective splits into homogeneous maps factoring through shifted graded projectives by taking its homogeneous components. Forgetting thus embeds the additive orbit fully faithfully on all shifts. The ordinary simple modules all have graded lifts, and generate the ordinary singularity category. This identifies its triangulated generation without assuming every ordinary Gorenstein-projective itself gradable.

For a gradable X, project Hom(ΦX,Φν_B X) to the zero deck component and apply the surface Serre trace. Composition gives a natural pairing between Hom(ΦX,Y) and Hom(Y,Φν_BX) for every ordinary singular object Y. It is perfect on every shifted gradable Y by Serre duality, pairing opposite deck components. The functor g commutes with ν_B, the trace is invariant under g with its canonical Serre-equivariant structure, and the component pairing is ordinary Serre evaluation after applying the appropriate deck equivalence. All Hom spaces in a given degree are finite-dimensional. The class of Y on which the pairing is perfect in all degrees is thick by the natural long exact sequences. It contains all ordinary singular objects. This identifies their Serre functor on ΦX and gives τ ΦX=Φ(X(−3)[1]).

## Testing ordinary markings on the cubic host

Now put m=3 and P_i=Φ(O(i)), i=0,1,2. Each P_i has period three, since σ preserves the line bundle. For phases a,b modulo three the Hom from P_i[a] to P_j[b] vanishes unless a=b and i≤j. At equal phase it has dimension dim H⁰(O(j−i)); in particular End(P_i[a])=k. The three P_i and their suspensions generate the full ordinary singularity category by the preceding argument.

Suppose the selected phase subsets A_i are all nonempty. Put H_i^a(Y)=Hom(P_i[a],Y), for arbitrary ordinary singular objects Y. Form a right approximation by taking one source summand per basis vector of each H_i^a for a∈A_i. Eliminate i=2,1,0 in this order. Once every phase of H_j has vanished for j>i there are no source summands at those labels, and all future cones still have this vanishing by triangularity. On vertex i each selected phase of the map on Hom is an isomorphism: only that label in that phase contributes to its own source Hom. At every other phase the source Hom vanishes. In the triangle Y′→M′→Y, the long exact sequence therefore identifies the groups H_i^a(Y′) with the previous groups in the adjacent phase, deleting those already covered by A_i. Within three iterations every phase has encountered a selected phase, so H_i vanishes in all phases. After at most nine iterations all groups vanish. This implies Y=0 since the P_i and their shifts generate. These are genuine relative resolutions even for objects outside the additive geometric orbit.

To conclude finite global dimension, put G=A⊕(the chosen Gorenstein-projectives). A projective presentation over End_A(G) shows the second syzygy of every module is Hom_A(G,X) for some A-module X, since maps of representable projectives are maps of the arguments and Hom preserves kernels. Take proper right add(G)-approximations of X, all surjective because A is a summand. After four steps the kernel is Gorenstein-projective: use Ext into A, vanishing on all the source terms in positive degrees, and the equality of maximal Cohen–Macaulay and Gorenstein-projective modules over the 4-Iwanaga–Gorenstein algebra A. Subsequent right stable approximations lift to proper ordinary ones by adding projectives covering X; their ordinary kernels are Gorenstein-projective and represent the indicated stable kernels. After at most nine further steps the residual kernel is projective (old, hence in add G). Applying Hom_A(G,−) proves global dimension ≤15.

Finally suppose a nonempty selection omits a label j. The simple S_j of the Beilinson algebra is right orthogonal in every degree to each marked P_i[a] in the stable orbit: all deck components have zero Hom because φ fixes its simple vertex label. Thus the entire thick subcategory of the marks is right orthogonal to S_j. For either ν_B P_i or ν_B⁻¹ P_i some degree has Ext into S_j nonzero. Indeed for the ordered old projectives the Serre action on classes and its inverse are B₀⁻¹B₀ᵗ and (B₀⁻¹B₀ᵗ)⁻¹ where B₀=[1 3 6;0 1 3;0 0 1]. The matrix B₀⁻¹B₀ᵗ has rows (10,6,3), (−15,−8,−3), (6,3,1). Its inverse has rows (1,3,6), (−3,−8,−15), (3,6,10). Every coefficient at a missing projective is nonzero. Taking the Euler pairing with S_j detects that coefficient, and its nonvanishing degree remains a nonzero summand after passage to the orbit. Hence τP_i[a] and τ⁻¹P_i[a] both lie outside the thick subcategory of the marks. Neither a right marked resolution of the first nor a left marked coresolution of the second can terminate. The primitive-marking criterion for Iwanaga–Gorenstein hosts gives the claimed two infinite projective dimensions on each selected label.

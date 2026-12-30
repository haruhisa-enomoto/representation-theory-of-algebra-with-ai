# Fibre and projective-dimension obstructions for six singular returns

Date: 2026-12-02T17:47:57+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Work on the 560-dimensional coefficient of the three-layer additive reflection over ℚ. Write B for its finite algebra and ℬ for its sheaf algebra on the projective line. The projectives used in the tilt are induced from O(−j+h), where j=0,1,2 is the horizontal layer and h=0,1 is the twist. The two colors in a layer are V and L; the Kronecker arrows point from L to V. The affine input X_n, n≥2, is supported at parameter n and has the preprojective representation of dimensions (n,n−1) at every layer. All of the added square-zero maps are zero on X_n.

Let U be any ordinary right B-module. Denote its dimensions at these twelve vertices by d(j,h,c), put ρ(j,c)=d(j,0,c)−d(j,1,c), and put b_j=ρ(j,L)−ρ(j,V). Set x₁=b₁−3b₂ and x₂=b₂. Write [a]₊=max(0,a). If Tor_i^B(U,X_n)=0 for every i>0 and a single n≥2, then
```
[ x₁]₊ + 3[ x₂]₊ ≤ d(0,0,L),
[−x₁]₊ + 3[−x₂]₊ ≤ d(0,1,L),
             −x₁ ≤ d(1,1,L),    −x₂ ≤ d(2,1,L).
```
If, in addition, dim(U⊗X_n) is n or n+1, the second bound strengthens to [−x₁]₊+3[−x₂]₊+2 ≤ d(0,1,L).

## Reduction to the fibre

Under the inverse tilt, DU becomes a complex A of ℬ-modules. Its derived evaluations against the two line bundles O(−j), O(−j+1) on the corresponding vertex are the spaces of dimensions d(j,0,c) and d(j,1,c), both in degree zero. The diagonal resolution on the projective line therefore represents each vertex complex of A by
```
[ O(−j−1)^{d(j,1,c)} → O(−j)^{d(j,0,c)} ]
```
in degrees −1,0. This describes the vertex complexes; no simultaneous strict choice of these two-term presentations for the horizontal maps is required. Write Z for the derived fibre of A at n. In particular Z has amplitude [−1,0] at each vertex, its virtual ranks are ρ, and dim H⁰(Z_(0,L))≤d(0,0,L).

Writing D for the algebra of the horizontal fibre and x for its affine module at n, derived adjunction for the Cartier inclusion gives
```
RHom_B(X_n,DU) ≅ RHom_D(x,Z)[−1]
```
after choosing a trivialization of the normal line. Indeed the fibre algebra over ℬ has the two-term resolution given by multiplication by a uniformizer, and its exceptional pullback is derived restriction shifted by −1 with the normal line twist. Consequently the hypothesis forces RHom_D(x,Z) to be concentrated in degree −1 at any of the indicated n.

## The two outgoing ideals

Let I be the sum of the new square-zero strips originating at layer zero. At layer one it has output the isolated regular Kronecker representation R with a=g=id on its (1,1) spaces. At layer two it has output three copies of R. Its right input is the L vertex at layer zero. Set D'=D/I. The algebra D is the split extension D'⋉I. As a right D'-module I is projective since its input is the source vertex (0,L). Also I⊗_{D'}I=0. For a D'-module X inflated to D there is a short exact sequence
```
0 → I⊗X → D⊗_{D'}X → X → 0 .
```
Use it with X=x and apply RHom_D(−,Z). Induction identifies the middle term of the resulting triangle with RHom_{D'}(x,Res Z). The object I⊗x is induced from itself over D' since it has zero initial coordinates. The next term therefore identifies with RHom_{D'}(I⊗x,Res Z). The map between the two is induced by first applying I⊗− to a morphism and then applying the left ideal action on Z. In degree i it factors through
```
Hom(k^{n−1},H^i(Z_(0,L))).
```
Indeed I⊗− is evaluation at (0,L) followed by tensoring with its fixed left output. For i≥1 this space vanishes. The long exact sequence and the concentration of RHom_D(x,Z) now show that RHom_{D'}(I⊗x,Res Z) has zero positive cohomology. In degree zero the map just described is surjective. Its rank is at most (n−1)d(0,0,L).

Write R_j for the isolated copy of R at layer j. The module I⊗x is (R₁⊕R₂³)^{n−1}. Thus each RHom_{D'}(R_j,Res Z) has zero positive cohomology. Since its target has vertex amplitude [−1,0], it also has zero cohomology below −1. Its degree-zero dimension is consequently at least the positive part of its Euler characteristic. At the terminal layer the Euler formula gives χ(R₂,Res Z)=b₂. For R₁ the diagonal horizontal Cartan block of D' is A=((1,2),(0,1)) and the block from layer one to two, including the surviving new width-one strip, is G=((5,8),(2,5)). Its class in projective coordinates on these layers is
```
p₁ = A⁻¹(1,1)ᵗ = (−1,1)ᵗ,
p₂ = −A⁻¹G p₁ = (3,−3)ᵗ .
```
The initial projective coordinates are zero. These fibre algebras are directed and have finite global dimension, so the formula gives χ(R₁,Res Z)=b₁−3b₂. Summing the lower bounds for R₁ and R₂³ and dividing by n−1 proves the first inequality.

In degree −1 the same map is surjective because the following term is Hom⁰_D(x,Z)=0. It factors through the (n−1) copies of H⁻¹(Z_(0,L)), of individual dimension at most d(0,1,L). If h_j⁻ and h_j⁰ are the degree −1 and degree-zero dimensions for R_j, then h_j⁻≥[−x_j]₊ and h_j⁰≥[x_j]₊ by Euler. This proves the second inequality. Also h_j⁻=dim Hom(R_j,H⁻¹ Z). Since R_j is generated by a single vector at (j,L), it is at most d(j,1,L). This gives the two individual bounds.

For the successor bound, Hom⁻¹_D(x,Z) has dimension dim(U⊗X_n), and the preceding degree −2 term for I⊗x is zero. Thus Hom⁻¹_(D')(x,Res Z) has dimension dim(U⊗X_n)+(n−1)(h₁⁻+3h₂⁻). This group is Hom_(D')(x,H⁻¹ Z). The module x is generated by its n−1 vectors at (0,L), because its horizontal binary-form maps span V for n≥2 and its transitions are isomorphisms. Consequently the dimension displayed is at most (n−1)d(0,1,L). For dim(U⊗X_n)≥n the contribution after division by n−1 is strictly greater than one. Integrality proves the stated strengthened bound.

## Projective dimension at most one

Suppose pd U≤1. Every left submodule S of a projective P satisfies Tor₁(U,S)=0 by dimension shifting along 0→S→P→P/S→0. Higher Tor vanishes too. Therefore the row of the K₀ action of U must take a nonnegative value on [S]. For an ordinary bimodule with action J and right projective dimension at most one this holds in every output coordinate. In particular J C_I is entrywise nonnegative for every ideal I of B, where the columns of C_I are the dimension vectors of I e_i.

For the three individual new ideals at 0→1, 1→2, and 0→2, tilting gives entries of C_I from the O(−1) bundle in width one and O(−1)⊕O(−2)² in width two. They are zero unless the input color is L and the indicated layers occur. On the indicated source twist r and target twist h, both output colors have multiplicity max(0,1+r−h) for width one, or max(0,2+r−h)+2max(0,1+r−h) for width two. These section spaces form ideals because positive-width products annihilate them. The V-simple at twist zero of each layer 1 or 2 embeds in a projective. To see this take the width-one ideal on input twist zero of the preceding L projective. The ideal output has only twist zero, with a=g=id on (1,1). Its V-subspace is a submodule since the ideal is killed by every positive-width map. Thus columns 4 and 8 of J must also be nonnegative in the zero-based ordering below.

## Six finite input tables

Let C be the ordinary Cartan matrix, E=C⁻ᵗ and A the block diagonal matrix with block ((2,−1),(1,0)) at every layer and twist. For each of the following weights let Q=w⊗I₂ for a six-entry w or Q=w⊗I₄ for a three-entry w. Put K=CᵗQ, H=QᵗK and J=A(I−K H⁻¹Qᵗ). The dimensions below are the sum of all entries of J C. Every J C is entrywise nonnegative. The verifier checks integral values of J, the ranks, the action on the positive roots, J(JJᴿ−I)=0 and Jᵗ(E−JᵗEJ)=0 for Jᴿ=E⁻¹JᵗE. The stronger late unit test (JᴿJ−I)J is nonzero in each case. The three-entry weights give the two tables commuting with the O(1) twist.

| Dimension | w | Rank | Output rows violating some fibre bound | Minima on the three new ideals | Minima on the two V-simples |
| ---: | --- | ---: | --- | --- | --- |
| 1256 | (3,0,−2,−3,0,2) | 10 | 6, 7 | 0, −3, −12 | −44, 0 |
| 1544 | (1,0,−2,−1,0,2) | 10 | 2, 3, 6, 7 | 0, −8, −32 | −44, 0 |
| 2272 | (1,−1,0) | 8 | none | 0, 0, 0 | 0, 0 |
| 6016 | (0,1,−1) | 8 | none | −6, 0, 0 | −10, 2 |
| 5504 | (1,−1,0,−1,−2,3) | 10 | 6 | −8, −16, −40 | 0, 4 |
| 8672 | (4,0,−4,−3,1,2) | 10 | none | 0, −16, −60 | −176, 8 |

Zero-based output row numbers follow increasing (j,h,c), with V preceding L. The 1256 table violates the first inequality by 3 and 4 on rows 6 and 7. The 1544 table violates it by 24,24,15,16 at rows 2,3,6,7. Every entry of the 5504 projective table is positive. Its row 6 has b₁=−7, b₂=−3 and capacity d(0,0,L)=1, which gives excess one. All three fail derived orbit realization for arbitrary ordinary row actions. The 6016 and 8672 tables pass these fibre inequalities but would require right projective dimension at least two. The smallest entry of the 8672 projective table is eight. The 2272 table passes all tests here. For the 2,272 table an [ordinary bimodule realizing the orbit](2026-12-02-180103-an-ordinary-split-realization-of-the-eight-vertex-return.md) has right projective dimension three.

The standalone verifier is verify_additive_return_tables.py. Run it with `uv run python experiments/gorenstein-symmetry-counterexample/verify_additive_return_tables.py --summary`; omitting `--summary` prints the exact matrices, all fibre excesses, and every negative new-ideal entry as JSON. The run used Python 3.12.11 and SymPy 1.14.0. Its complete output is additive-return-tables.json, SHA-256 `6473a67e61a8d8d82961bfabc93349800a390507e468f069d5df07a007a6f3f8`.

[Tables and reproduction instructions](../../../results/gorenstein-symmetry-counterexample/additive-return-tables.md).

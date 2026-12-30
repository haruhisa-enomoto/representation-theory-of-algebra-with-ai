# The nineteen-object three-axis line connector is singular over every field

Date: 2026-11-20T05:52:28+09:00
Agent: /root and /root/dg
Status: proved/agent, unaudited, based on integral QPA and Smith-rank certificates; the additional binary parameter cases are verified-computationally over GF(2).

The integral Schur sign and relative recurrence both persist over every field. The Cartan determinant is −1 and Ω³F(k) contains F(k) for F=Hom(N,−), where N denotes the nineteen-object generator. The [integral verifier and the binary line family](../../../results/cartan-determinant-counterexample/2026-11-20-smooth-halfturn-generators.md) give the exact maps and the three ranks over every field.

Start with the fourteen independent-square four-axis summands. Let U,gU have first-arrow functionals (1,1,1,0) and (1,0,1,1). Adjoin them, the six-summand kernel K⁺, Z=K/J²K, and Y. For the kernel take the sum of the six top maps of L,gL,A,gA,U,gU onto k. In K⁺ use five differences of tops with the fourth top, six first radical vectors and the two square vectors from A,gA. Each of the five differences acts by its own arrow functional into its corresponding radical vector minus the gA functional into the fourth radical vector. Thus these integral models commute with arbitrary base change.

For every ordered pair of summands, the integral matrix imposing the four commutation equations has only unit nonzero Smith factors. The Hom dimensions and their Cartan determinant −1 therefore specialize unchanged. Each rational endomorphism acts scalarly on the displayed top, and integral reduction gives every endomorphism after base change by the Hom-equation rank test. The top coordinates themselves specialize correctly since the stacked action matrices and the four individual action matrices have unit nonzero Smith factors. Each summand thus has split local endomorphism ring. The dimensions, top dimensions, and ranks of the four actions and their squares give distinct tuples for the nineteen summands. This proves that the Hom matrix is the basic Cartan matrix in every characteristic.

Let X₀=k. The three maps P_i→X_{i−1} and their kernels X_i are as follows.

| i | P_i | dim X_i |
|---|---|---|
| 1 | L⊕gL⊕A⊕gA⊕U⊕gU⊕Z | 20 |
| 2 | T₂⊕gB⊕K⁺⊕Y | 11 |
| 3 | 2L⊕2gL⊕2A⊕gA⊕2gC⊕2U⊕2gU⊕Z | 35 |

The script constructs each map over ℚ using the specified QPA Hom basis indices and obtains the ordinary kernel inclusion. All the kernel action matrices are integral. After integral rescaling the map and inclusion compose to zero, and have only unit nonzero Smith factors, with ranks dim X_{i−1} and dim X_i respectively. Hence all three are short exact sequences after any base change. For each source summand B and each i, the script computes integral composite maps B→P_i→X_{i−1}. Their matrix has unit nonzero Smith factors and its rank equals dim Hom(B,X_{i−1}) over every field by a further commutation-equation test. Thus applying F leaves each short sequence exact. The F(P_i) are projective.

In the 35-dimensional integral model for X₃, the nineteenth coordinate is absent from every arrow as both a source and a target. The inclusion and projection of this coordinate split off k over the integers. It follows that F(k) splits from the third syzygy in the displayed projective resolution. Since N contains the regular module T₄, the restricted Yoneda functor F is fully faithful on all modules: a natural module homomorphism F(X)→F(Y) is determined by its component on the regular summand, and maps from that summand to every other summand force postcomposition by the corresponding map X→Y. Hence F(k) is indecomposable and nonprojective, since the basic list of N contains no one-dimensional simple summand. Passing to the minimal resolution changes that syzygy only by projective summands, so Ω³F(k) still contains F(k). Repeated dimension shifting excludes finite global dimension. The half-turn gives the same conclusion when Y is replaced by gY.

## Why these two lines were added

The shorter independent-square modules admit the nontrivial cyclic grading with loop degrees (1,1,2,2) modulo three. A cyclic length-two quotient with top functional (1,1,1,0) cannot be given a compatible grading: its first three axes have nonzero images on the same line. More generally, in any axis-homogeneous grading satisfying the old lift equations, the line forces the equalities of the old two weights, while each is twice the other. Both vanish even for torsion weights.

Over GF(2) the eight half-turn orbits of previously absent length-two quotients are represented by masks 1,2,5,6,7,10,11,15 in binary axis coordinates. Only the orbits of 7 and 11 change the fourteen-summand ordinary determinant to −1 when adjoined. For each the two-by-two relative Schur matrix has rows (0,−1),(−1,0). Initially four copies of F(k) split from its own second syzygy. Adding K⁺ changes the ordinary determinant to +1 with invariant determinant −1 and resolves F(k), but the branch starting from Y has a returning syzygy. Adding Z preserves these two determinant signs and gives two copies of F(k) in its own third syzygy. Adding Y as well restores the ordinary determinant −1, with one copy of F(k) in its third syzygy. The preceding integral calculation treats the mask-7 nineteen-summand algebra and its Y/gY reflection in all characteristics.

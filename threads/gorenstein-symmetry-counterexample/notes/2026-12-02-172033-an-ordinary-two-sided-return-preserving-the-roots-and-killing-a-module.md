# An ordinary nonconservative return with growing positive roots and integral Laurent reciprocals

Date: 2026-12-02T17:20:33+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Work over Q. Let K be the two-arrow Kronecker algebra, with B₁,B₂:L→H, and use H,L order. Start with the graded algebra R over Q[u,x], in degrees one and two respectively, with additional arrows r₁,r₂:H→L in degree one. Impose
```
r₁B₁=u e_L,      B₁r₁+B₂r₂=u e_H,      r₂B₁=0.
```
Write Rʳ for the subalgebra with x removed. The last identity holds on all the normalized positive binary-form modules of the earlier construction. Orient the forbidden words r₁B₁, B₂r₂ and r₂B₁ as written. The only ambiguous overlap B₂r₂B₁ reduces to zero in both ways. The terminating degree-lex rules therefore give a free basis over Q[u,x]. At each positive degree j, the rows of Q_j=Rʳ_j/uRʳ_(j−1) as horizontal right modules are N³ and N², where N is the simple regular with B₁=0 and B₂=id. Indeed a normal word going from H to L starts at its left end with r₁ or r₂; all subsequent pairs there are B₂r₁. At H it begins with B₁r₁,B₁r₂ or B₂r₁. Appending B₁ at the right end gives zero in the quotient, and appending B₂ gives a distinct normal word. Thus the positive Q_j have constant dimension matrix ((3,3),(2,2)).

Let B° be the ordinary three-level interval 0,1,2 of R. Adjoin a square-zero B°-bimodule J supported on right input (L,0) and left outputs in levels 1,2. At each of these outputs its horizontal left module is the regular B₁=id,B₂=0. The left transition has u=r₁=id, r₂=0, and the right action is the simple right projective e_L K at level zero. All other positive actions are zero. The two section equations and r₂B₁=0 hold on this J. Put B=B°⋉J. Its Cartan G has diagonal blocks G₀=((1,2),(0,1)), and successive lower blocks
```
 G₁₀ = (4 6;2 4),    G₂₁ = (4 5;2 3),    G₂₀ = (8 11;4 7).
```
The difference between the first two blocks is precisely the first J slice. The last uses R₂=Rʳ₂⊕xK and the second J slice. For D=(I;I;I) one obtains
```
W=DᵗG⁻ᵗ = [ 1  0  1 -2 -1  0]
           [-2  1  0  1  2 -1],       WD=(1 -2;0 1).
```
These are exactly the W and H of the previous noncommuting-pencil construction. The algebra is finite dimensional and directed.

Take as X_n the normalized positive Kronecker binary-form representation of dimensions (n+1,n), repeated on all three levels with u=id and the usual division-by-the-first-variable section r₁. Let r₂ pick the boundary monomial. Put x=J=0 on these X_n. The pure split reflection still sends X_n to X_(n+1). It acts by the earlier swapped cokernel at every level, ignores x,J on the output and restricts to the previous formulas on u,r₁,r₂. The reflected r₂′B₁′ is identically zero: r₂′π=−(u−B₁r₁)p₁ and B₁′=−πι₂. This gives an ordinary right-exact functor F on B-mod. Its right projective presentations of the horizontal component rows are the old joint-column presentations; B₁ is left-injective on all interval projectives including J. Thus its derived component class is M=(2 −1;1 0) on each level, and the ordinary F computes its derived image on X_n.

Write P_i for the K–B-bimodule of right projectives at entire input level i, V_i=P_i/uP_(i−1) for i=1,2. Both u maps are injective: use PBW on B° and the identity connecting the two slices of J. Left B₁ is injective on P_i and V_i because prepending B₁ to a normal word preserves normality, and on the extra J-slice in V₁ it is the identity. The J-slice cancels from V₂. Thus the simple-regular presentation B₁:P_L^K→P_H^K of N remains injective on these modules. The right modules N⊗_K V_i are ordinary and give derived horizontal tensor.

Construct the ordinary return core U° with layers P₂,Y,Zʳ by the exact pushouts in [the original two-step construction](2026-12-02-154810-an-ordinary-two-layer-return-with-both-reciprocal-comparisons.md), using only Rʳ₁,Rʳ₂ with the new saturated relations and the present right projectives P_i. In particular the input–output balancing relation for the first stage rewrites [a⊗u p]=[u⊗ap]. For the second stage it multiplies degree-one generators and uses their products in Rʳ₂. The proofs of the two exact sequences require only left K-linearity, u monic and Tor₁^K(Q_j,V₂)=0, all verified above:
```
0 → P₂ → Y → Q₁⊗V₂ → 0,
0 → Y → Zʳ → Q₂⊗V₂ → 0.
```
Set the independent x and the added J equal to zero on the output. This defines an ordinary B–B-bimodule; the same saturation relation holds on the right and left in the pushouts. On X_n the quotient terms vanish and the induced action on the surviving vector spaces is exactly the given r₁,r₂,u, together with x=J=0. Hence U°⊗ᴸ X_n≅X_n as B-modules.

For a genuinely killed object take A to be the horizontal simple regular with B₁=id,B₂=0. On the first two levels take A with u=r₁=id and r₂=0, on the last level take zero, and put J=x=0. These actions define an ordinary nonzero B-module C. The terminal evaluation kills C, and V₂⊗ᴸC=A[1]; the presentation of N gives N⊗ᴸA=0. Thus all three core layers vanish on C. Also V₁⊗ᴸC=0 since its u-arrow is invertible. The same works with any horizontal regular module on which B₁ is invertible and a compatible section, provided the two initial levels agree as above. In particular the kernel is not explained by an isolated difference in the affine x-eigenvalue.

Here is a complete class table S for a padded return. Its first block row is (0,0,I); the last four rows and the ordinary multiplicity matrix SG are respectively
```
 −7  −5   −5  17  13 −12          8  11  4  5  1  2
 −1  −2   −2   5   3  −2          4   7  2  3  0  1
 −6  −1   −2   9   9  −8         63  78 23 36 13 14
−11  −5   −6  22  17 −16         17  23  6 10  3  4
                                  44  54 18 26  9 10
                                  81 100 30 47 17 18.
```
In the earlier noncommuting-pencil construction the two 2×2 parameters are P=(−3 3;6 −6), Q=(3 0;−3 −3). The block pencil (0 I;P Q) has consecutive ranks 3,2,1,0. The matrix S diag(M,M,M) has positive-power ranks 5,4,3,2,2, is M on D and W gives its complementary covariant projection. Thus the same nilpotence and block-Euler proof gives both full graded Cartan reciprocals Laurent-integral. One can also verify directly SD=D, WS=W and Mᵗ(WD)M=WD. The kernel of S is exactly Q(1,1;1,1;0,0), realized by C. The displayed table also gives the test directly: for the alternating transfer T with off-diagonal blocks S and diag(M,M,M), and C=diag(G,G), multiply to obtain (C⁻¹−TᵗC⁻¹T)T¹²=0.

In output H₁,L₁,H₂,L₂ order the two coefficients at the first cut are (7,5),(1,2),(6,1),(11,5) respectively. At the final cut the N multiplicities are 12,3,8,17; the core already supplies 3,2,6,4. Add the required copies of V_(H,1), V_(L,1), and N⊗V₂ to the individual output rows, all nonidentity left arrows on these additions initially zero. This realizes S by an ordinary B–B-bimodule U. All six rows now give U⊗ᴸC=0. The additions are derived-invisible on every X_n as well, so U⊗ᴸX_n≅X_n with their specified left actions. In particular the alternating transfer with F has actual unbounded forward objects, a genuine ordinary object in its derived kernel, and both full reciprocal Laurent tests.

For this particular choice the additions are a direct summand of the coefficient bimodule. Its old alternating F/U° summand already violates both regular requirements: S° has zero initial block column, whereas W₀ is invertible. The affine plane D lies in the stable image and hence cannot have nonzero Euler pairing with this initial-only kernel if either side were finite. Equivalently apply the reciprocal-series test to this subcoefficient after two steps. The direct-summand theorem gives both infinite regular dimensions for the padded split example as well. There is no Gorenstein symmetry counterexample here. An arbitrary extension of this correction bimodule by U° (or the opposite way) still kills C and still maps X_n back to the prescribed modules by its tensor triangle. This is the stronger flexibility of the saturation construction compared with the earlier individual-right-row proposal. Its scope excludes any assertion that an extension has a finite regular side.

### A nonsplit two-sided variant

A concrete extension at the output can make the core cease to be a direct summand, preserving the entire numerical table, the derived kernel and root action. From the final-level surplus reserve one copy of W'=N⊗V₂ at each horizontal vertex. On this pair let left B₁=0,B₂=id, so it is the left regular with B₁=0 tensored with W'. All other left arrows are zero on these corrections. Give the output x: P₂→Zʳ⊕(corrections) a nonzero component from P₂ to this pair and retain zero component in Zʳ. Namely, at input level two the pair is the left regular with B₁=0 tensored with the right regular N of the same parameter. Map the two horizontal right projectives via their generators to the diagonal H/H and L/L basis elements of this bimodule. The B₁ commutation equation is zero on each side; the B₂ equation matches the two chosen generators. By the right projective property these determine right B-linear row maps from P₂. This output x has degree two across the entire finite interval, so these horizontal equations are its only nontrivial commutation requirements. The output J is still zero.

The corrections are a sub-bimodule with the old U° as quotient. The exact sequence does not split. Indeed any lift of the old core would restrict to the identity on its first output layer (or an isomorphism for an arbitrary putative U° summand), but the old x acts by zero there while the displayed new x acts nontrivially. The derived triangle proves that C is still killed and X_n is still fixed. All the other independent correction summands can nevertheless be discarded as full bimodule summands. The retained subcoefficient has only the two linked final W' among the additions, hence still has zero initial block column. Its Laurent failure again gives two infinite sides. To pass this test after discarding direct summands, the initial-cut contributions have to be linked as well.

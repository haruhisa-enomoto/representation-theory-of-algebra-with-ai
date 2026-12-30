# A nine-dimensional source joins the original all-ones edge

Date: 2026-12-02T20:16:02+09:00
Agent: point_sets

Status: proved/agent for the block construction and non-extension-by-planes statement; exact finite dimensions of the displayed Hom and Ext groups also verified with rational qpa-rust 0.2.1. The seven relation coefficients and module convention are those of the special-fibre computation in the singular-pencil note. Write a relation as a 5×4 matrix R with its coefficient of b_j a_i in position (j,i). Their span is denoted by S.

## A determinant test on all individual planes

For the terminal edge Z use b=(1,1,1,1,1); for the thin L use b=(0,0,0,0,1). For any hyperplane H in k⁴, let Y_H have horizontal spaces H,k, its four arrows the coordinate restrictions, and its terminal space zero. There is no nonzero map from Y_H to either target. In an extension by a target with second and third spaces k,k, use α_i:H→k for the off-diagonal components at the a arrows, β_j:k→k at the b arrows. The mixed relation is
\[
             (bR)\alpha +(\beta R)|_H=0,\qquad R\in S.
\]
The target choices L,Z both have one-dimensional second vertex. Thus changing the second-vertex splitting permits adding an arbitrary multiple of b to β. Normalize by β₅=0. A solution α exists precisely when βR vanishes on H for every R in S_b={R∈S: bR=0}. This requires that the matrix with rows βR, for a basis of S_b, have rank at most one.

In the original relation order R₁,…,R₇, use the following bases of S_b:
\[
\begin{aligned}
L:&\quad R₁,\ R₂,\ -R₄+R₅,\ R₆;\\
Z:&\quad \tfrac32R₁+2R₂+2R₃+R₄,\
 -\tfrac52R₁-2R₂-R₃-3R₅+R₆,\
 \tfrac52R₁+3R₂-R₃+2R₅+R₇ .
\end{aligned}
\]
Their two-by-two minors span all ten quadrics in the four normalized β coordinates. To see this, order the row and column pairs lexicographically, row pair outermost, starting the list at zero. In the monomial order v_i v_j for 1≤i≤j≤4, the minors (0,1,3,6,8,9,13,18,20,21) for L have coefficient determinant −384; the first ten minors for Z have determinant −42024960. In characteristic zero β must vanish. For L, the map R↦bR has rank three with kernel of the induced α system accounted for by changing the first-vertex splitting: the missing direction is a(L)=(1,−1,0,0). For Z this map has rank four and there are no α choices left. Thus Ext¹(Y_H,L)=Ext¹(Y_H,Z)=0 for every H. When H avoids a(L), the reverse Ext¹ and Ext² vanish as well: for Z the only ordinary maps into Y_H are arbitrary scalar second-vertex maps, its Euler pairing is 1; for L absence of Hom and its zero Euler pairing suffice since Y_H has zero third vertex.

Consequently the growing-summand theorem for Δ=m₂−m₁≥2 in the companion right-adjoint note works for arbitrary mixtures and iterated extensions of all such moving planes and L,Z. All planes are stable of weight (1,−3); the category filtered by the chosen plane simples is wide, length, and supported on a hereditary subquiver. Its brick Hom bounds and dimension-vector Ext estimate are unchanged by the number of plane labels. In particular replacing the old Y by any mixture of planes that kill L cannot evade that theorem.

## A different ordinary module at the same numerical slope

Keep the original b of Z and the three-element basis of S_b above. Set B=k³, with its three coordinate covectors e_i*, and write β=(0,e₁*,e₂*,e₃*,0). Form the linear map N:B⁴→k³ whose three rows are the covectors βR for those three R. More explicitly its value at (x₁,…,x₄) in each relation row is the sum of R_ji β_j(x_i). Put
\[
  F_1=\ker N,\quad F_2=B,\quad F_3=0,
\]
with a_i the coordinate projections. For a scalar vector a at a thin input define a⊗−:B→B⁴ by v↦(a_i v)_i. The determinants of N(a⊗−) are −2,−16,−6 at the vectors a(X₀),a(X₁),a(L), respectively. Thus N has rank three, and F has dimensions (9,3,0). For the three thin modules, a homomorphism is precisely a v whose image under this evaluation vanishes, so all three Hom groups vanish. Their Euler pairing with F equals zero, and all Ext² into F vanish because its terminal coordinate is zero. Thus F is completely right orthogonal to all three thin inputs.

To construct the extension E of F by Z, use the displayed β as the mixed b components, now maps B→k. The desired mixed a components α_i:F₁→k must solve
\[
                   (bR)\alpha +(\beta R)|_{F₁}=0 .
\]
The definition of F₁ gives exactly the consistency conditions for all R∈S_b. Since R↦bR has rank four, α exists uniquely as a matrix. Explicitly E has spaces F₁, k⊕B, k, the a_i columns (α_i,a_i)^t and b_j rows (1,β_j). The extension is nonsplit. A change of second-vertex splitting only adds the same covector to all five β_j, while the first and fifth vanish and the other three are independent. This shows that Ext¹(F,Z)≠0. It also proves F cannot be built by successive extensions of the ordinary planes Y_H: every such plane has Ext¹(Y_H,Z)=0, and this vanishing passes to their extension closure by the long exact sequence. Therefore this is a genuinely new module even though [F]=3[Y] in the numerical lattice.

The exact computation gives End(F)=k, Ext¹(F,F)=k^19, Ext¹(F,Z)=k, Ext²(F,Z)=k^16 and End(E)=k, Ext¹(E,E)=k⁴. Both F and E are bricks, so in particular they do not split off plane factors. E has dimensions (9,4,1), with [E]=3[Y]+[Z]. Since E is an extension of right-orthogonal modules for X₁,L, its dual is an ordinary row killing W₁ and can replace three DY rows and one DZ row without changing the class table. The same row kills W₀. A separate original DY row is needed for the old selective detection, if that property is required. There is no claim of a surviving right counit for a new two-sided realization.

The [rational verifier](../../../experiments/gorenstein-symmetry-counterexample/verify_rank_three_pencil_detector.py) computes the displayed tables. It constructs E itself by solving the mixed linear matrix and clearing denominators by changing the initial-vertex basis. The QPA Hom and Ext¹ computations use the rational opposite path convention of the source verifier, with Ext² obtained from the Euler form and verified global dimension two. The script also prints both ten-minor certificates and the three incidence determinants.

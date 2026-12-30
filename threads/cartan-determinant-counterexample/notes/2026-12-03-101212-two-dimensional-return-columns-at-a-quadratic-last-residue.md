# Two-dimensional return columns at a quadratic last residue

Date: 2026-12-03T10:12:12+09:00
Agent: /root/descent

Status: proved/agent, unaudited. Work first over the splitting field, with vertex labels p,q,y₀,y₁. Assume a linear or semilinear symmetry exchanges the y labels and fixes p,q. Both old diagonal corners are scalar, and X=pAq and T=qAp are nonzero of dimensions a,b. Put f=y₀+y₁, e=p+q, O=fAf, R=eAe. Suppose pAf=0 and both columns U_p=fAp, U_q=fAq have dimension at most two at each y site. Set W=qAf, of dimension w at each y site. Write u and v for the per-site dimensions of U_p and U_q. Products are in path order. At finite global dimension:

1. The complementary quotient O/fAeAf is semisimple and A is positively graded with radical fourth power zero. The geometric and quadratic ground Cartan determinants are +1.
2. If the radical of O is nonzero, the entire geometric table and split multiplication are unique up to isomorphism. They have dimension 21 and global dimension four, and admit descent over every separable quadratic extension. Thus a genuinely nontrivial nilpotent action in a two-dimensional column can occur at finite global dimension.

## Faithfulness and semisimplicity of the complementary quotient

Every p→q element is primitive, since p→f is zero and diagonal radicals at p,q vanish. Every such element lies in the right q-socle, since its products into p land radically in the scalar p-corner and its products into f land in pAf=0. Every q→p element similarly belongs to the right p-socle, since p only exits to q. If a q→p element were primitive, its two products with any nonzero p→q element would vanish, yielding an alternating primitive bar cycle in every length. Hence at finite global dimension T=WU_p. In particular w is positive.

The two-sided annihilator of U=U_p⊕U_q inside O must vanish. Otherwise a simple in its right O-socle is also in the right A-socle (it kills the arms U). Transitivity supplies both last simples, filling the right socle support along with p,q. This contradicts finite global dimension: the last nonzero map in a minimal resolution of a nonprojective left simple is radical and injective, and a right socle vector ending at a label of its source would give a kernel vector. Therefore U is faithful over O.

For each of U_p,U_q, the radical filtration under O has equal dimensions at the two last sites by conjugacy. Each nonzero layer strictly lowers the common remaining dimension. Thus, at width at most two, (rad O)² annihilates both modules. Faithfulness gives (rad O)²=0. Write I=fAeAf and D=O/I. Necessarily the radical of D maps to zero in HH₀(D): D is a quotient of A, whose radical dies in HH₀(A) at split finite global dimension. In particular D has no loops. Indeed any diagonal radical vector modulo radical square survives in the cocenter. Also HH₁(D)=0. For Q=A//e, localization gives HH₁(Q)=0 since the loopless radical-square-zero R has cocenter spanned by its two vertices, which remain independent in HH₀(A). The edge map HH₁(Q)→HH₁(D) is surjective: in a minimal connective model on the two surviving vertices every degree-one coefficient/bar cycle of D still has just its ordinary Hochschild boundary. Now D has radical square zero and two conjugate labels. If its crossing spaces have common positive dimension m, each two-arrow necklace gives a class in HH₁(D): arrow-coefficient chains from the two starting sites have zero boundary and the sole boundaries identify their two cyclic orientations up to sign. This gives dimension m² in every characteristic. Hence D is semisimple, or equivalently rad O=I.

## The grading and its invariant determinant

We have I=U_qW, T=WU_p, and WU_q=0 since q is scalar. Associativity implies
```
I U_q=0,     W I=0,     U_q T=I U_p,     (U_p X)W=0,     (U_p X)T=0.
```
The fourth equality uses XW⊂pAf=0, the fifth XT=0. Define c and t as the per-site dimensions of U_qT and U_pX respectively. Put the four vertex scalars in weight zero. Use idempotent-respecting complements and put
```
weight 1: X, W, a complement of U_qT in U_p, a complement of U_pX in U_q;
weight 2: T, I, U_pX;
weight 3: U_qT.
```
These pieces give a positive algebra grading. The products into I and T factor through the indicated weight-one complements, because (U_pX)W=0 and W(U_qT)=0. The actions I U_p and U_q T are exactly weight three, with the higher inputs killed. The action U_pX lands in weight two, with (U_qT)X=0. All other products of radical pieces are zero, including I²=0. The dimensions of these spaces commute with the exchange, even if arbitrary complements are used.

Let i be the sum of the two entries on one y-row of I. Restrict the graded Cartan matrix to the orbit-sum subspace, in the basis p,q,y₀+y₁. The source-row matrix is
```
1                          a z                       0
b z²                       1                         2w z
(u−c)z+c z³                (v−t)z+t z²               1+i z².
```
This also computes the ground determinant at z=1 in the usual split fixed-label setting and quadratic residue (an equivalent index normalization gives a diagonal conjugate). More generally the ordinary Cartan determinant for a separable form is +1 by the geometric positive-grading criterion. At finite global dimension the full graded Cartan determinant is the constant +1: graded simple resolutions give a Laurent-polynomial inverse and its value at zero is +1. The fixed and difference subspaces of the label involution each give polynomial determinant factors with constant term +1, so each is also identically +1. Expanding the fixed factor gives
```
1 + [i−2w(v−t)] z²
  + [−ab−2wt+2aw(u−c)] z³
  + [−ab i+2aw c] z⁵.
```
Consequently i=2w(v−t), 2aw(u−c)=ab+2wt, and 2wc=bi. Since the balanced tensor (U⊗_R W)_ij has dimension (v−t)w at each pair of last sites, its multiplication onto I is in fact injective everywhere by the row sum equality.

If I≠0, we have c=b(v−t)>0. Since I=rad O, the space IU_p has per-site dimension strictly less than u≤2, so c=1 and u=2. Hence b=1 and v−t=1. The middle identity gives a(2w−1)=2wt. Since a>0 and w>0, t is positive. From v≤2 we get t=1 and v=2. Integrality now forces w=1 and a=2. In particular every I entry is one-dimensional, and the resulting geometric table in order p,q,y₀,y₁ is
```
1   2   0   0
1   1   1   1
2   2   2   1
2   2   1   2.
```
If I=0 the positivity conclusion already follows from the grading; the uniqueness statement concerns the nonzero I case.

## The two possibilities on the nonzero radical profile

Choose w_i:q→y_i and choose v_i:y_i→p in the top of U_p, g_i:y_i→q in a complement of U_pX, for i=0,1. Choose nonzero t_i in (U_pX)_i. The identities above show that w_i v_i is a multiple of a generator ρ of T. Both multiples are nonzero since the pairings on the tops are exchanged and span T. Rescale v_i to make w₀v₀=w₁v₁=ρ. Since c=1 and (U_pX)T=0, g_iρ is nonzero and spans the second component of U_p at i. For each i there is a nonzero linear form α_i on X such that
```
v_i x=α_i(x)t_i,       x∈X.
```
Products g_iw_j span each one-dimensional I_ij by the multiplication isomorphism. Thus all products on this rank profile are determined by the two lines ker α_i up to choice of bases. In particular xw_i=0 for all x∈X and w_i g_i=0 for all i.

If the two kernels are distinct, choose a basis x₀,x₁ of X dual to the functionals (after harmless scalings). A presentation has the displayed arrows x_j,w_i,v_i,g_i with relations
```
x_j w_i=0,    w_i g_i=0,    v_i x_(1−i)=0,    w₀v₀=w₁v₁.
```
For direct verification, the degree-two basis consists of ρ, t_i=v_ix_i and the four g_iw_j. In degree three only g_iρ survive. In particular ρx_j=0 since one can write ρ=w_(1−j)v_(1−j). All words of length four vanish. The normal forms are independent: the only nonmonomial relation identifies the two paths for ρ and, after left multiplication, their two extensions for each g_iρ. This gives exactly the table above by counting endpoints. The same normal basis and products follow from the graded arm description for any law under the necessary finite-global-dimension conditions, even before deciding the two lines.

Let P_z=zA be a right projective. The submodule g_iA≅P_q, via left multiplication by g_i, since all its images g_i,g_iw₀,g_iw₁,g_iρ are independent. We have
```
rad P_p ≅ S_q²,      rad P_(y_i)=g_iA⊕v_iA,       v_iA≅P_p/S_q,
```
where the copy of S_q in the last description is ker α_i⊂X. The cover P_(y₀)⊕P_(y₁)→rad P_q is induced by w₀,w₁. Its kernel contains g₀A⊕g₁A; besides these it has the p-vector (v₀,−v₁) and the two q-vectors in the separate t_i components. Right multiplication of (v₀,−v₁) by x produces (α₀(x)t₀,−α₁(x)t₁). If the functionals are independent this spans the two remaining q-vectors and gives another summand P_p. Thus Ω²S_q≅P_q²⊕P_p; ΩS_q is not projective since this is a nonzero kernel of its projective cover. Hence pd S_q=2, pd S_p=3, pd S_(y_i)=4 and global dimension is four.

If the functionals are proportional, the same kernel instead has a direct summand S_q: choose a complementary line in the t₀,t₁ subspace to the image of (v₀,−v₁)X. Both t vectors kill the radical. The remaining kernel is the direct sum of g₀A, g₁A and (v₀,−v₁)A. Thus S_q occurs in Ω²S_q, which forces infinite global dimension. This last calculation uses the aforementioned full arm dimensions and products of a potentially smooth law. Merely imposing the preceding four sets of quiver relations with a coincident kernel would require extra relations to preserve those arm dimensions.

The finite example admits the strict involution swapping the two indices, including x₀,x₁. Over any separable quadratic L/k compose this involution on the displayed L-algebra with the coefficient conjugation. The descended ordinary algebra has two scalar old corners and last simple residue L. Global dimension four is preserved by separable extension. The last ground corner has nonzero radical; geometrically I acts nontrivially on the two-dimensional U_p column. This realizes the nontrivial nilpotent case with the necessarily positive ground sign.

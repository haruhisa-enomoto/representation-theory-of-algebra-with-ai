# Two six-vertex ordinary quivers for the single-sphere construction

Date: 2026-12-08T11:34:42+09:00
Agent: OpenAI Codex, finite ordinary presentations.
Status: proved/agent, without independent or owner review.

The common and full one-coordinate charts have finite ordinary integral windows of ranks 680 and 651. Both quivers have six vertices in three layers, all arrows between successive layers, and relations from the first layer to the last. Over any field their global dimensions are at most two. The small integers are dimensions of the chart windows. The simultaneous finite kernel for the signed successor still enters the final ordinary ARC algebra. The simple input below is the [one-return rule](2026-12-08-112025-one-outgoing-boundary-return-for-every-height.md).

## The quivers

The two types are a root P and a bulk type. Use O,I for two copies of the bulk type, and order the three matrix slots as P,O,I. Matrix subscripts give row and column. In the following displays 1 in a bulk slot denotes its identity. Start with four variable entries of each of the two matrices

    T = [a  0  b]      D = [1  0  0]
        [c  0  d]          [0  e  f]
        [0  1  0]          [0  j  k].

Use a root variable g on the common chart and g=1 on the full chart, extended by the identity at O,I. There are also a column z: P→O, a row w: I→P, four entries of Q in the O,I block, and five free entries of the boundary matrix

    B = [b₀ σ τ]
        [u  0 0]
        [v  0 0].

Set H_(O,P)=z and H_(P,I)=w with zero other entries. This writes the old outgoing wT⁻¹ without any inverse, since the O row of T⁻¹ consists of the fixed I column. Impose the nine entries of

    (H+Q)T = T(B+Q).

When T is inverted this is precisely the old return equation, with its five boundary outputs made into independent variables. In dg terms the five extra equations eliminate the five extra variables by linear unit pivots after multiplying by T⁻¹. At this point all entries are ordinary letters or constants.

Add fourteen degree-zero letters, keeping the evident endpoints of their defining equations. The following groups account for 2+2+2+6+2 letters.

1. Introduce ℓ_O,ℓ_I: P→bulk by the two equations eℓ_O+fℓ_I=0, jℓ_O+kℓ_I=v. Write ℓ for their column in the O,I slots. Once the bulk matrix D is inverted, this column is D⁻¹IBP.
2. Introduce α=σj and β=σk. These are the two bulk entries of the row σ times the I row of D.
3. Introduce m₀=αc and m_I=αd. Put m_O=τ+β. Then L is the column (b₀,u+ℓ_O,ℓ_I), and M is the row (m₀,m_O,m_I). Extend them by zero to matrices on the three slots. In the original rule L=OBP+D⁻¹IBP+PBP. For M=PBIT+PBO T⁻¹DT, the first summand contributes τ to the O row, and the O row of T⁻¹ is the fixed I slot; multiplying out gives the stated row M.
4. Put V=1−L−M. Introduce six letters for the entries of the P and O rows of TV, with their six equations. Every entry of V is linear in the letters already introduced. The I row of TV is the O row of V and is already linear. Denote the resulting linear 3-by-3 matrix by U.
5. Introduce x=ab and y=cb. The matrix T² has rows (a²,b,x), (ca,d,y), (c,0,d). Thus T²D has entries of degree at most two in the letters: the first column is (a²,ca,c), and only x,y from the other columns require the added names.

Impose the nine quadratic entries of Dg U=T²D. In the old equation A=(DT)⁻¹T²D, the multiplier of A is T⁻¹g⁻¹T. Multiplying the full old residual on the left by DgT gives exactly this equation once T,D,g are inverted. All remaining conditions are invertibility conditions. In addition to the nontrivial 2-by-2 blocks of T and D and the common g, invert the two scalar root maps

    K₋ = 1−m₀,      K₊ = 1−m₀−b₀−m_Oℓ_O−m_Iℓ_I.

The second formula uses M D⁻¹IBP=Mℓ. The common-to-full map sends g to 1 and takes the other names to their names. There are 34 degree-zero letters on the common presentation, 33 on the full one, and 9+14+9=32 quadratic relation entries on each. The circuits can be read in their stated order except for the two independent letters ℓ: their two defining equations have the invertible linear coefficient D after localization. Rewriting the state and the final residual multiplies by the indicated invertible matrix and the twelve defining equations after the ℓ pair introduce their named letters with unit coefficient before substitution into later cells. Thus inverting the stated matrices gives an equivalence with the original semifree chart, including its relation cells, its marked integral modules, and the prescribed chart map. A formal derived inversion of a raw (or scalar) free matrix can first be modeled by a strict inverse, using the hereditary path quiver argument in the finite-window proof. Once the matrices are inverted, the changes above are triangular changes of basis and eliminations of elementary contractible pairs. This argument is valid over ℤ, also obtained by using the integral finite matrix cone contractions and the local equivalence test after rational and prime base changes.

Give letters weight 1 and the 32 relation cells weight 2. In the window on layers 0,1,2 put both vertex types at each layer. Its ordinary quiver has identity links on each type and a copy of every letter between each successive pair of layers. Its relations are the commuting squares for each letter and the 32 displayed equations padded with identity links to weight two. Send g on the two common layer intervals to the respective root links on the full window. To recover the charts, invert all layer links and the indicated matrix or scalar maps. A linear map is represented on consecutive layers; use the padded quadratic expression for K₊ across layers 0→2. The finite layer theorem identifies the first localization with the free dg presentation. Localizing further has the preceding value.

The three-layer dg window has no degree below −1. Its negative cells all run from 0 to 2, hence do not compose with any nonidentity path. Their differentials are linearly independent with primitive image over ℤ. For a proof evaluate the free relations at the length-three mark, where root and bulk ranks are both one; the formulae use integral permutation matrices. For the common and full chart the relation Jacobian has surjective rows over every field by the one-return row elimination. The tangent calculation may use arbitrary variations of forward T,D, since they are units on this mark. The five newly independent boundary values contribute five invertible rows after multiplying the state equation by T⁻¹. The two ℓ rows use the invertible D, and the twelve later gates contribute identity blocks. Multiplication of the last zero residual by DgT rescales its derivative by an invertible matrix in the target. Thus, after eliminating these rows, the remaining Jacobian is exactly the old one. The linear map sending the free relation lattice to the free lattice of path words therefore becomes split injective over every field: linear dependence of the word vectors would give the same dependence of their derivative rows. For a map of finite free abelian groups this means its integral cokernel is free and its kernel zero, by Smith normal form. Setting homogenizing links to 1 sends the padded relations to these same words, so the conclusion holds in the layer window after commuting links. This proves the quasi-isomorphism to its ordinary H⁰ and integral freeness of the displayed algebra. Over a field the global-dimension bound also follows directly from the three directed scalar layers: each step of a minimal projective resolution advances its first nonzero layer.

For completeness the matrices counting the degree-zero letters by target row and source column are

    G_common = [[5,10],[7,12]],       G_full = [[4,10],[7,12]].

Before the fourteen extra names the common matrix is [[3,4],[4,9]] (subtract E_PP for the full chart). The two ℓ add 2 to the bulk/root entry, α,β add 2 to root/bulk, and (m₀,m_I) add a root/root and a root/bulk. The six TV entries add [[1,2],[1,2]], and x,y add one root/bulk and one bulk/bulk. The relation incidence matrix for both charts is [[4,10],[7,11]]. Each of the two 3-by-3 systems contributes [[1,2],[2,4]], and the gate matrix is the one just counted. Write |G| for the sum of entries of a matrix. The path basis before imposing the 32 word relations has size 12+3|G|+|G²|. In fact the two empty paths contribute in six layer pairs, each one-letter word in three, and each two-letter word in one; the commuting squares move all identity links to a fixed end. Here |G²|=598 and 572, respectively. Thus the two ordinary ranks are 680 and 651. The common quiver has 72 arrows and 66 relations, while the full has 70 and 65. These counts use the presented relations; minimality is not asserted.

## The signed window

The full square uses the tensor square of the full leaf window. The punctured square has the common-common, full-common, and common-full faces with the usual transition morphisms. It has 108 vertices; the full square has 36. If r=680 and s=651, their ordinary ranks are s² and r²+4rs, respectively, by the strict face-order formula. The two signed blocks are products in the two possible orders, so the finite signed window has 2·36·108=7,776 vertices. Its cross coefficient is still a finite complex. The diagrams for the coefficient use only the specified face maps, the two root pairs, relative bars of these finite directed algebras, duals, and products. Thus the entire signed window before the marked successor can be written with finite integer matrices.

The unstabilized compact-lift criterion holds for these particular windows as well. For the K₀ comparison every localized vertex is the old root or bulk with the same shift, and the two half-length evaluation vectors still give the unimodular matrix. For the remaining based-diagonal comparison, first use the two-step degree-weight window *before* passage to H⁰. Its folded resolution has the same elementary link and interval differences as the preceding Whitehead calculation. After reducing the localized diagonal to the heart, the twelve gate rows eliminate their letter variations by identity, the ℓ rows by left multiplication by D, and the boundary rows by left multiplication by T or its inverse. The last change of nine equation rows multiplies by DgT on the left. All are one-sided pivots or unipotent basis changes. The extra conditions for matrix inversion contribute the standard two inverse-homotopy and compatibility pairs, with one-sided invertible pivots, including the two K's. Thus the previous argument applies with the identical primary chart successor and its correct overlap identification. Passing from finite dg windows to their quasi-isomorphic ordinary H⁰ algebras preserves the compact lift by derived equivalence. This step uses the existing integral [direct graph proof](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md) and the relative face construction.

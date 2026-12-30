# The eight primary cones and the completely separated cutoff

Date: 2026-12-08T16:11:01+09:00
Agent: Codex subagent geometric_idealizer
Status: proved/agent for the homological implications, and verified-computationally over ℚ on all 64 ordered pairs of the eight displayed cones.

Use the full ordinary 651-dimensional six-vertex window of [the ordinary six-vertex presentations](../../auslander-reiten-counterexample/notes/2026-12-08-113442-two-six-vertex-ordinary-quivers-for-the-odd-cycle-charts.md). Take four identity links p01,b01,p12,b12, the raw nontrivial T,D blocks and K₋ on the first interval, and K₊ on the interval 0→2. These eight inversions generate the primary localization: the commutation squares and the four invertible links identify the two possible placements of every linear matrix. Write P for the sum of the eight cones in degrees −1 and 0. All computations use covariant paths between the named projectives; the opposite source merely transposes all Hom shapes.

The cohomology of End(P) is supported in degrees 0,1. A degree-minus-one cycle from one cone to another is a map h from the first target to the second source with hf=0=gh. The only nonzero underlying spaces possible are constant matrices at the shared layer 1. The length-three proper representation has rank one on both types and makes each of the indicated f invertible. It detects every nonzero constant matrix, so h=0.

The three kinds of intervals are ordered (0,1), (0,2), (1,2). Reverse degree-zero chain maps between different kinds vanish: both components vanish by directedness or the sole remaining component is a constant matrix and is detected by the same representation. For an individual adjacent interval the scalar identity links and K₋, and the raw invertible variable blocks of T and D, are pairwise Hom-orthogonal bricks. For the scalar links versus K₋ compare the independent coefficient m₀. For the T block the four distinct variables connect both source and target slots, forcing their two diagonal scalar actions to be equal. For D, comparing the coefficient matrices of its four independent bulk variables forces a commuting pair of 2-by-2 matrices to be the same scalar. Terms from different raw matrices lie on disjoint variables except the indicated scalar links in K₋; comparison on a disjoint variable and invertibility on the length-three module kill both remaining matrices. The sole 0→2 mark has scalar endomorphisms. Thus H=H⁰End(P) is split basic and directed; its ordinary global dimension is finite.

Here are the actual dimensions. The rows are sources and columns targets, in the order

    p01, b01, T, D, K₋, K₊, p12, b12.

For H they form the identity matrix with the following additional entries in the last two columns: rows p01,b01,T,D give respectively (4,7),(10,13),(2,2),(2,2). In particular K₋ and K₊ are *isolated scalar factors* of this entire ordinary endomorphism algebra. For W=H¹End(P) the rows are

    4   7  10  14   3   81   82  105
   10  12  21  22  10  150  150  204
   13  18  32  36  13  231  220  291
   20  22  42  45  20  300  282  384
    3   7  10  14   4   81   78   98
    4   7  11  14   4   86   81  105
    1   0   1   0   1    4    4    7
    0   1   1   2   0   10   10   12

The graded determinant of H+tW is −(1+t)^5(642t³+1026t²−169t−1). In particular the formal square-zero algebra H⋉W itself has both regular duals nonperfect by graded Cartan reciprocity. The [computation manifest](../../../results/gorenstein-symmetry-counterexample/primary_cone_extensions.md) gives the program, exact invocation and both dimension matrices. It uses the stored integral path presentation, QPA 0.2.1 for the actual rational quotient algebra, its canonical paths and all products, and exact rational elimination on the two differentials in the indicated Hom complexes. The kernel dimensions in degree minus one are also checked directly.

## Consequence for the signed outer construction

In the signed ambient arrow category write old objects as L_A=(A,A,id,0) and a boundary object as sP′=(P′,0); here P′ is the specified Serre translate of P in the opposite source and has the same two cohomology dimensions, up to transpose. The arrow mapping dg category admits the following closed, composition-stable subcomplexes as Hom models. For L_A→L_A one takes the same source and target map and zero homotopy on the identity arrow; its remaining homotopy is on the B-arrow. For L_A→sP′ one has just the source map. For sP′→L_A take zero source map and zero identity-arrow homotopy, retaining only the homotopy on the B-arrow (the discarded pair of terms is the cone of the identity). For sP′→sP′ take the ordinary source endomorphisms. Inspection of the composition rule shows that the composite sP′→L_A→sP′ is strictly zero. We may include all needed shifts by the standard shifted-object convention.

Take shifts large enough that the cochain groups of all nonboundary Hom blocks are nonpositive, as possible since each of the complexes is finite; arbitrary close-to-boundary choices are not included. In Q=End(L_A⊕sP′[r]), set C=τ≤0Q. Then C projects as a dg algebra onto τ≤0End(P′) by the preceding zero composition, and thence onto H. The C-bimodule Q/C is the inflation of the complex End(P′)/τ≤0End(P′), since all its other blocks vanish. Its only cohomology is W in degree 1, and projection onto W[−1] is a dg bimodule quasi-isomorphism over the preceding maps (the strict boundary in degrees 0,1 is enough; alternatively use the truncation projection). Consequently its K₋-diagonal component splits off as four copies of the same outer product of the right and left scalar characters at that label. The K₊ component has 86 copies. The same conclusion holds for the directed cutoff retaining just the forward old-to-boundary crossings and putting the graph-return block in the other layer: the omitted graph-return block is then a separate coefficient summand. For the completely separated smart cutoff the following elementary lemma already settles both sides.

Let C be proper connective and let B=C⋉M with a proper square-zero dg bimodule. Suppose M has at least two split copies, up to a common shift, of U=k_χ⊗ₖ k_χ for a dg character χ:C→k (actions on their respective sides). Then DB is nonperfect on both sides. Indeed the internal-weight bar calculation for DB⊗ᴸ_B C gives, in arbitrarily high successive weights, the terms

    cone(DM⊗ᴸ_C M→DC) ⊗ᴸ_C M^(⊗_C^L n)

up to the known suspensions; the opposite has reversed factor order. The map is the actual left action evaluation. A tensor of the dual of one chosen copy with a different chosen copy has zero evaluation: their pairing is identically zero and the C-action preserves the labels. This is a summand also in the derived evaluation, since the action factors through the diagonal pieces. Thus every late cone has a summand DU⊗ᴸ_C U^(⊗_C^L (n+1)), up to shifts. It is nonzero by H⁰(k⊗ᴸ_C k)=k over the connective algebra, or by its iterates over k. If DB were perfect, its graded perfectness would agree with ungraded perfectness by the weight-zero retraction argument. After reduction to C its internal weight support would then be finite. The contradiction is independent of smoothness of C. This proves that for the separated shifts B_N=C⋉(Q/C)[N] has both duals nonperfect. By [the periodic ordinary marked realization](2026-12-08-161101-a-periodic-ordinary-realization-of-the-connective-dual-test.md), both regular dimensions of the corresponding finite ordinary algebra are infinite as well.

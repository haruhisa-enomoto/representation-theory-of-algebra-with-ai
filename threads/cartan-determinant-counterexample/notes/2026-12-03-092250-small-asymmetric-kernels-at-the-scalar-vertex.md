# Sparse multiplication kernels at the scalar vertex of the six-label table

Date: 2026-12-03T09:22:50+09:00
Agent: /root/dg

Status: proved/agent, unaudited. The F₃ six-label table of the December 3 image-closure example has infinite global dimension under any split-complement multiplication whose binary scalar-corner multiplication kernel is nonsymmetric and has at most four entries. Arbitrary support whose restriction to the four leaves is acyclic is also excluded. The proofs work over any ground field for the split table. The support restrictions below apply without a size bound.

Write 0 for the old projective, write 1,2,3,4 for the leaves, and write e for the added scalar idempotent, f=1−e. All arms U=fAe and W=eAf have one dimension at each of the five sites. Put F=fAf, I=UW, D=F/I. The multiplication U⊗ₖW→I has kernel K. Its dimension matrix, also denoted K, is binary. The matrix of D is D₀+K, where

    D₀ = [3   1ᵀ],        T=D₀⁻¹ = [−1    1ᵀ  ].
         [1   I₄]                  [ 1   I₄−J₄]

Assume F→D has an algebra section. Since WU=0, this makes A a graded algebra with degree zero k×D, degree one U⊕W and degree two I. The grading may be taken with the specified vertex lifts, up to simultaneous conjugation. Inflation injects Yoneda extensions from the retract k×D into A, so finite global dimension of A requires finite global dimension of D. At finite global dimension graded simple resolutions give a polynomial Cartan inverse. The Schur complement on the scalar vertex in its graded Cartan matrix is D₀+(1−q²)K. Thus det(D₀+sK)=−1 identically (dimension coefficients are integers), and det C(D)=−1. Equivalently det(1+sTK)=1.

## Necessary conditions on the support

The subcorner B of D on the leaves has Cartan matrix I₄+K_leaf. If the directed support graph of K_leaf has no cycle, loops included, B is a directed split algebra and has finite global dimension and Cartan determinant one. Since D is obtained from B by adding the single label 0, the codimension-one theorem (Claim 15, [proof](2026-12-02-221831-ext-degrees-at-a-two-vertex-deletion.md)) gives det C(D)=1. Thus a directed cycle among the leaves is necessary.

At finite global dimension each diagonal of K must also be spanned by the projections of D-commutators on K. Here is a derivation independent of positive-degree coefficient comparisons. In the derived deletion Q=A//e, adjoin a contracting endomorphism h of e in homological degree one. The normalized category model for Q on the five surviving labels has degree zero F, degree one U⊗ₖW with differential multiplication, and no higher terms. Indeed the intervening normalized e-corner is rad(eAe)=0; equivalently retaining all words before normalization gives U⊗ₖW hⁿ in each n≥1, d(hⁿ)=0 for n even and hⁿ⁻¹ for n odd, and projection killing words with n≥2 is a quasi-isomorphism. Products of positive-degree words vanish because WU=0. The section of F→D and the inclusion of the cycles K give a dg quasi-isomorphism D⊕K[1]→Q on the five labels. In degree one of its normalized Hochschild complex, internal degree one at bar length zero gives precisely ⊕Kᵢᵢ, modulo D-commutators as boundaries. This is a direct summand because the differential preserves internal degree. Localization at e gives HH₁(Q)=0: HH₁(A)=0 for split finite global dimension and HH₀(k)→HH₀(A) injects, as is already seen on the simple residue trace. Hence HH₀(D,K)=0.

For a leaf l with K_ll=1, that conclusion requires either a center arm of K incident at l, or a reciprocal leaf pair of K incident at l. Indeed in e_l[D,K]e_l only an opposite pair between D and K can contribute, off the diagonal. The radical of e_lDe_l acts by zero on either outer one-dimensional coefficient at l, so diagonal commutators have zero projection (the split scalars cancel). For distinct leaves i,j the only possible nonzero Dᵢⱼ occurs when Kᵢⱼ=1. More precisely, writing Rᵢ and Cᵢ for the support of row i and column i of K, a contribution to the l-th projection requires some j≠l with either D_lj≠0, K_jl=1 and Rⱼ⊆R_l, or D_jl≠0, K_lj=1 and Cⱼ⊆C_l. This is because a nonzero action on the appropriate one-dimensional outer coefficient must carry the entire corresponding row or column of K into its target. This last test works for the center diagonal as well.

Write d for the number of leaf diagonals of K, h for the number of center–leaf arms in both directions, c for the number of off-diagonal leaf entries, and p=K₀₀. The coefficient of s in det(1+sTK) is h−c−p. In particular

    h=c+p,             |K|=2h+d.

## Up to three entries

For weight at most two, an asymmetric K satisfying the trace identity has d=0 and h=1. There is at most one off-diagonal leaf entry, so the leaf graph is acyclic. At weight three an asymmetric K must have d=h=1. After transpose write the unique center arm as K₀ₐ=1 and the diagonal as K_ll=1. There is at most one leaf arrow; the diagonal commutator condition forces a=l. If p=1 the other entry is K₀₀; the coefficient of s² is −1. If p=0 the third entry is K_bc with distinct leaves b,c. For any list of entries (iα,jα) the nonconstant coefficients of det(1+sTK) are the sums of principal minors of the small matrix (T_{jα,iβ}), by Sylvester's determinant identity. In the present three-entry case the coefficient of s² is

    −[l=b]−[l∉{b,c}].

Thus the only candidate has c=l and b≠l. Its three ones are in column l, at rows 0,b,l.

Each of the other two leaves z has scalar corner and one-dimensional arms to and from 0, with no other arms. If their composite through z at 0 vanished, the two arms would be primitive arrows forming a 2-truncated cycle. Indeed rad(e₀De₀) annihilates these one-dimensional arms; the bidirectional scalar subquiver with both length-two paths zero is then a split algebra retract after retaining all vertex idempotents and projecting the full radical to these two arrows modulo its square. Its simple extensions are unbounded. Finite global dimension therefore forces the return through z at 0 nonzero. Then multiplication Dz⊗ₖzD→DzD is injective on each matrix entry: the only nonidentity check is that return. The ideal is heredity and the quotient again has finite global dimension. This follows also from the projective homological ideal giving a homological epimorphism. The deletion decreases just the central diagonal by one among retained entries and preserves the determinant by the Schur complement. Apply this to the two untouched leaves successively. On the labels 0,b,l the resulting table is

    [1  1  2]
    [1  1  1]
    [1  0  2].

Here is a direct proof that this table admits no finite-global-dimension law. Use the convention that the table gives dimensions of maps from the row to the column (the transpose argument is identical). Both 0 and b are scalar. The l-corner is k[ε]/ε². By the strong no-loop theorem, ε is a sum of radical products through other vertices; the only possibility is through 0. If w spans l→0 then ε=wu for some u:0→l after scaling. For any v:0→l, vε=(vw)u=0 by the scalar corner at 0. Every other nonzero incident arrow space has dimension one, so the nilpotent ε annihilates it on the relevant side. To see the radical cube vanishes, consider length-three products of off-diagonal radical factors. A repeated vertex at distance two gives a radical diagonal product, which is either zero or a multiple of ε and hence annihilates the remaining factor. If the repeated vertex is at distance three, it must be l to give a nonzero result; the three-edge path would be l→0→b→l, whose first two factors have zero product because l→b=0. A walk of length three on three vertices necessarily has one of these repetitions. This proves J³=0. Every split algebra with J³=0 admits a nonnegative grading with semisimple degree zero by choosing a vertex-bimodule complement to J² in J. Finite global dimension would now force determinant +1, contradicting the displayed table.

## Four entries

For an asymmetric K there are only two possibilities by |K|=2h+d. If h=1 and d=2, there is at most one off-diagonal leaf arrow, and just one center arm. At least one leaf diagonal fails the commutator condition. If h=2 and d=0, a leaf cycle requires exactly a reciprocal pair b↔c, and p=0. Write v₁,v₂ for the leaf endpoints of the two center arms. Let z count these endpoints inside {b,c}, with multiplicity. Put δ=1 when the center arms are opposite directions with the same leaf endpoint, and put δ=0 otherwise. The second coefficient is 1+δ−z: the principal minor on the reciprocal pair is 1, the minor on the center arms is δ, and each center arm contributes −1 across the pair precisely when its endpoint lies in the pair. If δ=1 the table K is symmetric. Otherwise z=1 is necessary. Up to relabeling and transpose the two arms are (0,b),(0,j) or (0,b),(j,0) with j outside {b,c}. In each case the third coefficient is −1. In detail, order the entries (b,c),(c,b),(0,b),last. The 3×3 principal minors obtained by omitting entries in order are respectively (0,0,−1,0) for two outward arms and (0,0,−1,0) for the mixed arms, up to the choice of orientation on the first reciprocal pair. Their sum is −1. These cases exhaust all asymmetric kernels with at most four entries.

The cyclic leaf condition, every individual projected commutator condition, and the pencil minors remain available in greater weights. This argument leaves open sparse cyclic nonsymmetric kernels of weight at least five, and also nonsplit F→D.

## Independent polynomial parameters for the coefficient components

Let K=⊕K_j be any decomposition as D-bimodules, with dimension matrices K_j. Finite global dimension under the section hypothesis requires

    det(C_D−Σ t_j K_j)=det C_D

as a polynomial with independent parameters; in fact the matrices T K_j (or K_j T) are jointly nilpotent even though T=C₀⁻¹ does not itself use the multiplication. For the first assertion use the above dg model Q=D⊕K[1]. The quotient of a smooth dg category by a full subcategory is smooth: base-change the diagonal along the homological epimorphism to the quotient. Here Q is proper from the finite displayed model. Its finite-dimensional augmentation module D is perfect on either side (tensor the finite cell presentation of the diagonal with that proper module). The relative bar splitting of the augmented square-zero extension gives

    D⊗ᴸ_Q D ≃ ⊕_{n≥0}(K⊗ᴸ_D⋯⊗ᴸ_D K)[2n].

For example use the normalized relative bar in the derived category of D-bimodules; all face maps on positive bar length vanish because the augmentation ideal has zero multiplication. Resolving the individual D-tensor factors by ordinary bars gives the same formula without flatness assumptions. The left side has bounded finite-dimensional homology. In particular K^{⊗ᴸ_D n}=0 eventually by connectivity and the indicated shifts. Every ordered word of that length in individual K_j is a direct summand and vanishes. On dimension vectors the left-tensor functors from these kernels have matrices K_j C_D⁻¹: each functor sends the projective dimension columns C_D to the columns of K_j. Thus all ordered products of sufficiently large length in K_j C_D⁻¹ vanish. A weighted linear combination is nilpotent, proving the polynomial identity. Also T=C₀⁻¹=C_D⁻¹(1−K C_D⁻¹)⁻¹, where K is the sum of the matrices K_j, so replacing C_D⁻¹ by T inside arbitrary words preserves eventual vanishing. This yields the slightly more convenient polynomial identity

    det(D₀+Σ t_j K_j)=−1.

In particular a singleton off-diagonal cell as an entire D-bimodule summand immediately contradicts finite global dimension because all off-diagonal entries T_{ji} are nonzero. One can construct a decomposition without any multiplication choices. Form a graph on the cells (i,j) for which Kᵢⱼ=1. Join (a,j) to (b,j) whenever D_ba≠0 and Rₐ⊆R_b; join (i,a) to (i,b) whenever D_ab≠0 and Cₐ⊆C_b. Treat the resulting edges as undirected for components. Each component spans a D-bimodule, since an actual nonzero radical action from one cell to another necessarily obeys these inclusion rules. One may further remove any edges that cannot arise from a given pair of thin representations U,W. In particular the directions of the actual nonidentity actions on U and on W are separately acyclic, since a cycle would give a nonzero nilpotent radical action at a one-dimensional space. Their directed supports are also transitively closed, since compositions of nonzero maps of one-dimensional spaces are nonzero.

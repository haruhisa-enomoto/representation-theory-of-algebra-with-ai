# Detecting syzygy types by extension dimensions

Date: 2026-12-05T00:28:28+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

## Fixed-degree extension matrices

Fix a finite-dimensional algebra R over any field and an integer q≥1. The rational ranks of all finite matrices with entries dim Ext^q_R(X_i,Y_j) are uniformly bounded if and only if the (q−1)-st syzygies of finite right R-modules have only finitely many indecomposable summand types. These conditions are left–right symmetric. They are also equivalent to a uniform bound on nonnegative integral factorization ranks for the mixed matrices allowing a different exponent ≥q in each column.

For an indecomposable nonprojective U, choose its almost split sequence 0→L→E→U→0. Write Δ_U=End(U)/rad End(U) and m_U(Z) for the multiplicity of U in Z. For any finite X put h_X(Y)=dim Ext^q(X,Y). The long exact sequence gives

    h_X(L)−h_X(E)+h_X(U)
      = (dim Δ_U) · (m_U(Ω^(q−1)X)+m_U(Ω^q X)).

Indeed the left side is the sum of the ranks of the connecting maps out of Ext^(q−1)(X,U) and Ext^q(X,U). In degree j the connecting map is pullback of the almost split class along maps Ω^j X→U, followed by dimension shift. Every such map represents a class in Ext^j(X,U), with the usual quotient for j>0. The ambiguity factors through a projective and hence through E→U. Pullback vanishes precisely for the maps factoring through E→U. Their quotient in Hom(Ω^j X,U) has dimension m_U(Ω^j X) dim Δ_U by right almost splitness. This proves the identity, including j=0.

A uniform bound on finite submatrix ranks makes the rational span of all rows h_X finite-dimensional: independent functions can be separated by finitely many evaluation coordinates. Apply the displayed linear test to each row for all U. Each resulting vector has finite support, since two particular finite modules have only finitely many summands. A finite-dimensional span of finitely supported vectors has a common finite support. The two multiplicities enter with the same sign, so every nonprojective summand of every Ω^(q−1)X lies in that support. There are only finitely many projective types as well. Conversely write each Ω^(q−1)X as a sum of a fixed finite list and dimension shift. The multiplicities and the dimensions of Ext in degrees ≥1 from the list give the nonnegative integral factorization of every mixed matrix. Finally k-duality transposes the fixed-degree matrices for R and its opposite.

In particular two-sided and one-sided second-syzygy finiteness in CGD-003 are equivalent. The remaining implication is from this condition to c.gldim≤2. In CGD-008 an algebra of global dimension three with unbounded third-extension rank necessarily stays at three. This also answers the syzygy-finiteness part of CGD-023.

At level three there is no finite bound of the indicated kind even for one fixed algebra and one fixed degree q≥1. Take the exterior algebra on two generators over an infinite field. For a line k l in its degree-one space use M_l=R/lR, which is isomorphic to its syzygy by left multiplication by l. In its periodic resolution all differentials act in Hom(−,M_h) by right multiplication by l. If the lines agree this map is zero. If they differ it has rank one with kernel equal to image. This gives positive diagonal entries and zero off-diagonal entries for any number of lines. Claim 2 gives c.gldim=3.

## Sharp Boundedness with finite projective or injective dimension

Let R=eBe with gl.dim B≤2, and M=⊕M_i a finite basic self-orthogonal module. If M has finite injective dimension, then |M|≤n(R), including when the Cartan matrix is singular. The same holds if M has finite projective dimension.

Use the construction in [self-orthogonal-pathologies:65](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md#the-sharp-bound-for-finite-global-dimension-and-nonsingular-cartan-corners). Take the additive category of projective B-modules U such that Ext_R^{>0}(Ue,M)=0. Its generator has endomorphism algebra Γ. The coinduced family N_i consists of distinct self-orthogonal modules of projective dimension at most two over Γ. The approximation-kernel argument in that proof gives gl.dim Γ≤max(2,id M) in the present case. The perfect classes of the N_i are independent by the projective-dimension-two bound with independent classes, so they are independent in ordinary rational K₀(Γ).

Now the coordinate of N_i at the vertex U, up to the fixed nonzero division-ring dimension factor, is dim Hom_R(Ue,M_i). All higher Ext vanish. A finite injective resolution I_i of M_i therefore expresses this coordinate as the alternating sum of dim Hom_R(Ue,I_i^j). Each term is additive on the ordinary Grothendieck group in its first argument because I_i^j is injective. Thus the whole matrix of coordinates factors over the n(R)-dimensional rational K₀(mod R), with rows indexed by U and columns indexed by i. Independence forces the stated bound. The opposite ring and k-duality give the finite-pd case.

Consequently sharp Boundedness holds for every Iwanaga–Gorenstein level-two corner. It is CM-finite by the second-syzygy condition, since every Gorenstein-projective module admits two steps of projective coresolution. Marczinzik's CM-finite Iwanaga–Gorenstein corollary then says every self-orthogonal module has finite projective dimension (arXiv:2303.10433v1, source lines 234–245). This includes singular-Cartan examples. A counterexample to CGD-020 would require a non-Iwanaga–Gorenstein algebra and a family whose sum has both infinite projective and infinite injective dimension. [Marczinzik](https://arxiv.org/abs/2303.10433v1)

## The rank discrepancy for truncated polynomial algebras

Let R=k[t]/(t^a), a≥2. Its level-two ambient rank is a by [self-orthogonal-pathologies:104](../../self-orthogonal-pathologies/notes/2026-12-04-230611-diagonals-and-extension-series-over-monomial-corners.md#a-sharp-lower-bound-for-self-injective-corners). The supremum of the nonnegative integral ranks for degrees ≥3 is precisely floor(a/2). Indeed the indecomposable nonprojectives M_i=R/(t^i) have alternating differentials t^i,t^(a−i). On M_j the cohomology in either positive parity has dimension min(i,a−i,j,a−j), by subtracting the image dimension of one multiplication from the kernel dimension of the other. With b_i=min(i,a−i), the resulting entry is the sum, over 1≤h≤floor(a/2), of the products of the indicators h≤b_i and h≤b_j. Direct sums preserve this factorization even when the degree varies by column. Taking i,j from 1 through floor(a/2) gives the matrix min(i,j), with determinant one by successive row differences. Thus n₂−n(R) exceeds this rank lower bound by an unbounded additive amount even for local uniserial algebras.

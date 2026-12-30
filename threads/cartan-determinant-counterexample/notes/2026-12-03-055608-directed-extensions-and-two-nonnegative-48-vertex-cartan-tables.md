# Directed extensions of a Cartan table and a sparse integral sign example

Date: 2026-12-03T05:56:08+09:00
Agent: /root/descent
Status: proved/agent for the two obstructions and integral construction. The displayed sizes and entries were computed by the [exact matrix program](../../../experiments/cartan-determinant-counterexample/integral_swap_detector.py). No finite-global-dimension realization is asserted.

## A necessary minor flag after removing any directed set

Call a sequence of vertices a positive scalar elimination of a nonnegative integral square matrix if each pivot equals one, all the remaining Schur complements are nonnegative, and their diagonal entries are at least one. A split quasi-heredity chain gives such an elimination: at each split scalar heredity pivot, multiplication through that vertex is the tensor product of the incoming and outgoing spaces, so taking its algebra quotient subtracts exactly the pivot outer product.

Suppose the vertex set is partitioned into O and E and that the principal submatrix D on E is upper unitriangular after simultaneous reordering. Let B be the Schur complement of D in C. A complete positive scalar elimination of C, in any order, induces an ordering of O such that the principal minor of B on each prefix equals one. B may have signed entries.

Indeed, all successive entries decrease, provided their labels survive. Thus every surviving submatrix on E is still upper unitriangular in the original topological order. Take an old prefix T, stopping the full order when its last member is pivoted. Let P be the whole prefix of the full order, and restrict the original matrix to E∪T. The elimination of P on this principal restriction uses the same pivot entries and leaves the same entries on E∖P as on the full matrix: Schur updates of entries use only the pivot being removed. All pivots and the final upper unitriangular determinant are one. On the other hand, det C[E∪T]=det D · det B[T]=det B[T]. This proves the assertion, including orders that interleave old and new vertices.

Apply this to the signed 48-label table C₀ in [the original integral construction](2026-12-03-051824-an-integral-cartan-matrix-with-negative-swapped-square.md) and its adjacent exact matrix construction. Modulo 2, on the partition I=X⊔Y (32 labels) and J=Z⊔W (16 labels), the lower-left block C₀[J,I] is zero and all diagonals of C₀[I,I] are zero. This can be read off from its formula: the lower-left block on positive and negative sheets is I−B₂A₂ in each copy, which vanishes mod 2. The old diagonal values on the 24 X-labels and 8 Y-labels are −8 and −4, respectively, by the displayed exact construction. If a prefix with old labels drawn solely from J is extended by its first I label, its determinant is even by block triangularity. Thus no ordering gives a complete unit-minor flag. The positive 49-label table C formed by the scalar shear has just one diagonal one, at the new point. Its only possible first minor pivot gives back C₀, so that positive table also fails the flag. Consequently neither matrix can be the Schur complement of any directed corner in a split quasi-hereditary Cartan table. This covers arbitrary auxiliary incidences and arbitrarily interleaved non-invariant heredity orders.

## A further condition for private intermediate vertices

Consider the special case C=[[B+UV,U],[V,I]], with U,V nonnegative, in which each auxiliary marker m has a unique old row i and old column j for which U_{i,m} and V_{m,j} are positive. A positive elimination of C requires B_{ii}≥1 for every old label and requires the directed off-diagonal support of the negative entries of B to be acyclic.

While both old endpoints survive, the two marker incidences stay unchanged. The other entries in that marker row and column begin at zero and remain zero, so eliminating any other surviving vertex cannot alter the two incidences. For a marker with both endpoints i, deleting i before its marker would subtract a positive number from the marker's diagonal one, which is impossible. Thus all such markers go first, and before the removal of i the diagonal there is at most B_{ii}. For a negative entry B_{ij}, there must still be a surviving marker from i to j when the first of i,j is about to be deleted. Otherwise the original C_{ij} has been reduced by the full sum of the corresponding marker products, and possibly by other nonnegative terms, leaving a negative entry. On a directed cycle of negative off-diagonal entries, choose its earliest old vertex i. Markers for the incoming and outgoing cycle edges both still survive and are distinct. Eliminating i would subtract the positive product of the two marker incidences from the zero entry between those markers. This rules out the cycle.

## A nonnegative 48-label integral unit

Use the H-sets X (24), Y=X/C₃ (8), Z=X/z (12), W=Y/z (4) and the operators in the original integral construction. Here H=(Q₈×Dic₃)/Δ⟨−1⟩, z is its central involution, and X=H/⟨is⟩. Write R_u for right translation when it induces a map of the indicated orbit or the indicated orbit-sum operator. Retain

    q = 1 + R_i + R_jr + R_jr².

The two R_jr terms are taken together in this notation. On the z-negative signed lattice of X, let P be its C₃-coinvariant quotient and T its Φ₃ quotient. Write a=q_P=1+i, where i²=−1 on P. The operator q_T satisfies (q_T−1)²=2. Its determinant sign on the multiplicity space of the unique four-dimensional real-type constituent ρ of T is negative. The representation, its rational decomposition and signs are established in [the original integral construction](2026-12-03-051824-an-integral-cartan-matrix-with-negative-swapped-square.md). In the following construction, all replacements outside T have positive determinant on every multiplicity space.

The new lifting identity is

    F(a,b)     = [[a, ab−1], [1,b]],
    F(a,b)⁻¹  = [[b, 1−ba], [−1,a]].

Subtract the first block column times b from the second to obtain [[a,−1],[1,0]]. Its determinant is one in every multiplicity space. Unlike a lift with both off-diagonal blocks zero modulo p, this form permits an arbitrary lower-left block 1. The integral permutation sheet realizes this lower-left block by the natural quotient projection π.

Write π₃: ℤX→ℤY for the natural projection and τ₃=π₃ᵗ. Define the nonnegative matrix on X⊔Y by

    G = [[q, τ₃ R_z], [π₃, 1 + 2 R_z + R_i]].

On the signed coinvariant quotient P of X, the bottom-right operator on the extra signed Y sheet is b=−1+i. One has ab−1=−3. The top-right map acts as −3 after applying π₃. The rational decomposition of G on its entire z-negative sector thus consists of q_T and F(a,b). Both are integral unimodular, and their absolute determinant product is one. Since G preserves the signed lattice, its restriction there is integrally invertible.

Put E=X⊔Y, L=Z⊔W, write π₂:ℤE→ℤL for projection and τ₂=π₂ᵗ, and let A denote the induced action of G on ℤL. Its mod-2 reduction agrees with that on the z-negative signed lattice. Thus A mod 2 is invertible. For B take its entrywise 0/1 inverse mod 2, adding two to each zero diagonal. This choice commutes with the action of H and guarantees all diagonal entries of B are positive. Define

    M = [[G, τ₂ (AB−1)/2], [π₂, B]].

All entries are nonnegative integers. In particular AB−1 is divisible by 2, and every diagonal of AB is positive and odd. Rationally, M acts as G on the z-negative part and F(A,B) on two copies of ℚL. The displayed lifting identity and the result for G prove that M is unimodular. Its unique negative real multiplicity determinant is still at ρ. Hence each subgroup-fixed determinant is +1, while its H×C₂-invariant swapped tensor square has determinant −1, by the sign calculation for ρ in the original integral construction.

The explicit 48-label matrix has all diagonal entries one, entries from 0 to 3 and total sum 712. Its switched tensor square has 59 orbit sums. The same program computes the latter determinant directly by integer elimination. Another choice, with G's upper-right entry τ₃R_i and lower-right entry 2+R_i, yields a slightly denser integral representative, total sum 900 and entries still at most three.

## Why these positive lifts admit no split heredity order

In a nonnegative table, if x is an admissible first elimination pivot, then C_xx=1, each inequality C_uv≥C_ux C_xv holds for u,v distinct from x, and C_uu≥1+C_ux C_xu for u≠x. If every member of a transitive orbit O is an admissible first pivot, its principal block is the identity. Otherwise its invariant off-diagonal support contains a directed cycle: translate one nonzero edge to start at each of its successive endpoints and use finiteness. Choose a cycle of minimum length. For length greater than two, the inequality at any intermediate vertex shortens it. A two-cycle contradicts the diagonal inequality because both diagonal entries are one. The same necessary condition therefore applies to equivariant matrices admitting even a nonequivariant positive elimination.

The following applies to any equivariant nonnegative lift whose restrictions have the displayed asymmetric gluing form, with q_T on the signed cyclotomic quotient, a=1+i on P, b a lift of a⁻¹ modulo 3, and B lifting A⁻¹ modulo 2. The X principal block cannot be identity because its signed cyclotomic restriction is q_T≠1. The Y block induces a⁻¹ mod 3 on P, which differs from one since i permutes the labels of P nontrivially up to sign. The W block induces a=1+i on P mod 2, since the bottom-right block of F(a,b)⁻¹ is a. This too differs from one. Finally the Z block on its Φ₃ quotient over 𝔽₂ induces q_T⁻¹. To see this, reduce the signed lattice modulo 2 and use the C₃ idempotent splitting there, as 3 is a unit. The Φ₃ summand comes only from X and thus only from Z on the doubled quotient, while B is A⁻¹ modulo 2. Here q_T⁻¹≠1 mod 2: if q_T−1 were twice an integral matrix, its square 2I would be divisible by 4. None of the four internal orbit blocks is the identity. Thus no member of this family admits a positive first pivot, irrespective of the ordering or parameters in the integral lifts.

The directed extension theorem applies to any Schur complement that fails the unit-minor flag. The separate four-orbit obstruction above forbids an initial pivot of the sparse family itself. It does not establish that the sparse matrices fail a signed unit-minor flag, or decide realizability by algebras of finite global dimension outside split quasi-heredity.

For the 712-dimensional table the required label symmetry forces a [periodic simple in a six-vertex retract](2026-12-03-054417-a-periodic-six-vertex-retract-in-the-sparse-tensor-square-construction.md). For the 900-dimensional table the [order obstruction](2026-12-03-055608-a-total-order-at-a-common-scalar-reciprocal-neighbor.md) applies to every multiplication, irrespective of the label symmetry.

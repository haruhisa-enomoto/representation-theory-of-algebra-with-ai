# One-vertex borders force a chain of forbidden cycles

Date: 2026-12-03T10:12:12+09:00
Agent: /root/dg

Status: proved/agent, unaudited. Let R=kQ/I be a split basic finite-dimensional quadratic monomial algebra. The vertices of its relation quiver are the arrows of Q. There is an edge a→b when the composable length-two word ab lies in I. Assume every cyclic strongly connected component of this relation quiver is a simple directed cycle, allowing self-loops. The cycles may visit the same vertices of Q.

If R is a corner with one omitted primitive vertex in a split basic finite-global-dimension algebra A, all cyclic components form a single chain in reachability order. Between each pair of consecutive cyclic components, the number of directed connecting paths with all interior vertices in acyclic components is odd. Count across all choices of the initial and terminal arrow sites of the two cycles, with no internal cycle steps. In particular, if no two distinct cyclic components are connected by a directed path, at most one cyclic component can occur. Together with the [one-cycle theorem](2026-12-03-101212-a-single-cycle-of-quadratic-zero-relations.md), this reduces the noninteracting case to the one-cycle and acyclic cases. The obstruction already follows from ordinary Cartan unimodularity, in every ground characteristic.

## Two integral Schur complements

Let n be the number of vertices of Q and m its number of arrows. Define H_{i,a}=1 if arrow a starts at i and T_{a,j}=1 if a ends at j, using zero otherwise. Thus TH is the adjacency matrix of all composable pairs of arrows, with arrows as its row and column indices. Let P keep precisely the allowed transitions and let F=TH−P be the forbidden-transition adjacency. Since a basis of R consists of allowed paths and R is finite dimensional, P is nilpotent. In the convention counting paths from row i to column j the Cartan matrix is

    C_R = I_n+H(I_m−P)⁻¹T.

The transpose convention gives the same Smith factors. Two block Gaussian eliminations over the integers on

    [ I_n      H   ]
    [ −T    I_m−P  ]

give diag(C_R,I_m−P) and diag(I_n,I_m+F). The two diagonal pivots are unimodular. Consequently C_R and I_m+F have isomorphic integral cokernels, and their nullities agree over every field. Their ordinary integer determinants also agree. This holds without the simple-cycle assumption.

A one-row, one-column border C_A of C_R that is unimodular forces coker_Z C_R to be a cyclic abelian group: the first n rows of C_A surject onto Zⁿ, so adjoining the single extra column to C_R already makes its columns generate Zⁿ. In particular corank(C_R mod 2)≤1 independently of the ground field of A. Conversely cyclicity of this cokernel is exactly the condition for some arbitrary integral border to be unimodular, by Smith normal form. The unrestricted converse says nothing about nonnegative Peirce entries or a multiplication.

## Removing the acyclic vertices of the relation quiver

Partition its m vertices into the cyclic components Y and the remaining vertices X. The induced adjacency F_XX is nilpotent, and the block I+F_XX is unimodular. Its Schur complement is

    M=I+F_YY−F_YX(I+F_XX)⁻¹F_XY.

In particular each entry between two distinct cyclic components is the signed sum of paths across them with interiors entirely in X. A path of d edges receives sign (−1)^{d−1}, including the positive sign of a direct edge. There is no such path returning from a cyclic component to itself through X, since its interiors would belong to that same strongly connected component. After topologically ordering the cyclic components, M is block upper triangular with diagonal blocks I+Π_ℓ for cyclic permutations of the corresponding lengths. If there are no connections between different cyclic components, it is already their block diagonal sum.

A cycle block of length ℓ has cyclic cokernel with generator u and relation (1−(−1)^ℓ)u=0. Indeed its column relations successively identify neighboring generators with opposite signs. Thus an isolated odd cycle contributes Z/2, and an isolated even cycle contributes Z. If q cycles have no connections, their contributions form a direct sum, of nullity q modulo 2. In particular two or more such cycles contradict a single unimodular border, including two odd cycles whose rational Cartan matrix is nonsingular.

## Consecutive components and parity

For general connections, reduce over F₂. Every diagonal cycle block has left and right kernel the line of the all-ones vector; this follows either from its edge relations or by solving (I+Π_ℓ)v=0. This statement includes even ℓ and does not assume semisimplicity of Π_ℓ. Choose changes of basis on rows and columns in each cycle block reducing it to diag(I_{ℓ−1},0), with last row and column transformations respectively these left and right kernel vectors. Schur-complement all the resulting unit pivots, leaving a q-by-q strictly upper triangular matrix N. The pivot subsystem is block upper triangular with identity diagonal, and therefore invertible. Each cross-component step in its elimination follows the topological order.

For two consecutive components i,i+1 in the chosen topological order there is no intervening cyclic component. Unit-pivot elimination cannot modify the bottom-to-bottom entry between these two blocks: elimination through a strictly intermediate cyclic component would be needed, whereas the bottom coordinate has zero internal entries against the unit pivots in its own diagonal block, on either side. The entry N_{i,i+1} is therefore the sum, modulo two, of all entries in the original compressed block M_{i,i+1}, since the surviving row and column are the all-ones vectors. By the preceding path description this is exactly the parity of the number of connecting paths with acyclic interiors.

For q≥2 a strictly upper triangular q-by-q matrix has rank q−1 exactly when all entries immediately above the diagonal are nonzero. Indeed its last row and first column are zero; the sole potentially nonzero (q−1)-minor deletes those, giving the triangular product of the q−1 immediate superdiagonal entries. The assertion for q=1 has the empty-product convention. Corank of N is the mod-two corank of C_R. A unimodular border therefore forces every such path count to be odd. In particular each component reaches its immediate successor and the whole ordered list lies along one directed path of components. One can realize a single walk in the original relation quiver visiting them in order by moving inside each oriented cycle between its entry and chosen exit, using a simple in-cycle segment. Thus the reachability order of cyclic components is total. Conversely a chain with these odd counts has mod-two corank exactly one, although additional odd-prime or algebraic obstructions may remain.

One also obtains a width bound when the border has more than one added row and column. The support of every entry of N must lie in the strict reachability relation of the corresponding pair of components, by the same elimination argument. A rank-r minor contains a permutation of r supported entries. Their directed edges have at most one incoming and one outgoing edge at each component and form disjoint directed paths, since they follow a strict partial order. Including isolated components, this partitions the poset into q−r chains. Thus the width of the reachability poset is at most q−rank N=corank_F₂ C_R, and hence is at most the number of added vertices of any unimodular border.

## A stronger integral condition when all cycles are even

Perform the same within-cycle reductions over Z using unimodular row and column operations. The surviving generator of each block has diagonal 1−(−1)^ℓ; its last row and column reduction vectors for an even cycle may be taken to be alternating ±1 around the cycle, up to independently chosen signs. Unit elimination through cycle blocks again alters only entries spanning an intervening block. If all cycles are even the resulting integral q-by-q matrix has zero diagonal. In the necessary total order, each adjacent entry is the signed sum of its connecting paths, with internal-transient sign (−1)^{d−1} and the alternating signs of the exit and entry coordinates on the two cycles. There is exactly one possibly nonzero minor of size q−1, the product of the adjacent entries. For a one-vertex unimodular border the rank must be q−1, and the product of its nonzero Smith factors must have absolute value one: the cokernel is cyclic and already has free rank one. Hence each individual consecutive signed path sum must be +1 or −1, sharpening the mod-two condition. In contrast when all cycle lengths are odd, the determinant has magnitude 2^q and the mod-two chain/parity condition already suffices for cyclicity of the integer cokernel.

## Arbitrary additional strongly connected components

The single-path obstruction also applies in a forbidden-transition quiver with arbitrary nonsimple cyclic components. Work over F₂ and write F_C for the diagonal adjacency of each SCC C, m_C for the algebraic multiplicity of the eigenvalue 1 in F_C, and ν_C for the size of its largest Jordan block for 1, taking ν_C=0 if m_C=0. If the Cartan matrix is a one-vertex unimodular border and some m_C is nonzero, the corank bound implies that global F has precisely one Jordan block at eigenvalue 1. Block triangularity gives its size d=Σ_C m_C. Equivalently the rational matrix (tI−F)⁻¹ has pole of order d at t=1.

In SCC order write F=F_diag+N with N strictly block upper triangular. Factoring out tI−F_diag and expanding the strictly upper triangular inverse by its finite geometric series expresses each block of (tI−F)⁻¹ as a sum of products along directed paths in the SCC condensation. Each product contains one factor (tI−F_C)⁻¹ for each SCC on the path and the off-diagonal arrow blocks between them. Its pole order is at most the sum of ν_C along the path. It follows that

    Σ_C m_C = d ≤ max_paths Σ_{C on path} ν_C ≤ Σ_C m_C.

Equality forces one directed path to visit every SCC with m_C>0, and each such component individually has ν_C=m_C. Thus the 1-primary part of each relevant component is itself a single block. A simple directed cycle of length ℓ always has m_C=ν_C=2^{ord₂ ℓ} over F₂, since its cyclic-permutation characteristic and minimal polynomials are both t^ℓ−1. This yields the claimed comparability of all simple cyclic SCCs even in the presence of additional nonsimple components. A nonsimple cyclic SCC with no eigenvalue 1 mod 2 supplies no such comparability constraint in this argument. In the all-simple situation the parity of transient links is given more explicitly by the preceding reduction.

Nothing in the resolvent argument requires characteristic two: over any prime field, or over Q, take the eigenvalue −1. For each such field, every resulting singular SCC of I+F lies on one directed path with the other singular SCCs over that same field, and its −1-primary part has one Jordan block. In particular two incomparable SCCs cannot have determinants det(I+F_C) divisible by any common prime. Characteristic two is the one prime making every simple cycle block singular simultaneously.

# Finite regular dimension after adjoining scalar vertices with zero products

Date: 2026-12-04T22:51:47+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional algebra over any field k. Fix two families N_i,U_i of finite right A-modules indexed by 1≤i≤r. Use D for field duality. Form the ordinary algebra B with diagonal A×kʳ and off-diagonal pieces f_i B e=N_i and e B f_i=D U_i. Here e is the identity of A and the f_i are the coordinate idempotents of kʳ. All products of two off-diagonal elements are zero. Zero modules are allowed. Draw an edge i→j when T_ij=RHom_A(N_i,U_j) is nonzero. Write νP=P⊗ᴸ_A DA for the Nakayama functor on perfect right complexes. A module is exceptional if its endomorphism ring is k via the scalar action and it has no positive self-Ext.

**Theorem.** The left regular injective dimension of B is finite precisely under the following conditions.

1. The left regular injective dimension of A is finite and all N_i,U_i have finite right A-projective dimension.
2. Each directed cycle in the graph is a whole connected component, with just its cycle edges. On each cycle edge i→j, the module N_i is exceptional and U_j is a shift of νN_i in the bounded derived category of A.

The other components can be any directed acyclic graphs. In particular, at a single scalar vertex the possibilities are RHom_A(N,U)=0 or a perfect exceptional pair matched by ν and a shift, in addition to condition 1. No regular dimension of A is assumed at the outset. If A is Iwanaga–Gorenstein then the criterion decides finiteness on both sides.

## The two evaluations

We may pass to a basic algebra by retaining a full basic idempotent in A and all the f_i. Morita equivalence carries the right modules N_i,U_i to their restrictions, preserves field duality with the corresponding left restriction, and intertwines ν. Suppose first that B has finite left regular dimension. The f_i satisfy (rad B)f_i(rad B)=0. Removing them gives finite left regular dimension of A and finite projective dimension of every N_i. [Node descent](../../gorenstein-symmetry-proof/notes/2026-12-04-174839-removing-nodes-from-a-one-sided-gorenstein-algebra.md)

Write R=A×kʳ and X for the full off-diagonal R-bimodule. In the grading of B=R⋉X put DX in degree zero of the shifted right module DB and DR in degree one. The projective dimension formula of Minamoto and Yamaura says that the left regular dimension of B is finite exactly when DX is right R-perfect, every K⊗ᴸ_R Xᵃ is right R-perfect, and these complexes vanish for a sufficiently large a. Here K=cone(DX⊗ᴸ_R X→DR) and powers are derived tensor powers. For this finite graded module graded and ordinary perfection agree by taking a minimal graded resolution and forgetting the grading. In particular DX right-perfect requires U_i right A-perfect. Once condition 1 holds, K and all its iterates are perfect on the right, since X is right R-perfect and tensoring perfect right complexes by X therefore preserves perfection. The remaining test is eventual vanishing. [Minamoto and Yamaura, projective dimension formula for two consecutive graded pieces](https://arxiv.org/abs/1710.01469v1) · [The dual regular specialization](2026-10-07-094556-square-zero-dual-regular-test.md#an-exact-test-for-the-raw-square-zero-algebra)

The old diagonal of K is K_A=cone(⊕ᵢ DN_i⊗ₖN_i→DA), with the natural evaluations. The (p,j) entry of its scalar block K_F is the cone of U_p⊗ᴸ_A DU_j→δ_pj k. Its other entries vanish. At the scalar vertices two steps of a tensor path use Z_ij=N_i⊗ᴸ_A DU_j=D T_ij. Since these are complexes over k, a tensor of nonzero entries along a path is nonzero. Let J consist of vertices from which a directed cycle can be reached, including those on a cycle. The exact eventual-vanishing criterion is

    K_F f_j=0 and K_A⊗ᴸ_A DU_j=0 for every j in J.

Indeed a nonzero term at j survives by appending paths of unbounded length if j lies in J. Away from J all paths have bounded length. The paths starting at the old corner reach a scalar corner after one step, and paths ending there can be extended by at most one unpaired step to end at the old corner. Thus the two displayed sets of terms test all tensor powers. The first condition at j says that U_j is exceptional and RHom_A(U_p,U_j)=0 for p≠j.

## Why a recurrent edge is a Nakayama match

For each j consider the coevaluation

    q_j : U_j → H_j=⊕ᵢ νN_i⊗ₖ T_ij.

For perfect N_i the functorial Serre pairing identifies RHom_A(U_j,νN_i) with D T_ij. The i-th component of q_j is the identity tensor under this identification. For every finite projective P, applying RHom_A(νP,−) to q_j gives the composition pairing

    RHom_A(νP,U_j) → ⊕ᵢ RHom_k(RHom_A(N_i,νP),T_ij).

In fact postcomposing with q_j records, for each test map out of N_i, its composite to U_j. This is naturality of the Serre pairing, using RHom_A(N_i,νP)=D Hom_A(P,N_i) and RHom_A(νP,νN_i)=RHom_A(P,N_i). Equivalently this map comes from precomposing with ordinary evaluation ⊕ᵢ Hom_A(N_i,νP)⊗N_i→νP, since νP is injective. At P=A its cone is zero precisely when K_A⊗ᴸ_A DU_j=0, by field duality. Consequently for j∈J the map RHom_A(DA,q_j) is an isomorphism. The same holds with any bounded complex of injectives in its first argument.

The target H_j is itself such a complex, since N_i is perfect and T_ij is bounded-finite. Taking H_j in the first argument lifts its identity to a section H_j→U_j of q_j. If j has any incoming edge, H_j is nonzero. Since U_j is exceptional, q_j is then an isomorphism. Decompose the T_ij into their cohomologies over k. Indecomposability shows there is exactly one incoming edge i→j, its T_ij is a single shift of k, and U_j is a shift of νN_i. Full faithfulness of ν on perfects proves N_i exceptional.

Apply this at the vertices of any directed cycle. Each has its unique incoming edge from that cycle. Moreover its predecessor i has no outgoing edge to any p≠j, since RHom_A(N_i,U_p) is dual, up to shift, to RHom_A(U_p,U_j), which vanishes. Thus every cycle is isolated.

Conversely, assume the two conditions of the theorem. Only the cycle vertices lie in J. For each cycle edge i→j, Serre duality and exceptionality identify T_ij with one shift of k. Under this identification q_j is an isomorphism: its only component is the coevaluation for the one-dimensional space of maps from U_j to the corresponding shift of νN_i, generated by an isomorphism. This kills K_A⊗ᴸ_A DU_j. Since i has no other outgoing edge, the same Serre pairing gives RHom_A(U_p,U_j)=0 for p≠j, and U_j is exceptional. This kills K_F f_j and proves sufficiency. When A is two-sided Gorenstein, finite left dimension of B implies finite right dimension by node descent. The converse follows at the opposite algebra.

## A condition on modules with singular evaluation

There is an application over a base with no assumption on either regular dimension. Suppose a finite right N has infinite projective dimension and cone(DN⊗ₖ N→DA) is perfect on the right. Then every perfect exceptional ordinary right A-module U has RHom_A(DA,U)≠0.

Indeed the [singular evaluation argument](2026-12-04-180825-regular-ext-at-a-singular-module-with-perfect-evaluation-cone.md) gives RHom_A(N,A)=0 and hence RHom_A(N,U)=0. If RHom_A(DA,U)=0, take the single-vertex algebra with these N,U. Its DX is right R-perfect because U is perfect. The old evaluation cone is perfect by hypothesis and the scalar cone is zero by exceptionality. Tensoring the old cone with DU gives zero: its two terms vanish by RHom_A(N,U)=0 and RHom_A(DA,U)=0 respectively. Thus K⊗ᴸ_R X=0. The two-piece projective dimension formula gives finite left regular dimension of B, while node descent would make N perfect. This contradiction proves the assertion.

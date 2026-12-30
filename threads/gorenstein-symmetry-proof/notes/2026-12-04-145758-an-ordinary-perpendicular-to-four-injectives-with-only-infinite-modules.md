# An ordinary perpendicular to four injectives with only infinite nonzero modules

Date: 2026-12-04T14:57:58+09:00
Agent: Codex, serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Over every field k there is a 16-dimensional algebra A of finite global dimension and a direct sum T of four of its six indecomposable injectives such that a right A-module X has RHom_A(T,X)=0 only if X=0 or X is infinite-dimensional. Nonzero modules of countable dimension occur. These conclusions persist over every extension field. The algebra is a comparison for trying to turn an arbitrary large ordinary right-local module into a finite one.

Let B have two vertices 1,2 and three arrows a,b,c from 1 to 2. For right projectives P_j=e_jB let

    M₁=coker(P₂ → P₁),             arrow b,
    M₂=coker(P₂⊕P₂ → P₁),         arrows (a,c).

The displayed maps are injective, being the inclusions of linearly independent arrows in the radical of P₁. Thus the modules have dimension vectors (1,2) and (1,1), and each has Euler form χ_B(M_i,M_i)=−1. Explicitly the Euler value for (u,v) is u²+v²−3uv.

Add two independent sinks r₁,r₂ by the triangular algebra with blocks

    C = [ B    D M₁ ⊕ D M₂ ]
        [ 0          k²      ] .

The last bimodule has the evident left B-action and one component at each new idempotent. Thus the indecomposable right injective D(Ce_{r_i}) restricts to M_i on B and has one-dimensional fibre at r_i and zero at the other sink. Now append an arrow r_i→t_i for each i, killing every composition from an old vertex through r_i to t_i. Equivalently form A by a second upper triangular extension at two new sinks using as left C-modules the simples at r₁,r₂. In A every old projective is zero at the t_j. The indecomposable injective I_{r_i}=D(Ae_{r_i}) is unchanged, and I_{t_i}=P_{r_i} consists of the identity k→k from r_i to t_i. Put T=I_{r₁}⊕I_{r₂}⊕I_{t₁}⊕I_{t₂}.

The dimension is 5+(3+2)+2+2+2=16: the five dimensions of B, five added in D M₁⊕D M₂, two new sink vertices r, two arrows r→t, and two final vertices t. The quiver remains acyclic. Every nonzero projective cover of a simple has syzygy supported on later vertices, inductively giving finite global dimension.

Suppose X is an arbitrary right A-module. Perpendicularity to I_{t_i} says X(r_i)=0. Let P(i) be the finite minimal projective resolution of I_{r_i}, and let β^i_{d,j} be the multiplicity of P_j in its homological degree d. Restriction to the old vertices maps each old projective to its B-projective, and all new projectives to zero. It is exact and preserves radical entries between old indecomposables because all paths with both endpoints old belong to B. Hence the restricted resolution is exactly the minimal B-resolution of M_i.

Next evaluate P(i) at t_j. All old projectives vanish there. Among projectives supported at new vertices only P_{r_j} and P_{t_j} have a nonzero fibre, each one-dimensional. The only possible nonzero differential block on these fibres is induced by an arrow map P_{t_j}→P_{r_j}: diagonal entries among copies of either indecomposable vanish by minimality and the lack of loops. Since I_{r_i}(t_j)=0, exactness gives isomorphisms between the P_{t_j} block in degree d+1 and the P_{r_j} block in degree d. In particular β^i_{d+1,t_j}=β^i_{d,r_j} for all d≥0, with β^i_{0,t_j}=0. At the vertex r_j each old projective P_h has fibre dimension dim M_j(h). Among new projectives only P_{r_j} contributes, in dimension one. The Euler identity reads

    ∑_d (−1)^d β^i_{d,r_j} = δ_{ij}−χ_B(M_i,M_j).

The terms from old projectives give precisely the ordinary B Euler form by the previous restriction calculation. For j=i the right hand side equals 2, so some β^i_{d+1,t_i}>0.

Assume now all X(r_j)=0. Apply Hom_A(−,X) to P(i). The terms from the r_j drop out. Between the remaining old blocks the differential computes RHom_B(M_i,X|B). There are no paths between the old vertices and any t_j in either direction, and there is no radical map between the terminal projectives. The other blocks are therefore direct sums of the complexes X(t_j) concentrated in single degrees, with β^i_{d,t_j} copies in degree d. Vanishing for i=1,2 forces X(t_1)=X(t_2)=0 by the preceding positive Betti multiplicities. Conversely when all new fibres vanish, the only tests left are RHom_B(M_i,X|B)=0.

These two tests say that b:X(1)→X(2) and (a,c):X(1)→X(2)⊕X(2) are both isomorphisms. A finite-dimensional solution must vanish. For a countably infinite k-space W, set X(1)=X(2)=W, b=id, and let a,c be the coordinate maps of any fixed isomorphism W→W⊕W. Inflating by zero gives the stated infinite-dimensional witness. Everything is defined over the prime field.

In particular even a finite projective resolution and injective self-orthogonal test of finite rank do not turn a large ordinary perpendicular into a small one. Here exactly the original two indecomposable injectives are omitted. The full regular cogenerator has zero total perpendicular because A has finite global dimension. This does not decide the same passage for the canonical full cogenerator on an algebra of one-sided finite regular injective dimension.

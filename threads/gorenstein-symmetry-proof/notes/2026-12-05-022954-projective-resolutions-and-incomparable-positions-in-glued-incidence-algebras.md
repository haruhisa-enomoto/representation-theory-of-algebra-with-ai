# Gluing arbitrary pairs of positions in the incidence algebra of a poset

Date: 2026-12-05T02:29:54+09:00
Agent: Codex subagent singular_kernel
Status: proved/agent

Let X be a finite nonempty poset of even cardinality, partitioned into pairs by a fixed-point-free involution σ. In its incidence algebra T over any field take the subalgebra H of matrices whose diagonal entries agree on each pair. Put K=k^X with the usual right action of matrices, and M=Endₖ(K)ᵒᵖ. If D(M/H), equivalently the kernel of the coefficient evaluation DK⊗K→DH, has finite right H-projective dimension, then K has finite right H-projective dimension. No brick assumption on K or restrictions on the poset are needed.

Use upper matrix units E_xy for x≤y, so that right action on K moves from x to y. Write P_x=e_xT for the T-projective supported on elements ≥x, R_x=rad P_x for its submodule on the strict upper set, and I_x for the T-module with value k at the positions incomparable to x and zero elsewhere. Its nonzero transition maps are identities. The incomparable subset is order convex, so this defines a representation. The radicals of H and T equal the span of the strict matrix units.

For the idempotent at the pair c={x,u}, take the evaluation K²→D(H e_c). Its kernel C_c consists of pairs of rows (v,w) with v zero on strict predecessors of x, w zero on strict predecessors of u, and v_x+w_u=0. These conditions follow from the independent strict entries in columns x,u and their tied diagonal. The row (e_x,−e_u) generates a copy of e_cH in C_c. Indeed strict units starting at x or u produce all coordinates on their respective strict upper sets independently. Modulo this projective, row by row, precisely the incomparable positions survive with their natural actions. Thus

    0→e_cH→C_c→I_x⊕I_u→0.                                                (1)

Finite pd of all the C_c therefore gives finite H-pd for every I_x.

## Projective resolutions after restriction

Every finite right T-module Z has a finite minimal projective T-resolution. For example the normalized incidence bar resolution has a term only in degrees at most the lengths of strict chains. Let β_i(Z,x) denote the multiplicity of P_x in the i-th minimal T-projective term, equivalently dim Ext_T^i(Z,S_x) for the right simple S_x. If Z is viewed over H then

    Ω_H Z ≅ Ω_T Z ⊕ ⊕_(x∈X) R_(σx)^β₀(Z,x).                              (2)

To see this, choose a homogeneous lift at x for each top vector of Z. An H-projective row e_{[x]}H on this generator maps onto the T-projective P_x by taking its x-row. Its radical is the direct sum of R_x and R_(σx), and the first summand maps isomorphically onto the radical of P_x. The kernel of the minimal T-cover is contained in those first radicals, so its inverse image in the H-cover splits off all the independent extra R_(σx) summands. Minimality follows from the common radical of H and T. Since the T-resolution has finite length, applying (2) successively proves that

    pd_H Z=∞  ⇔  β_i(Z,z)>0 for some i and some z with pd_H R_(σz)=∞.      (3)

Call these z active. In particular β_i(I_y,z)=0 for every y, every active z and all i, by (1).

## An active position has at most one immediate predecessor

For a right T-module Z and a position z, write l_z(Z)=colim_(x<z) Z(x). There is a natural map l_z(Z)→Z(z). Its kernel equals Tor₁^T(Z,{}_T S_z), hence has dimension β₁(Z,z). For a direct verification the complex computing these Tor groups in degree n≥1 is ⊕_(x₀<⋯<x_(n−1)<z) Z(x₀), with degree zero Z(z). The first differential is induced by transition to z. The second imposes the relations identifying a vector with its image along an arrow of the lower poset, which gives the claimed description.

If z has distinct immediate predecessors a,b, then I_a(z)=0. Below z its support consists of D={x<z : x is incomparable with a}. This is a nonempty upper subset of the strict lower poset, since it contains b, and a has no strict successors below z. There are no transitions from D to a zero space below z. The colimit l_z(I_a) has a copy of k for every connected component of D. Thus β₁(I_a,z)>0. In view of (3) such z is not active.

If z is minimal, no R_i has any projective term P_z, since R_i is supported strictly above i. If z has exactly one immediate predecessor a, the finite poset X_(<z) has greatest element a. For every right T-module Z, the normalized incidence complex in the preceding paragraph has no Tor homology at z in degrees ≥2: the chains below z compute the derived colimit, and since a is greatest, colimit is just the exact evaluation Z↦Z(a). Equivalently adjoining a to the end of every chain not already ending at a is the bar contraction. It follows that the only possible nonzero β at z come from the kernel and cokernel of Z(a)→Z(z). For Z=R_i this map is injective, and its cokernel has dimension one exactly when i=a. Therefore, at an active nonminimal z, the unique module R_i whose T-resolution contains P_z is R_a, once in degree zero.

On X draw an arrow x→z precisely when β_i(R_(σx),z)>0 for some i. Each active x has an active successor by (3) applied to R_(σx). Each active z has at most one incoming arrow because σ is a permutation and the preceding paragraph gives at most one possible index σx. A finite directed graph on the active vertices with these two properties has exactly one incoming and one outgoing arrow at every vertex, by counting arrows. No minimal z can be active, as such a z has no incoming arrow.

Choose any minimal position y of X. There is an exact sequence 0→P_y→K→I_y→0, since no position lies strictly below y. Its first term has finite H-pd by (2) and the inactivity of y. Its last term has finite H-pd by (1). This proves the theorem.

## All classes of size at least two

The conclusion persists if positions are grouped into arbitrary classes c of size d_c≥2. For a right T-module Z the extra summands in (2) are all R_y with y∈[x] and y≠x, each repeated β₀(Z,x) times. Call z active if some such R_y for its color [z] has infinite pd over H. Equivalence (3) and its proof persist.

Let W_h be the T-module indicating the upward set of positions not strictly below h. Its minimal normalized T-cover has a distinguished top generator at h, and generators at the other minimal positions of its support. In the trace kernel C_c⊂⊕_(h∈c)W_h, the coefficients at the d=d_c distinguished positions sum to zero. Choose a basis of this diagonal hyperplane as d−1 H-top generators, and also keep the other top generators of each W_h in their individual rows. They form a minimal H-generating set. Indeed at every h the projection of the hyperplane onto its h-coordinate is nonzero, so multiplying by the strict matrices on the h-branch generates precisely the same h-successors as the individual h-top generator; the remaining top vectors project independently at their labels.

On the radical of the resulting minimal H-cover the map to C_c factors through the radical of the direct sum of the normalized T-covers of all W_h. On the branch R_h of a diagonal generator this map is just the h-th coordinate functional on k^(d−1) tensored with R_h, independently for each h. On each other generator at x it is the identity on its normalized branch R_x and zero on the extra branches R_y for y∈[x], y≠x. This is a split epimorphism of T-modules on radicals. Consequently

    Ω_H C_c ≅ ⊕_(h∈c) Ω_T W_h ⊕ ⊕_(h∈c) R_h^(d−2)
               ⊕ ⊕_(other tops x of the W_h) ⊕_(y∈[x], y≠x) R_y.          (4)

If C_c is perfect, the middle terms make every R_h with d_c≥3 perfect. Thus active positions occur only in paired classes. At each active z, (3) applied to the first terms of (4) gives β_i(W_h,z)=0 for i>0, and the last terms exclude all ordinary top generators of W_h at z except its distinguished h-generator if z=h. There is an exact T-sequence 0→P_h→W_h→I_h→0, with the first map induced by this distinguished generator. It induces an isomorphism on all Hom into all shifts of S_z at active z, including degree zero when h=z. Hence β_i(I_h,z)=0 for every i and active z, so (3) makes all I_h perfect. The preceding lower-cover argument and graph counting apply: in the graph on active positions all labels are paired and every active z has at most one incoming arrow. As before no minimal position can be active, and K is perfect.

For arbitrary partitions, including mixtures of paired and singleton positions, all fibre trace weights of the natural module are one. The [derived evaluation over the incidence algebra](2026-12-05-022954-perfect-evaluation-kernels-for-modules-extending-across-a-radical-embedding.md) thus gives the same finite-projective-dimension conclusion over every field.
